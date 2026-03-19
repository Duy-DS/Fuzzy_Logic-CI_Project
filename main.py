import traci
import time
from fuzzy_controller import TrafficFuzzyController

def run_smart_traffic():
    print("--- BẮT ĐẦU KHỞI ĐỘNG HỆ THỐNG GIAO THÔNG MỜ ---")
    
    # 1. Khởi tạo "Bộ não AI" của Thành viên 2
    ai_controller = TrafficFuzzyController()
    print("[Hệ thống] Đã nạp thành công bộ điều khiển Fuzzy Logic.")

    # 2. Lệnh gọi SUMO của Thành viên 3 (dùng giao diện sumo-gui)
    # LƯU Ý: Nếu em đổi tên file kịch bản, nhớ sửa tên file sumocfg ở đây nhé!
    sumo_cmd = ["sumo-gui", "-c", "run_scenario_5.sumocfg", "--start"] 
    traci.start(sumo_cmd)
    
    tls_id = "J15" # Mã số của ngã tư trong SUMO
    
    step = 0
    prev_phase = -1 # Biến để theo dõi sự thay đổi pha đèn

    # 3. Vòng lặp thời gian thực (chạy từ giây 0 đến giây 3600)
    while traci.simulation.getMinExpectedNumber() > 0:
        traci.simulationStep()
        
        # Lấy pha đèn hiện tại (0: Xanh B-N, 1: Vàng B-N, 2: Xanh Đ-T, 3: Vàng Đ-T)
        current_phase = traci.trafficlight.getPhase(tls_id)
        
        # CHỈNH SỬA THỜI GIAN ĐÈN: Ngay khoảnh khắc đèn chuyển sang Xanh cho hướng Bắc-Nam (Pha 0)
        if current_phase == 0 and current_phase != prev_phase:
            
            # A. ĐỌC CẢM BIẾN (Từ SUMO)
            # Lấy lưu lượng xe đang tới (Arrival) ở Làn 1 (Cạnh E5)
            # Dùng getLastStepVehicleNumber để đếm tất cả xe trên đoạn đường đó
            arrival_count = traci.edge.getLastStepVehicleNumber("E5")
            
            # Lấy số xe đang xếp hàng chờ (Queue) ở hướng cắt ngang (-E6 và -E8)
            # Dùng getLastStepHaltingNumber để đếm xe đang dừng (vận tốc < 0.1 m/s)
            queue_count = traci.edge.getLastStepHaltingNumber("-E6") + traci.edge.getLastStepHaltingNumber("-E8")
            
            # Giới hạn giá trị đầu vào để không vượt qua thiết kế của TV1 (Arrival max 80, Queue max 45)
            arrival_count = min(arrival_count, 80)
            queue_count = min(queue_count, 45)

            # B. GIAO CHO AI SUY NGHĨ (Gọi hàm của TV2)
            new_green_time = ai_controller.compute(arrival_count, queue_count)

            # C. XUẤT LỆNH ĐIỀU KHIỂN (Can thiệp vào SUMO)
            # Thay vì để 60s như mặc định, ta ép SUMO chạy theo thời gian AI tính ra
            traci.trafficlight.setPhaseDuration(tls_id, new_green_time)
            
            print(f"[Giây {step}] Đèn Xanh Làn 1 | Xe tới: {arrival_count} | Hàng đợi ngang: {queue_count} => AI quyết định: {new_green_time} giây")

        # Cập nhật pha đèn để theo dõi cho nhịp sau
        prev_phase = current_phase
        step += 1
        
        # Để tốc độ chạy vừa phải cho mắt nhìn (trễ 50 mili-giây mỗi bước)
        # Nếu muốn chạy siêu tốc lấy kết quả ngay thì comment dòng này lại
        #time.sleep(0.05) 

    traci.close()
    print("--- KẾT THÚC MÔ PHỎNG ---")

if __name__ == "__main__":
    run_smart_traffic()