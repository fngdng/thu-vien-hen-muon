# Thư viện Hẹn Mượn

Dự án cá nhân CSE 3045 — Đặng Thanh Phong (23110329), GV Bùi Huy Kiên, Trường Đại học Việt Nhật. Phiên bản tham chiếu: `v0.1.2-demo`.

Ứng dụng Django/SQLite cho phép tra cứu, giữ sách và giao nhận tại một quầy. Mỗi bản vật lý có mã riêng. Dự án vận dụng Scrum điều chỉnh cho cá nhân; kế hoạch không đồng nghĩa với Sprint đã hoàn thành.

## Chạy demo

Theo báo cáo hiện có, trên Windows đã cài Python:

```powershell
git clone -b v0.1.2-demo https://github.com/fngdng/thu-vien-hen-muon.git
cd thu-vien-hen-muon
.\run-demo.cmd
```

Mở http://127.0.0.1:8000/; lấy tài khoản/mật khẩu mẫu từ terminal. Dữ liệu hư cấu. Repo riêng tư cần quyền đọc. Lệnh Linux chưa được xác minh.

## Kế hoạch theo tuần

| Tuần | Công việc | Đầu ra | Giờ / phụ thuộc | Thực tế và điều chỉnh |
|---|---|---|---|---|
| 1 | W01–W03: yêu cầu, thiết kế, repo | Hồ sơ B9, migration, đăng nhập | 10 / không | Báo cáo ghi 11/12 khởi tạo repo; giờ thực tế chưa ghi |
| 2 | W04–W06: tìm, giữ, giao, trả | Luồng chính và ca bản cuối | 10 / tuần 1 | Luồng kỹ thuật làm sớm 11/12, có Codex hỗ trợ |
| 3 | W07–W09: UX, test, dùng thử | Log, phản hồi, demo sạch | 10 / tuần 2 | Báo cáo ghi 14/14 test và Edge 390 px; chưa có phản hồi độc lập |
| 4 | W10–W11: báo cáo, slide, bàn giao | Tag, demo, diễn tập | 10 / tuần 3 | Hồ sơ cập nhật 12/12; diễn tập bấm giờ và quyền người chấm chưa xác nhận |

Tổng 40 giờ dự kiến. Không có số giờ thực tế theo ngày để tính velocity/burndown. Daily self-check, Review và Retrospective là quy trình đề xuất; ghi nhật ký thực tế vào docs/LOG.md khi có.

## Mốc phát triển qua Git

