# Kế hoạch và nhật ký dự án

Lập vào 11/12/2026 theo giờ Việt Nam. Kế hoạch dưới đây là đường cơ sở 40 giờ ước lượng, gồm kiểm thử, hồ sơ và diễn tập. Tuần 1 bắt đầu tại mốc khởi tạo. Lịch thi và mốc nộp thủ công theo LMS.

## Bài tập ước lượng trong tài liệu học phần

Ngân sách theo đề là 10 giờ/tuần × 4 tuần = 40 giờ. Dành 8 giờ cho sửa lỗi, viết báo cáo và diễn tập, còn 32 giờ phát triển.

| Phương án | Giờ phát triển | So với ngân sách 32 giờ | Quyết định |
| --- | ---: | --- | --- |
| Luồng cốt lõi + UX | 22 + 4 = 26 | Còn 6 giờ | Chọn |
| Luồng cốt lõi + AI | 22 + 12 = 34 | Vượt 2 giờ | Hoãn |

Với Thư viện Hẹn Mượn, UX hỗ trợ trực tiếp việc tra cứu và đặt giữ trên điện thoại và bằng bàn phím. Kết quả có thể kiểm tra qua tác vụ tìm sách, giữ bản và đọc mã xác nhận ở chiều rộng 390 px. Giữ 6 giờ linh hoạt trong ngân sách phát triển để xử lý việc phát sinh và kiểm chứng luồng chính. Nếu xem xét AI sau này, thử một phương án nhỏ rồi ước lượng lại trước khi đưa vào kế hoạch.

Các số 22, 12, 4 và 8 giờ ở phần này là dữ kiện của bài tập. Kế hoạch và WBS dưới đây là ước lượng theo từng việc cụ thể của dự án.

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
| 11/12/2026 | Cấu hình khởi động VS Code và thêm lệnh chạy Windows | Commit `b16fd29`. Task chuẩn bị chạy được trên DB trống, danh mục và màn đăng nhập trả HTTP 200 | Đưa lệnh chạy vào buổi dùng thử |
| 11/12/2026 | Bổ sung bài ước lượng và lịch dùng thử | Commit `ae48ce6`. Lịch có hai vai dùng thử. Kế hoạch và WBS cùng tổng 40 giờ | Ghi kết quả thực tế sau khi dùng thử |
| 12/12/2026 | Cập nhật bìa, ghi nhận nguồn đề tài và chuẩn bị gói nộp cùng phiên bản | Tag `v0.1.1-demo` và `docs/RELEASE.md` | Kiểm tra quyền người chấm và diễn tập theo lịch thi |
| 12/12/2026 | Biên tập lại báo cáo theo chương, bổ sung ví dụ và chuẩn hóa bố cục học phần | PDF và Word tại tag `v0.1.2-demo` | Dùng đúng phiên bản tài liệu khi diễn tập và nộp |

Kết quả theo đường cơ sở: bản kỹ thuật được làm sớm trong tuần khởi tạo với hỗ trợ của Codex. Thời lượng 40 giờ là ngân sách dự kiến. Tuần 2–4 tiếp tục theo dõi việc sinh viên tự chạy, giải thích và sửa theo phản hồi thực tế. Khi có thay đổi, bổ sung một dòng nhật ký có commit, kết quả và quyết định.

## Lịch dùng thử và ghi nhận phản hồi

| Thời điểm dự kiến | Người tham gia dự kiến | Tác vụ | Điều cần quan sát |
| --- | --- | --- | --- |
| Tuần 3, trong W08 | Một người thử vai sinh viên | Trên điện thoại, tìm một đầu sách, giữ một bản và tải lại phiếu | Tìm được sách, nhận ra trạng thái và tra lại được mã |
| Tuần 3, trong W08 | Một người thử vai thủ thư | Tìm theo mã, giao rồi nhận trả bản sách | Tìm đúng lượt, hiểu hạn trả và thấy tồn trở lại sau khi trả |

Sau mỗi buổi, ghi ngày và giờ thực tế, tên hoặc biệt danh với sự đồng ý, ca thử, kết quả, phản hồi và quyết định xử lý. Dẫn commit hoặc bằng chứng nếu có thay đổi. Các buổi dùng thử với người thật đang chờ thực hiện. Các ca đã chạy trên trình duyệt nằm trong [báo cáo kiểm thử](TEST-REPORT.md). Rủi ro và phương án ứng phó nằm tại [RISKS.md](RISKS.md).
