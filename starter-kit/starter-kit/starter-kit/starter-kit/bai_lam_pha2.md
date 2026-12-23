# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:Vũ Nhất Thống **
- **Lớp:CNTT4**
- **Link repository:https://github.com/vunhatthong10122007-rgb/CNTT4_CSDL-GT_H01**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):gemini**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
===================================================================== 2 passed in 0.04s ======================================================================

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | | |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | | |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | | |
| TH4. Mã đơn giặt không có trong hàng | | |
```



### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất (node nằm ở cuối hàng hoặc không tồn tại), thuật toán phải duyệt tuần tự qua toàn bộ $n$ phần tử từ head đến tail. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thay đổi con trỏ next của node đứng trước (và cập nhật head/tail, _size nếu cần) với số phép toán cố định. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang không giảm (vẫn là O(n)). Vì việc tìm kiếm node theo giá trị `alue vẫn bắt buộc phải duyệt tuần tự qua các phần tử, nên bước tìm kiếm vẫn chiếm thời gian O(n) và chi phối toàn bộ hàm.