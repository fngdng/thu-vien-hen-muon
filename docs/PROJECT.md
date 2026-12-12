# Khởi tạo dự án Thư viện Hẹn Mượn

Ngày lập hồ sơ ban đầu 06/12/2026 (Asia/Ho_Chi_Minh).

## Bài toán và lựa chọn ý tưởng

Sinh viên muốn biết sách còn bản để mượn và có cách giữ sách trước khi đến quầy. Thủ thư cần nhìn cùng một trạng thái để tránh giao trùng một bản sách và để tra cứu các lượt đang mượn. Đây là giả định bài toán của đề tài, cần được xác nhận bằng buổi dùng thử.

| Phương án | Giá trị và chi phí | Quyết định |
| --- | --- | --- |
| Danh mục sách tĩnh | Dễ làm, chỉ giải quyết tra cứu | Dùng làm phần đầu luồng |
| Đặt giữ và giao/nhận tại quầy | Giải quyết cả tra cứu, tình trạng bản sách và bàn giao | Chọn cho MVP |
| Quản lý nhiều chi nhánh và nhắc hạn qua email | Mở rộng nghiệp vụ và vận hành | Hoãn sau đợt đánh giá |

## Phạm vi

- Một thư viện, một quầy, danh mục có nhiều bản cho từng đầu sách.
- Khách tra cứu danh mục, lọc chủ đề, xem số bản còn.
- Tài khoản sinh viên được cấp trước. Sinh viên đặt giữ, xem lịch sử của mình và hủy lượt đang giữ.
- Tài khoản thủ thư xác nhận giao, nhận trả hoặc hủy lượt giữ tại quầy. Mỗi lần giao thiết lập hạn trả 14 ngày theo ngày Việt Nam.
- Quản trị viên duy trì danh mục và tài khoản qua giao diện quản trị. Danh mục mẫu dùng nội dung tự biên soạn.
- Ngoài phạm vi đánh giá gồm nhiều chi nhánh, gia hạn, tiền phạt, hàng đợi, thông báo tự động, và tự động giải phóng lượt giữ.

## User story và tiêu chí chấp nhận

| Mã | User story | Tiêu chí kiểm chứng |
| --- | --- | --- |
| US01 | Là sinh viên, tôi muốn tìm sách theo tên, tác giả hoặc chủ đề để chọn sách phù hợp. | Tìm theo từ khóa hoặc lọc chủ đề trả đúng danh mục mẫu. Trang chi tiết hiển thị số bản còn và giá trị đó thay đổi khi một bản được giữ hoặc giải phóng. |
| US02 | Là sinh viên, tôi muốn giữ một bản sách và thấy mã xác nhận để đưa cho thủ thư. | Đăng nhập, đặt giữ thành công khi còn bản, nhận mã và tải lại vẫn thấy lượt giữ. Gửi lại yêu cầu của cùng một đầu sách hoặc đặt khi hết bản được báo rõ và giữ nguyên dữ liệu hợp lệ. |
| US03 | Là thủ thư, tôi muốn tra cứu lượt giữ và xác nhận giao để biết hạn trả. | Tài khoản thủ thư tìm được theo mã hoặc người mượn, chỉ giao được lượt đang giữ và thấy hạn trả 14 ngày. Sinh viên thấy trạng thái mới khi tải lại. |
| US04 | Là thủ thư, tôi muốn xác nhận trả để cho người khác mượn bản đó. | Chỉ nhận trả lượt đang mượn. Sau khi trả, lượt nằm trong lịch sử và bản sách xuất hiện lại trong tồn kho khả dụng. |
| US05 | Là sinh viên, tôi muốn hủy lượt giữ của mình nếu đổi kế hoạch. | Hủy được lượt đang giữ của chính mình. Bản sách được giải phóng, lịch sử ghi hủy và trang của người khác được bảo vệ. |
| US06 | Là quản trị viên, tôi muốn thêm đầu sách và từng bản in. | Thêm qua trang quản trị, đặt mã bản duy nhất và kiểm tra danh mục hiển thị đầu sách mới. |

