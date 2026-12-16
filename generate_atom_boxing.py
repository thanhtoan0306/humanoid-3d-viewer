#!/usr/bin/env python3
"""
Generate a 7.0-second (420 frames @ 60 FPS) 36-column Unitree G1 CSV motion
matching the exact shadowboxing sequence of Atom in the first 7 seconds of
the Real Steel training clip.
"""
import csv
import math
from pathlib import Path

FPS = 60
DURATION = 7.0
NUM_FRAMES = int(FPS * DURATION)  # 420 frames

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

# Base orthodox boxing high-guard stance
GUARD = {
    'root_z': 0.74, 'root_yaw': -0.25, 'root_pitch': 0.04, 'root_roll': 0.0,
    'left_hip_pitch_joint': -0.34, 'left_hip_roll_joint': 0.08, 'left_hip_yaw_joint': 0.12,
    'left_knee_joint': 0.56, 'left_ankle_pitch_joint': -0.22, 'left_ankle_roll_joint': -0.06,
    'right_hip_pitch_joint': -0.10, 'right_hip_roll_joint': -0.10, 'right_hip_yaw_joint': -0.18,
    'right_knee_joint': 0.44, 'right_ankle_pitch_joint': -0.34, 'right_ankle_roll_joint': 0.08,
    'waist_yaw_joint': -0.22, 'waist_roll_joint': 0.0, 'waist_pitch_joint': 0.10,
    'left_shoulder_pitch_joint': -0.78, 'left_shoulder_roll_joint': 0.24, 'left_shoulder_yaw_joint': -0.45,
    'left_elbow_joint': -0.82, 'left_wrist_roll_joint': 0.35, 'left_wrist_pitch_joint': 0.0, 'left_wrist_yaw_joint': 0.0,
    'right_shoulder_pitch_joint': -0.74, 'right_shoulder_roll_joint': -0.24, 'right_shoulder_yaw_joint': 0.45,
    'right_elbow_joint': -0.85, 'right_wrist_roll_joint': -0.35, 'right_wrist_pitch_joint': 0.0, 'right_wrist_yaw_joint': 0.0,
}

def pose(**overrides):
    p = dict(GUARD)
    p.update(overrides)
    return p

