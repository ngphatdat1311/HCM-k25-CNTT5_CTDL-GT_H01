"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG-101")
    q.enqueue("DG-102")
    q.enqueue("DG-103")

    assert q.roi_hang("DG-103") is True
    q.enqueue("DG-104")

    assert q.to_list() == ["DG-101", "DG-102", "DG-104"]
    assert q.size() == 3
    assert q.dequeue() == "DG-101"
    assert q.dequeue() == "DG-102"
    assert q.dequeue() == "DG-104"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG-201")
    q.enqueue("DG-202")

    assert q.roi_hang("DG-201") is True
    assert q.dequeue() == "DG-202"
    assert q.size() == 0
