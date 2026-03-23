import traci
import time
from fuzzy_controller import TrafficFuzzyController

def run_scenario(scenario_id, ai_controller):
    """Hàm này chịu trách nhiệm chạy 1 kịch bản cụ thể"""
    print(f"\n========== ĐANG CHẠY KỊCH BẢN {scenario_id} ==========")
    
    # Chỉ đường dẫn vào đúng thư mục con của từng kịch bản
    config_file = f"Scenarios_for_using_fuzzy_logic/Scen_{scenario_id}/Scen_{scenario_id}.sumocfg"
    
    # Dùng 'sumo' thay vì 'sumo-gui' để chạy ngầm siêu tốc. 
    # (Nếu Hội đồng muốn xem hình, em đổi chữ "sumo" thành "sumo-gui" nhé)
    sumo_cmd = ["sumo-gui", "-c", config_file, "--start", "--quit-on-end"] 
    traci.start(sumo_cmd)
    
    tls_id = "clusterJ5_J7_J8"
    step = 0
    prev_phase = -1

    # Vòng lặp mô phỏng
    while traci.simulation.getMinExpectedNumber() > 0:
        traci.simulationStep()
        current_phase = traci.trafficlight.getPhase(tls_id)
        
        # Bắt khoảnh khắc đèn chuyển sang xanh cho hướng chính
        if current_phase == 0 and current_phase != prev_phase:
            arrival_count = traci.edge.getLastStepVehicleNumber("edge_L1_in")
            queue_count = traci.edge.getLastStepHaltingNumber("edge_L3_in") + traci.edge.getLastStepHaltingNumber("edge_L4_in")
            
            arrival_count = min(arrival_count, 80)
            queue_count = min(queue_count, 45)

            new_green_time = ai_controller.compute(arrival_count, queue_count)
            traci.trafficlight.setPhaseDuration(tls_id, new_green_time)
            
        prev_phase = current_phase
        step += 1
        
    traci.close()
    print(f"✅ Hoàn thành Kịch bản {scenario_id}! Dữ liệu đã được lưu.")

def run_all_scenarios():
    """Hàm quản lý vòng lặp chạy toàn bộ kịch bản"""
    print("--- BẮT ĐẦU CHẠY TỰ ĐỘNG 9 KỊCH BẢN ---")
    
    ai_controller = TrafficFuzzyController()
    print("[Hệ thống] Đã nạp thành công bộ điều khiển Fuzzy Logic.")

    # Vòng lặp cho i chạy từ 1 đến 9
    for i in range(1, 10):
        run_scenario(i, ai_controller)
        
    print("\n🎉 HOÀN TẤT TOÀN BỘ 9 KỊCH BẢN! Các file XML đã nằm gọn trong thư mục Output.")

if __name__ == "__main__":
    run_all_scenarios()