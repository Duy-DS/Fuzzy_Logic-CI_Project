# Nhật Ký Nghiên Cứu

## 26/2 
- Khởi động dự án

## 13/3 
- Khởi tạo kho lưu trữ mã nguồn GitHub

## 15/3 
- Chia task và đôn thúc thành viên 1 hoàn thành task

## 16/3 
- đôn thúc thành viên 2 3 4 thực hiện task

## 18/3 
- Cài đặt SUMO, 
- test_traci, 
- tạo file diary để viết nhật ký, 
- viết demo file fuzzy_controller.py của thành viên 2.

## 19/3
- Thêm hàm vẽ biểu đồ cho file fuzzy_controller.py
- Thiết kế file cross.net.xml: Sử dụng phần netedit để thiết kế Sa bàn ngã tư
- Thiết kế file scenario_5.rou.xml: Thiết kế lưu lượng cho kịch bản số 5, đây là mẫu cho các kịch bản khác
- Thiết kế file run_scenario_5.sumocfg: file này đóng gói sa bàn và kịch bản lưu lượng để chạy nghiệm thu trên SUMO
- Tích hợp Control Logic (Fuzzy Logic) với môi trường mô phỏng SUMO qua TraCI (main.py).
- Xử lý mượt lỗi đóng traci đột ngột (FatalTraCIError).
- Viết báo cáo TRACKING_MEMBER4.md và bàn giao lỗi kẹt pha đèn cho Thành viên 2 xử lý tiếp.

## 20/3
- Fix lỗi 9 kịch bản của thành viên 3
- Merge lại với fuzzy_controller.py
- viết file analyzer_all_scenarios.py để kết hợp fuzzy_logic + sumo-gui + xuất ra kết quả / biểu đồ

## 21/3
- Thêm mã nguồn kiểm thử cho hệ thống tĩnh
- Tạo folder Output/fuzzy_logic_sys.. và Output/static_sys.. để lưu trữ kết quả thực nghiệm của hệ thống mờ và hệ thống tĩnh
- Tạo folder  Scenarios_for_using_fuzzy_logic và Scenarios_for_using_static_sys để lưu kịch bản thực nghiệm
- Tạo mã nguồn generate_scenarios_static_sys.py để sinh hàng loạt kịch bản cho hệ thống tĩnh
- Tạo mã nguồn run_static_experiments.py để chạy hàng loạt kịch bản của hệ thống tĩnh trên sumo và thu về dữ liệu

## 22/3 
- Viết mã nguồn graph_representing_fuzzy_sets.py để tạo sơ đồ luật mờ để trực quan

## 23/3
- Merge sa bàn ngã tư hoàn chỉnh
- Chạy thực nghiệm lại và đánh giá kết luận lại

## 24/3
- Bổ sung file compare_performance_two_systems_charts.py để vẽ biểu đồ so sánh hiệu suất của 2 hệ thống.