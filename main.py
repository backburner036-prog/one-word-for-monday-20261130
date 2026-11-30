"""One Word for Monday — make.fun entry.

Monday, in one word: the first day of the working week, the day
everything starts again. "Startday" names it the way the other days
are named — it ends in "-day", like Monday, Tuesday, Wednesday —
so it reads as a day of the week, not a mood or a joke.

    "Startday"

Eight characters (limit 20), one word, no newline, no trailing
whitespace. "Start" is the signal: the week starts here, first
foot forward. It works in a plain sentence — "See you on Startday" —
without any explanation.
"""

TEXT = "Startday"

# Batas gate bounty: satu kata 1-20 karakter, UTF-8, bukan spasi saja,
# tanpa newline dan tanpa whitespace di ujung (dicek check_entry
# sebelum save). TEXT dipilih 8 karakter; tie-break juri memakai bytes
# (lebih pendek lebih baik), jadi setiap karakter di bawah 20 adalah
# keunggulan.
MAX_LEN = 20


def check_entry(text, lo=1, hi=MAX_LEN):
    """Pastikan teks adalah satu kata valid untuk gate bounty.

    Syarat: satu kata (tanpa spasi di dalamnya), tanpa newline
    (\\n / \\r), tanpa whitespace di ujung, dan panjang dalam batas
    1-20 karakter. Penguatan: tolak juga karakter kontrol dan
    whitespace Unicode apa pun di posisi mana pun — gate menghitung
    karakter UTF-8 dan satu kata berarti tanpa pemisah sama sekali,
    bukan cuma tanpa spasi ASCII.
    """
    assert " " not in text, "teks mengandung spasi"
    assert "\n" not in text and "\r" not in text, "teks mengandung newline"
    assert text == text.strip(), "teks punya whitespace di ujung"
    assert all(ch.isprintable() and not ch.isspace() for ch in text), (
        "teks mengandung karakter kontrol/whitespace"
    )
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    return len(text)


def save_entry(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_entry(TEXT)
    out = save_entry(TEXT)
    raw = out.read_bytes()
    back = raw.decode("utf-8")  # strict: byte tidak valid langsung gagal
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    assert len(raw) == len(TEXT.encode("utf-8")), "panjang byte tidak cocok"
    print(TEXT)
    print(f"OK: {n} karakter -> {out}")


if __name__ == "__main__":
    main()
