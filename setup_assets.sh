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

echo "==> Generating 7s Atom Boxing CSV & downloading real Unitree G1 mocap CSVs..."
python3 generate_atom_boxing.py
python3 generate_jankan_male.py
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/walk1_subject1.csv" -o motions/raw_clips/walk1_subject1.csv
python3 generate_fps_crouch_walk.py
python3 generate_shierr12_dance.py
mkdir -p motions/raw_clips
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/M_Move1/retarget/M_Move1.csv" -o motions/raw_clips/M_Move1.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/M_ShortMove12/retarget/M_ShortMove12.csv" -o motions/raw_clips/M_ShortMove12.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/M_Move9/retarget/M_Move9.csv" -o motions/raw_clips/M_Move9.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/M_Move7/retarget/M_Move7.csv" -o motions/raw_clips/M_Move7.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/M_ShortMove16/retarget/M_ShortMove16.csv" -o motions/raw_clips/M_ShortMove16.csv
python3 stitch_atom_mocap.py
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/dance/J_Dance0_StepTouch/retarget/J_Dance0_StepTouch.csv" -o motions/raw_clips/J_Dance0_StepTouch.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/dance/J_Dance5_Hype/retarget/J_Dance5_Hype.csv" -o motions/raw_clips/J_Dance5_Hype.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/dance/J_Dance8_WestCoast/retarget/J_Dance8_WestCoast.csv" -o motions/raw_clips/J_Dance8_WestCoast.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/dance/J_Dance19_LetsGO/retarget/J_Dance19_LetsGO.csv" -o motions/raw_clips/J_Dance19_LetsGO.csv
python3 stitch_atom_dance.py
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/dance/J_Dance17_Shuffle/retarget/J_Dance17_Shuffle.csv" -o motions/dance_shuffle.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/B_SpinKarate/retarget/B_SpinKarate.csv" -o motions/karate_spin.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/B_AttackKarate/retarget/B_AttackKarate.csv" -o motions/karate_attack.csv
curl -sL "https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/B_CrazyChopsKarate/retarget/B_CrazyChopsKarate.csv" -o motions/karate_chops.csv
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/fight1_subject2.csv" -o motions/lafan1_fight1.csv
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/fightAndSports1_subject1.csv" -o motions/lafan1_fight_sports.csv
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/dance1_subject2.csv" -o motions/lafan1_dance1.csv
curl -sL "https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset/resolve/main/g1/jumps1_subject1.csv" -o motions/lafan1_jumps1.csv

echo "==> Downloading .glb outfit assets..."
curl -sL "https://raw.githubusercontent.com/OverweightUnicorn/StansLegalWeapons/main/Assets/Models/m4a1.glb" -o outfits/m4a1.glb
curl -sL "https://raw.githubusercontent.com/criticberlin/3D_Clothes_Project/main/models/hoodie.glb" -o outfits/hoodie.glb
curl -sL "https://raw.githubusercontent.com/criticberlin/3D_Clothes_Project/main/models/tshirt.glb" -o outfits/tshirt.glb
curl -sL "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/DamagedHelmet/glTF-Binary/DamagedHelmet.glb" -o outfits/damaged_helmet.glb
curl -sL "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/SunglassesKhronos/glTF-Binary/SunglassesKhronos.glb" -o outfits/sunglasses.glb

echo "Done!"
