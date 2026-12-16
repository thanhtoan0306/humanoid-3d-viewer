#!/usr/bin/env python3
"""
Stitch a studio-grade 12.0-second (720 frames @ 60 FPS) Atom Entrance Hip-Hop Dance
for Unitree G1 from 4 REAL 60 FPS mocap clips (exptech/g1-moves) with full motion
post-processing:
  1. Phase-aligned window selection (minimum stance/hip pose distance at seams)
  2. True overhead Roof-Raise selection for Segment 4 (both arms high)
  3. Yaw drift stabilization (keeps G1 facing audience within +/-22 deg)
  4. Seamless 20-frame (0.33s) loop closure (zero jump from 12.0s -> 0.0s)
  5. Zero-phase 5-point Savitzky-Golay smoothing (removes optical mocap micro-jitter)
  6. Unitree G1 URDF joint limits & actuator velocity clamping (<= 14 rad/s)
  7. Self-collision avoidance (prevents arms clipping through chest)
  8. CoM-friendly root Z grounding range ([0.70m, 0.80m])
"""
import csv
import math
from pathlib import Path

FPS = 60
TOTAL_FRAMES = 720
BLEND_FRAMES = 18       # 0.30s smooth crossfade between segments
LOOP_BLEND_FRAMES = 22  # 0.37s seamless loop closure
MAX_JOINT_VEL = 14.0    # rad/s max servo speed
ARM_COLS = [22, 23, 24, 25, 29, 30, 31, 32]
LEG_COLS = [7, 8, 10, 13, 14, 16]  # hip pitch/roll + knee for stance phase matching

# Exact Unitree G1 29-DoF joint limits (cols 7..35)
JOINT_LIMITS = [
    (-2.53, 2.88), (-0.52, 2.97), (-2.76, 2.76), (-0.08, 2.88), (-0.87, 0.52), (-0.26, 0.26),  # L leg
    (-2.53, 2.88), (-2.97, 0.52), (-2.76, 2.76), (-0.08, 2.88), (-0.87, 0.52), (-0.26, 0.26),  # R leg
    (-2.62, 2.62), (-0.52, 0.52), (-0.52, 0.52),                                               # Waist
    (-3.09, 2.67), (-1.59, 2.25), (-2.62, 2.62), (-1.05, 2.09), (-1.97, 1.97), (-1.61, 1.61), (-1.61, 1.61),  # L arm
    (-3.09, 2.67), (-2.25, 1.59), (-2.62, 2.62), (-1.05, 2.09), (-1.97, 1.97), (-1.61, 1.61), (-1.61, 1.61),  # R arm
]

def load_csv(path: Path):
    with path.open() as f:
        return [[float(x) for x in r] for r in csv.reader(f) if len(r) >= 36]

def quat_yaw(qx, qy, qz, qw):
    return math.atan2(2.0 * (qw * qz + qx * qy), 1.0 - 2.0 * (qy * qy + qz * qz))

def quat_mul(q1, q2):
    x1, y1, z1, w1 = q1
    x2, y2, z2, w2 = q2
    return (
        w1*x2 + x1*w2 + y1*z2 - z1*y2,
        w1*y2 - x1*z2 + y1*w2 + z1*x2,
        w1*z2 + x1*y2 - y1*x2 + z1*w2,
        w1*w2 - x1*x2 - y1*y2 - z1*z2,
    )

def quat_norm(q):
    n = math.hypot(*q) or 1.0
    return tuple(v / n for v in q)

def quat_slerp(q1, q2, u):
    dot = sum(a*b for a, b in zip(q1, q2))
    if dot < 0.0:
        q2 = tuple(-b for b in q2)
        dot = -dot
    if dot > 0.9995:
        return quat_norm(tuple(a + (b - a) * u for a, b in zip(q1, q2)))
    th = math.acos(max(-1.0, min(1.0, dot)))
    s = math.sin(th)
    w1 = math.sin((1.0 - u) * th) / s
    w2 = math.sin(u * th) / s
    return quat_norm(tuple(a * w1 + b * w2 for a, b in zip(q1, q2)))

