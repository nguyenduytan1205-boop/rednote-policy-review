# RedNote Policy Review

Skill cho Claude và Codex để kiểm tra lịch nội dung RedNote, hỗ trợ tiếng Việt, Trung, Anh và Malay. Dùng cho đội mỹ phẩm Malaysia. Kết quả chỉ là đánh giá trước khi đăng. Người duyệt vẫn giữ quyền quyết định.

## Dùng Claude · Bắt đầu ở đây

[**1. Tải bộ cài Claude (.zip)**](https://github.com/nguyenduytan1205-boop/rednote-policy-review/releases/download/claude-v1.1/rednote-policy-review-claude.zip) · [**2. Mở hướng dẫn 7 bước bằng tiếng Việt**](./Huong-dan-Claude-RedNote.md)

Giữ nguyên tệp **rednote-policy-review-claude.zip**. Vào [Claude Plugins](https://claude.ai/plugins) → **Add → Upload plugin** và chọn tệp này. Nếu dùng giao diện **Customize**, mở **Skills → + → Create skill → Upload a skill**. Nút **Code → Download ZIP** chỉ dành cho người cần toàn bộ mã nguồn.

| Bạn muốn làm gì? | Làm theo hướng dẫn |
|---|---|
| Xem kết quả trong chat | Bước 1–4, chạy thử chỉ đọc trên bản sao |
| Ghi kết quả vào Google Sheets | Bước 5, thử đúng một dòng và giữ ghi chú cũ |
| Duyệt tự động | Bước 6, chọn 16:00 Việt Nam (17:00 Malaysia) thứ Hai đến thứ Bảy |

Mỗi bảng chỉ nên có một lịch ghi P–Q. Nếu chưa mở được video hoặc chưa nghe được lời thoại, giữ **Chờ kiểm**. Skill không tự đăng bài. Chỉ gửi link Google Sheets trong kênh riêng của đội.

## Dùng Codex

1. Tải ZIP từ **Code → Download ZIP** trên GitHub, giải nén và đặt thư mục chứa SKILL.md, guard.py vào thư mục dự án với tên rednote-policy-review. Cần Python 3.9+, Codex có tìm kiếm web, Google Drive/Sheets và công cụ xem video, đọc âm thanh hoặc chép lời.
2. Kết nối Google Drive của bạn. Cấp quyền xem tư liệu và quyền sửa bảng cho tài khoản thực thi. Giữ link, thông tin khách và khóa truy cập ngoài kho GitHub. Bản tải về không tự cấp quyền hoặc kích hoạt lịch.
3. Dùng bảng riêng theo cấu trúc bên dưới. Chạy thử trong Codex bằng yêu cầu sau, thay LINK_RIENG bằng URL bảng của bạn trong chat riêng.

> Đọc rednote-policy-review/SKILL.md. Duyệt thử LINK_RIENG ở chế độ chỉ đọc, liệt kê mã bài và P/Q dự kiến. Báo rõ tệp không truy cập được.

4. Sau khi kiểm tra, yêu cầu Codex tạo lịch riêng trong dự án:

> Lúc 16:00 giờ Việt Nam từ thứ Hai tới thứ Bảy, đọc rednote-policy-review/SKILL.md, duyệt LINK_RIENG theo chính sách hiện hành. Cho phép chỉ ghi P và Q trong Lịch nội dung, kiểm tra lại kết quả và báo lỗi trong chat. Không tự đăng bài.

Đảm bảo Codex có thể truy cập thư mục, kết nối và lịch khi đến giờ chạy. Lịch kiểm tra một lần mỗi ngày chạy. Bài thêm sau giờ kiểm sẽ chờ lượt tiếp theo. Nếu cần, yêu cầu chạy thủ công trước giờ đăng.

<a id="maubang"></a>

## Mẫu bảng

Dòng 1 là tiêu đề, dòng 2 dành cho ví dụ, dữ liệu thật từ dòng 3. Tạo tab **Lịch nội dung** với hàng tiêu đề sau (dán vào A1, phân tách bằng tab):

```tsv
Mã bài	Tuần	Mã nghiên cứu	Sản phẩm	Tài khoản đăng	Dạng bài	Tư liệu gốc	Quyền sử dụng	Góc tiếp cận	Chữ trên bìa (tiếng Trung)	Tiêu đề (tiếng Trung)	Caption (tiếng Trung)	Bản dịch tiếng Việt	Hashtag	Nhãn khai báo	Kết quả kiểm duyệt	Ghi chú kiểm duyệt	Trạng thái duyệt	Người duyệt	Giờ đăng	Trạng thái đăng	ID bài trên XHS	Thư mục file đăng	Dấu nội dung đã duyệt	Cách đăng	Bước xử lý	Số lần thử	Thử lại sau	Lỗi gần nhất	Cập nhật lúc
```

- **Danh sách chọn**: K2:K5 lần lượt là Chờ kiểm, Đạt, Cần sửa, Chặn. Tạo dropdown cột P từ K2:K21 của tab này.
- **Hướng dẫn**: ghi quy trình và giữ quyền phê duyệt của người phụ trách tách khỏi kết quả P.
- **Quy tắc kiểm duyệt**: mã, nhóm, cụm từ, nghĩa, cách so khớp, mức rủi ro, nơi áp dụng, lý do, cách sửa tiếng Trung và tiếng Việt, nguồn, URL. Quy tắc nội bộ cần được đối chiếu với nguồn hiện hành.
- Điền mã duy nhất ở A, video/ảnh ở G hoặc thư mục bản cuối ở W, quyền ở H, ngày giờ ở T (YYYY-MM-DD HH:MM), U là Chưa lên lịch hoặc Đã lên lịch. Bài đã đăng được bỏ qua. Để trống V trước khi đăng.
- P là kết luận, Q là ghi chú. Ví dụ: **Đạt** · [RN] Gợi ý: rút ngắn câu mở đầu. Thiếu video thì **Chờ kiểm**. Có lỗi đáng kể thì **Cần sửa**. Vi phạm nghiêm trọng đã xác minh thì **Chặn**.

## Kiểm thử

Chạy `python3 -B -m unittest discover -v` trong thư mục này. guard.py chỉ kiểm tra dòng và tạo đề xuất, không tự đọc Drive, gọi AI hay ghi dữ liệu. Codex thực hiện các bước đó theo SKILL.md. Thử trên bản sao trước khi dùng với quy trình đăng thật. Không có khóa API, dữ liệu thương hiệu hay lịch riêng đi kèm.
