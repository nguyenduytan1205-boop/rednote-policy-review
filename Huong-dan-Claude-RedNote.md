# Cài RedNote Policy Review trên Claude

[**Tải bộ cài Claude 1.1 (.zip)**](https://github.com/nguyenduytan1205-boop/rednote-policy-review/releases/download/claude-v1.1/rednote-policy-review-claude.zip) · [Xem cấu trúc Google Sheets](./README.md#maubang) · [Về trang chính](./README.md)

Skill hỗ trợ đội nội dung mỹ phẩm Malaysia kiểm tra bài trước khi đăng. Bạn có thể dừng ở bước 4 để chỉ nhận nhận xét trong chat. Bước 5 dành cho người được phép sửa bảng. Bước 6 dành cho người quản lý lịch chung. Nếu đã có Codex ghi P và Q, chỉ dùng bản sao để thử Claude cho đến khi chuyển giao.

## 1. Tải đúng tệp

1. Bấm **Tải bộ cài Claude 1.1** ở đầu trang. Giữ nguyên **rednote-policy-review-claude.zip**. Nếu Safari tự giải nén, xem bước 7.
2. Nếu đã chọn **Code → Download ZIP**, bạn đã tải cả kho mã. Hãy quay lại và bấm link trên. Trên trang Releases, chọn đúng tệp có đuôi **-claude.zip** trong Assets, bỏ qua hai tệp Source code do GitHub tạo.
3. Gói có một thư mục rednote-policy-review chứa SKILL.md (hướng dẫn), guard.py (kiểm tra đề xuất ghi) và test_guard.py (kiểm thử). Claude sẽ chạy Python trong môi trường của mình nếu được bật. Bạn không cần cài Python trên laptop để dùng cách này.
4. Xin người phụ trách đường dẫn bảng và quyền xem thư mục tư liệu qua kênh riêng. Giữ dữ liệu nội bộ và khóa truy cập ngoài GitHub.

## 2. Bật skill

1. Đăng nhập Claude trên web hoặc Desktop. Vào **Settings → Capabilities** và bật **Code execution and file creation** nếu có. Nếu bị khóa, nhờ quản trị viên bật Skills và quyền thực thi mã.
2. Mở [Plugins](https://claude.ai/plugins) → **Add → Upload plugin**. Với giao diện cũ, chọn **Customize → Skills → + → Create skill → Upload a skill**.
3. Chọn ZIP ở bước 1. Tìm **rednote-policy-review**, bật skill, mở chat mới và bật tìm kiếm web nếu cần.
4. Bấm biểu tượng sao chép ở góc khối bên dưới rồi dán vào Claude.

```text
Dùng skill rednote-policy-review. Tìm guard.py và test_guard.py trong skill. Tại thư mục chứa hai tệp, chạy python3 -B -m unittest discover -v. Trả tên từng bài kiểm thử và kết quả thực tế. Không mở hay ghi Google Sheets.
```

**Mong đợi:** 4 tests và OK. Nếu có 0 test, kiểm tra thư mục chạy và sự hiện diện của hai tệp .py. Kiểm thử này chỉ xác nhận logic chọn dòng và đề xuất kết quả. Hãy thử quyền đọc, video và quyền ghi ở các bước sau.

## 3. Kết nối Google và tạo bản thử

1. Vào **Connectors** trong Claude, tìm **Google Drive** và **Google Sheets**. Chọn **Connect** cho từng dịch vụ. Đăng nhập đúng tài khoản Google được chia sẻ bảng. Nếu công ty khóa kết nối, liên hệ quản trị viên.
2. Cần quyền xem từng tệp tư liệu và quyền **Editor** trên bảng nếu muốn ghi. Giữ các tệp ở chế độ chia sẻ nội bộ.
3. Mở bảng → **File → Make a copy** → đặt tên **TEST RedNote**. Kiểm tra bản sao không có quy trình tự đăng đang chạy. Dùng bản thử chỉ chứa dữ liệu mẫu. Nếu chưa có bảng, làm theo [Mẫu bảng](./README.md#maubang).
4. Kiểm tra bốn tab **Lịch nội dung**, **Hướng dẫn**, **Quy tắc kiểm duyệt**, **Danh sách chọn**. Hàng 1 là tiêu đề, hàng 2 là mẫu, dữ liệu bắt đầu từ dòng 3. P có dropdown Chờ kiểm, Đạt, Cần sửa, Chặn. Q chứa ghi chú. R dành cho người duyệt.

## 4. Thử chỉ đọc

Trên bản thử, điền hai dòng trống từ dòng 3. Đặt T là ngày mai lúc 20:30 theo múi giờ của bảng. Để G, V và W trống. Ở Q của TEST-01, gõ “Giữ ghi chú này”.

| A · Mã bài | F · Dạng bài | R · Trạng thái duyệt | U · Trạng thái đăng | Dự kiến |
|---|---|---|---|---|
| TEST-01 | Video | Chờ duyệt | Chưa lên lịch | Chờ kiểm vì thiếu video |
| TEST-02 | Video | Chờ duyệt | Đã đăng | Bỏ qua |

Thay LINK_THU bằng URL bản sao trong chat riêng. Dán câu lệnh sau.

```text
Dùng rednote-policy-review với LINK_THU ở chế độ chỉ đọc. Kiểm tra các tab, múi giờ, tiêu đề và dropdown P. Liệt kê mã bài đủ điều kiện, dòng bị bỏ qua và lý do. Tra quy định RedNote và hướng dẫn NPRA hiện hành. Chỉ báo P/Q dự kiến trong chat. Không ghi vào bảng.
```

Tiếp theo, thêm một dòng thử với video đã được phép sử dụng ở G hoặc thư mục bản cuối ở W, điền quyền sử dụng ở H, tiêu đề, caption, thời gian và trạng thái. Thay MA_VIDEO bằng mã dòng này.

```text
Duyệt thử MA_VIDEO trên LINK_THU bằng rednote-policy-review, chỉ đọc. Nêu mốc hình ảnh, chữ và lời thoại thực tế, phần không xem hoặc nghe được, nguồn chính thức và cách sửa. Không gửi file sang dịch vụ ngoài và không ghi bảng.
```

Đối chiếu với video thật. Google Drive có thể chỉ trả về văn bản. Chỉ thấy tên file, ảnh bìa hoặc transcript thì chưa đủ để cho Đạt. Hãy giữ Chờ kiểm khi thiếu tư liệu quan trọng và chưa phát hiện lỗi rõ khác.

## 5. Thử ghi một dòng trên bản sao

```text
Dùng rednote-policy-review trên LINK_THU. Chỉ cho phép ghi P và Q của mã TEST-01. Chạy guard.py, đọc lại dòng ngay trước khi ghi, giữ nguyên ghi chú của người dùng. Nếu không có công cụ cập nhật đúng phạm vi và trường userEnteredValue theo SKILL.md, dừng ghi và báo lý do. Đọc lại P/Q để xác nhận. Không sửa bài khác hoặc đăng bài.
```

Kiểm tra trực tiếp trong Google Sheets:

- [ ] TEST-01 hiện **Chờ kiểm** ở P. Q giữ “Giữ ghi chú này” và có một dòng [RN] mô tả việc thiếu video.
- [ ] TEST-02, cột R, dropdown và định dạng vẫn như cũ. Chạy lại không nhân đôi ghi chú.
- [ ] Thử một bài có đủ hình, chữ, lời thoại và quyền sử dụng. Lỗi diễn đạt nhẹ vẫn **Đạt** kèm gợi ý. Lỗi đáng kể có thể chỉnh thì **Cần sửa**. Vi phạm nghiêm trọng đã xác minh thì **Chặn**.

Nếu công cụ không hỗ trợ cập nhật đúng phạm vi, giữ chế độ chỉ đọc. Không cấp quyền ghi đè toàn bộ bảng để giải quyết lỗi.

## 6. Đặt lịch 16:00 từ thứ Hai đến thứ Bảy

**Chỉ một người bật lịch ghi kết quả cho mỗi bảng.** Vào [Scheduled](https://claude.ai/scheduled-task) → **New task → Create with Claude**. Nếu giao diện mới, có thể yêu cầu ngay trong chat. Thử trước với LINK_THU. Sau khi xác minh lượt chạy, sửa tác vụ hiện có để dùng LINK_THAT, tức URL bảng chính. Tạm dừng lịch ghi cũ trên cùng bảng trước khi chuyển sang Claude.

```text
Tạo lịch “Duyệt RedNote Malaysia” lúc 16:00 giờ Việt Nam (Asia/Ho_Chi_Minh) từ thứ Hai đến thứ Bảy, nghỉ Chủ nhật. Mỗi lượt dùng skill rednote-policy-review đã cài với LINK_THAT, tab Lịch nội dung. Xét mọi bài hợp lệ có giờ đăng ở trạng thái Đã lên lịch hoặc Chưa lên lịch, bỏ qua bài đã đăng. Kiểm tra video, hình ảnh, lời thoại, chữ và chính sách hiện hành. Lỗi nhẹ vẫn Đạt nếu đủ bằng chứng. Chỉ cho phép ghi P và Q theo SKILL.md sau khi chạy guard.py, giữ ghi chú người dùng. Không sửa trạng thái duyệt, không đăng bài, không chia sẻ tệp. Kiểm tra lại kết quả và báo mã bài bị vướng, lỗi quyền, số bài từng mức trong Claude. Nếu không thể ghi đúng phạm vi thì dừng ghi và báo.
```

1. Kiểm tra múi giờ trước khi bấm **Schedule**. **16:00 Việt Nam = 17:00 Malaysia**. Nếu không chọn được sáu ngày, dùng lịch thứ Hai đến thứ Sáu và một lịch riêng thứ Bảy.
2. Kiểm tra lượt tiếp theo trong Scheduled. Nếu có **Run now**, chạy trên bản sao và đối chiếu kết quả. Nếu dùng **Require this computer**, giữ máy thức và mở Claude Desktop. Phiên đám mây cần truy cập được skill, connector và tư liệu mà không phụ thuộc đường dẫn máy cá nhân.
3. Sau lượt đầu, mở lịch sử chạy, đối chiếu mã bài và P/Q. Quyền Always ask có thể khiến tác vụ chờ xác nhận. Giữ cách phê duyệt theo quy định của công ty. Bài thêm sau giờ kiểm phải đợi lượt tiếp theo hoặc được kiểm thủ công.

## 7. Xử lý lỗi

| Hiện tượng | Cách xử lý |
|---|---|
| Safari tự giải nén | Nhấp phải thư mục rednote-policy-review chứa ba tệp → Compress. Chọn ZIP vừa tạo. |
| Không thấy skill | Kiểm tra tên SKILL.md, cấu trúc ZIP, quyền thực thi và chính sách quản trị. |
| Thiếu bài | Kiểm tra mã duy nhất, giờ ở T, trạng thái U, ID ở V và dòng mẫu 2. |
| Không đọc được video | Kiểm tra quyền xem và công cụ xử lý video, đối chiếu bản cuối với người duyệt. |
| Không sửa được P/Q | Kiểm tra Editor, vùng bảo vệ, dropdown, quyền chạy guard.py và khả năng ghi theo đúng phương thức yêu cầu. Dùng báo cáo trong chat nếu còn vướng. |
| Không có Scheduled | Kiểm tra gói và quyền Cowork của tổ chức. Dùng bước 4 để kiểm thủ công. |
| Đã cập nhật skill | Chạy lại trên bản thử. Kiểm tra không có lịch trùng trước khi chuyển sang bảng thật. |

## Tài liệu của Anthropic

[Cài skill](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Cấu trúc ZIP](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) · [Lịch định kỳ](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)
