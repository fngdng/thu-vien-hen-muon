# Nguồn sử dụng và mức độ hỗ trợ

- Đặng Thanh Phong xác nhận kho quản lý thư viện [lib_mng](https://github.com/fngdng/lib_mng) năm 2024 là dự án do mình thực hiện. Bài toán thư viện là nguồn cảm hứng cho đề tài hiện tại. Dự án học phần dùng kho riêng và triển khai mới mã nguồn, giao diện và dữ liệu.
- OpenAI Codex được dùng để đề xuất phương án, soạn các hồ sơ, viết mã và kiểm thử, chạy thử trên trình duyệt, biên soạn báo cáo và slide, và thực hiện commit/push theo ủy quyền. Các kết quả kiểm thử được lấy từ lệnh đã chạy và phiên trình duyệt thực tế.
- Thành phần dùng trong ứng dụng gồm Python, Django, SQLite, tzdata và Waitress. Playwright cùng Microsoft Edge được dùng để kiểm chứng trình duyệt. Các thành phần xác thực, quản trị, middleware, template engine, ORM và test runner chuẩn đến từ Django.
- Mã nghiệp vụ cốt lõi nằm trong `circulation/models.py`, `circulation/services.py` và `circulation/views.py`. Danh mục, tên tác giả, nội dung sách và bìa kiểu chữ trong bản mẫu là dữ liệu minh họa của đề tài.
- Phần sinh viên trực tiếp làm hoặc kiểm chứng trên dự án học phần được cập nhật sau khi có hoạt động và bằng chứng thực tế. Báo cáo, slide và nhật ký dùng cùng cách ghi nhận.
- Nguồn yêu cầu là ảnh bài giảng “Buổi 9 — Khởi tạo và lập kế hoạch dự án cá nhân” và “Hướng dẫn báo cáo cuối kỳ — Xây dựng dự án cá nhân”, môn CSE3045, Trường Đại học Việt Nhật, do người dùng cung cấp.
