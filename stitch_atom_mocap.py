#!/usr/bin/env python3
"""
Stitch a 7.0-second (420 frames @ 60 FPS) Unitree G1 boxing routine directly
from 5 REAL human motion capture clips downloaded from Hugging Face
(exptech/g1-moves):
  1. M_Move1       (Guard Combo)   -> 0.0s - 1.5s (90f)
  2. M_ShortMove12 (Quick Jab)     -> 1.5s - 2.6s (66f)
  3. M_Move9       (Level Change)  -> 2.6s - 4.1s (90f) [deepest bob & weave]
  4. M_Move7       (Rapid Punch)   -> 4.1s - 5.8s (102f) [fastest 1-2 combo]
  5. M_ShortMove16 (Power Burst)   -> 5.8s - 7.0s (72f)  [explosive finish]
"""
import csv
import math
from pathlib import Path

FPS = 60
BLEND_FRAMES = 12  # 0.20s smooth crossfade between real mocap clips
ARM_COLS = [22, 23, 24, 25, 29, 30, 31, 32]  # L/R shoulder & elbow

def load_csv(path: Path):
    with path.open() as f:
        return [[float(x) for x in r] for r in csv.reader(f) if len(r) >= 36]

def quat_yaw(qx, qy, qz, qw):
    siny_cosp = 2.0 * (qw * qz + qx * qy)
    cosy_cosp = 1.0 - 2.0 * (qy * qy + qz * qz)
    return math.atan2(siny_cosp, cosy_cosp)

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

def find_best_window(rows, win_len, mode='arm_vel'):
    n = len(rows)
    if n <= win_len:
        return 0
    best_i, best_score = 0, -1e9
    step = 6
    for i in range(0, n - win_len, step):
        seg = rows[i:i + win_len]
        if mode == 'low_z':
            # Deepest bob & weave (lowest min z + active motion)
            min_z = min(r[2] for r in seg)
            z_range = max(r[2] for r in seg) - min_z
            score = -min_z * 2.0 + z_range * 1.5
        else:
            # Highest arm punching velocity
            vel = sum(abs(seg[k+1][c] - seg[k][c]) for k in range(len(seg)-1) for c in ARM_COLS)
            score = vel
        if score > best_score:
            best_score = score
            best_i = i
    return best_i

def normalize_segment(seg):
    # Rotate segment around Z so initial heading faces +X (yaw = 0)
    yaw0 = quat_yaw(seg[0][3], seg[0][4], seg[0][5], seg[0][6])
    q_inv_yaw = (0.0, 0.0, math.sin(-yaw0 * 0.5), math.cos(-yaw0 * 0.5))
    x0, y0 = seg[0][0], seg[0][1]
    c, s = math.cos(-yaw0), math.sin(-yaw0)
    out = []
    for r in seg:
        nr = list(r)
        dx, dy = r[0] - x0, r[1] - y0
        nr[0] = dx * c - dy * s
        nr[1] = dx * s + dy * c
        q = quat_norm(quat_mul(q_inv_yaw, (r[3], r[4], r[5], r[6])))
        nr[3], nr[4], nr[5], nr[6] = q
        out.append(nr)
    return out

def blend_frames(r1, r2, u):
    # Cosine ease
    w = 0.5 - 0.5 * math.cos(u * math.pi)
    out = [r1[k] + (r2[k] - r1[k]) * w for k in range(36)]
    q = quat_slerp((r1[3], r1[4], r1[5], r1[6]), (r2[3], r2[4], r2[5], r2[6]), w)
    out[3], out[4], out[5], out[6] = q
    return out

def main():
    base = Path(__file__).parent
    src_dir = Path('/Users/fe.tony/.gemini/antigravity/brain/9b2ac43e-ef19-4dcb-8a4f-0240643a3a87/scratch/tiktok')
    if not (src_dir / 'M_Move1.csv').exists():
        src_dir = base / 'motions' / 'raw_clips'

    plan = [
        ('M_Move1.csv',       'Guard Combo',  90 + BLEND_FRAMES,  'arm_vel'),
        ('M_ShortMove12.csv', 'Quick Jab',    66 + BLEND_FRAMES,  'arm_vel'),
        ('M_Move9.csv',       'Level Change', 90 + BLEND_FRAMES,  'low_z'),
        ('M_Move7.csv',       'Rapid Punch',  102 + BLEND_FRAMES, 'arm_vel'),
        ('M_ShortMove16.csv', 'Power Burst',  72,                 'arm_vel'),
    ]

    segments = []
    for fn, label, length, mode in plan:
        rows = load_csv(src_dir / fn)
        start = find_best_window(rows, length, mode)
        seg = normalize_segment(rows[start:start + length])
        print(f'  [{label:13s}] {fn:18s} frames {start}..{start+len(seg)} ({len(seg)/FPS:.2f}s)')
        segments.append(seg)

    # Stitch with smooth crossfade
    stitched = list(segments[0])
    for seg in segments[1:]:
        b = min(BLEND_FRAMES, len(stitched), len(seg))
        # Align XY start of new segment to end of previous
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

    stitched = stitched[:420]
    out_path = base / 'motions' / 'atom_boxing_7s_mocap.csv'
    with out_path.open('w', newline='') as fp:
        w = csv.writer(fp)
        for r in stitched:
            w.writerow([f'{v:.6f}' for v in r])
    print(f'Wrote stitched real mocap: {len(stitched)} frames ({len(stitched)/FPS:.2f}s @ {FPS} FPS) -> {out_path}')

if __name__ == '__main__':
    main()
