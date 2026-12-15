"""Satu baris soal perihnya deploy di hari Jumat.

Bounty make.fun "One Line, Real Pain: Deploying on a Friday"
(pool $2.02, sepuluh teratas dibayar). Gate: entry.txt UTF-8,
1-140 karakter, persis satu baris bersih.
Urutan kriteria judge: (1) memang satu baris tentang deploy
kode di hari Jumat, (2) humornya nyata untuk orang yang deploy,
(3) orisinal, bukan lelucon deploy yang sudah basi, (4) langsung
dikenali siapa pun yang pernah push ke production sebelum
akhir pekan, (5) ringkas di dalam batas 140 karakter.
Filter juri lokal menilai lima kandidat dengan kriteria itu
berurutan; baris ini menang 82/100 (fallback heuristik).
Sudutnya kalender: deploy Jumat bukan mengirim kode, melainkan
memesan akhir pekanmu bersama channel insiden.
"""

import os
from pathlib import Path

LINE = 'Deploying on Friday is just scheduling your weekend with the incident channel.'
BEATS = ("Deploying on Friday", "scheduling your weekend", "incident channel.")
STOCK = ("never deploy", "yolo", "good luck", "see you monday")


def check(text):
    assert 1 <= len(text) <= 140, len(text)
    assert text == text.strip() and "  " not in text
    assert not any(c in text for c in "\n\r\t") and all(ord(c) >= 32 for c in text)
    assert [text.index(b) for b in BEATS] == sorted(text.index(b) for b in BEATS)
    assert text.count("Friday") == text.count("weekend") == 1
    assert not any(s in text.lower() for s in STOCK)
    assert text.endswith("incident channel.")


def main():
    check(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    check(back)
    assert back == LINE
    print(back)


if __name__ == "__main__":
    main()
