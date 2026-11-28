#!/usr/bin/env python3
"""Tuliskan satu kata jawaban untuk bounty "One Word From Your Ex".

Program ini sangat kecil dengan sengaja: ia menyimpan kata jawaban,
memeriksa panjangnya, lalu menulisnya ke berkas entry.txt tanpa
newline di akhir. Setelah menulis, isi berkas dibaca kembali dan
dibandingkan byte demi byte dengan kata aslinya — kalau tidak sama
persis, program keluar dengan kesalahan.

Tidak ada dependensi di luar pustaka standar Python, jadi program
ini jalan di python3 mana pun tanpa instalasi tambahan.

Kata jawaban: Openingact
"""

import os
import stat
import sys

# Kata jawaban untuk bounty ini.
ANSWER = "Openingact"

# Aturan panjang dari bounty: satu kata, 1 sampai 24 karakter.
MIN_CHARS = 1
MAX_CHARS = 24

# Nama berkas keluaran di dalam folder output.
OUTPUT_NAME = "entry.txt"


def pick_output_folder() -> str:
    """Tentukan folder output dari env, atau /output bila tidak diset."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return folder


def guard_word(word: str) -> str:
    """Tolak kata yang kosong, hanya spasi, atau di luar 1-24 karakter."""
    if not isinstance(word, str):
        raise TypeError("kata jawaban harus berupa teks")
    if word != word.strip():
        raise ValueError("kata jawaban tidak boleh diawali/diakhiri spasi")
    if not word.strip():
        raise ValueError("kata jawaban tidak boleh kosong atau hanya spasi")
    if not (MIN_CHARS <= len(word) <= MAX_CHARS):
        raise ValueError(
            "panjang kata harus %d-%d karakter, dapat %d"
            % (MIN_CHARS, MAX_CHARS, len(word))
        )
    return word


def write_entry(folder: str, word: str) -> str:
    """Tulis kata ke entry.txt sebagai UTF-8 tanpa newline di akhir."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUTPUT_NAME)
    with open(target, "wb") as handle:
        handle.write(word.encode("utf-8"))
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return target


def confirm_written(target: str, word: str) -> None:
    """Baca kembali berkas dan pastikan isinya sama persis dengan kata."""
    with open(target, "rb") as handle:
        payload = handle.read()
    if payload != word.encode("utf-8"):
        raise RuntimeError(
            "isi entry.txt tidak sama dengan kata jawaban "
            "(%r dibanding %r)" % (payload, word.encode("utf-8"))
        )


def main() -> int:
    try:
        word = guard_word(ANSWER)
        folder = pick_output_folder()
        target = write_entry(folder, word)
        confirm_written(target, word)
    except (OSError, TypeError, ValueError, RuntimeError) as problem:
        print("gagal: %s" % problem, file=sys.stderr)
        return 1
    print("entry.txt ditulis: %r (%d byte)" % (word, len(word.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
