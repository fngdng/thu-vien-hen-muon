# Nguồn sử dụng và mức độ hỗ trợ

- Bối cảnh lấy cảm hứng từ đề tài thư viện trong kho [lib_mng](https://github.com/fngdng/lib_mng). Dự án mới dùng kho Git tách riêng. Mã nguồn, dữ liệu, ảnh và giao diện của hệ thống cũ nằm ngoài phạm vi tái sử dụng.
- OpenAI Codex được dùng để đề xuất phương án, soạn các hồ sơ, viết mã và kiểm thử, chạy thử trên trình duyệt, biên soạn báo cáo và slide, và thực hiện commit/push theo ủy quyền. Các kết quả kiểm thử được lấy từ lệnh đã chạy và phiên trình duyệt thực tế.
- Thành phần dùng trong ứng dụng gồm Python, Django, SQLite, tzdata và Waitress. Playwright cùng Microsoft Edge được dùng để kiểm chứng trình duyệt. Các thành phần xác thực, quản trị, middleware, template engine, ORM và test runner chuẩn đến từ Django.
- Mã nghiệp vụ cốt lõi nằm trong `circulation/models.py`, `circulation/services.py` và `circulation/views.py`. Danh mục, tên tác giả, nội dung sách và bìa kiểu chữ trong bản mẫu là dữ liệu minh họa của đề tài.
- Xác nhận của sinh viên về phần tự thực hiện, nội dung đã xem xét và phần có thể giải thích sẽ được bổ sung sau khi sinh viên tự kiểm chứng. Báo cáo và slide phải dùng đúng cách ghi nhận này.
- Nguồn yêu cầu là ảnh bài giảng “Buổi 9 — Khởi tạo và lập kế hoạch dự án cá nhân” và “Hướng dẫn báo cáo cuối kỳ — Xây dựng dự án cá nhân”, môn CSE3045, Trường Đại học Việt Nhật, do người dùng cung cấp.
