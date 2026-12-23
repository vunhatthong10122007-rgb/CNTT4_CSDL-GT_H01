"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DH1")
    q.enqueue("DH2")
    q.enqueue("DH3")

    # Cho đơn giặt cuối rời hàng
    ket_qua = q.roi_hang("DH3")
    assert ket_qua is True

    # Thêm 1 đơn giặt mới để kiểm tra con trỏ tail đã được cập nhật đúng chưa
    q.enqueue("DH4")

    # Kiểm tra thứ tự các đơn giặt trong hàng và kích thước
    assert q.to_list() == ["DH1", "DH2", "DH4"]
    assert q.size() == 3


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DH1")
    q.enqueue("DH2")

    # Cho đơn giặt đầu rời hàng
    ket_qua = q.roi_hang("DH1")

    # Kiểm tra giá trị roi_hang trả về và đơn giặt được dequeue() tiếp theo
    assert ket_qua is True
    assert q.dequeue() == "DH2"
    assert q.is_empty() is True
    assert q.size() == 0