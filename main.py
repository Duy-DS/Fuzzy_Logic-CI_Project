import traci
import time
import csv
import os
from fuzzy_logic import get_green_extension
# Cờ điều khiển chế độ chạy
# True: Chạy theo thời gian tĩnh của SUMO (chỉ thu thập dữ liệu hàng đợi/lưu lượng để làm baseline so sánh)
# False: Chạy mô phỏng có can thiệp báo hiệu đèn (kết hợp bộ điều khiển Fuzzy)
USE_FIXED_TIME = False

# ==============================================================================
# 1. MODULE ĐỌC CẢM BIẾN (Trích xuất dữ liệu SUMO)
# ==============================================================================
def get_queue_length(edge_id):
    """
    Đếm số lượng xe đang dừng (chờ) tại một cạnh (edge) cụ thể.
    """
    return traci.edge.getLastStepHaltingNumber(edge_id)

def get_flow_rate(edge_id):
    """
    Đếm tổng số xe đang di chuyển tại một cạnh (edge) cụ thể.
    """
    return traci.edge.getLastStepVehicleNumber(edge_id)

# ==============================================================================
# 2. MODULE ĐIỀU KHIỂN ĐÈN (Can thiệp SUMO)
# ==============================================================================
def get_current_phase(tls_id):
    """
    Lấy trạng thái đèn hiện tại (chỉ mục pha - phase index)
    """
    return traci.trafficlight.getPhase(tls_id)

def get_current_phase_duration(tls_id):
    """
    Lấy thời gian của pha đèn hiện tại.
    """
    return traci.trafficlight.getPhaseDuration(tls_id)

def set_phase_duration(tls_id, new_duration):
    """
    Cập nhật thời gian kéo dài cho pha đèn hiện tại.
    """
    traci.trafficlight.setPhaseDuration(tls_id, new_duration)

# ==============================================================================
# BỘ ĐIỀU KHIỂN ẢO (DUMMY CONTROLLER)


# ==============================================================================
# 3. VÒNG LẶP HỆ THỐNG (MAIN LOOP) & BASELINE LOGGING
# ==============================================================================
def run_simulation():
    # Lưu ý: Đã sửa lại tên tệp tin `.sumocfg` cho khớp với file có trong thư mục
    sumo_cmd = ["C:/sumo/bin/sumo-gui.exe", "-c", "run_scenario_5.sumocfg"] 
    traci.start(sumo_cmd)
    
    tls_id = "J15" 
    edge_bac_nam = "E5"
    log_file = "baseline_log.csv"

    # Chuẩn bị file baseline (ghi tiêu đề) nếu cờ USE_FIXED_TIME bật
    if USE_FIXED_TIME:
        file_exists = os.path.isfile(log_file)
        with open(log_file, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["Step(s)", "Hàng đợi (xe)", "Lưu lượng (xe)"])

    step = 0
    print(f"--- BẮT ĐẦU MÔ PHỎNG. Chế độ USE_FIXED_TIME = {USE_FIXED_TIME} ---")
    
    # Vòng lặp chính hoạt động cho tới chừng nào vẫn còn xe muốn đi vào lưới đường
    try:
        while traci.simulation.getMinExpectedNumber() > 0:
            traci.simulationStep() 
            
            # Cứ mỗi 30 bước mô phỏng (chu kì 30 giây thu thập dữ liệu)
            if step % 30 == 0:
                # Thu thập tình trạng giao thông
                current_queue = get_queue_length(edge_bac_nam)
                current_flow = get_flow_rate(edge_bac_nam)
                
                if USE_FIXED_TIME:
                    # [Chế độ Baseline] Ghi lại dữ liệu thô ra file và KHÔNG căn thiệp đèn
                    with open(log_file, mode='a', newline='', encoding='utf-8') as f:
                        writer = csv.writer(f)
                        writer.writerow([step, current_queue, current_flow])
                    print(f"Bước {step}: [Baseline] Hàng đợi={current_queue}, Lưu lượng={current_flow} => Đã ghi Log.")
                
                else:
                    # [Chế độ Can thiệp] Sử dụng Fuzzy Controller và set lại hiệu lực đèn
                    green_extension = get_green_extension(current_queue, current_flow)
                    
                    # Hàm hỗ trợ đọc để kiểm soát logic (in ra kiểm tra phase hiện tại)
                    current_phase_idx = get_current_phase(tls_id)
                    current_phase_duration = get_current_phase_duration(tls_id)
                    
                    new_duration = current_phase_duration + green_extension
                    set_phase_duration(tls_id, new_duration)
                    
                    print(f"Bước {step}: Pha đèn hiện tại={current_phase_idx}. Đã kéo dài đèn thêm {green_extension}s. Tổng thời gian pha: {new_duration}s")
                
            step += 1

        traci.close()
        print("--- KẾT THÚC MÔ PHỎNG ---")
    except traci.exceptions.FatalTraCIError:
        print("--- GIAO DIỆN SUMO ĐÃ BỊ ĐÓNG. KẾT THÚC MÔ PHỎNG ---")

if __name__ == "__main__":
    run_simulation()
