#!/usr/bin/env python3
"""
Generate a 15.0-second (900 frames @ 60 FPS) 36-column Unitree G1 CSV motion
simulating the 6 filtered movements of the male character from TikTok @jankan2812:
  1. 0.0s - 2.5s: Dramatic lean-back with arms spread wide
  2. 2.5s - 4.5s: Stand upright -> lean forward extending right arm (present umbrella)
  3. 4.5s - 7.5s: Wide heroic stance -> raise right arm high to the sky -> heroic stand
  4. 7.5s - 10.5s: Escalator rail surf crouch (knees bent, arms spread wide for balance)
  5. 10.5s - 12.2s: Deep wide-leg squat landing with both arms raised up (V/W pose)
  6. 12.2s - 15.0s: Stand tall upright -> gentleman invite/handshake gesture with right arm
"""
import csv
import math
from pathlib import Path

FPS = 60
DURATION = 15.0
NUM_FRAMES = int(FPS * DURATION)  # 900 frames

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

BASE = {
    'root_z': 0.78, 'root_yaw': 0.0, 'root_pitch': 0.0, 'root_roll': 0.0,
    'left_hip_pitch_joint': -0.10, 'left_hip_roll_joint': 0.04, 'left_hip_yaw_joint': 0.0,
    'left_knee_joint': 0.20, 'left_ankle_pitch_joint': -0.10, 'left_ankle_roll_joint': -0.04,
    'right_hip_pitch_joint': -0.10, 'right_hip_roll_joint': -0.04, 'right_hip_yaw_joint': 0.0,
    'right_knee_joint': 0.20, 'right_ankle_pitch_joint': -0.10, 'right_ankle_roll_joint': 0.04,
    'waist_yaw_joint': 0.0, 'waist_roll_joint': 0.0, 'waist_pitch_joint': 0.0,
    'left_shoulder_pitch_joint': 0.08, 'left_shoulder_roll_joint': 0.14, 'left_shoulder_yaw_joint': 0.0,
    'left_elbow_joint': 0.85, 'left_wrist_roll_joint': 0.0, 'left_wrist_pitch_joint': 0.0, 'left_wrist_yaw_joint': 0.0,
    'right_shoulder_pitch_joint': 0.08, 'right_shoulder_roll_joint': -0.14, 'right_shoulder_yaw_joint': 0.0,
    'right_elbow_joint': 0.85, 'right_wrist_roll_joint': 0.0, 'right_wrist_pitch_joint': 0.0, 'right_wrist_yaw_joint': 0.0,
}

def pose(**kw):
    p = dict(BASE)
    p.update(kw)
    return p

