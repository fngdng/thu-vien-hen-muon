# Rủi ro và quản lý chất lượng

| Mã | Rủi ro | Dấu hiệu | Ứng phó | Điều kiện đóng |
| --- | --- | --- | --- | --- |
| R01 | Hai sinh viên giữ cùng bản cuối | Hai lượt hoạt động chia sẻ một bản, tồn kho sai | Giao dịch khóa ghi khi bắt đầu, ràng buộc duy nhất có điều kiện, ca cạnh tranh trên SQLite | Chỉ một lượt thành công và tồn bằng 0 |
| R02 | Vai trò đọc hoặc đổi lượt của người khác | Sinh viên truy cập URL của thủ thư hoặc đổi dữ liệu khác chủ | Lọc truy vấn theo người dùng, kiểm tra quyền máy chủ, kiểm thử với hai tài khoản | Từ chối đúng và dữ liệu giữ nguyên |
| R03 | Tích hợp/triển khai vượt ước lượng | Migration thất bại trên repo sạch hoặc bản trình diễn cần nhiều cấu hình | Tái tạo SQLite bằng migration, seed lặp lại được, bàn giao thể hiện cách chạy cục bộ | Cài và khởi động được từ bản chốt |
| R04 | Phạm vi lan sang gia hạn hoặc nhắc hạn | Luồng giao/trả chưa chạy cùng lúc đã thêm dịch vụ | Mốc chặn mở rộng, giữ UX làm hướng nâng cấp duy nhất | Luồng chính được nghiệm thu trước |
| R05 | Test giả định khác thao tác thực tế tại quầy | Người dùng khó tìm mã hoặc không nhận ra trạng thái | Dùng thử với vai trò thật hoặc thử mô phỏng có ghi rõ; bổ sung nhãn, lọc, thông báo | Ghi kết quả và quyết định sau buổi thử |
| R06 | Chậm cấp quyền repo cho người chấm | Người chấm không mở được repo hoặc tag | Bàn giao đúng URL và kiểm tra truy cập bằng tài khoản được cấp quyền trước ngày thi | Người chấm xác nhận mở được hoặc có kênh nộp được chấp thuận |

## Tiêu chí chất lượng

- Đạt các tiêu chí US01–US06 trong hồ sơ yêu cầu. Đánh dấu riêng các mục mới kiểm thử tự động, kiểm thử trình duyệt hoặc đang chờ dùng thử.
- Kiểm tra ca lỗi hết bản, gửi lại thao tác, sai vai trò, và chuyển trạng thái sai thứ tự.
- Giữ bằng chứng lệnh, phiên bản môi trường, kết quả và hạn chế trong báo cáo kiểm thử.
- Mọi đổi trạng thái mở rộng cần cập nhật sơ đồ, bài kiểm thử và README bàn giao nếu thay đổi cách vận hành.
