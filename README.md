# Thư viện Hẹn Mượn

Ứng dụng web tiếng Việt cho sinh viên tra cứu và đặt giữ sách, và cho thủ thư xác nhận giao sách, nhận trả tại một điểm phục vụ.

Đề tài cá nhân CSE3045. Kho mã nguồn được khởi tạo riêng vào ngày 11/12/2026. Bối cảnh lấy cảm hứng từ bài toán quản lý thư viện trong kho `lib_mng` năm 2024. Mã nguồn, giao diện và dữ liệu của dự án này được xây dựng mới.

## Chạy bản demo trên Windows

Yêu cầu Python 3.12–3.14. Bản được kiểm tra với Python 3.14.5, Django 5.2.20, SQLite và Waitress 3.0.2.

Trong VS Code, dùng **File → Open Folder** và chọn thư mục `thu-vien-hen-muon` có `manage.py` và `.vscode`. Khi đã có extension **Python Debugger**, nhấn **F5** để chạy cấu hình **Thư viện Hẹn Mượn (Windows)**. Task chuẩn bị sẽ cài phụ thuộc nếu cần, chạy migration và tạo dữ liệu mẫu.

Bạn cũng có thể chạy `.\run-demo.cmd` trong terminal PowerShell ở cùng thư mục. Nếu cổng 8000 đang bận, dùng `.\run-demo.cmd --port 8010`. Khi cần chạy từng bước thủ công, dùng các lệnh sau.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:LIBRARY_DEMO = '1'
$env:PYTHONUTF8 = '1'
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py serve_demo
```

Mở [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Lệnh `seed_demo` tạo sách hư cấu và in mật khẩu ngẫu nhiên một lần cho các tài khoản mới. Dùng `seed_demo --reset-passwords` để đặt lại mật khẩu các tài khoản demo. Nếu cổng 8000 bận, chạy `serve_demo --port 8010`. Dừng bằng Ctrl+C.

| Vai trò | Tài khoản demo | Việc có thể thực hiện |
| --- | --- | --- |
| Sinh viên | `sinhvien`, `sinhvien2` | Tìm sách, giữ bản, hủy và xem lịch sử cá nhân |
| Thủ thư | `thuthu` | Tìm mã ở bàn thủ thư, giao và nhận trả sách |
| Quản trị | `quantri` | Duy trì danh mục, bản sách và tài khoản |

Trên macOS/Linux thay `.\.venv\Scripts\python.exe` bằng `./.venv/bin/python` và khai báo `export LIBRARY_DEMO=1`. Máy chủ demo chỉ lắng nghe trên loopback. SQLite nằm ở `library.sqlite3` theo mặc định. Đặt `LIBRARY_DB_PATH` thành đường dẫn mới để chạy một bộ dữ liệu độc lập. Tệp DB, môi trường ảo và thông tin đăng nhập được giữ ở máy cục bộ.

## Kiểm thử

Sau khi khai báo `LIBRARY_DEMO=1`:

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe -W error manage.py test --noinput
```

Xem [kết quả và cách chạy kiểm thử trình duyệt](docs/TEST-REPORT.md).

## Hồ sơ dự án

- [Bài toán, yêu cầu và thiết kế sơ bộ](docs/PROJECT.md)
- [WBS, kế hoạch 4 tuần và nhật ký tiến độ](docs/PLAN.md)
- [Rủi ro và tiêu chí chất lượng](docs/RISKS.md)
- [Nguồn tham khảo và công việc có AI hỗ trợ](docs/CONTRIBUTIONS.md)
- [Kịch bản demo và câu hỏi bảo vệ](docs/DEMO.md)
- [Phiên bản bàn giao và những mục cần xác nhận](docs/RELEASE.md)
- [Báo cáo PDF](submission/bao-cao-cse3045.pdf), [bản Word](submission/bao-cao-cse3045.docx) và [slide PowerPoint](submission/thuyet-trinh-cse3045.pptx)

Hồ sơ Buổi 9 nằm tại [tag buoi-9](https://github.com/fngdng/thu-vien-hen-muon/tree/buoi-9), commit `5535e39`. Gói chuẩn bị nộp cuối kỳ nằm tại [tag v0.1.1-demo](https://github.com/fngdng/thu-vien-hen-muon/tree/v0.1.1-demo).
