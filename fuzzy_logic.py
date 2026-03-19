import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ==============================================================================
# 1. ĐỊNH NGHĨA CÁC BIẾN NGÔN NGỮ (Linguistic Variables)
# ==============================================================================
# Đầu vào (Antecedents)
# Hàng đợi: 0 đến 50 xe (Bước nhảy 1)
queue = ctrl.Antecedent(np.arange(0, 51, 1), 'queue')

# Lưu lượng: 0 đến 100 xe (Bước nhảy 1)
flow = ctrl.Antecedent(np.arange(0, 101, 1), 'flow')

# Đầu ra (Consequent)
# Thời gian cộng thêm (Green Extension): 0 đến 30 giây (Bước nhảy 1)
extension = ctrl.Consequent(np.arange(0, 31, 1), 'extension')


# ==============================================================================
# 2. XÂY DỰNG CÁC TẬP MỜ (Fuzzy Sets / Membership Functions) 
# Sử dụng hàm tam giác (trimf) để đơn giản và hiệu quả trong tính toán
# ==============================================================================
# Hàng đợi (Queue): Ít (low), Vừa (medium), Dài (high)
queue['low'] = fuzz.trimf(queue.universe, [0, 0, 20])
queue['medium'] = fuzz.trimf(queue.universe, [10, 25, 40])
queue['high'] = fuzz.trimf(queue.universe, [30, 50, 50])

# Lưu lượng (Flow): Thấp (low), Trung bình (medium), Cao (high)
flow['low'] = fuzz.trimf(flow.universe, [0, 0, 40])
flow['medium'] = fuzz.trimf(flow.universe, [20, 50, 80])
flow['high'] = fuzz.trimf(flow.universe, [60, 100, 100])

# Thời gian kéo dài thêm (Extension): Ngắn (short), Vừa (medium), Dài (long)
extension['short'] = fuzz.trimf(extension.universe, [0, 0, 10])
extension['medium'] = fuzz.trimf(extension.universe, [5, 15, 25])
extension['long'] = fuzz.trimf(extension.universe, [20, 30, 30])


# ==============================================================================
# 3. THIẾT LẬP TẬP LUẬT SUY DIỄN (Fuzzy Rules)
# Ma trận hệ chuyên gia:
# Hàng Đợi (Queue) \ Lưu lượng (Flow) |   Low (Thấp)   | Medium (TB)   |  High (Cao)   |
# ------------------------------------------------------------------------------------
# Low (Ít)                            | Short (Ngắn)   | Short (Ngắn)  | Medium (Vừa)  |
# Medium (Vừa)                        | Short (Ngắn)   | Medium (Vừa)  | Long (Dài)    |
# High (Dài)                          | Medium (Vừa)   | Long (Dài)    | Long (Dài)    |
# ==============================================================================

rule1 = ctrl.Rule(queue['low'] & flow['low'], extension['short'])
rule2 = ctrl.Rule(queue['low'] & flow['medium'], extension['short'])
rule3 = ctrl.Rule(queue['low'] & flow['high'], extension['medium'])

rule4 = ctrl.Rule(queue['medium'] & flow['low'], extension['short'])
rule5 = ctrl.Rule(queue['medium'] & flow['medium'], extension['medium'])
rule6 = ctrl.Rule(queue['medium'] & flow['high'], extension['long'])

rule7 = ctrl.Rule(queue['high'] & flow['low'], extension['medium'])
rule8 = ctrl.Rule(queue['high'] & flow['medium'], extension['long'])
rule9 = ctrl.Rule(queue['high'] & flow['high'], extension['long'])


# ==============================================================================
# 4. KHỞI TẠO HỆ THỐNG MÔ PHỎNG (Control System)
# ==============================================================================
green_extension_ctrl = ctrl.ControlSystem([
    rule1, rule2, rule3, 
    rule4, rule5, rule6, 
    rule7, rule8, rule9
])

# Tạo Simulator thực thi (được nạp các luật chuyên gia ở trên)
green_extension_sim = ctrl.ControlSystemSimulation(green_extension_ctrl)


# ==============================================================================
# 5. HÀM GIAO TIẾP CHÍNH CỦA MODULE (GỌI TỪ main.py)
# ==============================================================================
def get_green_extension(queue_length, flow_rate):
    """
    Nhận vào dữ liệu thực (Crisp Inputs) từ SUMO, đưa qua hệ thống suy diễn Mờ (Fuzzy inference)
    để giải mờ (Defuzzify) và trả về số giây đèn xanh cần kéo dài.
    
    Args:
        queue_length (int/float): Số lượng xe đang dừng ở nhánh đèn đỏ (0-50)
        flow_rate (int/float): Số lượng xe đang hướng tới giao lộ (0-100)
        
    Returns:
        int: Sô giây kéo dài thêm được làm tròn thành số nguyên (0-30).
    """
    
    # Bước 1: Bảo vệ (Sanitize) đầu vào để không vượt qua vũ trụ (Universe limit)
    # Skfuzzy sẽ dễ trả về mảng kết quả None/Error nếu biến nằm ngoài vùng np.arange định nghĩa ban đầu
    q_in = max(0, min(50, queue_length))
    f_in = max(0, min(100, flow_rate))
    
    # Bước 2: Truyền Crisp Inputs vào thiết bị suy diễn (Simulation)
    green_extension_sim.input['queue'] = q_in
    green_extension_sim.input['flow'] = f_in
    
    # Bước 3: Tính toán (Suy diễn mờ & Giải mờ bằng thuật toán Centroid mặc định của thư viện)
    green_extension_sim.compute()
    
    # Bước 4: Lấy đầu ra Crisp Output
    calculated_extension = green_extension_sim.output['extension']
    
    # Bước 5: Trả về số nguyên giây (Làm tròn toán học thông thường)
    return int(round(calculated_extension))

# (Tuỳ chọn) Test logic trực tiếp nếu chạy độc lập file này
if __name__ == "__main__":
    test_q = 35
    test_f = 80
    result = get_green_extension(test_q, test_f)
    print(f"Test Mờ: Hàng đợi = {test_q} chiếc, Lưu lượng = {test_f} chiếc.")
    print(f"=> Thời gian kéo dài đề xuất: {result} giây.")