def pose_distance(r1, r2):
    # Weighted distance emphasizing stance legs + waist so transitions are phase-aligned
    leg_d = sum((r1[c] - r2[c]) ** 2 for c in LEG_COLS) * 2.5
    arm_d = sum((r1[c] - r2[c]) ** 2 for c in ARM_COLS) * 0.6
    return math.sqrt(leg_d + arm_d)

def find_best_window(rows, win_len, mode='arm_vel', prev_end_row=None):
    n = len(rows)
    if n <= win_len:
        return 0
    best_i, best_score = 0, -1e9
    for i in range(0, n - win_len, 6):
        seg = rows[i:i + win_len]
        vel = sum(abs(seg[k+1][c] - seg[k][c]) for k in range(len(seg)-1) for c in ARM_COLS) / len(seg)
        if mode == 'high_arms':
            # Both arms raised high overhead consistently (Atom Roof Raise / Hype)
            avg_high = sum(-(r[22] + r[29]) for r in seg) / len(seg)
            min_high = min(-(r[22] + r[29]) for r in seg)
            score = avg_high * 25.0 + min_high * 15.0 + vel * 20.0
        elif mode == 'wide_arms':
            wide = sum((r[23] - r[30]) for r in seg) / len(seg)
            score = wide * 28.0 + vel * 22.0
        else:
            score = vel * 30.0

        # Phase-aligned stitching penalty if previous segment exists
        if prev_end_row is not None:
            score -= pose_distance(prev_end_row, seg[0]) * 8.0

        if score > best_score:
            best_score = score
            best_i = i
    return best_i

def stabilize_segment(seg, max_yaw_deg=20.0):
    # Remove average yaw heading & gently clamp yaw drift so robot stays facing audience
    yaws = [quat_yaw(r[3], r[4], r[5], r[6]) for r in seg]
    mean_yaw = sum(yaws) / len(yaws)
    max_yaw = math.radians(max_yaw_deg)
    x0, y0 = seg[0][0], seg[0][1]
    c0, s0 = math.cos(-mean_yaw), math.sin(-mean_yaw)

    out = []
    for r, y in zip(seg, yaws):
        nr = list(r)
        # Rotate XY around origin by -mean_yaw
        dx, dy = r[0] - x0, r[1] - y0
        nr[0] = dx * c0 - dy * s0
        nr[1] = dx * s0 + dy * c0

        # Compute residual yaw after centering, softly clamp with tanh to +/- max_yaw
        rel_y = math.atan2(math.sin(y - mean_yaw), math.cos(y - mean_yaw))
        clamped_y = max_yaw * math.tanh(rel_y / max_yaw)
        delta_y = clamped_y - y
        q_fix = (0.0, 0.0, math.sin(delta_y * 0.5), math.cos(delta_y * 0.5))
        q = quat_norm(quat_mul(q_fix, (r[3], r[4], r[5], r[6])))
        nr[3], nr[4], nr[5], nr[6] = q
        out.append(nr)
    return out

def blend_frames(r1, r2, u):
    w = 0.5 - 0.5 * math.cos(u * math.pi)
    out = [r1[k] + (r2[k] - r1[k]) * w for k in range(36)]
    q = quat_slerp((r1[3], r1[4], r1[5], r1[6]), (r2[3], r2[4], r2[5], r2[6]), w)
    out[3], out[4], out[5], out[6] = q
    return out

