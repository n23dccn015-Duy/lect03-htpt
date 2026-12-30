# Chương 03 · Thời gian và đồng bộ

**Khoa Công nghệ Thông tin 2**<br>
Học viện Công nghệ Bưu chính Viễn thông - Phân viện Thành phố Hồ Chí Minh<br>
**Học phần** INT1405 Hệ thống Phân tán<br>
**Sinh viên** Nguyễn Ngọc Duy · **Mã SV** N23DCCN015<br>
**Email trường** n23dccn015@student.ptithcm.edu.vn

## Lab 03 · Mô phỏng đồng hồ Lamport và Vector Clock

Cho ba luồng P0, P1, P2 trao đổi qua hàng đợi an toàn cho nhiều luồng. Mỗi luồng tự sinh sự kiện nội bộ, gửi và nhận, cập nhật Lamport cùng vector ba phần tử. Ghi lại các sự kiện và phát hiện hai vector đồng thời trước khi hợp nhất.

[Mã nguồn](Lab03/code/) · [Nhật ký chạy](Lab03/console_trace.txt) · [Bài tập và lời giải](B%C3%A0i%20t%E1%BA%ADp.docx)

<details>
<summary>Đề bài gốc và tiêu chí chấm · Nhóm 1, dòng 7 trong bảng giao bài</summary>

**Logical Clock Simulator**<br>
Python 3, Java, or Go (Threads + Queues)

3 concurrent thread processes (P0, P1, P2) communicating via thread-safe queues with Lamport & Vector clocks.

Executable source code, event execution log showing Lamport/Vector updates & conflicts.

- Lamport Clock Update Mechanics (25%): Correct max() and increment handling on local, send, and receive events.
- Vector Clock Merge Logic (35%): Correct component-wise max merge across size-3 integer arrays.
- Concurrency Conflict Detection (20%): Accurate evaluation of vector concurrency operator (||) and conflict logging.
- Code Quality & Logging Transparency (20%): Clean multi-threaded synchronization and detailed output traces.

</details>

Nội dung thực hành theo tài liệu Lecture 03, trang 51–53 của tệp PDF.

## Cài đặt và chạy

1. Cài Python 3.9 trở lên và kiểm tra bằng `python --version`. Chương trình dùng thư viện chuẩn của Python.
2. Mở PowerShell tại thư mục `lect03-htpt` và chạy `.\Lab03\run.bat`. Bạn cũng có thể nhấp đúp vào [run.bat](Lab03/run.bat) trong File Explorer.
3. Đọc kết quả trong cửa sổ lệnh. Khi kịch bản hoàn tất, nhấn phím bất kỳ để đóng cửa sổ.

Để chạy trực tiếp từ `lect03-htpt`, dùng lệnh sau.

```powershell
python -X utf8 -u .\Lab03\code\simulator.py
```

## Kết quả chạy

Lần chạy ghi nhận 15 lượt gửi, 15 lượt nhận và 15 dòng `CONFLICT DETECTED`. Mỗi luồng tăng đồng hồ của mình khi xử lý sự kiện nội bộ hoặc gửi. Khi nhận, Lamport mới bằng `max(local, received) + 1`. Luồng nhận lấy giá trị lớn nhất ở từng thành phần vector rồi tăng thành phần của chính nó.

Hai vector đồng thời khi mỗi vector có ít nhất một thành phần lớn hơn vector kia. Ví dụ, `[0, 0, 3] || [0, 2, 0]`. Thứ tự xen kẽ giữa các luồng có thể thay đổi. [Sơ đồ luồng và hàng đợi](Lab03/code/SO_DO_KIEN_TRUC.txt).

## Ảnh chụp màn hình

![Sự kiện gửi và nhận](screenshots/demo-1.png)

![Phát hiện xung đột và kết thúc](screenshots/demo-2.png)
