#!/usr/bin/env python3
"""
Generate a 10.0-second (300 frames @ 30 FPS) tactical FPS crouch-walk aiming
motion for Unitree G1 by combining the REAL LAFAN1 walking leg cycle
(walk1_subject1.csv) with a crouched tactical knee/hip offset and a two-handed
FPS rifle-aiming upper-body grip with gentle left-right sector scanning.
"""
import csv
import math
from pathlib import Path

FPS = 30
NUM_FRAMES = 300  # 10.0s @ 30 FPS
LOOP_BLEND = 15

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
    return quat_norm(tuple((a * math.sin((1-u)*th) + b * math.sin(u*th)) / s for a, b in zip(q1, q2)))

def main():
    base = Path(__file__).parent
    src = base / 'motions' / 'raw_clips' / 'walk1_subject1.csv'
    rows = load_csv(src)

    # Pick steady mid-clip walking segment (frames 300..600)
    start = min(300, max(0, len(rows) - NUM_FRAMES - 1))
    seg = rows[start:start + NUM_FRAMES]

    # Stabilize heading straight forward (+X)
    yaws = [quat_yaw(r[3], r[4], r[5], r[6]) for r in seg]
    out = []
    for i, (r, y) in enumerate(zip(seg, yaws)):
        t = i / FPS
        nr = list(r)

        # Rotate root quaternion to face straight forward (+X) with slight tactical forward tilt
        q_inv_y = (0.0, 0.0, math.sin(-y * 0.5), math.cos(-y * 0.5))
        q_fwd = quat_norm(quat_mul(q_inv_y, (r[3], r[4], r[5], r[6])))
        # Subtle forward crouch pitch (0.08 rad)
        q_pitch = (0.0, math.sin(0.04), 0.0, math.cos(0.04))
        nr[3], nr[4], nr[5], nr[6] = quat_norm(quat_mul(q_pitch, q_fwd))

        # Keep real walking X/Y displacement rotated to forward heading, drop Z for crouch
        nr[0] = t * 0.55
        nr[1] = 0.0
        nr[2] = max(0.56, r[2] - 0.14)

        # --- LOWER BODY: Real LAFAN1 walk gait + tactical crouch offset ---
        # L leg (7..12): hip_pitch, hip_roll, hip_yaw, knee, ankle_pitch, ankle_roll
        nr[7]  = max(-1.6, r[7] - 0.32)   # L hip pitch more flexed
        nr[8]  = r[8] + 0.06              # slightly wider stance
        nr[10] = min(2.2, r[10] + 0.52)   # L knee crouched
        nr[11] = max(-0.82, r[11] - 0.22) # L ankle compensated
        # R leg (13..18)
        nr[13] = max(-1.6, r[13] - 0.32)
        nr[14] = r[14] - 0.06
        nr[16] = min(2.2, r[16] + 0.52)
        nr[17] = max(-0.82, r[17] - 0.22)

        # --- WAIST: Tactical lean forward + smooth sector scan left/right ---
        scan = math.sin(t * math.pi * 0.6) * 0.22
        bob = math.sin(t * math.pi * 2.0) * 0.025
        nr[19] = -0.20 + scan             # waist_yaw (angled like FPS shooter + scanning)
        nr[20] = -0.04                    # waist_roll
        nr[21] = 0.28 + bob               # waist_pitch (hunched forward)

        # --- LEFT ARM (22..28): Support hand extended forward under M4A1 handguard ---
        nr[22] = -1.12 + bob * 0.4        # left_shoulder_pitch
        nr[23] = 0.02                     # left_shoulder_roll
        nr[24] = -0.46                    # left_shoulder_yaw (reach across to handguard)
        nr[25] = 0.28                     # left_elbow (extended forward under barrel)
        nr[26] = -0.85                    # left_wrist_roll (palm up cradling handguard)
        nr[27] = 0.10                     # left_wrist_pitch
        nr[28] = 0.0                      # left_wrist_yaw

        # --- RIGHT ARM (29..35): Trigger hand on pistol grip, stock in shoulder pocket ---
        nr[29] = -0.62 + bob * 0.4        # right_shoulder_pitch
        nr[30] = -0.18                    # right_shoulder_roll
        nr[31] = 0.24                     # right_shoulder_yaw
        nr[32] = -0.45                    # right_elbow (grip aligned with pistol grip)
        nr[33] = 0.10                     # right_wrist_roll
        nr[34] = 0.15                     # right_wrist_pitch
        nr[35] = 0.0                      # right_wrist_yaw

        out.append(nr)

    # Seamless loop blend
    for k in range(LOOP_BLEND):
        idx = len(out) - LOOP_BLEND + k
        u = 0.5 - 0.5 * math.cos(((k + 1) / (LOOP_BLEND + 1)) * math.pi)
        r1, r2 = out[idx], out[0]
        bl = [r1[c] + (r2[c] - r1[c]) * u for c in range(36)]
        bl[3], bl[4], bl[5], bl[6] = quat_slerp((r1[3], r1[4], r1[5], r1[6]), (r2[3], r2[4], r2[5], r2[6]), u)
        out[idx] = bl

    # 5-point Savitzky-Golay filter
    sg = [-3.0, 12.0, 17.0, 12.0, -3.0]
    n = len(out)
    smoothed = [list(r) for r in out]
    for i in range(n):
        for col in [2] + list(range(7, 36)):
            smoothed[i][col] = sum(out[(i + j - 2) % n][col] * w for j, w in enumerate(sg)) / 35.0

    out_path = base / 'motions' / 'fps_crouch_walk.csv'
    with out_path.open('w', newline='') as fp:
        w = csv.writer(fp)
        for r in smoothed:
            w.writerow([f'{v:.6f}' for v in r])
    print(f'Wrote {len(smoothed)} frames ({len(smoothed)/FPS:.1f}s @ {FPS} FPS) -> {out_path}')

if __name__ == '__main__':
    main()
