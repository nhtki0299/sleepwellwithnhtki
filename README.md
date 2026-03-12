# Trợ lý Sức khỏe & Tự động Sleep (macOS)

Ứng dụng Desktop nhẹ nhàng chạy ngầm (System Tray) dành cho hệ điều hành macOS, được viết bằng Python và PyQt5. 

Ứng dụng giúp bảo vệ sức khỏe người dùng bằng cách nhắc nhở điều chỉnh tư thế ngồi và tự động đưa máy tính vào trạng thái Sleep sau một khoảng thời gian làm việc dài.

## Tính năng chính
1. **Chạy ngầm trên Menu Bar (System Tray):** Ứng dụng không làm phiền quá trình làm việc, luôn chạy ngầm và có thể thoát hoàn toàn thông qua icon trên màn hình.
2. **Nhắc nhở tư thế (Mỗi 15 phút):** Hiển thị cửa sổ (QDialog) ở giữa màn hình nhắc nhở "Bạn nhớ điều chỉnh tư thế nhé!" với nút xác nhận "Đã hiểu".
3. **Hỏi đáp Sleep máy (Mỗi 30 phút):** 
   - Hiển thị cửa sổ đếm ngược 5 giây hỏi "Bạn có muốn sleep máy không?".
   - Nếu bạn chọn "Không", ứng dụng sẽ tiếp tục đếm ngược cho chu kỳ tiếp theo.
   - Nếu bạn không tương tác (hết 5 giây), ứng dụng sẽ tự động kích hoạt lệnh `pmset sleepnow` để đưa macOS vào trạng thái Sleep.

## Yêu cầu hệ thống
- Hệ điều hành: macOS
- Ngôn ngữ: Python 3.x

## Cài đặt

1. Đảm bảo bạn đã cài đặt Python 3 trên máy tính.
2. Mở Terminal và di chuyển đến thư mục chứa mã nguồn ứng dụng:
   ```bash
   cd /Users/macos/Documents/AppForPC
   ```
3. Cài đặt các thư viện yêu cầu (PyQt5) thông qua file `requirements.txt`:
   ```bash
   pip3 install -r requirements.txt
   ```

## Hướng dẫn sử dụng

1. Mở Terminal và khởi chạy ứng dụng:
   ```bash
   python3 app_mac.py
   ```
2. Cấp quyền hiển thị thông báo/chạy ngầm (nếu macOS yêu cầu).
3. Ứng dụng sẽ xuất hiện dưới dạng một Icon (hình máy tính) trên thanh Menu Bar ở góc trên cùng bên phải.
4. Để thoát hoàn toàn ứng dụng, nhấn vào Icon trên Menu Bar và chọn **"Thoát Hoàn Toàn"**.

## Tùy chỉnh (dành cho Developer)
Bạn có thể dễ dàng thay đổi chu kỳ thời gian nhắc nhở trong mã nguồn `app_mac.py`:
- `self.posture_timer.start(15 * 60 * 1000)`: Thay đổi `15` thành số phút bạn muốn.
- `self.sleep_timer.start(30 * 60 * 1000)`: Thay đổi `30` thành số phút bạn muốn đếm ngược Sleep.
- Để test nhanh, hãy đổi `... * 60 * 1000` thành `10000` (để test chu kỳ 10 giây).
