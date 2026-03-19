import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import os

# --- 1. HÀM TÍNH THỜI GIAN CHỜ TRUNG BÌNH (Từ file tripinfo) ---
def analyze_waiting_time(tripinfo_file):
    try:
        tree = ET.parse(tripinfo_file)
        root = tree.getroot()
        
        total_waiting_time = 0
        vehicle_count = 0
        
        for trip in root.findall('tripinfo'):
            total_waiting_time += float(trip.get('waitingTime'))
            vehicle_count += 1
            
        avg_wait = total_waiting_time / vehicle_count if vehicle_count > 0 else 0
        print(f"📊 KẾT QUẢ TỪ FILE: {tripinfo_file}")
        print(f"   - Tổng số xe đã thoát khỏi ngã tư: {vehicle_count} xe")
        print(f"   - Thời gian chờ trung bình: {avg_wait:.2f} giây/xe\n")
        
        return avg_wait
    except Exception as e:
        print(f"Lỗi khi đọc file {tripinfo_file}: {e}")
        return 0

# --- 2. HÀM VẼ BIỂU ĐỒ HÀNG ĐỢI (Từ file queue) ---
def plot_queue_length(queue_file, lane_id="E5_0"):
    """
    lane_id: ID của làn đường muốn vẽ. 
    E5_0 là làn đi thẳng từ Bắc xuống Nam (Làn 1 trong Kịch bản 5)
    """
    try:
        tree = ET.parse(queue_file)
        root = tree.getroot()
        
        times = []
        queues = []
        
        for data in root.findall('data'):
            timestep = float(data.get('timestep'))
            for lanes in data.findall('lanes'):
                for lane in lanes.findall('lane'):
                    if lane.get('id') == lane_id:
                        times.append(timestep)
                        # SUMO xuất độ dài hàng đợi bằng số mét (queueing_length)
                        # Chiều dài trung bình 1 xe + khoảng cách an toàn = 7.5m
                        queue_length_meters = float(lane.get('queueing_length', 0))
                        num_vehicles = int(queue_length_meters / 7.5)
                        queues.append(num_vehicles)
        
        # Vẽ biểu đồ
        plt.figure(figsize=(10, 5))
        plt.plot(times, queues, label=f'Hàng đợi (Fuzzy Logic) tại làn {lane_id}', color='blue', linewidth=2)
        
        plt.xlabel('Thời gian mô phỏng (giây)', fontsize=12)
        plt.ylabel('Số lượng xe chờ (xe)', fontsize=12)
        plt.title(f'Biểu đồ Chiều dài Hàng đợi theo Thời gian - Kịch bản 5', fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()
        
        # Lưu hình ảnh vào thư mục Graph
        if not os.path.exists("Graph"):
            os.makedirs("Graph")
        plt.savefig("Graph/Queue_Chart.png", dpi=300)
        print("📸 Đã lưu biểu đồ hàng đợi thành công tại: Graph/Queue_Chart.png")
        
        #plt.show()
    except Exception as e:
        print(f"Lỗi khi vẽ biểu đồ từ file {queue_file}: {e}")

# --- KHU VỰC CHẠY CHÍNH ---
if __name__ == "__main__":
    print("==================================================")
    print("   BỘ CÔNG CỤ PHÂN TÍCH DỮ LIỆU CỦA THÀNH VIÊN 5   ")
    print("==================================================\n")
    
    # Trỏ đường dẫn tới 2 file em vừa tải lên (đảm bảo file đang nằm đúng chỗ)
    trip_file = "Output/tripinfo_out.xml" 
    queue_file = "Output/queue_out.xml"
    
    # 1. Tính toán thời gian chờ
    analyze_waiting_time(trip_file)
    
    # 2. Vẽ biểu đồ hàng đợi cho Làn 1 (Cạnh E5_0)
    plot_queue_length(queue_file, lane_id="E5_0")