## Yêu cầu phi chức năng

- Quyền truy cập được kiểm tra trên máy chủ. Khách chỉ đọc danh mục. Sinh viên chỉ xem và thao tác trên lượt của mình. Thủ thư có quyền thao tác tại quầy.
- Mỗi bản sách có tối đa một lượt giữ hoặc mượn đang hoạt động. Giao, trả và hủy dùng giao dịch và kiểm tra trạng thái hiện tại.
- Form thay đổi dữ liệu dùng POST và token CSRF. Tài khoản mẫu và dữ liệu demo có mục đích chạy cục bộ.
- Giao diện tiếng Việt hỗ trợ bàn phím và màn hình điện thoại. Hướng kiểm chứng là hoàn thành tra cứu và giữ sách ở chiều rộng khoảng 390 px, chỉ dùng bàn phím, với thông báo xác nhận đọc được.
- Khôi phục bản demo từ repo sạch bằng migration và lệnh tạo dữ liệu mẫu. Dùng cơ sở dữ liệu riêng cho kiểm thử.

## Thiết kế sơ bộ

Luồng sinh viên là danh mục → chi tiết → đăng nhập nếu cần → đặt giữ → xem mã. Luồng thủ thư là đăng nhập → bàn thủ thư → tìm mã → giao sách → nhận trả. Sinh viên có thể hủy khi còn ở trạng thái giữ.

| Thực thể | Dữ liệu chính | Quy tắc |
| --- | --- | --- |
| Chủ đề | Tên, slug | Slug duy nhất |
| Đầu sách | Tên, tác giả, mô tả, chủ đề, slug | Một chủ đề cho một đầu sách trong bản demo |
| Bản sách | Đầu sách, mã vạch, cờ lưu hành | Mã vạch duy nhất. Chỉ bản lưu hành được chọn khi đặt giữ |
| Lượt mượn | Sinh viên, bản sách, mã, trạng thái, mốc giữ/giao/trả/hủy | Bản ghi được giữ làm lịch sử. Mã xác nhận là UUID |
| Tài khoản | Django User, cờ quyền thủ thư | Máy chủ phân quyền theo người dùng hiện tại |

Trình duyệt gửi yêu cầu HTTP đến Django. View xác thực và chọn phạm vi dữ liệu. Lớp nghiệp vụ kiểm tra bản khả dụng và trạng thái, thực hiện giao dịch qua ORM. SQLite lưu danh mục và lượt mượn. Django Templates trả HTML. Một số URL nghiệp vụ gồm `GET /`, `GET /sach/<slug>/`, `POST /sach/<slug>/giu/`, `GET /luot-cua-toi/` và `GET /ban-thu-thu/`. Danh sách URL chính thức nằm trong ứng dụng.

## Công nghệ và kiểm chứng cần làm

Python + Django LTS phù hợp với giao diện web, xác thực phiên, phân quyền, ORM, quản trị và kiểm thử tích hợp. SQLite giúp tái tạo demo một máy. Cần kiểm chứng cơ chế khóa ghi trên SQLite bằng hai yêu cầu đồng thời trước khi nghiệm thu. HTML/CSS phía máy chủ giảm số thành phần cần chạy.

Hẹn thử 60–90 phút trong tuần 1 để chạy migration và xác nhận phiên đăng nhập, rồi tuần 2 thử hai sinh viên cạnh tranh bản cuối. Ghi kết quả thực tế trong nhật ký. Hướng mở rộng được chọn là UX trên điện thoại và bàn phím. Dịch vụ ngoài và AI trong sản phẩm được hoãn.

Nguồn kỹ thuật: [Django 5.2 LTS](https://docs.djangoproject.com/en/5.2/releases/5.2/), [xác thực Django](https://docs.djangoproject.com/en/5.2/topics/auth/default/), [SQLite trong Django](https://docs.djangoproject.com/en/5.2/ref/databases/#sqlite-notes).
