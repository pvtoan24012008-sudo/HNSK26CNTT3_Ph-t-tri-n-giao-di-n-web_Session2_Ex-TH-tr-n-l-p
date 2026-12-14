# Bài tập tổng hợp trên lớp: Trang bảng giá của nhóm Góc Máy Sạch

- Môn IT-104, Session 02 (buổi thực hành). Làm tại lớp trong 30 phút cuối buổi, làm cá nhân.
- Tầng: Bắt buộc (cùng với tầng Bắt buộc của lab là điều kiện đạt buổi học)
- Mức AI: AI-0 (tự làm; không nhờ AI viết mã, không nhờ AI tìm lỗi; được mở lại bài đọc Session 01 và trang hồ sơ vừa làm ở lab)
- Kiến thức: toàn bộ Session 01, tổng hợp trong một trang

## 1. Mục tiêu bài tập

- Tự dựng một trang HTML hoàn chỉnh từ bộ khung tối thiểu, không có hướng dẫn từng chặng.
- Chọn được thẻ theo ý nghĩa của từng phần nội dung: tiêu đề ba cấp, đoạn văn, ảnh, hai loại danh sách, liên kết, bảng có ô gộp cột.
- Tự kiểm trang bằng script, trình kiểm W3C và chế độ thiết bị 390 px trước khi nộp.

## 2. Mô tả bối cảnh và yêu cầu bài toán (đầu vào, đầu ra)

- **Bối cảnh.** Góc Máy Sạch là nhóm ba sinh viên nhận vệ sinh máy tính xách tay ở ký túc xá khu B. Tuần trước nhóm gửi bảng giá vào nhóm chat của ký túc xá bằng một tấm ảnh chụp tờ giấy viết tay. Ảnh mờ nên hai bạn mang máy tới vào tối thứ Tư, hôm nhóm không nhận máy; một bạn khác tưởng việc kiểm tra máy cũng mất tiền nên không hỏi. Nhóm trưởng nhờ bạn dựng một trang thay cho tấm ảnh, mở bằng điện thoại vẫn đọc rõ.
- **Dữ liệu đầu vào.**
  - `starter/index.html`: bộ khung tối thiểu.
  - `starter/noi_dung.txt`: toàn bộ chữ của trang, chép vào không đổi câu chữ.
  - `starter/images/may-tinh.png`: hình vẽ của nhóm, ảnh gốc 400 x 300 px.
  - `mau/`: ảnh giao diện mẫu của trang cần dựng (cũng in ở dưới).
  - Bảng giá:

    | Dịch vụ | Thời gian | Giá |
    |---|---|---|
    | Lau bàn phím và màn hình | 20 phút | 30.000 đồng |
    | Vệ sinh quạt tản nhiệt | 60 phút | 90.000 đồng |
    | Cài lại phần mềm văn phòng | 45 phút | 50.000 đồng |
    | Kiểm tra máy và tư vấn | Miễn phí, làm ngay khi nhận máy (một ô rộng hai cột) | |

- **Kết quả đầu ra.** Một tệp `index.html` là trang HTML chuẩn của môn, có tên trang trên tab "Góc Máy Sạch" và đủ các phần sau, theo đúng thứ tự:
  1. Tên nhóm là tiêu đề của cả trang; ngay dưới là ảnh của nhóm, hiện rộng 240 px, không méo, có chữ thay thế mô tả hình.
  2. Câu giới thiệu. Trong câu này chỉ cụm "chỉ nhận máy vào tối thứ Ba và tối thứ Năm" là điều khách không được bỏ sót.
  3. Mục lớn "Bảng giá dịch vụ": bảng giá ở trên, hàng tên cột tách khỏi các hàng dịch vụ.
  4. Mục lớn "Đặt lịch" có hai mục con: "Cần chuẩn bị" (hai thứ, không có thứ tự) và "Các bước" (ba việc phải làm lần lượt).
  5. Mục lớn "Liên hệ": một liên kết có chữ bấm "Mở phiếu đặt lịch", mở trang đích ở tab mới, địa chỉ ghi trong `noi_dung.txt`.

### Giao diện mẫu

Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây, kể cả tên trên tab. Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu trang Góc Máy Sạch ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất: tên nhóm |
| 2 | Ảnh của nhóm, rộng 240 px |
| 3 | Câu giới thiệu, chỉ một cụm in đậm |
| 4 | Mục lớn "Bảng giá dịch vụ" |
| 5 | Hàng tên cột: chữ đậm, căn giữa |
| 6 | Bốn hàng dịch vụ; hàng cuối có một ô rộng hai cột |
| 7 | Mục lớn "Đặt lịch" |
| 8 | Mục con "Cần chuẩn bị": hai dòng có chấm tròn |
| 9 | Mục con "Các bước": ba việc được đánh số |
| 10 | Mục lớn "Liên hệ": một liên kết |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu trang Góc Máy Sạch ở 1280 px](mau/mau_1280.png)

