"""Lab 03 - Logical Clock Simulator.

Three independent worker threads exchange timestamped messages through queues.
Each worker owns its Lamport clock and 3-element vector clock.
Run: python simulator.py
"""

import random
import threading
import time
from queue import Empty, Queue

SO_NUT = 3
SO_BUOC = 12


def dong_thoi(a, b):
    """True if neither vector causally precedes the other."""
    a_nho_hon_b = all(x <= y for x, y in zip(a, b))
    b_nho_hon_a = all(y <= x for x, y in zip(a, b))
    return not a_nho_hon_b and not b_nho_hon_a


class Nut(threading.Thread):
    def __init__(self, ma_nut, hang_doi, hang_doi_log):
        super().__init__(name=f"P{ma_nut}")
        self.ma = ma_nut
        self.hang_doi = hang_doi
        self.hang_doi_log = hang_doi_log
        self.lamport = 0
        self.vector = [0] * SO_NUT
        self.da_xong = set()
        self.ngau_nhien = random.Random(2026 + ma_nut)

    def ghi_log(self, hanh_dong):
        self.hang_doi_log.put(
            f"[P{self.ma}] {hanh_dong:<19} | "
            f"Lamport: {self.lamport:<3} | Vector: {self.vector}"
        )

    def su_kien_noi_bo(self):
        self.lamport += 1
        self.vector[self.ma] += 1
        self.ghi_log("LOCAL EVENT")

    def gui_tin(self, dich):
        self.lamport += 1
        self.vector[self.ma] += 1
        # Message includes a snapshot, not a shared mutable clock list.
        tin = ("MSG", self.ma, self.lamport, self.vector.copy())
        self.ghi_log(f"SEND MSG to P{dich}")
        self.hang_doi[dich].put(tin)

    def nhan_tin(self, cho=False):
        try:
            if cho:
                tin = self.hang_doi[self.ma].get(timeout=1.0)
            else:
                tin = self.hang_doi[self.ma].get_nowait()
        except Empty:
            return False

        loai, nguon, dong_ho_gui, vector_gui = tin
        if loai == "DONE":
            self.da_xong.add(nguon)
            return True

        # Detect concurrent causal histories BEFORE merging vectors.
        if dong_thoi(self.vector, vector_gui):
            self.hang_doi_log.put(
                f"[P{self.ma}] CONFLICT DETECTED with P{nguon}: "
                f"{self.vector} || {vector_gui}"
            )

        # Lamport receive: max(local, message_timestamp) + 1.
        self.lamport = max(self.lamport, dong_ho_gui) + 1
        # Vector receive: element-wise maximum, then increment own element.
        self.vector = [max(x, y) for x, y in zip(self.vector, vector_gui)]
        self.vector[self.ma] += 1
        self.ghi_log(f"RECV MSG fr P{nguon}")
        return True

    def run(self):
        # Startup events make the demo easy to follow.
        self.su_kien_noi_bo()
        self.gui_tin((self.ma + 1) % SO_NUT)

        # Each thread randomly performs local, send, or receive actions.
        for _ in range(SO_BUOC):
            kieu = self.ngau_nhien.choice(("LOCAL", "SEND", "RECV"))
            if kieu == "LOCAL":
                self.su_kien_noi_bo()
            elif kieu == "SEND":
                nguoi_nhan = self.ngau_nhien.choice(
                    [i for i in range(SO_NUT) if i != self.ma]
                )
                self.gui_tin(nguoi_nhan)
            else:
                # If there is no message yet, do a local event instead.
                if not self.nhan_tin():
                    self.su_kien_noi_bo()
            time.sleep(0.015)

        # DONE is a control message; it is not an application-clock event.
        # Each sender enqueues DONE after its last application message.
        for i in range(SO_NUT):
            if i != self.ma:
                self.hang_doi[i].put(("DONE", self.ma, None, None))

        # Finish receiving messages from every other thread, without
        # reading another thread's clock or using shared clock state.
        while len(self.da_xong) < SO_NUT - 1:
            self.nhan_tin(cho=True)
        self.hang_doi_log.put(("WORKER_DONE", self.ma))


def main():
    print("=== LAB 03: LOGICAL CLOCK SIMULATOR ===")
    print("Three threads communicate only through thread-safe queues.\n")

    hang_doi = [Queue() for _ in range(SO_NUT)]
    hang_doi_log = Queue()
    cac_nut = [Nut(i, hang_doi, hang_doi_log) for i in range(SO_NUT)]

    for nut in cac_nut:
        nut.start()

    so_nut_xong = 0
    while so_nut_xong < SO_NUT:
        dong = hang_doi_log.get()
        if isinstance(dong, tuple) and dong[0] == "WORKER_DONE":
            so_nut_xong += 1
        else:
            print(dong)

    for nut in cac_nut:
        nut.join()
    print("\nDemo finished. All three workers exited normally.")


if __name__ == "__main__":
    main()
