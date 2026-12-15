"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    def do_ms(lay_dau, n):
        def lay_het():
            for _ in range(n):
                lay_dau()

        return round(timeit.timeit(lay_het, number=1) * 1000, 1)

    ket_qua = []
    for n in cac_n:
        danh_sach = list(range(n))
        hang_lien_ket = LinkedQueue()
        for gia_tri in range(n):
            hang_lien_ket.enqueue(gia_tri)
        hang_deque = deque(range(n))
        ket_qua.append((
            n,
            do_ms(lambda: danh_sach.pop(0), n),
            do_ms(hang_lien_ket.dequeue, n),
            do_ms(hang_deque.popleft, n),
        ))
    return ket_qua