Sơ đồ ô của bảng giá (viền và nền vàng chỉ để nhìn ô; bài nộp không có viền):

![Sơ đồ ô của bảng giá](mau/so_do_o.png)

### Bảng ví dụ minh họa đầu vào, đầu ra

| Trường hợp | Dữ liệu đầu vào | Kết quả kỳ vọng trên trang | Ghi chú nghiệp vụ |
| :--- | :--- | :--- | :--- |
| **Dịch vụ có đủ thời gian và giá** | Vệ sinh quạt tản nhiệt, 60 phút, 90.000 đồng | Một hàng ba ô; "60 phút" nằm dưới cột Thời gian, "90.000 đồng" nằm dưới cột Giá | Hàng chiếm 3 cột |
| **Dịch vụ miễn phí** | Kiểm tra máy và tư vấn: miễn phí, làm ngay khi nhận máy | Một hàng hai ô; ô thứ hai trải dưới cả hai cột Thời gian và Giá | Hàng vẫn chiếm 3 cột: 1 + 2 |
| **Dàn ý** | Tên nhóm, ba mục lớn, hai mục con của "Đặt lịch" | Đọc riêng các tiêu đề ra: Góc Máy Sạch; Bảng giá dịch vụ; Đặt lịch (Cần chuẩn bị, Các bước); Liên hệ | Cấp tiêu đề không nhảy bậc |
| **Mở phiếu đặt lịch** | Khách bấm vào "Mở phiếu đặt lịch" | Phiếu mở ở tab mới, trang bảng giá vẫn còn ở tab cũ | Khách quay lại xem giá khi đang điền phiếu |

## 3. Các bước thực hiện và quy định kỹ thuật

- **Tài nguyên và môi trường.** VS Code, trình duyệt nhân Chromium, Python từ bản 3.10. Làm ngay trong `starter/index.html`; giữ thư mục `cong_cu` nằm cạnh thư mục bài.
- **Yêu cầu kỹ thuật.**
  - Chỉ dùng kiến thức Session 01. Không CSS (kể cả thuộc tính `style`), không JavaScript, không biểu mẫu, không thẻ bố cục ngữ nghĩa, không `caption`, `scope`, `colgroup`, không thẻ và thuộc tính trình bày đã lỗi thời, không dùng `table` để xếp bố cục. Bảng hiện không có đường kẻ là đúng.
  - Theo quy ước mã của môn: thụt lề 2 khoảng trắng; thẻ không rỗng nào cũng có thẻ đóng; một `h1`; ảnh có `alt`, `width`, `height`; liên kết mở tab mới viết đủ như đã học.
  - Tự kiểm ba lớp: `python kiem_tra.py` (chạy trong thư mục bài); trình kiểm W3C không lỗi và không cảnh báo (bắt buộc khi có mạng; mất mạng thì làm theo hướng dẫn của giảng viên); chế độ thiết bị 390 px.

  Lưu ý: bài không có hướng dẫn từng bước. Bạn tự quyết định thứ tự làm và thẻ dùng cho từng phần.

## 4. Checklist đánh giá kết quả (nghiệm thu)

- [ ] `python kiem_tra.py` báo mọi mục đạt.
- [ ] Trình kiểm W3C: 0 lỗi, 0 cảnh báo.
- [ ] Ở chế độ thiết bị 390 px: chữ đọc được, không bị thu nhỏ, ảnh hiện, không phải cuộn ngang.
- [ ] Mọi hàng của bảng giá chiếm đúng 3 cột; hàng "Kiểm tra máy và tư vấn" có một ô rộng hai cột.
- [ ] Bấm "Mở phiếu đặt lịch": một tab mới mở ra, tab cũ còn nguyên.
- [ ] Mã thụt lề 2 khoảng trắng, không còn chú thích của tệp khởi đầu.

## Chấm điểm và nộp bài

- Chấm tự động bằng `kiem_tra.py` của bạn và một bộ kiểm tra của giảng viên không công bố (kiểm thêm những điều đề đã nêu: ảnh đúng tỷ lệ, chỉ đúng cụm quan trọng được đánh dấu, từng phần nằm đúng mục và đúng thứ tự). Giảng viên xem thêm kết quả trình kiểm và hiển thị ở 390 px.
- Nộp tệp `.zip` đặt tên `[Tên lớp]_IT104_Session02_TaiLop` (ví dụ `CNTT1_IT104_Session02_TaiLop.zip`), bên trong là thư mục `starter` gồm `index.html` và `images/may-tinh.png`. Nộp theo kênh giảng viên thông báo.
