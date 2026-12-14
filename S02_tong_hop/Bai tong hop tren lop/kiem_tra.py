"""Bài tổng hợp tại lớp Session 02 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài.")

k = BaiKiem(__file__, "tổng hợp tại lớp Session 02")
k.bo_khung(tieu_de="Góc Máy Sạch")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Góc Máy Sạch"), (2, "Bảng giá dịch vụ"), (2, "Đặt lịch"), (3, "Cần chuẩn bị"), (3, "Các bước"), (2, "Liên hệ")])
k.anh("images/may-tinh.png", "Ảnh của nhóm", rong=240)
k.noi_dung("Nhóm ba sinh viên nhận vệ sinh máy tính xách tay tại phòng sinh hoạt chung tầng 1, ký túc xá khu B.", "p",
           "Câu giới thiệu nằm trong một đoạn văn")
k.noi_dung("chỉ nhận máy vào tối thứ Ba và tối thứ Năm", "strong", "Lịch nhận máy được đánh dấu là nội dung quan trọng")
# "#": ô tiêu đề; "<": chỗ thuộc về ô bên trái trải sang
k.bang("Bảng giá",
       dau=[["#Dịch vụ", "#Thời gian", "#Giá"]],
       than=[["Lau bàn phím và màn hình", "20 phút", "30.000 đồng"],
             ["Vệ sinh quạt tản nhiệt", "60 phút", "90.000 đồng"],
             ["Cài lại phần mềm văn phòng", "45 phút", "50.000 đồng"],
             ["Kiểm tra máy và tư vấn", "Miễn phí, làm ngay khi nhận máy", "<"]])
k.danh_sach("ul", ["Sạc của máy", "Mật khẩu mở máy, nếu có đặt"], "Hai thứ cần chuẩn bị là danh sách không thứ tự")
k.danh_sach("ol", ["Chọn dịch vụ trong bảng giá.", "Điền phiếu đặt lịch trước ít nhất một ngày.", "Mang máy tới đúng giờ ghi trên phiếu."],
            "Ba bước đặt lịch là danh sách có thứ tự")
k.lien_ket("Mở phiếu đặt lịch", "Liên kết tới phiếu đặt lịch: đúng địa chỉ, mở ở tab mới",
           href="https://example.com/goc-may-sach/phieu-dat-lich", tab_moi=True)
k.moi_anh_va_lien_ket()
k.ket_luan()
