# Phiên bản bàn giao kỹ thuật

| Hạng mục | Hiện vật |
| --- | --- |
| Kho và mốc B9 | [Repo GitHub](https://github.com/fngdng/thu-vien-hen-muon), tag `buoi-9`, commit `5535e39` |
| Phiên bản diễn tập | Tag `v0.1.0-demo` và README tại cùng mốc |
| Chạy lại | [README](../README.md), migration chuẩn, `seed_demo` và `serve_demo` |
| Kiểm chứng | 14 test tự động, ca trình duyệt Edge và [ảnh bằng chứng](TEST-REPORT.md) |
| Báo cáo và slide | [PDF](../submission/bao-cao-cse3045.pdf), [Word](../submission/bao-cao-cse3045.docx), [PowerPoint](../submission/thuyet-trinh-cse3045.pptx) |
| Trình diễn | [Kịch bản demo](DEMO.md) |

## Nghiệm thu kỹ thuật

Ứng viên đạt luồng tìm–giữ–giao–trả trên dữ liệu mẫu, tạo lại được DB cục bộ qua migration, và giữ tồn chính xác trong ca cạnh tranh hai người cho một bản. Phạm vi triển khai đã kiểm chứng là một máy chạy Windows, có Waitress lắng nghe qua loopback.

## Việc cần xác nhận để nộp

- Điền thông tin sinh viên/MSSV. Xác nhận phần tự thực hiện và mức hỗ trợ trong báo cáo, slide và `CONTRIBUTIONS.md`.
- Ghi kết quả dùng thử và diễn tập thực tế theo lịch học. Giữ các mốc lịch sử Git ở ngày thực hiện.
- Cấp quyền đọc repo riêng tư cho người chấm, đối chiếu link/commit trên phiếu B9 và kiểm tra kênh nộp theo LMS.
- Chọn tag chính thức sau khi xác nhận báo cáo, slide, demo và kết quả cuối cùng cùng phiên bản. Nộp và trình bày theo ngày thi của học phần.
