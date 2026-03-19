# 📊 BÁO CÁO TIẾN ĐỘ THÀNH VIÊN 4 (Integration Engineer)

## 1. 🚀 Tổng quan Hệ thống (System Architecture)
File `main.py` đóng vai trò là trạm điều khiển trung tâm, sử dụng thư viện **TraCI** (Traffic Control Interface) để làm "cầu nối" TCP/IP trực tiếp giữa mã nguồn Python và phần mềm mô phỏng giao thông **SUMO**. 

**🔁 Luồng dữ liệu hoạt động:**
1. **Thu nhận:** Python đọc hệ thống cảm biến (Số Hàng đợi `Queue`, Lưu lượng `Flow`) từ bản đồ mạng lưới SUMO.
2. **Suy luận:** Đẩy các tín hiệu này vào hệ suy diễn mờ (Fuzzy Logic) đã được xây dựng.
3. **Quyết định:** Lấy về kết quả Thời gian gia hạn cần thiết (Green Extension).
4. **Thực thi:** Ép SUMO ghi đè và thay đổi thời gian pha đèn hiện tại theo quyết định của hệ thống AI.

---

## 2. ✅ Bảng Track Tiến độ của Thành viên 4 (Integration Tasks)
- [x] Xây dựng hàm đọc cảm biến (Queue & Flow).
- [x] Xây dựng hàm can thiệp đèn giao thông (Lấy pha hiện tại & Ghi đè thời gian pha).
- [x] Hoàn thiện Vòng lặp chính (Main Loop) chạy mượt mà không crash.
- [x] Xử lý lỗi `FatalTraCIError` bằng lệnh `try... except` để ngắt script Python an toàn khi người dùng đột ngột đóng cửa sổ SUMO.
- [x] Bổ sung tính năng "Thu thập Baseline" (tự động ghi data ra file `baseline_log.csv` khi hệ thống chạy ở chế độ Fixed-time mặc định).
- [x] Bảo vệ đầu vào (Sanitize Inputs) trong module `fuzzy_logic.py` để tránh crash lỗi mảng thư viện mô phỏng `scikit-fuzzy`.

---

## 3. ⚠️ Bug Logic Hiện Tại & Bàn Giao cho Thành viên 2

**🚨 Triệu chứng:** 
> Đèn giao thông đang bị **"kẹt" vĩnh viễn ở Pha 0** (đèn xanh liên tục cho riêng một hướng trạm). Trục cảnh cảnh giao thông còn lại hoàn toàn bị ùn tắc chết cứng vì không bao giờ được bật đèn xanh.

**🔬 Nguyên nhân cốt lõi:**
Hiểu một cách đơn giản nhất: Hiện tại, vòng lặp lớn cứ **30 giây** lại gọi hàm AI một lần và ép ghi đè thẳng tổng thời gian mới (`setPhaseDuration`). Việc liên tục cộng dồn ghi đè một chu kì mới *khi đồng hồ đếm ngược của SUMO chưa kịp chạm mức 0* khiến phần mềm tự động nhốt hệ thống ở đúng pha đèn đó suốt đời (không bao giờ chuyển được sang pha đèn vàng và đỏ theo kịch bản chuẩn).

**👉 Yêu cầu cho Thành viên 2 (Next Step):**
Cần code tinh chỉnh lại thuật toán ở Vòng lặp chính. 
* *Gợi ý cho bạn:* Chỉ kích hoạt gọi AI tính toán gia hạn khi thời gian đèn xanh hiện tại **đã sắp cạn mốc** (ví dụ $\le 5$ giây cuối cùng), hoặc chuyển sang dùng chiến thuật *cộng tích luỹ thời gian gia hạn vào chu kì cuối pha* thay vì ghi đè mù quáng.

---

## 4. 💻 Hướng dẫn chạy code (Quick Start) cho Team

**Bước 1: Cài đặt các thư viện lõi cho môi trường**
```bash
pip install traci scikit-fuzzy numpy
```

**Bước 2: Lệnh khởi chạy chính**
```bash
python main.py
```
*(Giao diện SUMO GUI sẽ tự động nhảy lên. Đừng quên bấm nút **Play 🟢** phía trên đỉnh màn hình để bắt đầu vòng lặp giao thông nhé!)*
