# Kịch bản demo và chuẩn bị bảo vệ

Trang chạy ở `http://127.0.0.1:8000/`. Tạo DB mới theo README trước lần diễn tập. Chuẩn bị hai cửa sổ trình duyệt độc lập cho sinh viên và thủ thư. Dùng `Thiết kế web từng bước` vì đầu sách mẫu này có một bản. Dự kiến 5–7 phút cho luồng và phần giải thích, điều chỉnh theo thời lượng giảng viên thông báo.

| Bước | Thao tác | Quan sát cần chỉ ra |
| --- | --- | --- |
| 1 | Nêu bài toán, mở danh mục, tìm `thiet ke web`, mở chi tiết | Tìm không dấu cho kết quả đúng. Còn 1/1 bản |
| 2 | Đăng nhập sinh viên, giữ sách, sao lại mã, tải lại | Có thông báo, mã xác nhận và trạng thái Đang giữ |
| 3 | Mở danh mục ở cửa sổ thủ thư hoặc sinh viên khác | Bản còn chuyển thành Hết bản khả dụng |
| 4 | Thủ thư tìm theo mã và bấm Giao sách | Lượt chuyển Đang mượn. Hiển thị hạn trả. Sinh viên tải lại thấy cùng trạng thái |
| 5 | Thủ thư bấm Nhận trả, mở danh mục và lịch sử sinh viên | Lượt chuyển Đã trả. Tồn trở lại 1/1 |
| 6 | Nêu bằng chứng cho tình huống lỗi | Mở ảnh ca hết bản và kết quả ca cạnh tranh bản cuối trong TEST-REPORT |

Nếu máy mạng yếu, mở repo từ checkout cục bộ đã cài phụ thuộc. Nếu cần thử vai trò khác, dùng hồ sơ trình duyệt riêng để giữ các phiên. Nếu DB trình diễn đã qua nhiều lượt, khởi tạo một DB khác bằng `LIBRARY_DB_PATH`.

## Câu hỏi chuẩn bị

- Vì sao tách đầu sách và bản sách? Một đầu sách gom mô tả. Lượt mượn giữ đúng bản vật lý theo mã vạch. Số còn tính từ số bản đang lưu hành và lượt hoạt động.
- Ai quyết định đặt được hay hết? Django view kiểm tra quyền, rồi service tra tồn trong giao dịch. Ràng buộc duy nhất có điều kiện bảo vệ bản khỏi hai lượt hoạt động.
- Vì sao SQLite? Bản demo chạy một máy và cài lại từ migration. Ca cạnh tranh được chạy trên SQLite dạng file. Tải nhiều quầy là điều kiện đánh giá một cơ sở dữ liệu máy chủ.
- Khi thao tác đến sai thứ tự thì sao? Service đọc lại trạng thái trong giao dịch, trả thông báo cho người dùng và giữ dữ liệu đã có.
- Nhóm bằng chứng quản lý dự án ở đâu? Hồ sơ khởi tạo nằm tại tag `buoi-9`, bảng WBS và nhật ký ở `PLAN.md`, kết quả kỹ thuật ở `TEST-REPORT.md`. Lịch sử commit cho biết ngày làm thực tế.
- Phần nào có AI hỗ trợ và phần nào sinh viên đã tự kiểm chứng? Dùng `CONTRIBUTIONS.md` và các mốc có bằng chứng để trình bày cụ thể.
