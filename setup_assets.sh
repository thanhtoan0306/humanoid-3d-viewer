#!/usr/bin/env bash
set -euo pipefail

mkdir -p models motions outfits

echo "==> Downloading official URDF models..."
if [ ! -d models/unitree_ros ]; then
  git clone --depth 1 --filter=blob:none --sparse https://github.com/unitreerobotics/unitree_ros.git models/unitree_ros
  (cd models/unitree_ros && git sparse-checkout set robots/g1_description robots/h1_description robots/h1_2_description)
fi

if [ ! -d models/agibot_x2 ]; then
  git clone --depth 1 --filter=blob:none --sparse https://github.com/AgibotTech/agibot_x2_urdf.git models/agibot_x2
  (cd models/agibot_x2 && git sparse-checkout set X2_URDF-v1.4.0)
fi

if [ ! -d models/fourier_grx ]; then
  git clone --depth 1 --filter=blob:none --sparse https://github.com/FFTAI/Wiki-GRx-Models.git models/fourier_grx
  (cd models/fourier_grx && git sparse-checkout set GRX/GR2 GRX/GR3)
fi

echo "==> Downloading real Unitree G1 mocap CSVs..."
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/M_Move7/retarget/M_Move7.csv" | head -n 420 > motions/atom_boxing_7s.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/B_SpinKarate/retarget/B_SpinKarate.csv" -o motions/karate_spin.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/B_AttackKarate/retarget/B_AttackKarate.csv" -o motions/karate_attack.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/B_CrazyChopsKarate/retarget/B_CrazyChopsKarate.csv" -o motions/karate_chops.csv
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/fight1_subject2.csv" -o motions/lafan1_fight1.csv
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/fightAndSports1_subject1.csv" -o motions/lafan1_fight_sports.csv
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/dance1_subject2.csv" -o motions/lafan1_dance1.csv
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/jumps1_subject1.csv" -o motions/lafan1_jumps1.csv

echo "==> Downloading .glb outfit assets..."
curl -sL "https://raw.githubusercontent.com/criticberlin/3D_Clothes_Project/main/models/hoodie.glb" -o outfits/hoodie.glb
curl -sL "https://raw.githubusercontent.com/criticberlin/3D_Clothes_Project/main/models/tshirt.glb" -o outfits/tshirt.glb
curl -sL "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/DamagedHelmet/glTF-Binary/DamagedHelmet.glb" -o outfits/damaged_helmet.glb
curl -sL "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/SunglassesKhronos/glTF-Binary/SunglassesKhronos.glb" -o outfits/sunglasses.glb

echo "Done!"
