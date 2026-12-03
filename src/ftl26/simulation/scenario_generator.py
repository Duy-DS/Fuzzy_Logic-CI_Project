# Khởi tạo tự động 9 kịch bản 

import os

# 9 mức lưu lượng xe Làn 1 theo Kịch bản (Trang 14-15 Báo cáo)
flows_L1 = [0, 24, 3804, 1068, 3360, 588, 4272, 2868, 4590]

print("--- BẮT ĐẦU XÂY DỰNG CẤU TRÚC THƯ MỤC SCENARIOS FOR FUZZY LOGIC ---")

# Tạo thư mục cha "Scenarios" nếu chưa tồn tại
if not os.path.exists("Scenarios_for_using_fuzzy_logic"):
    os.makedirs("Scenarios_for_using_fuzzy_logic")

for i, flow in enumerate(flows_L1, start=1):
    # 1. Tạo thư mục con cho từng kịch bản (ví dụ: Scenarios/Scen_1)
    folder_path = f"Scenarios_for_using_fuzzy_logic/Scen_{i}"
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    # XỬ LÝ LỖI CHIA CHO 0: Nếu flow = 0 thì không ghi dòng lệnh sinh xe nữa
    if flow == 0:
        flow_L1_line = ""
    else:
        flow_L1_line = f'<flow id="flow_L1_KB{i}" type="mixed_traffic" begin="0" end="3600" vehsPerHour="{flow}" route="route_dist_L1" departLane="best"/>'
        
    # 2. Tạo nội dung file xe chạy (.rou.xml)
    rou_content = f"""<routes> 
    <vType id="car_standard" accel="0.8" decel="4.5" sigma="0.5" length="5" maxSpeed="70"/> 

    <vTypeDistribution id="mixed_traffic">
        <vType id="car" vClass="passenger" length="5" accel="0.8" decel="4.5" maxSpeed="20" probability="0.70"/>
        <vType id="moto" vClass="motorcycle" length="2" accel="1.2" decel="6.0" maxSpeed="20" probability="0.20"/>
        <vType id="bus" vClass="bus" length="12" accel="0.4" decel="3.0" maxSpeed="15" probability="0.10"/>
    </vTypeDistribution>

    <routeDistribution id="route_dist_L1">
        <route id="L1_straight" edges="edge_L1_in edge_L1_out" probability="0.70"/>
        <route id="L1_right" edges="edge_L1_in edge_L3_out" probability="0.15"/>
        <route id="L1_left" edges="edge_L1_in edge_L4_out" probability="0.15"/>
    </routeDistribution>  
    
    {flow_L1_line}
    <flow id="flow_L2" type="mixed_traffic" begin="0" end="3600" vehsPerHour="200" from="edge_L2_in" to="edge_L2_out" departLane="best"/> 
    <flow id="flow_L3" type="mixed_traffic" begin="0" end="3600" vehsPerHour="400" from="edge_L3_in" to="edge_L3_out" departLane="best"/> 
    <flow id="flow_L4" type="mixed_traffic" begin="0" end="3600" vehsPerHour="300" from="edge_L4_in" to="edge_L4_out" departLane="best"/> 

    <personFlow id="pedestrian_cross_1" begin="0" end="3600" personsPerHour="50">
        <walk from="edge_L1_in" to="edge_L2_out"/>
    </personFlow>

    <personFlow id="pedestrian_cross_2" begin="0" end="3600" personsPerHour="40">
        <walk from="edge_L3_in" to="edge_L4_out"/>
    </personFlow>
</routes>"""

    # 3. Tạo nội dung file khởi chạy (.sumocfg)
    sumocfg_content = f"""<configuration> 
    <input> 
        <net-file value="../../cross.net.xml"/> 
        <route-files value="Scen_{i}.rou.xml"/>
        <additional-files value="../../addition.add.xml"/> 
    </input> 
    <time> 
        <begin value="0"/> 
        <end value="3600"/> 
    </time> 
    <output> 
        <tripinfo-output value="../../Output/fuzzy_logic_sys/tripinfo_Scen{i}.xml"/> 
        <queue-output value="../../Output/fuzzy_logic_sys/queue_Scen{i}.xml"/> 
    </output> 
</configuration>"""

    # 4. Lưu 2 file vào đúng thư mục con của nó
    with open(f"{folder_path}/Scen_{i}.rou.xml", "w", encoding="utf-8") as f:
        f.write(rou_content)
        
    with open(f"{folder_path}/Scen_{i}.sumocfg", "w", encoding="utf-8") as f:
        f.write(sumocfg_content)
        
    print(f"✅ Đã tạo cấu trúc: {folder_path}/ (Lưu lượng: {flow} xe/h)")

print("\n Ok đã tạo ra các bộ kịch bản")