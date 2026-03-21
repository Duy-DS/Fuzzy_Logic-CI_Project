import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import os

# 9 mức lưu lượng xe Làn 1 theo Kịch bản
flows_L1 = [0, 24, 3804, 1068, 3360, 588, 4272, 2868, 4590]
scenarios = [f"Kịch bản {i}" for i in range(1, 10)]
avg_waiting_times = []

print("--- BẮT ĐẦU PHÂN TÍCH DỮ LIỆU 9 KỊCH BẢN ---")

# 1. Đọc dữ liệu từ 9 file XML
for i, flow in enumerate(flows_L1, start=1):
    file_path = f"Output/static_sys/tripinfo_Scen{i}.xml"
    
    # Nếu là kịch bản 1 (0 xe) hoặc file không tồn tại
    if not os.path.exists(file_path):
        avg_waiting_times.append(0)
        print(f"Kịch bản {i} (Lưu lượng {flow} xe/h): Thời gian chờ = 0s")
        continue
        
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()
        
        total_waiting_time = 0
        vehicle_count = 0
        
        for trip in root.findall('tripinfo'):
            total_waiting_time += float(trip.get('waitingTime'))
            vehicle_count += 1
            
        avg_wait = total_waiting_time / vehicle_count if vehicle_count > 0 else 0
        avg_waiting_times.append(avg_wait)
        print(f"Kịch bản {i} (Lưu lượng {flow} xe/h): Thời gian chờ = {avg_wait:.2f}s (Tổng xe: {vehicle_count})")
        
    except Exception as e:
        print(f"Lỗi khi đọc Kịch bản {i}: {e}")
        avg_waiting_times.append(0)

# 2. Vẽ biểu đồ Bar Chart
plt.figure(figsize=(12, 6))
bars = plt.bar(scenarios, avg_waiting_times, color='teal', edgecolor='black')

# Thêm con số hiển thị trên đầu mỗi cột cho chuyên nghiệp
for bar in bars:
    yval = bar.get_height()
    if yval > 0:
        plt.text(bar.get_x() + bar.get_width()/2, yval + 1, f'{yval:.1f}s', ha='center', va='bottom', fontweight='bold')

# Trang trí biểu đồ
plt.title('ĐÁNH GIÁ THỜI GIAN CHỜ TRUNG BÌNH QUA 9 KỊCH BẢN HỆ THỐNG TĨNH', fontsize=14, fontweight='bold')
plt.xlabel('Các kịch bản kiểm thử', fontsize=12)
plt.ylabel('Thời gian chờ trung bình (giây/xe)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.ylim(0, max(avg_waiting_times) * 1.2 if max(avg_waiting_times) > 0 else 10)

# Ghi chú thêm lưu lượng xe ở trục X
xticks_labels = [f"{scen}\n({flow} xe/h)" for scen, flow in zip(scenarios, flows_L1)]
plt.xticks(range(len(scenarios)), xticks_labels)

plt.tight_layout()

# 3. Lưu ảnh vào thư mục Output
plt.savefig("Graph/Compare_All_Scenarios_static_sys.png", dpi=300)
print("\n📸 Đã lưu biểu đồ thành công tại: Graph/Compare_All_Scenarios_static_sys.png")

plt.show()