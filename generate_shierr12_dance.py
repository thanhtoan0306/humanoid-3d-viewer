#!/usr/bin/env python3
"""
Generate a 14.8-second (888 frames @ 60 FPS) 36-column Unitree G1 CSV dance
learned from TikTok @shierr12 (video 7337103260555300138):
  0.0s - 2.2s: Wide ready stance + rhythmic bounce
  2.4s - 3.6s: Left hand point forward toward camera
  4.0s - 5.8s: Horizontal elbow/arm pump & chest cross
  6.4s - 7.5s: Diagonal high arm sweeps (right high -> step in & left high)
  8.0s - 11.4s: Cross-body hug -> left side kick-tap -> face swipe -> pop open
  12.0s - 14.8s: Forearm-to-forehead frame -> overhead switch -> final point pose
"""
import csv
import math
from pathlib import Path

FPS = 60
DURATION = 14.8
NUM_FRAMES = int(round(FPS * DURATION))  # 888 frames

JOINTS = [
    'left_hip_pitch_joint', 'left_hip_roll_joint', 'left_hip_yaw_joint',
    'left_knee_joint', 'left_ankle_pitch_joint', 'left_ankle_roll_joint',
    'right_hip_pitch_joint', 'right_hip_roll_joint', 'right_hip_yaw_joint',
    'right_knee_joint', 'right_ankle_pitch_joint', 'right_ankle_roll_joint',
    'waist_yaw_joint', 'waist_roll_joint', 'waist_pitch_joint',
    'left_shoulder_pitch_joint', 'left_shoulder_roll_joint', 'left_shoulder_yaw_joint',
    'left_elbow_joint', 'left_wrist_roll_joint', 'left_wrist_pitch_joint', 'left_wrist_yaw_joint',
    'right_shoulder_pitch_joint', 'right_shoulder_roll_joint', 'right_shoulder_yaw_joint',
    'right_elbow_joint', 'right_wrist_roll_joint', 'right_wrist_pitch_joint', 'right_wrist_yaw_joint'
]

# Staggered A-frame ready stance matching frames 1-5 (0.0s - 2.0s): right foot slightly forward, knees straight
WIDE = {
    'root_z': 0.78, 'root_yaw': 0.0, 'root_pitch': 0.0, 'root_roll': 0.0,
    'left_hip_pitch_joint': 0.04, 'left_hip_roll_joint': 0.15, 'left_hip_yaw_joint': 0.08,
    'left_knee_joint': 0.06, 'left_ankle_pitch_joint': -0.06, 'left_ankle_roll_joint': -0.15,
    'right_hip_pitch_joint': -0.10, 'right_hip_roll_joint': -0.15, 'right_hip_yaw_joint': -0.08,
    'right_knee_joint': 0.08, 'right_ankle_pitch_joint': -0.02, 'right_ankle_roll_joint': 0.15,
    'waist_yaw_joint': 0.0, 'waist_roll_joint': 0.0, 'waist_pitch_joint': 0.0,
    'left_shoulder_pitch_joint': 0.02, 'left_shoulder_roll_joint': 0.08, 'left_shoulder_yaw_joint': 0.0,
    'left_elbow_joint': 1.40, 'left_wrist_roll_joint': 0.0, 'left_wrist_pitch_joint': 0.0, 'left_wrist_yaw_joint': 0.0,
    'right_shoulder_pitch_joint': 0.02, 'right_shoulder_roll_joint': -0.08, 'right_shoulder_yaw_joint': 0.0,
    'right_elbow_joint': 1.40, 'right_wrist_roll_joint': 0.0, 'right_wrist_pitch_joint': 0.0, 'right_wrist_yaw_joint': 0.0,
}

def pose(**kw):
    p = dict(WIDE)
    p.update(kw)
    return p

