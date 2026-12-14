"""Phần 1 (AI-0): Bộ kiểm thử trường hợp biên cho FR-01 (LinkedQueue), FR-02 (LinkedStack),
và FR-03 (LichSac). Dùng assert và try/except (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


# ---------- Kiểm thử LinkedQueue (FR-01) ----------
def test_queue_rong_va_ngoai_le():
    """Hàng đợi rỗng: is_empty, size, to_list, roi_hang và ngoại lệ khi dequeue/peek."""
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("A") is False

    da_bao_loi_dequeue = False
    try:
        q.dequeue()
    except IndexError as e:
        da_bao_loi_dequeue = str(e) == "hàng đợi rỗng"
    assert da_bao_loi_dequeue

    da_bao_loi_peek = False
    try:
        q.peek()
    except IndexError as e:
        da_bao_loi_peek = str(e) == "hàng đợi rỗng"
    assert da_bao_loi_peek


def test_queue_mot_phan_tu_va_lay_het_them_lai():
    """Lấy hết phần tử (kể cả 1 phần tử duy nhất) phải đưa head=tail=None và thêm lại được."""
    q = LinkedQueue()
    q.enqueue("A")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.head is q.tail

    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    # Thêm lại sau khi lấy hết
    q.enqueue("B")
    q.enqueue("C")
    assert q.size() == 2
    assert q.to_list() == ["B", "C"]
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0


def test_queue_roi_hang_cac_vi_tri_bien():
    """Kiểm tra roi_hang ở vị trí duy nhất, đầu, cuối, không có và có giá trị trùng."""
    # 1. Xoá phần tử duy nhất rồi thêm lại
    q = LinkedQueue()
    q.enqueue("X")
    assert q.roi_hang("X") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
    q.enqueue("Y")
    assert q.to_list() == ["Y"]
    assert q.size() == 1

    # 2. Xoá phần tử ở đầu hàng
    q.enqueue("Z")
    assert q.roi_hang("Y") is True
    assert q.to_list() == ["Z"]
    assert q.size() == 1
    assert q.head.value == "Z"
    assert q.tail.value == "Z"

    # 3. Xoá phần tử ở cuối hàng rồi enqueue tiếp (kiểm tra cập nhật tail)
    q.enqueue("M")
    q.enqueue("N")
    assert q.roi_hang("N") is True
    assert q.to_list() == ["Z", "M"]
    assert q.size() == 2
    assert q.tail.value == "M"
    q.enqueue("P")
    assert q.to_list() == ["Z", "M", "P"]
    assert q.size() == 3

    # 4. Xoá phần tử không tồn tại -> False, hàng giữ nguyên
    assert q.roi_hang("KHONG_CO") is False
    assert q.to_list() == ["Z", "M", "P"]
    assert q.size() == 3

    # 5. Chỉ xoá node đầu tiên khớp giá trị khi có phần tử trùng
    q.enqueue("Z")
    assert q.roi_hang("Z") is True
    assert q.to_list() == ["M", "P", "Z"]
    assert q.size() == 3


# ---------- Kiểm thử LinkedStack (FR-02) ----------
def test_stack_rong_ngoai_le_va_mot_phan_tu():
    """Ngăn xếp rỗng báo IndexError đúng thông báo; push/pop 1 phần tử rồi push lại."""
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    da_bao_loi_pop = False
    try:
        s.pop()
    except IndexError as e:
        da_bao_loi_pop = str(e) == "ngăn xếp rỗng"
    assert da_bao_loi_pop

    da_bao_loi_peek = False
    try:
        s.peek()
    except IndexError as e:
        da_bao_loi_peek = str(e) == "ngăn xếp rỗng"
    assert da_bao_loi_peek

    s.push(10)
    assert s.size() == 1
    assert s.peek() == 10
    assert s.size() == 1  # peek không lấy phần tử ra
    assert s.pop() == 10
    assert s.is_empty() is True
    assert s.size() == 0

    # Push lại sau khi lấy hết
    s.push(20)
    assert s.peek() == 20
    assert s.size() == 1


def test_stack_clear_va_tai_su_dung():
    """Kiểm tra clear đưa head về None, _size về 0 và dùng lại bình thường."""
    s = LinkedStack()
    for x in [1, 2, 3]:
        s.push(x)
    assert s.size() == 3
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0

    da_bao_loi = False
    try:
        s.pop()
    except IndexError as e:
        da_bao_loi = str(e) == "ngăn xếp rỗng"
    assert da_bao_loi

    s.push(99)
    assert s.size() == 1
    assert s.pop() == 99
    assert s.is_empty() is True


# ---------- Kiểm thử LichSac (FR-03) ----------
def test_lich_rong_va_loi_trung_khong_ton_tai():
    """Hoàn tác/làm lại trên lịch rỗng trả None; đặt trùng báo ValueError; huỷ không có trả False."""
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    da_bao_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError as e:
        da_bao_loi = str(e) == "Xe đã có lịch sạc"
    assert da_bao_loi
    assert lich.ds_lich == ["51K-111.11"]

    # Lần đặt trùng không được ghi vào lịch sử: 1 lần hoàn tác là về rỗng
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_huy_giua_cuoi_hoan_tac_va_lam_lai():
    """Huỷ ở đầu, giữa, cuối rồi hoàn tác phải khôi phục đúng vị trí ban đầu, sau đó làm lại được."""
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ phần tử giữa (vị trí 1)
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Huỷ phần tử cuối (vị trí 1 mới)
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11"]

    # Hoàn tác lần 1: khôi phục 51K-333.33 vào cuối
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác lần 2: khôi phục 51K-222.22 vào đúng vị trí giữa
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại lần 1: huỷ lại 51K-222.22
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Làm lại lần 2: huỷ lại 51K-333.33
    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.lam_lai() is None


def test_lich_thao_tac_moi_sau_hoan_tac_xoa_lam_lai():
    """Thao tác mới thành công sau hoàn tác xoá _lam_lai; thao tác thất bại không xoá _lam_lai."""
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]

    # Thao tác thất bại (huỷ xe không có / đặt trùng) KHÔNG làm mất _lam_lai
    assert lich.huy_lich("51K-999.99") is False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError:
        pass
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # Hoàn tác rồi đặt lịch mới thành công -> mất _lam_lai
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác rồi huỷ lịch thành công -> cũng mất _lam_lai
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
