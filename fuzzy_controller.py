import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

class TrafficFuzzyController:
    def __init__(self):
        # 1. KHỞI TẠO KHÔNG GIAN NỀN (UNIVERSE OF DISCOURSE)
        # Số lượng xe tới (Arrival) từ 0 đến 80 xe [cite: 215]
        self.arrival = ctrl.Antecedent(np.arange(0, 81, 1), 'arrival')
        
        # Hàng đợi (Queue) từ 0 đến 45 xe [cite: 219]
        self.queue = ctrl.Antecedent(np.arange(0, 46, 0.5), 'queue')
        
        # Thời gian đèn xanh (Green Duration) từ 0 đến 60 giây [cite: 201, 226]
        self.green_duration = ctrl.Consequent(np.arange(0, 61, 1), 'green_duration')

        # 2. KHAI BÁO CÁC HÀM LIÊN THUỘC (MEMBERSHIP FUNCTIONS)
        # Sử dụng hàm tam giác (trimf) theo đúng thiết kế của Thành viên 1 [cite: 204, 205]

        # Biến Arrival (Xe đang tới) [cite: 216, 217, 218]
        self.arrival['F'] = fuzz.trimf(self.arrival.universe, [0, 0, 40])
        self.arrival['MY'] = fuzz.trimf(self.arrival.universe, [20, 40, 60])
        self.arrival['TMY'] = fuzz.trimf(self.arrival.universe, [40, 80, 80])

        # Biến Queue (Hàng đợi) [cite: 220, 221, 222]
        self.queue['S'] = fuzz.trimf(self.queue.universe, [0, 0, 22.5])
        self.queue['M'] = fuzz.trimf(self.queue.universe, [10, 22.5, 35])
        self.queue['L'] = fuzz.trimf(self.queue.universe, [22.5, 45, 45])

        # Biến Đầu ra: Thời gian đèn xanh [cite: 224, 225, 226]
        self.green_duration['S'] = fuzz.trimf(self.green_duration.universe, [0, 0, 30])
        self.green_duration['M'] = fuzz.trimf(self.green_duration.universe, [15, 30, 45])
        self.green_duration['L'] = fuzz.trimf(self.green_duration.universe, [30, 60, 60])

        # 3. XÂY DỰNG TẬP 9 LUẬT MỜ (FUZZY RULES)
        # Dịch từ ma trận 3x3 ở Mục 3.4 trong báo cáo [cite: 233]
        
        # Hàng 1: Khi Arrival là Ít (F) [cite: 233]
        rule1 = ctrl.Rule(self.arrival['F'] & self.queue['S'], self.green_duration['S'])
        rule2 = ctrl.Rule(self.arrival['F'] & self.queue['M'], self.green_duration['S'])
        rule3 = ctrl.Rule(self.arrival['F'] & self.queue['L'], self.green_duration['S'])

        # Hàng 2: Khi Arrival là Trung bình (MY) [cite: 233]
        rule4 = ctrl.Rule(self.arrival['MY'] & self.queue['S'], self.green_duration['M'])
        rule5 = ctrl.Rule(self.arrival['MY'] & self.queue['M'], self.green_duration['M'])
        rule6 = ctrl.Rule(self.arrival['MY'] & self.queue['L'], self.green_duration['S'])

        # Hàng 3: Khi Arrival là Nhiều (TMY) [cite: 233]
        rule7 = ctrl.Rule(self.arrival['TMY'] & self.queue['S'], self.green_duration['L'])
        rule8 = ctrl.Rule(self.arrival['TMY'] & self.queue['M'], self.green_duration['L'])
        rule9 = ctrl.Rule(self.arrival['TMY'] & self.queue['L'], self.green_duration['M'])

        # 4. TẠO HỆ THỐNG ĐIỀU KHIỂN
        self.traffic_ctrl = ctrl.ControlSystem([
            rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9
        ])
        
        # Mặc định scikit-fuzzy sẽ dùng phương pháp Trọng tâm (Centroid) để khử mờ [cite: 179]
        self.traffic_sim = ctrl.ControlSystemSimulation(self.traffic_ctrl)

    def compute(self, current_arrival, current_queue):
        """
        Hàm này nhận vào số xe thực tế và trả ra số giây đèn xanh.
        """
        # Đưa dữ liệu thực tế vào hệ thống
        self.traffic_sim.input['arrival'] = current_arrival
        self.traffic_sim.input['queue'] = current_queue

        # Kích hoạt suy luận Mamdani
        self.traffic_sim.compute()

        # Trả về kết quả làm tròn 1 chữ số thập phân
        return round(self.traffic_sim.output['green_duration'], 1)

    def visualize(self):
        """
        Hàm dùng để vẽ đồ thị và lưu thành file ảnh chất lượng cao.
        """
        import matplotlib.pyplot as plt
        import os #thư viện kiểm tra folder đã tồn tại chưa

        # TỰ ĐỘNG TẠO THƯ MỤC 'Graph' NẾU CHƯA CÓ
        if not os.path.exists("Graph"):
            os.makedirs("Graph")
            print("Đã tạo thư mục mới tên là 'Graph'.")

        # 1. Vẽ đồ thị cho biến Arrival
        self.arrival.view()
        plt.title("Hàm liên thuộc: Số lượng xe tới (Arrival)")
        plt.tight_layout()
        plt.savefig("Graph/fig_arrival_mf.png", dpi=300) # Lưu ảnh nét 300dpi
        
        # 2. Vẽ đồ thị cho biến Queue
        self.queue.view()
        plt.title("Hàm liên thuộc: Chiều dài hàng đợi (Queue)")
        plt.tight_layout()
        plt.savefig("Graph/fig_queue_mf.png", dpi=300)

        # 3. Vẽ đồ thị cho biến Green Duration
        self.green_duration.view()
        plt.title("Hàm liên thuộc: Thời gian đèn xanh (Green Duration)")
        plt.tight_layout()
        plt.savefig("Graph/fig_green_duration_mf.png", dpi=300)

        # Hiển thị tất cả các cửa sổ đồ thị lên màn hình
        print("Đã lưu 3 file ảnh (fig_arrival_mf.png, fig_queue_mf.png, fig_green_duration_mf.png) vào thư mục dự án!")
        plt.show()

# --- KHU VỰC TEST THỬ CODE (Chỉ chạy khi em chạy trực tiếp file này) ---
if __name__ == "__main__":
    # Khởi tạo bộ điều khiển
    fuzzy_ai = TrafficFuzzyController()
    
    # Kịch bản test 1: Ít xe tới (10 xe), hàng đợi ngắn (5 xe)
    # Kỳ vọng: Đèn xanh Ngắn (S)
    print("Test 1 (Vắng vẻ):", fuzzy_ai.compute(10, 5), "giây")

    # Kịch bản test 2: Cực nhiều xe tới (70 xe), hàng đợi ở hướng cắt ngang rất ngắn (2 xe)
    # Kỳ vọng: Đèn xanh Dài (L) để cho luồng xe lớn đi qua
    print("Test 2 (Cao điểm một chiều):", fuzzy_ai.compute(70, 2), "giây")
    
    # Kịch bản test 3: Kẹt xe cả 2 hướng (Arrival 75 xe, Queue 42 xe)
    # Kỳ vọng: Trả về mức Trung bình (M) vì phải chia sẻ thời gian cho hướng cắt ngang [cite: 233]
    print("Test 3 (Kẹt cứng ngã tư):", fuzzy_ai.compute(75, 42), "giây")

    # Gọi hàm vẽ đồ thị
    fuzzy_ai.visualize()