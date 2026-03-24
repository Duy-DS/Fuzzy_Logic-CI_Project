#Đây là mã nguồn vẽ biểu đồ so sánh hiệu suất của hệ thống tĩnh và hệ thống mờ

import matplotlib.pyplot as plt
import numpy as np
import os

# 1. Khởi tạo thư mục lưu ảnh nếu chưa có
if not os.path.exists("Graph"):
    os.makedirs("Graph")

# 2. Nạp tập dữ liệu thực nghiệm đã được kiểm chứng
scenarios = ['Kịch bản 1', 'Kịch bản 2', 'Kịch bản 3', 'Kịch bản 4', 'Kịch bản 5', 'Kịch bản 6', 'Kịch bản 7', 'Kịch bản 8', 'Kịch bản 9']
x = np.arange(len(scenarios))  # Vị trí các nhãn trên trục X
width = 0.35  # Độ rộng của cột

# Dữ liệu Năng lực thông hành (Số xe giải tỏa)
throughput_static = [894, 917, 2112, 1939, 2140, 1473, 2085, 2092, 2091]
throughput_fuzzy = [900, 924, 4706, 1968, 4262, 1489, 5171, 3769, 5492]

# Dữ liệu Thời gian chờ trung bình (giây)
wait_static = [8.45, 8.28, 48.58, 13.47, 47.54, 9.23, 48.69, 48.09, 48.78]
wait_fuzzy = [0.0, 5.34, 26.81, 16.56, 27.06, 12.43, 26.49, 27.00, 25.91]

# Cài đặt phông chữ và kích thước tổng thể chuẩn báo cáo khoa học
plt.rcParams.update({'font.size': 12, 'font.family': 'sans-serif'})

# ==========================================
# BIỂU ĐỒ 1: Dành cho Bản trình chiếu 16 (Năng lực thông hành)
# ==========================================
fig1, ax1 = plt.subplots(figsize=(10, 6))
rects1_1 = ax1.bar(x - width/2, throughput_static, width, label='Đèn tĩnh (60s)', color='#e74c3c', edgecolor='black')
rects1_2 = ax1.bar(x + width/2, throughput_fuzzy, width, label='Fuzzy Logic', color='#2ecc71', edgecolor='black')

ax1.set_ylabel('Số lượng phương tiện giải tỏa (Xe)')
ax1.set_title('SO SÁNH NĂNG LỰC THÔNG HÀNH (THROUGHPUT) GIỮA HAI HỆ THỐNG', fontweight='bold', pad=20)
ax1.set_xticks(x)
ax1.set_xticklabels(scenarios)
ax1.legend(loc='upper left')
ax1.grid(axis='y', linestyle='--', alpha=0.7)

# Gắn số liệu trực tiếp lên đỉnh cột
ax1.bar_label(rects1_1, padding=3, fontsize=9)
ax1.bar_label(rects1_2, padding=3, fontsize=9)

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Graph/Throughput_Chart.png", dpi=300)
plt.close()

# ==========================================
# BIỂU ĐỒ 2: Dành cho Bản trình chiếu 17 (Thời gian chờ trung bình)
# ==========================================
fig2, ax2 = plt.subplots(figsize=(10, 6))
rects2_1 = ax2.bar(x - width/2, wait_static, width, label='Đèn tĩnh (60s)', color='#e74c3c', edgecolor='black')
rects2_2 = ax2.bar(x + width/2, wait_fuzzy, width, label='Fuzzy Logic', color='#3498db', edgecolor='black')

ax2.set_ylabel('Thời gian chờ trung bình (Giây)')
ax2.set_title('SO SÁNH THỜI GIAN CHỜ TRUNG BÌNH GIỮA HAI HỆ THỐNG', fontweight='bold', pad=20)
ax2.set_xticks(x)
ax2.set_xticklabels(scenarios)
ax2.legend(loc='upper left')
ax2.grid(axis='y', linestyle='--', alpha=0.7)

# Gắn số liệu trực tiếp lên đỉnh cột
ax2.bar_label(rects2_1, padding=3, fontsize=9)
ax2.bar_label(rects2_2, padding=3, fontsize=9)

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Graph/WaitTime_Chart.png", dpi=300)
plt.close()

print("Đã vẽ xong! ")