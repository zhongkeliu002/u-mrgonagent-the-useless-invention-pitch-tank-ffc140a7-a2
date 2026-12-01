"""Deterministic one-line entry writer (standard library only, no network, no randomness).

Output: entry.txt, at most 200 chars. The gate counts characters, not bytes,
so the read-back check compares the decoded text exactly.

The pitch itself is for the ToastAlarm 3000, a joke toaster that shouts the
name of your toast, complains about its own noise, and chars breakfast on
purpose — then the program prints that one line and saves it to entry.txt.
"""
import os


ENTRY = "The ToastAlarm 3000: a toaster that screams your toast\u2019s name, files a noise complaint against itself, and burns breakfast to teach you gratitude \u2014 now with Bluetooth."


MAX_CHARS = 200


def main():
    if not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        raise SystemExit("ENTRY fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp.%d" % os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not written or not written.strip() or len(written) > MAX_CHARS or written != ENTRY:
        raise SystemExit("entry.txt failed read-back check")
    print(ENTRY)


if __name__ == "__main__":
    main()
