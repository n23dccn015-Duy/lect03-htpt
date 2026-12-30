# Chương 03 · Thời gian và đồng bộ

**Khoa Công nghệ Thông tin 2**<br>
Học viện Công nghệ Bưu chính Viễn thông - Thành phố Hồ Chí Minh<br>
**Học phần** INT1405 Hệ thống Phân tán<br>
**Sinh viên** Nguyễn Ngọc Duy · **Mã SV** N23DCCN015<br>
**Email trường** n23dccn015@student.ptithcm.edu.vn

## Lab 03 · Mô phỏng đồng hồ Lamport và Vector Clock

Cho ba luồng P0, P1, P2 trao đổi qua hàng đợi an toàn cho nhiều luồng. Mỗi luồng tự sinh sự kiện nội bộ, gửi và nhận, cập nhật Lamport cùng vector ba phần tử. Ghi lại các sự kiện và phát hiện hai vector đồng thời trước khi hợp nhất.

[Mã nguồn](Lab03/code/) · [Nhật ký chạy](Lab03/console_trace.txt) · [Bài tập và lời giải](B%C3%A0i%20t%E1%BA%ADp.pdf)

## Cài đặt và chạy

1. Cài Python 3.9 trở lên và kiểm tra bằng `python --version`. Chương trình dùng thư viện chuẩn của Python.
2. Mở PowerShell tại thư mục `lect03-htpt` và chạy `.\Lab03\run.bat`. Bạn cũng có thể nhấp đúp vào [run.bat](Lab03/run.bat) trong File Explorer.
3. Khi kịch bản kết thúc, nhấn phím bất kỳ để đóng cửa sổ.

### Giải thích lệnh chạy

`run.bat` chạy `code\simulator.py`. Chương trình tạo ba luồng P0–P2, mỗi luồng có đồng hồ riêng và hàng đợi nhận tin. Các sự kiện của ba luồng có thể xen kẽ khác nhau giữa các lần chạy.

### Chạy trực tiếp bằng Python

```powershell
python -X utf8 -u .\Lab03\code\simulator.py
```

Cờ `-X utf8` bật chế độ UTF-8 và `-u` hiển thị log ngay khi chương trình ghi ra.

## Tình huống demo

1. **Xử lý nội bộ.** Ở dòng `LOCAL EVENT`, kiểm tra Lamport tăng 1 và chỉ thành phần vector của luồng đang chạy tăng 1.
2. **Gửi và nhận.** Tìm một dòng `SEND MSG to P1` của P0 rồi đối chiếu với `RECV MSG fr P0` của P1. P1 lấy Lamport lớn hơn giữa hai bên rồi cộng 1. Với vector, P1 lấy giá trị lớn nhất ở từng vị trí rồi tăng thành phần của mình.
3. **Sự kiện đồng thời.** Dòng `CONFLICT DETECTED` in hai vector trước khi gộp. Ví dụ, `[0, 0, 3] || [0, 2, 0]` vì mỗi vector lớn hơn vector kia ở ít nhất một vị trí.

## Kết quả chạy

Log mẫu có 15 lượt gửi, 15 lượt nhận và 15 lần phát hiện xung đột. Dòng `All three workers exited normally` xác nhận cả ba luồng đã kết thúc. [Sơ đồ luồng và hàng đợi](Lab03/code/SO_DO_KIEN_TRUC.txt).

## Ảnh chụp màn hình

![Sự kiện gửi và nhận](screenshots/demo-1.png)

![Phát hiện xung đột và kết thúc](screenshots/demo-2.png)
