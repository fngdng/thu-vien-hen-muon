# Kiểm chứng kỹ thuật

Ngày kiểm tra 11/12/2026 (giờ Việt Nam). Môi trường Windows, Python 3.14.5, Django 5.2.20, SQLite theo Python, Waitress 3.0.2 và Edge 158.0.4370.61.

| Mục | Cách kiểm | Kết quả |
| --- | --- | --- |
| Cấu hình và migration | `manage.py check`, `makemigrations --check --dry-run`, migration trên SQLite sạch | Đạt. Kiểm tra hệ thống sạch và migration khớp với mô hình |
| Tìm và lọc sách | Từ khóa có dấu, không dấu, viết hoa, tác giả, chủ đề, trang 2 giữ bộ lọc | Đạt qua Django. Tìm không dấu và mở đúng kết quả qua Edge |
| Tồn và giữ | Bản ngừng lưu hành, giữ bản còn, gửi lại, hết bản | Đạt. Mỗi lượt thành công giữ một bản |
| Giao, nhận trả, thời hạn | Tra mã ở bàn thủ thư, giao, xem hạn và nhận trả | Đạt qua Django và Edge. Bản khả dụng trở lại sau khi trả |
| Hủy và lịch sử | Hủy lượt đang giữ, gửi hủy lần thứ hai, tải lại màn lịch sử | Đạt qua Django. Bản được giải phóng đúng một lần |
| Quyền | Khách gửi thao tác, sinh viên truy cập bàn hoặc lượt của người khác, thủ thư đặt giữ, thiếu CSRF | Đạt các kiểm tra trên dữ liệu giả. Edge nhận 404 khi tài khoản thứ hai mở URL lượt giữ |
| Cạnh tranh bản cuối | Hai kết nối ghi vào SQLite file, xuất phát cùng lúc. Ràng buộc DB thử riêng | Đạt. Một lượt được ghi, yêu cầu còn lại nhận báo hết bản |
| Quá hạn, danh mục và seed | Lượt mượn quá hạn, thêm đầu sách và bản qua admin, chạy seed hai lần | Đạt qua Django |
| Kích thước 390 px và bàn phím | Đến nội dung chính, tìm, mở sách, đăng nhập, giữ và tải lại | Đạt qua Edge. Danh mục và phiếu vừa viewport, thao tác chính thực hiện bằng bàn phím |

Kết quả lệnh cuối ghi `Found 14 test(s)`, `Ran 14 tests` và `OK` khi chạy `python -W error manage.py test --noinput -v 2`. Kiểm thử ban đầu phát hiện cảnh báo phân trang danh mục do truy vấn có tổng hợp tồn. Bản hiện tại sắp xếp rõ theo tên và khóa chính. Ca hồi quy xác nhận ranh giới trang và bộ lọc ổn định.

## Kiểm thử trên trình duyệt

Trong môi trường ảo của README, cài Playwright rồi chạy lệnh sau trên Windows đã có Edge. Kịch bản tạo riêng DB và máy chủ Waitress chỉ ở loopback, thực hiện luồng rồi dừng máy chủ.

```powershell
.\.venv\Scripts\python.exe -m pip install playwright==1.66.0
.\.venv\Scripts\python.exe docs/evidence/verify_browser.py
```

Ảnh được chụp từ phiên kiểm tra có dữ liệu hư cấu:

- [Danh mục 1280 px](evidence/catalog.png)
- [Phiếu giữ sách 390 px](evidence/mobile-receipt.png)
- [Bàn thủ thư sau khi giao](evidence/desk-handover.png)
- [Ca hết bản](evidence/unavailable.png)

## Phạm vi bằng chứng

Các ca trên kiểm chứng nội dung kỹ thuật trong môi trường đã ghi. Tải đồng thời lớn, dùng thử với sinh viên/thủ thư thật, trợ năng với trình đọc màn hình và nghiệm thu của học phần đang chờ bằng chứng. Dùng nhật ký dự án để cập nhật ngày, người thử, hành động và kết quả sau khi thực hiện.