KEYFRAMES = [
    # 1. Dramatic lean-back with arms spread wide (0.0s - 2.4s)
    (0.00, pose(
        root_z=0.76, root_pitch=-0.22,
        left_hip_pitch_joint=0.14, left_knee_joint=0.22, left_ankle_pitch_joint=-0.14, left_hip_roll_joint=0.10,
        right_hip_pitch_joint=0.14, right_knee_joint=0.22, right_ankle_pitch_joint=-0.14, right_hip_roll_joint=-0.10,
        waist_pitch_joint=-0.42, waist_yaw_joint=0.05,
        left_shoulder_pitch_joint=0.15, left_shoulder_roll_joint=1.18, left_shoulder_yaw_joint=-0.25, left_elbow_joint=1.15,
        right_shoulder_pitch_joint=0.15, right_shoulder_roll_joint=-1.18, right_shoulder_yaw_joint=0.25, right_elbow_joint=1.15,
    )),
    (2.10, pose(
        root_z=0.75, root_pitch=-0.26,
        left_hip_pitch_joint=0.16, left_knee_joint=0.24, left_ankle_pitch_joint=-0.14, left_hip_roll_joint=0.10,
        right_hip_pitch_joint=0.16, right_knee_joint=0.24, right_ankle_pitch_joint=-0.14, right_hip_roll_joint=-0.10,
        waist_pitch_joint=-0.46, waist_yaw_joint=-0.05,
        left_shoulder_pitch_joint=0.20, left_shoulder_roll_joint=1.25, left_shoulder_yaw_joint=-0.30, left_elbow_joint=1.20,
        right_shoulder_pitch_joint=0.20, right_shoulder_roll_joint=-1.25, right_shoulder_yaw_joint=0.30, right_elbow_joint=1.20,
    )),

    # 2. Upright hold -> lean forward extending right arm to offer umbrella (2.8s - 4.4s)
    (2.90, pose(
        root_z=0.78, root_yaw=0.08,
        right_shoulder_pitch_joint=-0.65, right_shoulder_roll_joint=-0.28, right_elbow_joint=0.25,
        left_shoulder_pitch_joint=0.05, left_shoulder_roll_joint=0.15, left_elbow_joint=0.95,
    )),
    (3.95, pose(
        root_z=0.73, root_yaw=-0.18, root_pitch=0.18,
        left_hip_pitch_joint=-0.42, left_knee_joint=0.45, left_ankle_pitch_joint=-0.20,
        right_hip_pitch_joint=-0.18, right_knee_joint=0.30, right_ankle_pitch_joint=-0.28,
        waist_pitch_joint=0.42, waist_yaw_joint=-0.22,
        right_shoulder_pitch_joint=-1.52, right_shoulder_roll_joint=-0.12, right_shoulder_yaw_joint=0.10, right_elbow_joint=1.25,
        left_shoulder_pitch_joint=0.35, left_shoulder_roll_joint=0.20, left_elbow_joint=0.85,
    )),

    # 3. Wide heroic stance -> raise right arm high to sky -> heroic stand (5.0s - 7.3s)
    (5.20, pose(
        root_z=0.74, root_yaw=0.0,
        left_hip_pitch_joint=-0.26, left_knee_joint=0.52, left_ankle_pitch_joint=-0.26, left_hip_roll_joint=0.26, left_ankle_roll_joint=-0.22,
        right_hip_pitch_joint=-0.26, right_knee_joint=0.52, right_ankle_pitch_joint=-0.26, right_hip_roll_joint=-0.26, right_ankle_roll_joint=0.22,
        waist_yaw_joint=-0.15, waist_pitch_joint=-0.06,
        right_shoulder_pitch_joint=-2.45, right_shoulder_roll_joint=-0.45, right_shoulder_yaw_joint=0.15, right_elbow_joint=1.25,
        left_shoulder_pitch_joint=0.18, left_shoulder_roll_joint=0.42, left_elbow_joint=0.95,
    )),
    (6.70, pose(
        root_z=0.75, root_yaw=0.0,
        left_hip_pitch_joint=-0.22, left_knee_joint=0.44, left_ankle_pitch_joint=-0.22, left_hip_roll_joint=0.22, left_ankle_roll_joint=-0.18,
        right_hip_pitch_joint=-0.22, right_knee_joint=0.44, right_ankle_pitch_joint=-0.22, right_hip_roll_joint=-0.22, right_ankle_roll_joint=0.18,
        waist_yaw_joint=0.0, waist_pitch_joint=0.0,
        right_shoulder_pitch_joint=0.15, right_shoulder_roll_joint=-0.35, right_elbow_joint=1.05,
        left_shoulder_pitch_joint=0.10, left_shoulder_roll_joint=0.24, left_elbow_joint=0.90,
    )),

    # 4. Escalator rail surf crouch: bent knees, leaning forward, arms spread straight out (7.9s - 10.1s)
    (8.10, pose(
        root_z=0.61, root_yaw=0.15, root_pitch=0.14, root_roll=-0.08,
        left_hip_pitch_joint=-0.78, left_knee_joint=1.32, left_ankle_pitch_joint=-0.52, left_hip_roll_joint=0.18,
        right_hip_pitch_joint=-0.52, right_knee_joint=1.10, right_ankle_pitch_joint=-0.55, right_hip_roll_joint=-0.18,
        waist_pitch_joint=0.30, waist_roll_joint=-0.14, waist_yaw_joint=0.18,
        left_shoulder_pitch_joint=-0.22, left_shoulder_roll_joint=1.42, left_shoulder_yaw_joint=0.0, left_elbow_joint=1.25,
        right_shoulder_pitch_joint=-0.10, right_shoulder_roll_joint=-1.42, right_shoulder_yaw_joint=0.0, right_elbow_joint=1.25,
    )),
    (9.70, pose(
        root_z=0.62, root_yaw=-0.12, root_pitch=0.12, root_roll=0.10,
        left_hip_pitch_joint=-0.62, left_knee_joint=1.18, left_ankle_pitch_joint=-0.54, left_hip_roll_joint=0.20,
        right_hip_pitch_joint=-0.74, right_knee_joint=1.28, right_ankle_pitch_joint=-0.52, right_hip_roll_joint=-0.20,
        waist_pitch_joint=0.26, waist_roll_joint=0.14, waist_yaw_joint=-0.14,
        left_shoulder_pitch_joint=-0.10, left_shoulder_roll_joint=1.45, left_shoulder_yaw_joint=0.0, left_elbow_joint=1.25,
        right_shoulder_pitch_joint=-0.25, right_shoulder_roll_joint=-1.45, right_shoulder_yaw_joint=0.0, right_elbow_joint=1.25,
    )),

    # 5. Deep wide squat landing with both arms raised up in V/W pose (10.7s - 12.0s)
    (10.85, pose(
        root_z=0.53, root_yaw=0.0, root_pitch=0.08,
        left_hip_pitch_joint=-0.92, left_knee_joint=1.62, left_ankle_pitch_joint=-0.66, left_hip_roll_joint=0.38, left_ankle_roll_joint=-0.24,
        right_hip_pitch_joint=-0.92, right_knee_joint=1.62, right_ankle_pitch_joint=-0.66, right_hip_roll_joint=-0.38, right_ankle_roll_joint=0.24,
        waist_pitch_joint=0.24, waist_yaw_joint=0.0,
        left_shoulder_pitch_joint=-1.45, left_shoulder_roll_joint=1.15, left_shoulder_yaw_joint=-0.20, left_elbow_joint=-0.35,
        right_shoulder_pitch_joint=-1.45, right_shoulder_roll_joint=-1.15, right_shoulder_yaw_joint=0.20, right_elbow_joint=-0.35,
    )),
    (11.80, pose(
        root_z=0.55, root_yaw=0.0, root_pitch=0.06,
        left_hip_pitch_joint=-0.86, left_knee_joint=1.54, left_ankle_pitch_joint=-0.64, left_hip_roll_joint=0.35, left_ankle_roll_joint=-0.22,
        right_hip_pitch_joint=-0.86, right_knee_joint=1.54, right_ankle_pitch_joint=-0.64, right_hip_roll_joint=-0.35, right_ankle_roll_joint=0.22,
        waist_pitch_joint=0.18, waist_yaw_joint=0.0,
        left_shoulder_pitch_joint=-1.55, left_shoulder_roll_joint=1.08, left_shoulder_yaw_joint=-0.18, left_elbow_joint=-0.25,
        right_shoulder_pitch_joint=-1.55, right_shoulder_roll_joint=-1.08, right_shoulder_yaw_joint=0.18, right_elbow_joint=-0.25,
    )),

    # 6. Stand tall upright & gentleman invite/handshake gesture (12.8s - 14.5s)
    (12.90, pose(
        root_z=0.78, root_yaw=-0.12,
        waist_yaw_joint=-0.12, waist_pitch_joint=0.02,
        right_shoulder_pitch_joint=-0.95, right_shoulder_roll_joint=-0.38, right_shoulder_yaw_joint=0.20, right_elbow_joint=1.15,
        left_shoulder_pitch_joint=0.06, left_shoulder_roll_joint=0.12, left_elbow_joint=1.00,
    )),
    (14.15, pose(
        root_z=0.78, root_yaw=-0.10,
        waist_yaw_joint=-0.08, waist_pitch_joint=0.04,
        right_shoulder_pitch_joint=-0.78, right_shoulder_roll_joint=-0.22, right_shoulder_yaw_joint=0.15, right_elbow_joint=0.35,
        left_shoulder_pitch_joint=0.06, left_shoulder_roll_joint=0.12, left_elbow_joint=1.00,
    )),

    # Smooth loop back to 0.0s lean-back
    (15.00, pose(
        root_z=0.76, root_pitch=-0.22,
        left_hip_pitch_joint=0.14, left_knee_joint=0.22, left_ankle_pitch_joint=-0.14, left_hip_roll_joint=0.10,
        right_hip_pitch_joint=0.14, right_knee_joint=0.22, right_ankle_pitch_joint=-0.14, right_hip_roll_joint=-0.10,
        waist_pitch_joint=-0.42, waist_yaw_joint=0.05,
        left_shoulder_pitch_joint=0.15, left_shoulder_roll_joint=1.18, left_shoulder_yaw_joint=-0.25, left_elbow_joint=1.15,
        right_shoulder_pitch_joint=0.15, right_shoulder_roll_joint=-1.18, right_shoulder_yaw_joint=0.25, right_elbow_joint=1.15,
    )),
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
    out_path = Path(__file__).parent / 'motions' / 'jankan_male_15s.csv'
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

        qx, qy, qz, qw = euler_zyx_to_quat_xyzw(lerp('root_roll'), lerp('root_pitch'), lerp('root_yaw'))
        row = [0.0, 0.0, lerp('root_z'), qx, qy, qz, qw]
        for j in JOINTS:
            row.append(lerp(j))
        rows.append(row)

    # Zero-phase 5-point Savitzky-Golay smoothing (cyclic wrap for seamless loop)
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
