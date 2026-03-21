import os
import subprocess

# Cấu hình đường dẫn thư mục
SCENARIOS_DIR = "Scenarios_for_using_static_sys"  # Thư mục chứa các kịch bản
OUTPUT_DIR = "Output/static_sys"  # Thư mục đích lưu kết quả đối chứng

def run_batch_static_simulation():
    # Bước 1: Kiểm tra và tạo thư mục đầu ra nếu chưa tồn tại
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Đã khởi tạo thư mục lưu trữ: {OUTPUT_DIR}")

    print("--- BẮT ĐẦU QUY TRÌNH THỰC NGHIỆM HÀNG LOẠT HỆ THỐNG TĨNH ---")

    # Bước 2: Vòng lặp khởi chạy xuyên suốt 9 kịch bản
    for i in range(1, 10):
        scenario_name = f"Scen_{i}"
        # Đường dẫn tệp tin cấu hình mô phỏng của từng kịch bản
        config_file = os.path.join(SCENARIOS_DIR, scenario_name, f"{scenario_name}.sumocfg")
        
        # Đường dẫn tệp tin kết quả sẽ xuất ra
        output_file = os.path.join(OUTPUT_DIR, f"tripinfo_Scen{i}.xml")

        if os.path.exists(config_file):
            print(f"Đang thực thi mô phỏng Kịch bản {i}...")
            
            # Lệnh thực thi SUMO ở chế độ dòng lệnh (không mở giao diện để tăng tốc độ)
            # --tripinfo-output: Chỉ định nơi lưu tệp tin kết quả hành trình
            # --quit-on-end: Tự động đóng tiến trình khi kết thúc mô phỏng
            command = [
                "sumo", 
                "-c", config_file, 
                "--tripinfo-output", output_file,
                "--quit-on-end", "true"
            ]

            try:
                # Khởi chạy tiến trình hệ thống
                subprocess.run(command, check=True)
                print(f"Hoàn thành Kịch bản {i}. Kết quả đã được lưu tại: {output_file}")
            except subprocess.CalledProcessError as e:
                print(f"Lỗi xảy ra tại Kịch bản {i}: {e}")
        else:
            print(f"Cảnh báo: Không tìm thấy tệp tin cấu hình cho Kịch bản {i} tại {config_file}")

    print("--- QUY TRÌNH THỰC NGHIỆM ĐÃ KẾT THÚC THÀNH CÔNG ---")

if __name__ == "__main__":
    run_batch_static_simulation()