KEYFRAMES = [
    # 0.0s: High Guard Boxing Stance
    (0.00, pose()),

    # 0.45s: Left Hook (Đấm móc ngang tay trái)
    (0.45, pose(
        root_z=0.73, root_yaw=-0.05,
        waist_yaw_joint=-0.52, waist_roll_joint=0.08, waist_pitch_joint=0.12,
        left_shoulder_pitch_joint=-1.28, left_shoulder_roll_joint=0.82, left_shoulder_yaw_joint=-0.55,
        left_elbow_joint=-0.10, left_wrist_roll_joint=1.1,
    )),

    # 0.90s: Right Hook (Đấm móc ngang tay phải)
    (0.90, pose(
        root_z=0.73, root_yaw=-0.38,
        waist_yaw_joint=0.48, waist_roll_joint=-0.08, waist_pitch_joint=0.12,
        right_shoulder_pitch_joint=-1.28, right_shoulder_roll_joint=-0.82, right_shoulder_yaw_joint=0.55,
        right_elbow_joint=-0.10, right_wrist_roll_joint=-1.1,
    )),

    # 1.25s: Back to High Guard
    (1.25, pose()),

    # 1.65s: Straight Left Jab (Đấm thẳng vươn dài tay trái)
    (1.65, pose(
        root_z=0.74, root_yaw=-0.12,
        waist_yaw_joint=-0.42, waist_pitch_joint=0.14,
        left_shoulder_pitch_joint=-1.48, left_shoulder_roll_joint=0.06, left_shoulder_yaw_joint=-0.05,
        left_elbow_joint=1.18, left_wrist_roll_joint=0.8,
        right_shoulder_pitch_joint=-0.78, right_elbow_joint=-0.88,
    )),

    # 2.05s: Straight Right Cross (Đấm thẳng tay phải)
    (2.05, pose(
        root_z=0.74, root_yaw=-0.32,
        waist_yaw_joint=0.52, waist_pitch_joint=0.14,
        right_shoulder_pitch_joint=-1.50, right_shoulder_roll_joint=-0.06, right_shoulder_yaw_joint=0.05,
        right_elbow_joint=1.18, right_wrist_roll_joint=-0.8,
        left_shoulder_pitch_joint=-0.78, left_elbow_joint=-0.88,
    )),

    # 2.55s: Bob & Weave (Hụp người chùng gối sâu né đòn ngang)
    (2.55, pose(
        root_z=0.55, root_yaw=-0.20, root_pitch=0.14,
        left_hip_pitch_joint=-0.82, left_knee_joint=1.42, left_ankle_pitch_joint=-0.58,
        right_hip_pitch_joint=-0.68, right_knee_joint=1.32, right_ankle_pitch_joint=-0.62,
        waist_yaw_joint=-0.18, waist_roll_joint=0.22, waist_pitch_joint=0.40,
        left_shoulder_pitch_joint=-0.95, left_elbow_joint=-0.92,
        right_shoulder_pitch_joint=-0.95, right_elbow_joint=-0.92,
    )),

    # 3.10s: Pop up & Counter Right Hook (Bật dậy phản công)
    (3.10, pose(
        root_z=0.76, root_yaw=-0.38,
        waist_yaw_joint=0.56, waist_roll_joint=-0.10, waist_pitch_joint=0.04,
        right_shoulder_pitch_joint=-1.38, right_shoulder_roll_joint=-0.65, right_shoulder_yaw_joint=0.45,
        right_elbow_joint=0.35, right_wrist_roll_joint=-0.9,
    )),

    # 3.55s: High Guard Reset
    (3.55, pose()),

    # 4.00s: Combo 1 (Left Jab)
    (4.00, pose(
        root_z=0.74, root_yaw=-0.14,
        waist_yaw_joint=-0.38, waist_pitch_joint=0.12,
        left_shoulder_pitch_joint=-1.46, left_shoulder_roll_joint=0.08, left_shoulder_yaw_joint=-0.05,
        left_elbow_joint=1.15,
    )),

    # 4.40s: Combo 2 (Right Cross)
    (4.40, pose(
        root_z=0.74, root_yaw=-0.34,
        waist_yaw_joint=0.52, waist_pitch_joint=0.12,
        right_shoulder_pitch_joint=-1.48, right_shoulder_roll_joint=-0.08, right_shoulder_yaw_joint=0.05,
        right_elbow_joint=1.16,
    )),

    # 4.95s: Low Slip & Left Body Hook (Hạ trọng tâm né + móc tầm thấp)
    (4.95, pose(
        root_z=0.59, root_yaw=-0.12, root_pitch=0.10,
        left_hip_pitch_joint=-0.72, left_knee_joint=1.22, left_ankle_pitch_joint=-0.48,
        right_hip_pitch_joint=-0.56, right_knee_joint=1.12, right_ankle_pitch_joint=-0.54,
        waist_yaw_joint=-0.45, waist_roll_joint=-0.20, waist_pitch_joint=0.34,
        left_shoulder_pitch_joint=-0.95, left_shoulder_roll_joint=0.55, left_shoulder_yaw_joint=-0.40,
        left_elbow_joint=0.05,
    )),

    # 5.50s: Double Straight 1 (Đấm thẳng tầm cao tay trái)
    (5.50, pose(
        root_z=0.75, root_yaw=-0.10,
        waist_yaw_joint=-0.42, waist_pitch_joint=0.08,
        left_shoulder_pitch_joint=-1.56, left_shoulder_roll_joint=0.06, left_shoulder_yaw_joint=0.0,
        left_elbow_joint=1.20,
    )),

    # 5.95s: Double Straight 2 (Đấm thẳng tầm cao tay phải)
    (5.95, pose(
        root_z=0.75, root_yaw=-0.34,
        waist_yaw_joint=0.55, waist_pitch_joint=0.08,
        right_shoulder_pitch_joint=-1.58, right_shoulder_roll_joint=-0.06, right_shoulder_yaw_joint=0.0,
        right_elbow_joint=1.20,
    )),

    # 6.45s: Tight High Guard (Che kín mặt phòng thủ & nạp đà)
    (6.45, pose(
        root_z=0.69, root_yaw=-0.28, root_pitch=0.08,
        left_hip_pitch_joint=-0.46, left_knee_joint=0.80, left_ankle_pitch_joint=-0.34,
        right_hip_pitch_joint=-0.28, right_knee_joint=0.70, right_ankle_pitch_joint=-0.42,
        waist_yaw_joint=-0.30, waist_roll_joint=0.10, waist_pitch_joint=0.22,
        left_shoulder_pitch_joint=-1.10, left_shoulder_roll_joint=0.10, left_shoulder_yaw_joint=-0.55, left_elbow_joint=-0.95,
        right_shoulder_pitch_joint=-1.05, right_shoulder_roll_joint=-0.10, right_shoulder_yaw_joint=0.55, right_elbow_joint=-0.95,
    )),

    # 6.85s: Explosive Right Uppercut! (Móc ngược từ dưới lên trời!)
    (6.85, pose(
        root_z=0.79, root_yaw=-0.15, root_pitch=-0.06,
        left_hip_pitch_joint=-0.18, left_knee_joint=0.30, left_ankle_pitch_joint=-0.12,
        right_hip_pitch_joint=0.02, right_knee_joint=0.22, right_ankle_pitch_joint=-0.24,
        waist_yaw_joint=0.45, waist_roll_joint=-0.14, waist_pitch_joint=-0.14,
        left_shoulder_pitch_joint=-0.82, left_shoulder_roll_joint=0.28, left_shoulder_yaw_joint=-0.42, left_elbow_joint=-0.88,
        right_shoulder_pitch_joint=-2.05, right_shoulder_roll_joint=-0.15, right_shoulder_yaw_joint=0.25, right_elbow_joint=-0.35,
    )),

    # 7.00s: Smooth loop back to High Guard
    (7.00, pose()),
]

