# Danh Sách Kho Hành Động (Motion Capture) Cho Unitree G1

Tổng hợp các kho dữ liệu chuyển động người thật đã được retarget sẵn cho **Unitree G1 (23/29 DoF)** để phát trực tiếp trên trình xem 3D web (`index.html`) hoặc huấn luyện RL (Isaac Lab / MuJoCo).

---

## 1. Nhóm "Cắm là chạy ngay" (Có sẵn `.csv` 36 cột, 29 DoF)

Định dạng chuẩn mỗi dòng: `root_x, root_y, root_z, root_qx, root_qy, root_qz, root_qw` + `29 góc khớp (radian)`. Chỉ cần tải `.csv` vào thư mục `motions/` và khai báo trong `MOCAP_CLIPS` của `index.html`.

| Kho dữ liệu | Link | Quy mô & Nội dung | Tốc độ gốc | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| **`exptech/g1-moves`** | https://huggingface.co/datasets/exptech/g1-moves | **60 clip**: 28 Dance trending (Shuffle, TikTok, Thriller, Peacemaker, Salsa, Disco, Single Ladies...), 27 Karate/Boxing (Quick Jab, Rapid Punch, Spin Karate...), 5 Bonus | **60 FPS** | Khuyên dùng nhất cho biểu diễn & giải trí. Kèm video preview và ONNX policy. |
| **`lvhaidong/LAFAN1_Retargeting_Dataset`** | https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset | **~40 clip dài** từ Ubisoft LAFAN1: đánh võ, chạy, nhảy parkour, đi bộ, né chướng ngại vật, nhảy múa | **30 FPS** | Khuyên dùng nhất cho vận động toàn thân. Hỗ trợ cả **G1, H1, H1-2**. |
| **`wty-yy/LAFAN1_g1`** | https://huggingface.co/datasets/wty-yy/LAFAN1_g1 | Bộ LAFAN1 chuẩn hóa cho G1 (`.csv` & `.npz`) | **30 / 50 FPS** | Tối ưu cho BeyondMimic / `unitree_rl_lab`. |
| **`GeorgiaTech/g1_lafan1_50hz`** | https://huggingface.co/datasets/GeorgiaTech/g1_lafan1_50hz | **40 bài** LAFAN1 nội suy sẵn 50 Hz cho G1 | **50 FPS** | Phù hợp cho huấn luyện Isaac Lab motion tracking. |
| **`Oyunbat26/g1-dance-rl`** | https://huggingface.co/datasets/Oyunbat26/g1-dance-rl | Bộ bài nhảy RL đa phong cách cho G1 (29 DoF) | **50 / 60 FPS** | Có tùy chọn xuất `.csv` trực tiếp. |

---

## 2. Nhóm Kho siêu lớn (`.pkl` / `.npz` — cần 1 script Python nhỏ xuất ra `.csv`)

| Kho dữ liệu | Link | Quy mô & Nội dung | Định dạng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| **`openhe/g1-retargeted-motions`** | https://huggingface.co/datasets/openhe/g1-retargeted-motions | **174 chuỗi động tác**: `kungfu_retargeted` (Kung Fu, Lý Tiểu Long, đá vòng cầu), `dance_db_retargeted` (Hip-Hop, Latin, Street Dance), `lafan1_retargeted` | `.pkl` | Đã retarget qua Mink IK (23 DoF G1). |
| **`Kyry10/g1-dances`** | https://huggingface.co/datasets/Kyry10/g1-dances | Chuyển từ kho vũ đạo đường phố **AIST++** (Breakdance, Popping, Locking, Krump, House, Jazz...) | `.npz` / `.pkl` | Rất hợp vũ đạo chuyên nghiệp, dùng với NVIDIA SONIC / PHUMA. |
| **`NPCLEI/KungFuAthleteBot`** | https://github.com/NPCLEI/KungFuAthleteBot | **848 mẫu võ thuật & thể thao cường độ cao** (dưới đất + bật nhảy) | GMR / RL pipeline | Tối ưu riêng cho Unitree G1, có cả fall recovery và sim-to-real. |

---

## 3. Nhóm Tự tạo hành động không giới hạn (Mixamo / AMASS / Video → G1)

Khi cần chuyển bất kỳ động tác nào chưa có sẵn trong các kho trên:

* **Nguồn động tác người thật:**
  * **Mixamo** (https://www.mixamo.com) — Hơn 2.000 động tác `.fbx` / `.bvh` miễn phí (nhảy, võ, hành động game).
  * **AMASS** (https://amass.is.tue.mpg.de) — Kho mocap học thuật khổng lồ chuẩn SMPL.
* **Công cụ Retarget sang 29 khớp G1:**
  * **GMR (General Motion Retargeting)** hoặc **Mink IK** — Tự động chuyển đổi file `.bvh` / `.fbx` / SMPL sang đúng giới hạn khớp của Unitree G1 và xuất `.csv` 36 cột.

---

## Cách thêm nhanh 1 file `.csv` mới vào dự án này

1. Tải file `.csv` vào thư mục `motions/` (ví dụ `motions/ten_bai.csv`).
2. Thêm 1 mục mới vào `MOCAP_CLIPS` và `<select id="mocapSelect">` trong `index.html` với đúng `fps` gốc (`60` cho `exptech/g1-moves`, `30` cho `LAFAN1`).
3. Tải lại trang `http://localhost:8765/` để xem trực tiếp.