KEYFRAMES = [
    # --- BLOCK 1 (0.0s - 2.5s): Re-learned frame-by-frame from 0.5s composite ---
    # 0.0s - 2.0s: Straight A-stance, both arms straight down at sides
    (0.00, pose()),
    (2.00, pose()),

    # 2.5s: Left arm points straight forward at chest height, right arm stays down at side
    (2.50, pose(
        waist_yaw_joint=-0.06,
        left_shoulder_pitch_joint=-1.15, left_shoulder_roll_joint=0.08, left_shoulder_yaw_joint=-0.06, left_elbow_joint=1.18,
    )),

    # --- BLOCK 2 (3.0s - 5.5s): Re-learned frame-by-frame from 0.5s composite ---
    # 3.0s: Left arm extends wider forward-left with open palm, right arm stays down
    (3.00, pose(
        waist_yaw_joint=-0.10,
        left_shoulder_pitch_joint=-1.24, left_shoulder_roll_joint=0.28, left_shoulder_yaw_joint=0.0, left_elbow_joint=1.22,
    )),

    # 3.5s: Left elbow bends up near left shoulder; right arm slightly out low at hip
    (3.50, pose(
        waist_yaw_joint=0.06,
        left_shoulder_pitch_joint=-0.85, left_shoulder_roll_joint=0.32, left_shoulder_yaw_joint=-0.15, left_elbow_joint=-0.52,
        right_shoulder_pitch_joint=0.04, right_shoulder_roll_joint=-0.34, right_elbow_joint=1.32,
    )),

    # 4.0s: BOTH arms extended straight diagonally down + weight on RIGHT leg, LEFT knee tucks/kicks back slightly
    (4.00, pose(
        root_roll=0.08,
        left_hip_pitch_joint=0.14, left_hip_roll_joint=0.12, left_knee_joint=0.42, left_ankle_pitch_joint=-0.18,
        right_hip_pitch_joint=-0.12, right_hip_roll_joint=-0.20, right_knee_joint=0.10, right_ankle_pitch_joint=-0.02,
        waist_roll_joint=-0.08,
        left_shoulder_pitch_joint=0.02, left_shoulder_roll_joint=0.72, left_shoulder_yaw_joint=0.0, left_elbow_joint=1.42,
        right_shoulder_pitch_joint=0.02, right_shoulder_roll_joint=-0.72, right_shoulder_yaw_joint=0.0, right_elbow_joint=1.42,
    )),

    # 4.5s: Left forearm across chin, right across chest + hip sway RIGHT, left knee soft pop
    (4.50, pose(
        root_roll=0.06,
        left_hip_pitch_joint=-0.16, left_hip_roll_joint=0.22, left_knee_joint=0.34, left_ankle_pitch_joint=-0.18,
        right_hip_pitch_joint=-0.06, right_hip_roll_joint=-0.12, right_knee_joint=0.10, right_ankle_pitch_joint=-0.04,
        waist_roll_joint=0.12, waist_yaw_joint=-0.10,
        left_shoulder_pitch_joint=-1.48, left_shoulder_roll_joint=0.65, left_shoulder_yaw_joint=-0.88, left_elbow_joint=-0.58,
        right_shoulder_pitch_joint=-0.72, right_shoulder_roll_joint=-0.25, right_shoulder_yaw_joint=0.78, right_elbow_joint=-0.42,
    )),

    # 5.0s: Crisp T-pose + wide center knee bounce
    (5.00, pose(
        root_z=0.76, root_roll=0.0,
        left_hip_pitch_joint=-0.14, left_hip_roll_joint=0.18, left_knee_joint=0.26, left_ankle_pitch_joint=-0.12,
        right_hip_pitch_joint=-0.14, right_hip_roll_joint=-0.18, right_knee_joint=0.26, right_ankle_pitch_joint=-0.12,
        waist_roll_joint=0.0, waist_yaw_joint=0.0,
        left_shoulder_pitch_joint=-0.12, left_shoulder_roll_joint=1.46, left_shoulder_yaw_joint=0.0, left_elbow_joint=1.42,
        right_shoulder_pitch_joint=-0.12, right_shoulder_roll_joint=-1.46, right_shoulder_yaw_joint=0.0, right_elbow_joint=1.42,
    )),

    # 5.5s: Right forearm across forehead + weight shifts LEFT, right knee bends & heel pivots
    (5.50, pose(
        root_roll=-0.07,
        left_hip_pitch_joint=-0.06, left_hip_roll_joint=0.12, left_knee_joint=0.10, left_ankle_pitch_joint=-0.04,
        right_hip_pitch_joint=-0.22, right_hip_roll_joint=-0.22, right_knee_joint=0.38, right_ankle_pitch_joint=-0.16,
        waist_roll_joint=-0.12, waist_yaw_joint=0.12,
        right_shoulder_pitch_joint=-1.68, right_shoulder_roll_joint=-0.62, right_shoulder_yaw_joint=0.92, right_elbow_joint=-0.65,
        left_shoulder_pitch_joint=-0.12, left_shoulder_roll_joint=0.35, left_shoulder_yaw_joint=0.0, left_elbow_joint=0.22,
    )),

    # 6.4s - 7.3s: Big diagonal arm sweeps — right high, then quick step-in & left straight sky-high (Frames 9-10)
    (6.45, pose(
        waist_yaw_joint=-0.16, waist_roll_joint=0.12,
        right_shoulder_pitch_joint=-2.12, right_shoulder_roll_joint=-0.78, right_elbow_joint=1.18,
        left_shoulder_pitch_joint=-0.20, left_shoulder_roll_joint=0.98, left_elbow_joint=1.10,
    )),
    (7.15, pose(
        root_z=0.78,
        left_hip_roll_joint=0.05, right_hip_roll_joint=-0.05,
        left_ankle_roll_joint=-0.05, right_ankle_roll_joint=0.05,
        waist_yaw_joint=0.22, waist_roll_joint=-0.14,
        left_shoulder_pitch_joint=-2.32, left_shoulder_roll_joint=0.98, left_elbow_joint=1.28,
        right_shoulder_pitch_joint=-0.88, right_shoulder_roll_joint=-0.50, right_shoulder_yaw_joint=0.72, right_elbow_joint=-0.62,
    )),

    # 8.0s: Cross-body arm hug leaning right (Frame 11)
    (8.05, pose(
        waist_yaw_joint=-0.22, waist_roll_joint=0.15,
        left_hip_pitch_joint=-0.28, left_knee_joint=0.52, left_ankle_pitch_joint=-0.24,
        left_shoulder_pitch_joint=-0.88, left_shoulder_roll_joint=0.12, left_shoulder_yaw_joint=-0.78, left_elbow_joint=-0.58,
        right_shoulder_pitch_joint=-0.78, right_shoulder_roll_joint=-0.12, right_shoulder_yaw_joint=0.78, right_elbow_joint=-0.58,
    )),

    # 8.85s: Left side kick-tap — FIXED clearer lean & higher straight left leg (Frame 12)
    (8.85, pose(
        root_z=0.77, root_roll=-0.16,
        left_hip_pitch_joint=-0.46, left_hip_roll_joint=0.58, left_knee_joint=0.12, left_ankle_pitch_joint=0.26,
        right_hip_pitch_joint=-0.16, right_hip_roll_joint=-0.06, right_knee_joint=0.30, right_ankle_pitch_joint=-0.14,
        waist_roll_joint=-0.18, waist_yaw_joint=0.14,
        left_shoulder_pitch_joint=-1.75, left_shoulder_roll_joint=0.92, left_elbow_joint=-0.20,
        right_shoulder_pitch_joint=-0.25, right_shoulder_roll_joint=-0.82, right_elbow_joint=-0.52,
    )),

    # 9.65s: Left hand swipe up by face, right arm across chest (Frame 13)
    (9.65, pose(
        waist_yaw_joint=-0.12, waist_roll_joint=0.10,
        left_shoulder_pitch_joint=-1.35, left_shoulder_roll_joint=0.22, left_shoulder_yaw_joint=-0.55, left_elbow_joint=-0.85,
        right_shoulder_pitch_joint=-0.65, right_shoulder_roll_joint=-0.15, right_shoulder_yaw_joint=0.75, right_elbow_joint=-0.55,
    )),

    # 10.45s: Both arms pop open to sides + light left heel tap (Frame 14)
    (10.45, pose(
        left_hip_pitch_joint=-0.30, left_hip_roll_joint=0.32, left_knee_joint=0.22,
        waist_yaw_joint=0.10, waist_roll_joint=-0.08,
        left_shoulder_pitch_joint=-0.95, left_shoulder_roll_joint=1.05, left_elbow_joint=-0.35,
        right_shoulder_pitch_joint=-0.95, right_shoulder_roll_joint=-1.05, right_elbow_joint=-0.35,
    )),

    # 11.25s: Wide A-frame drop bounce (Frame 15)
    (11.25, pose(
        root_z=0.73,
        left_hip_pitch_joint=-0.28, left_knee_joint=0.56, left_ankle_pitch_joint=-0.28,
        right_hip_pitch_joint=-0.28, right_knee_joint=0.56, right_ankle_pitch_joint=-0.28,
        left_shoulder_pitch_joint=0.12, left_shoulder_roll_joint=0.55, left_elbow_joint=1.05,
        right_shoulder_pitch_joint=0.12, right_shoulder_roll_joint=-0.55, right_elbow_joint=1.05,
    )),

    # 12.0s - 12.8s: Right forearm frame across forehead + hip sway — FIXED deeper elbow & clearer lean (Frames 16-17)
    (12.05, pose(
        waist_yaw_joint=-0.18, waist_roll_joint=0.20,
        right_shoulder_pitch_joint=-1.78, right_shoulder_roll_joint=-0.48, right_shoulder_yaw_joint=0.95, right_elbow_joint=-0.88,
        left_shoulder_pitch_joint=-0.58, left_shoulder_roll_joint=0.35, left_shoulder_yaw_joint=-0.50, left_elbow_joint=-0.60,
    )),
    (12.75, pose(
        waist_yaw_joint=-0.22, waist_roll_joint=0.22,
        right_shoulder_pitch_joint=-1.84, right_shoulder_roll_joint=-0.54, right_shoulder_yaw_joint=0.98, right_elbow_joint=-0.85,
        left_shoulder_pitch_joint=-0.48, left_shoulder_roll_joint=0.48, left_elbow_joint=-0.45,
    )),

    # 13.70s: Switch — left arm high overhead, right arm across chest (Frame 18)
    (13.70, pose(
        waist_yaw_joint=0.16, waist_roll_joint=-0.12,
        left_shoulder_pitch_joint=-1.85, left_shoulder_roll_joint=0.75, left_shoulder_yaw_joint=-0.45, left_elbow_joint=-0.45,
        right_shoulder_pitch_joint=-0.78, right_shoulder_roll_joint=-0.15, right_shoulder_yaw_joint=0.80, right_elbow_joint=-0.45,
    )),

    # 14.35s: Final point pose toward camera (Frame 19)
    (14.35, pose(
        waist_yaw_joint=-0.14, waist_roll_joint=0.12,
        left_shoulder_pitch_joint=-1.42, left_shoulder_roll_joint=0.12, left_shoulder_yaw_joint=0.0, left_elbow_joint=1.18,
        right_shoulder_pitch_joint=0.10, right_shoulder_roll_joint=-0.32, right_elbow_joint=0.85,
    )),

    # 14.80s: Seamless loop back to wide stance
    (14.80, pose()),
]

