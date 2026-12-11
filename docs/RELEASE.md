# Gói chuẩn bị nộp cuối kỳ

| Hạng mục | Hiện vật |
| --- | --- |
| Báo cáo cá nhân | [PDF 22 trang](../submission/bao-cao-cse3045.pdf) và [bản Word](../submission/bao-cao-cse3045.docx) |
| Link Git/tag | [v0.1.2-demo](https://github.com/fngdng/thu-vien-hen-muon/tree/v0.1.2-demo) chứa mã nguồn, hồ sơ trong `docs/`, nhật ký trong `docs/PLAN.md`, và [bằng chứng kiểm thử](TEST-REPORT.md) |
| Slide và tài liệu trình bày | [PowerPoint](../submission/thuyet-trinh-cse3045.pptx) và [kịch bản demo, câu hỏi bảo vệ](DEMO.md) |
| Hướng dẫn chạy | [README tại tag v0.1.2-demo](https://github.com/fngdng/thu-vien-hen-muon/blob/v0.1.2-demo/README.md). Trên Windows, mở thư mục repo và chạy `.\run-demo.cmd` |

Mốc Buổi 9 được lưu ở [tag buoi-9](https://github.com/fngdng/thu-vien-hen-muon/tree/buoi-9), commit `5535e39`. Tag bàn giao ở bảng trên dùng để đối chiếu đúng phiên bản tài liệu và bản chạy cho cuối kỳ.

## Nghiệm thu kỹ thuật

Ứng viên đạt luồng tìm–giữ–giao–trả trên dữ liệu mẫu, tạo lại được DB cục bộ qua migration, và giữ tồn chính xác trong ca cạnh tranh hai người cho một bản. Phạm vi triển khai đã kiểm chứng là một máy chạy Windows, có Waitress lắng nghe qua loopback.

## Việc cần xác nhận để nộp

- Ghi kết quả dùng thử, diễn tập và phần trực tiếp thực hiện trên repo học phần khi có bằng chứng. Phần đã xác nhận về kho năm 2024 và mức hỗ trợ hiện tại đã ghi ở [CONTRIBUTIONS.md](CONTRIBUTIONS.md).
- Cấp quyền đọc repo riêng tư cho người chấm. Vào ngày thi, gửi báo cáo, slide, link tag và hướng dẫn chạy theo kênh được thông báo.
- Trình bày và trả lời về dự án trong buổi thi. Nếu tài liệu hoặc mã nguồn được cập nhật thêm, đối chiếu tag mới với bản dùng để trình bày trước khi nộp lại.
