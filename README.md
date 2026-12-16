# Official Humanoid Robots 3D Viewer (Real CAD/URDF + Mocap)

WebGL 3D viewer using Three.js + `urdf-loader` to inspect real official humanoid robot CAD/URDF models, play real Hugging Face motion capture CSV datasets (60 FPS Karate & 30 FPS LAFAN1), and preview `.glb` outfits on Unitree G1.

## Included Official Models
- **Unitree G1 (29 DoF + Hand)** (`unitreerobotics/unitree_ros`)
- **Unitree H1-2** (`unitreerobotics/unitree_ros`)
- **Unitree H1** (`unitreerobotics/unitree_ros`)
- **AgiBot Lingxi X2 Ultra** (`AgibotTech/agibot_x2_urdf`)
- **Fourier GR-2** (`FFTAI/Wiki-GRx-Models`)
- **Fourier GR-3** (`FFTAI/Wiki-GRx-Models`)

## Quick Start
```bash
npm install
bash setup_assets.sh
python3 -m http.server 8765
```
Then open `http://localhost:8765/`.