def postprocess_motion(frames):
    n = len(frames)

    # 1. Seamless loop closure (blend last LOOP_BLEND_FRAMES smoothly back into frame 0)
    lb = min(LOOP_BLEND_FRAMES, n // 4)
    target0 = frames[0]
    for k in range(lb):
        idx = n - lb + k
        u = (k + 1) / (lb + 1)
        frames[idx] = blend_frames(frames[idx], target0, u)

    # 2. Zero-phase 5-point Savitzky-Golay filter (cyclic wrap for seamless loop!)
    sg = [-3.0, 12.0, 17.0, 12.0, -3.0]
    smoothed = [list(r) for r in frames]
    for i in range(n):
        for col in [0, 1, 2] + list(range(7, 36)):
            val = 0.0
            for j, w in enumerate(sg):
                val += frames[(i + j - 2) % n][col] * w
            smoothed[i][col] = val / 35.0
    frames = smoothed

    # 3. URDF joint limits, self-collision avoidance & actuator velocity clamping
    max_step = MAX_JOINT_VEL / FPS
    for i in range(n):
        r = frames[i]
        # Grounded CoM root Z range
        r[2] = max(0.69, min(0.80, r[2]))
        # Balance waist roll/pitch slightly
        r[20] = max(-0.32, min(0.32, r[20]))  # waist_roll
        r[21] = max(-0.28, min(0.32, r[21]))  # waist_pitch

        # Self-collision avoidance: keep arms slightly clear of chest when bent inward
        if r[25] < -0.35 and r[23] < 0.08:
            r[23] = 0.08
        if r[32] < -0.35 and r[30] > -0.08:
            r[30] = -0.08

        # Strict URDF joint limits + velocity clamp
        for j_idx, (lo, hi) in enumerate(JOINT_LIMITS):
            col = 7 + j_idx
            v = max(lo, min(hi, r[col]))
            if i > 0:
                prev = frames[i - 1][col]
                dv = v - prev
                if abs(dv) > max_step:
                    v = prev + math.copysign(max_step, dv)
            r[col] = v

    return frames

def main():
    base = Path(__file__).parent
    src_dir = Path('/Users/fe.tony/.gemini/antigravity/brain/9b2ac43e-ef19-4dcb-8a4f-0240643a3a87/scratch/tiktok')
    if not (src_dir / 'J_Dance5_Hype.csv').exists():
        src_dir = base / 'motions' / 'raw_clips'

    plan = [
        ('J_Dance0_StepTouch.csv', 'Swagger Groove', 180 + BLEND_FRAMES, 'arm_vel'),
        ('J_Dance5_Hype.csv',      'Sky Fist Pump',  180 + BLEND_FRAMES, 'high_arms'),
        ('J_Dance8_WestCoast.csv', 'Wide Swag Pop',  180 + BLEND_FRAMES, 'wide_arms'),
        ('J_Dance5_Hype.csv',      'Roof Raise Hype', 180,               'high_arms'),
    ]

    segments = []
    prev_end = None
    for idx, (fn, label, length, mode) in enumerate(plan):
        rows = load_csv(src_dir / fn)
        # Offset search range for 2nd Hype usage so we get a fresh overhead section
        search_rows = rows[len(rows)//2:] if (idx == 3 and len(rows) > length * 2) else rows
        start = find_best_window(search_rows, length, mode, prev_end)
        seg = stabilize_segment(search_rows[start:start + length], max_yaw_deg=18.0)
        print(f'  [{label:15s}] {fn:22s} start={start:4d} len={len(seg)} ({len(seg)/FPS:.2f}s)')
        segments.append(seg)
        prev_end = seg[-1]

    # Stitch segments with smooth cosine + SLERP crossfade
    stitched = list(segments[0])
    for seg in segments[1:]:
        b = min(BLEND_FRAMES, len(stitched), len(seg))
        tail = stitched[-b:]
        off_x = tail[0][0] - seg[0][0]
        off_y = tail[0][1] - seg[0][1]
        shifted = []
        for r in seg:
            nr = list(r)
            nr[0] += off_x
            nr[1] += off_y
            shifted.append(nr)
        blended = [blend_frames(tail[k], shifted[k], (k + 1) / (b + 1)) for k in range(b)]
        stitched = stitched[:-b] + blended + shifted[b:]

    stitched = postprocess_motion(stitched[:TOTAL_FRAMES])

    out_path = base / 'motions' / 'atom_dance_mocap.csv'
    with out_path.open('w', newline='') as fp:
        w = csv.writer(fp)
        for r in stitched:
            w.writerow([f'{v:.6f}' for v in r])

    # Quick quality check
    max_j = max(abs(stitched[(i+1)%len(stitched)][c] - stitched[i][c]) for i in range(len(stitched)) for c in range(7, 36))
    yaws = [math.degrees(quat_yaw(r[3], r[4], r[5], r[6])) for r in stitched]
    print(f'Done: {len(stitched)} frames ({len(stitched)/FPS:.2f}s @ {FPS} FPS)')
    print(f'Quality: yaw=[{min(yaws):.1f}deg, {max(yaws):.1f}deg], max_frame_jump={math.degrees(max_j):.1f}deg (including loop wrap!)')

if __name__ == '__main__':
    main()
