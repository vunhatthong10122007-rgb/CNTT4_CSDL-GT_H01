# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên: Vũ Nhất Thống**
- **Lớp: CNTT4**
- **Link repository:https://github.com/vunhatthong10122007-rgb/HN-K25-CNTT4_CTDL-GT_H01 **
- **Hệ điều hành (Windows/macOS): Windowns **
- **Phiên bản Python (gõ `python --version`):Python 3.12.10**

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_don_giat | O(n) | ma_don_giat ở cuối danh sách hoặc không có trong danh sách |
| loc_trung | O(n) | ma_don_giat không có |
| goi_het | O(n) | đơn giặt vẫn còn duyệt hết mới dừng |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
ABBA

```

### b) Tên lỗi Python báo

```text
IndexError

```

### b) Nguyên nhân

không có trường hợp <=1 nên khi mảng rỗng hoặc chẵn sẽ lỗi
