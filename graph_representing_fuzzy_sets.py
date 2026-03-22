import numpy as np
import matplotlib.pyplot as plt
import os

# Định nghĩa hàm toán học cho tập mờ hình tam giác
def hinh_tam_giac(x, toa_do_dinh):
    a, b, c = toa_do_dinh
    y = np.zeros_like(x)
    idx1 = (x >= a) & (x <= b)
    idx2 = (x >= b) & (x <= c)
    if b > a: y[idx1] = (x[idx1] - a) / (b - a)
    if c > b: y[idx2] = (c - x[idx2]) / (c - b)
    return y

# Định nghĩa hàm toán học cho tập mờ hình thang
def hinh_thang(x, toa_do_dinh):
    a, b, c, d = toa_do_dinh
    y = np.zeros_like(x)
    idx1 = (x >= a) & (x < b)
    idx2 = (x >= b) & (x <= c)
    idx3 = (x > c) & (x <= d)
    if b > a: y[idx1] = (x[idx1] - a) / (b - a)
    y[idx2] = 1.0
    if d > c: y[idx3] = (d - x[idx3]) / (d - c)
    return y

# Thiết lập định dạng hiển thị cho tất cả đồ thị
plt.rcParams.update({'font.size': 12})

# =========================================================
# 1. BIẾN ĐẦU VÀO: LƯU LƯỢNG PHƯƠNG TIỆN (xe/giờ)
# =========================================================
x_luu_luong = np.linspace(0, 5000, 500)
ll_thap = hinh_thang(x_luu_luong, [0, 0, 1000, 2000])
ll_trung_binh = hinh_tam_giac(x_luu_luong, [1000, 2500, 4000])
ll_cao = hinh_thang(x_luu_luong, [3000, 4000, 5000, 5000])

plt.figure(figsize=(8, 4))
plt.plot(x_luu_luong, ll_thap, 'b', linewidth=2, label='Thấp')
plt.plot(x_luu_luong, ll_trung_binh, 'g', linewidth=2, label='Trung bình')
plt.plot(x_luu_luong, ll_cao, 'r', linewidth=2, label='Cao')
plt.title('Đồ thị hàm liên thuộc: Lưu lượng phương tiện')
plt.xlabel('Lưu lượng (xe/giờ)')
plt.ylabel('Mức độ liên thuộc')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()

if not os.path.exists("Graph"):
            os.makedirs("Graph")
plt.savefig('Graph/Ham_Lien_Thuoc_Luu_Luong.png', dpi=300) # Lưu ảnh chất lượng cao

# =========================================================
# 2. BIẾN ĐẦU VÀO: CHIỀU DÀI HÀNG ĐỢI (số lượng xe)
# =========================================================
x_hang_doi = np.linspace(0, 100, 500)
hd_ngan = hinh_thang(x_hang_doi, [0, 0, 20, 40])
hd_vua = hinh_tam_giac(x_hang_doi, [20, 50, 80])
hd_dai = hinh_thang(x_hang_doi, [60, 80, 100, 100])

plt.figure(figsize=(8, 4))
plt.plot(x_hang_doi, hd_ngan, 'b', linewidth=2, label='Ngắn')
plt.plot(x_hang_doi, hd_vua, 'g', linewidth=2, label='Trung bình')
plt.plot(x_hang_doi, hd_dai, 'r', linewidth=2, label='Dài')
plt.title('Đồ thị hàm liên thuộc: Chiều dài hàng đợi')
plt.xlabel('Hàng đợi (xe)')
plt.ylabel('Mức độ liên thuộc')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()

if not os.path.exists("Graph"):
            os.makedirs("Graph")
plt.savefig('Graph/Ham_Lien_Thuoc_Hang_Doi.png', dpi=300)

# =========================================================
# 3. BIẾN ĐẦU RA: THỜI LƯỢNG ĐÈN XANH (giây)
# =========================================================
x_den_xanh = np.linspace(0, 60, 500)
dx_ngan = hinh_thang(x_den_xanh, [0, 0, 15, 25])
dx_trung_binh = hinh_tam_giac(x_den_xanh, [15, 30, 45])
dx_dai = hinh_thang(x_den_xanh, [35, 45, 60, 60])

plt.figure(figsize=(8, 4))
plt.plot(x_den_xanh, dx_ngan, 'b', linewidth=2, label='Ngắn')
plt.plot(x_den_xanh, dx_trung_binh, 'g', linewidth=2, label='Trung bình')
plt.plot(x_den_xanh, dx_dai, 'r', linewidth=2, label='Dài')
plt.title('Đồ thị hàm liên thuộc: Thời lượng đèn xanh')
plt.xlabel('Thời gian (giây)')
plt.ylabel('Mức độ liên thuộc')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()

if not os.path.exists("Graph"):
            os.makedirs("Graph")
plt.savefig('Graph/Ham_Lien_Thuoc_Den_Xanh.png', dpi=300)

print("Đã khởi tạo thành công ba biểu đồ hàm liên thuộc!")