def euler_zyx_to_quat_xyzw(roll, pitch, yaw):
    cr, sr = math.cos(roll * 0.5), math.sin(roll * 0.5)
    cp, sp = math.cos(pitch * 0.5), math.sin(pitch * 0.5)
    cy, sy = math.cos(yaw * 0.5), math.sin(yaw * 0.5)
    qw = cr * cp * cy + sr * sp * sy
    qx = sr * cp * cy - cr * sp * sy
    qy = cr * sp * cy + sr * cp * sy
    qz = cr * cp * sy - sr * sp * cy
    return qx, qy, qz, qw

def smoothstep(u):
    return u * u * (3.0 - 2.0 * u)

def main():
    out_path = Path(__file__).parent / 'motions' / 'atom_boxing_7s.csv'
    out_path.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    for f in range(NUM_FRAMES):
        t = f / FPS
        # Find surrounding keyframes
        i = 0
        while i < len(KEYFRAMES) - 2 and t >= KEYFRAMES[i + 1][0]:
            i += 1
        t0, p0 = KEYFRAMES[i]
        t1, p1 = KEYFRAMES[i + 1]
        u = smoothstep(max(0.0, min(1.0, (t - t0) / max(1e-6, t1 - t0))))

        def lerp(key):
            return p0[key] + (p1[key] - p0[key]) * u

        # Subtle boxer footwork bounce
        bounce = math.sin(t * math.pi * 4.0) * 0.012
        rz = lerp('root_z') + bounce
        qx, qy, qz, qw = euler_zyx_to_quat_xyzw(lerp('root_roll'), lerp('root_pitch'), lerp('root_yaw'))

        row = [0.0, 0.0, rz, qx, qy, qz, qw]
        for j in JOINTS:
            row.append(lerp(j))
        rows.append(row)

    with out_path.open('w', newline='') as fp:
        w = csv.writer(fp)
        for r in rows:
            w.writerow([f'{v:.6f}' for v in r])

    print(f'Wrote {len(rows)} frames ({len(rows)/FPS:.2f}s @ {FPS} FPS) to {out_path}')

if __name__ == '__main__':
    main()