Các mốc ban đầu được đối chiếu với lịch sử commit GitHub; xem [lịch sử đầy đủ](https://github.com/fngdng/thu-vien-hen-muon/commits/main/).

| Ngày | Thay đổi | Commit/tag | Bằng chứng / bước tiếp |
|---|---|---|---|
| 11/12/2026 | Khởi tạo và kế hoạch B9 | `5535e39`, `buoi-9` | Hồ sơ yêu cầu; đối chiếu repo |
| 11/12 | Luồng chính và kiểm thử | `ac1e956` | docs/evidence; chạy lại test |
| 11/12 | Bản demo đầu | `e3c02e0`, `v0.1.0-demo` | Báo cáo, slide, demo |
| 11/12 | Chạy Windows/VS Code | `b16fd29` | Kiểm tra máy sạch |
| 11/12 | Ước lượng và lịch dùng thử | `ae48ce6` | Ghi phản hồi thật |
| 12/12 | Cập nhật hồ sơ | `ea2eb58`, `v0.1.1-demo`, `v0.1.2-demo` | Xác nhận tag và quyền truy cập |

## User story và tiêu chí chấp nhận

Must/Should là ưu tiên đề xuất. Mã TC dưới đây là mã đối chiếu tài liệu mới, không phải tên hàm test trong repo.

| Mã | Ưu tiên | User story | Tiêu chí chấp nhận | Ca |
|---|---|---|---|---|
| US01 | Must | Là sinh viên, tôi muốn tìm sách để biết còn bản hay không | Tìm tên/tác giả/chủ đề; hiện số còn | TC01 |
| US02 | Must | Là sinh viên, tôi muốn giữ sách trước khi đến quầy | Mã còn sau tải lại; tồn giảm một; không giữ trùng | TC02, TC06 |
| US03 | Must | Là thủ thư, tôi muốn tìm mã và giao sách | Đang giữ → Đang mượn; hạn 14 ngày | TC03 |
| US04 | Must | Là thủ thư, tôi muốn nhận trả | Đã trả; tồn tăng một; giữ lịch sử | TC04 |
| US05 | Must | Là sinh viên, tôi muốn hủy lượt của mình | Đã hủy; giải phóng đúng một lần | TC05 |
| US06 | Should | Là quản trị viên, tôi muốn thêm đầu sách và bản | Mã bản duy nhất; bản lưu hành xuất hiện | TC07 |
| US07 | Must | Là sinh viên, tôi muốn bảo vệ phiếu cá nhân | Khác chủ nhận 404; bàn thủ thư trả 403 | TC08 |

## Rủi ro dự án

Mức độ đề xuất, không phải kết quả đo xác suất.

| Mã | Rủi ro | Dấu hiệu | Mức | Ứng phó / kiểm tra |
|---|---|---|---|---|
| R01 | Giữ trùng bản cuối | Hai lượt hoạt động cùng bản | Cao | Giao dịch và ràng buộc DB; TC06 |
| R02 | Lộ phiếu khác chủ | URL của A mở được bởi B | Cao | Lọc theo user, phân quyền; TC08 |
| R03 | Gửi lặp hoặc sai trạng thái | Tồn thay đổi hai lần | Cao | Kiểm tra trạng thái, POST/CSRF; TC09 |
| R04 | Demo không chạy | Thiếu phụ thuộc hoặc cổng bận | Cao | Tag, migration, seed, thử máy sạch |
| R05 | UX khó dùng | Không tìm được mã trên điện thoại | Trung bình | Edge 390 px, dùng thử thật |
| R06 | Thiếu bằng chứng tiến độ | Không có log giờ hoặc quyền repo | Cao | Git log, nhật ký, xác nhận quyền người chấm |

## Cấu trúc thư mục

```text
thu-vien-hen-muon/
├── circulation/
│   ├── apps.py
│   ├── models.py
│   ├── services.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── henmuon/
├── docs/
│   ├── PLAN.md
│   ├── architecture.puml
│   ├── use-case.puml
│   ├── loan-state.puml
│   ├── reservation-sequence.puml
│   └── circulation-sequence.puml
├── manage.py
├── requirements.txt
├── run-demo.cmd
└── README.md
```

Cây rút gọn các thành phần chính.

## Thiết kế UML

- [Component Diagram](docs/architecture.puml)
- [Use Case Diagram](docs/use-case.puml)
- [State Diagram](docs/loan-state.puml)
- [Sequence Diagram: giữ sách](docs/reservation-sequence.puml)
- [Sequence Diagram: giao và trả](docs/circulation-sequence.puml)

Mở các tệp bằng PlantUML để xem sơ đồ.

## Workflow và sơ đồ

```mermaid
flowchart LR
 A[Tra cứu] --> B[Đăng nhập và giữ]
 B --> C[Đang giữ]
 C --> D[Đang mượn]
 C --> E[Đã hủy]
 D --> F[Đã trả]
```

```mermaid
sequenceDiagram
 actor S as Sinh viên
 participant V as Django View
 participant L as Service
 participant DB as SQLite
 actor T as Thủ thư
 S->>V: POST giữ sách
 V->>L: Kiểm tra quyền và yêu cầu
 L->>DB: Giao dịch, kiểm tra bản khả dụng
 alt Còn bản
 DB-->>L: Lưu lượt giữ
 L-->>S: Mã giữ qua view
 else Hết bản
 L-->>S: Thông báo hết bản qua view
 end
 T->>V: POST giao theo lượt
 V->>L: Kiểm tra quyền và trạng thái
 L->>DB: Đang mượn, hạn 14 ngày
 T->>V: POST nhận trả
 V->>L: Kiểm tra trạng thái
 L->>DB: Đã trả, giải phóng bản
```

Use case: khách → tra cứu; sinh viên → tra cứu, giữ, xem phiếu, hủy; thủ thư → tìm lượt, giao, trả; quản trị → quản lý đầu sách, bản và tài khoản.

## Demo và testcase

Demo: tìm `thiet ke web` → giữ bản cuối → tải lại mã → phiên thứ hai thấy hết bản → thủ thư giao → kiểm tra hạn 14 ngày → nhận trả → tồn 1/1.

| Ca | Thao tác | Kỳ vọng | Bằng chứng hiện có |
|---|---|---|---|
| TC01 | Tìm sách | Đúng kết quả | Báo cáo/ảnh |
| TC02 | Giữ và tải lại | Mã giữ còn; 1→0 | Báo cáo/ảnh |
| TC03 | Giao | Đang mượn; hạn 14 ngày | Báo cáo/ảnh |
| TC04 | Trả | Đã trả; 0→1 | Báo cáo |
| TC05 | Hủy | Giải phóng một lần | Báo cáo nhóm test |
| TC06 | Hai người giữ bản cuối | Chỉ một thành công | Báo cáo nhóm test |
| TC07 | Thêm bản | Mã duy nhất, thấy trong danh mục | Tiêu chí; chưa xác nhận ca riêng |
| TC08 | Mở phiếu khác chủ / bàn thủ thư | 404 / 403 | Báo cáo |
| TC09 | POST thiếu CSRF, GET thay đổi, trả trước giao | Từ chối, không đổi trạng thái | Báo cáo |
| TC10 | Màn hình 390 px, bàn phím | Hoàn thành tìm/giữ | Báo cáo Edge |

Báo cáo ghi 14/14 ca Django đạt; chưa chạy lại. Đối chiếu `circulation/tests.py`, `docs/TEST-REPORT.md`, `docs/evidence/`, `docs/PLAN.md`, `docs/RISKS.md`, `docs/DEMO.md`, `docs/CONTRIBUTIONS.md` khi có quyền repo. Codex hỗ trợ triển khai và kiểm thử theo báo cáo.

Tham khảo cấu trúc hồ sơ: https://github.com/Fucxuan16/Gia-Pha (không sử dụng nghiệp vụ gia phả).
