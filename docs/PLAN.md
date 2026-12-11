# Kế hoạch và nhật ký dự án

Lập vào 11/12/2026 theo giờ Việt Nam. Kế hoạch dưới đây là đường cơ sở 40 giờ ước lượng, gồm kiểm thử, hồ sơ và diễn tập. Tuần 1 bắt đầu tại mốc khởi tạo. Lịch thi và mốc nộp thủ công theo LMS.

## Kế hoạch 4 tuần

| Tuần | Công việc và mục tiêu | Đầu ra / tiêu chí kiểm tra | Giờ dự kiến | Phụ thuộc |
| --- | --- | --- | ---: | --- |
| 1 | W01–W03, xác định yêu cầu, khởi tạo repo và chạy thử stack | Hồ sơ B9 có phạm vi, tiêu chí chấp nhận, rủi ro. Migration chạy và đăng nhập thử được | 10 | Môi trường Python |
| 2 | W04–W06, xây và nối luồng đặt giữ, giao, trả | Kiểm thử luồng chính, quyền truy cập, gửi lại thao tác và bản cuối | 10 | W03 |
| 3 | W07–W09, hoàn thiện UI, nghiệm thu, thu phản hồi và sửa lỗi | Giao diện điện thoại/bàn phím, kết quả thử và bản demo chạy từ repo sạch | 10 | W04–W06, người dùng thử |
| 4 | W10–W11, tổng hợp báo cáo, đóng phiên bản, diễn tập | Báo cáo, slide, kịch bản, tag ứng viên và kết quả diễn tập | 10 | W08–W09, lịch thi |
| Ngày thi | Gửi gói nộp, thuyết trình, demo và trả lời | Báo cáo, quyền repo, phiên bản bàn giao, tài liệu trình bày và demo | Theo lịch | W10–W11, LMS |

## WBS và mốc kiểm tra

| Mã | Đầu ra | Giờ | Phụ thuộc | Mốc kiểm tra |
| --- | --- | ---: | --- | --- |
| W01 | Ý tưởng, user story, phạm vi và yêu cầu | 3 | — | Kiểm tra từng user story có đầu vào và kết quả |
| W02 | Thiết kế sơ bộ, WBS, rủi ro và repo B9 | 4 | W01 | Commit khởi tạo đối chiếu được |
| W03 | Venv, cấu hình, migration, đăng nhập thử | 3 | W02 | Chạy các lệnh khởi tạo trên DB sạch |
| W04 | Danh mục, tìm kiếm, xem tồn | 3 | W03 | Tìm sách theo tên/tác giả/chủ đề |
| W05 | Giữ/hủy, mã và lịch sử cá nhân | 4 | W04 | Mã tồn tại sau tải lại, người khác bị từ chối |
| W06 | Luồng thủ thư và nhất quán giao dịch | 3 | W05 | Giao/trả cập nhật tồn, cạnh tranh bản cuối |
| W07 | Cải thiện trải nghiệm điện thoại và bàn phím | 3 | W04–W06 | Danh sách kiểm tra trên 390 px và xác nhận hành động |
| W08 | Kiểm thử, dùng thử và sửa lỗi | 5 | W06–W07 | Kết quả từng ca và ghi nhận người thử |
| W09 | Chuẩn bị vận hành demo và dữ liệu mẫu | 2 | W08 | Khởi động lại trên máy cục bộ, chạy luồng chính |
| W10 | Báo cáo, phiên bản chốt và hướng dẫn bàn giao | 6 | W08–W09 | Báo cáo dẫn đúng file, tag, kết quả |
| W11 | Slide, kịch bản và diễn tập | 4 | W10 | Chạy trọn luồng demo cùng một tình huống lỗi |

Nếu thiếu thời gian, ưu tiên W01–W06 và bằng chứng kiểm thử. Giảm độ rộng của W07 và giữ nguyên thời lượng cần cho nghiệm thu, bàn giao, báo cáo. Mỗi thay đổi cần ghi ngày, lý do và ảnh hưởng.

## Nhật ký kết quả thực tế

| Ngày (Việt Nam) | Thay đổi thực tế | Bằng chứng và kiểm chứng | Quyết định tiếp |
| --- | --- | --- | --- |
| 11/12/2026 | Chọn đề tài, lập hồ sơ ban đầu và khởi tạo Git trong thư mục mới | README và các tệp hồ sơ ở commit khởi tạo | Kiểm chứng stack và triển khai luồng tra cứu/giữ |
| 11/12/2026 | Cài stack, sinh migration, thực hiện US01–US06, giao diện và dữ liệu mẫu | Commit `ac1e956`, 14 ca Django, phiên Edge và ảnh tại `docs/evidence/` | Dùng thử với người thật và ghi nhận phản hồi |
| 11/12/2026 | Soạn báo cáo, slide và kịch bản. Đóng tag diễn tập | Tag `v0.1.0-demo`, thư mục `submission/` và kịch bản demo | Xác nhận phần sinh viên tự làm, cập nhật hồ sơ và ngày thi |

Kết quả theo đường cơ sở: bản kỹ thuật được làm sớm trong tuần khởi tạo với hỗ trợ của Codex. Thời lượng 40 giờ là ngân sách dự kiến. Tuần 2–4 tiếp tục theo dõi việc sinh viên tự chạy, giải thích và sửa theo phản hồi thực tế. Khi có thay đổi, bổ sung một dòng nhật ký có commit, kết quả và quyết định.

Phản hồi người dùng dự kiến ở tuần 3: một người thử vai sinh viên và một người thử vai thủ thư. Ghi tên hoặc biệt danh với sự đồng ý, ngày thử, ca thử, vướng mắc và quyết định. Lịch thực hiện thực tế được ghi từ lúc hoạt động diễn ra.