def euler_zyx_to_quat_xyzw(roll, pitch, yaw):
    cr, sr = math.cos(roll * 0.5), math.sin(roll * 0.5)
    cp, sp = math.cos(pitch * 0.5), math.sin(pitch * 0.5)
    cy, sy = math.cos(yaw * 0.5), math.sin(yaw * 0.5)
    return (
        sr * cp * cy - cr * sp * sy,
        cr * sp * cy + sr * cp * sy,
        cr * cp * sy - sr * sp * cy,
        cr * cp * cy + sr * sp * sy,
    )

def smoothstep(u):
    return u * u * (3.0 - 2.0 * u)

def main():
    out_path = Path(__file__).parent / 'motions' / 'shierr12_dance_15s.csv'
    out_path.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    for f in range(NUM_FRAMES):
        t = f / FPS
        i = 0
        while i < len(KEYFRAMES) - 2 and t >= KEYFRAMES[i + 1][0]:
            i += 1
        t0, p0 = KEYFRAMES[i]
        t1, p1 = KEYFRAMES[i + 1]
        u = smoothstep(max(0.0, min(1.0, (t - t0) / max(1e-6, t1 - t0))))

        def lerp(k):
            return p0[k] + (p1[k] - p0[k]) * u

        # Subtle dance beat bounce (2 Hz)
        bounce = math.sin(t * math.pi * 4.0) * 0.012
        qx, qy, qz, qw = euler_zyx_to_quat_xyzw(lerp('root_roll'), lerp('root_pitch'), lerp('root_yaw'))
        row = [0.0, 0.0, lerp('root_z') + bounce, qx, qy, qz, qw]
        for j in JOINTS:
            row.append(lerp(j))
        rows.append(row)

    # Zero-phase 5-point Savitzky-Golay filter (cyclic wrap for seamless loop)
    sg = [-3.0, 12.0, 17.0, 12.0, -3.0]
    n = len(rows)
    smoothed = [list(r) for r in rows]
    for i in range(n):
        for col in [2] + list(range(7, 36)):
            smoothed[i][col] = sum(rows[(i + j - 2) % n][col] * w for j, w in enumerate(sg)) / 35.0

    with out_path.open('w', newline='') as fp:
        w = csv.writer(fp)
        for r in smoothed:
            w.writerow([f'{v:.6f}' for v in r])

    print(f'Wrote {len(smoothed)} frames ({len(smoothed)/FPS:.2f}s @ {FPS} FPS) -> {out_path}')

if __name__ == '__main__':
    main()
