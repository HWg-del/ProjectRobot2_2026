"""Face sample integrity lab for the MakeCode + K210 classroom demonstration.

A user supplies a cropped image from a recognized frame. No board connection,
automatic recognition, logging, image export or network traffic is required.
"""
from pathlib import Path
import sys
import hashlib
import hmac
import secrets
import tkinter as tk
from tkinter import filedialog
import cv2
import numpy as np
from cryptography.fernet import Fernet, InvalidToken

HERE = Path(__file__).resolve().parent
ROUNDS = 200_000
NAVY, TEAL, LIGHT, MUTED = "#132f42", "#006d66", "#f0f5f6", "#506473"


def read_pixels(path):
    path = Path(path)
    if not path.is_file() or path.stat().st_size > 32 * 1024 * 1024:
        raise ValueError("Choose an image under 32 MB.")
    gray = cv2.imdecode(np.fromfile(str(path), np.uint8), cv2.IMREAD_GRAYSCALE)
    if gray is None or min(gray.shape) < 16:
        raise ValueError("Choose a cropped face image at least 16 pixels across.")
    return cv2.resize(gray, (160, 160), interpolation=cv2.INTER_AREA).tobytes()


def digest(pixels, salt):
    return hashlib.pbkdf2_hmac("sha256", pixels, salt, ROUNDS)


def protect(pixels):
    """Use a fresh salt and an ephemeral key for a single in-memory exercise."""
    if len(pixels) != 160 * 160:
        raise ValueError("Unexpected pixel count.")
    salt = secrets.token_bytes(16)
    reference = digest(pixels, salt)
    cipher = Fernet(Fernet.generate_key())
    token = cipher.encrypt(pixels)
    return salt, reference, cipher, token


def verify(record):
    salt, reference, cipher, token = record
    recovered = cipher.decrypt(token)
    valid = hmac.compare_digest(reference, digest(recovered, salt))
    modified = bytearray(recovered)
    modified[80 * 160 + 80] ^= 1
    second = digest(modified, salt)
    changed = not hmac.compare_digest(reference, second)
    return valid, changed, second


class Demo:
    def __init__(self, root):
        self.root = root
        self.record = None
        root.title("Face Data Protection  |  ProjectRobot2")
        root.configure(bg=LIGHT)
        root.resizable(False, False)
        root.option_add("*Font", "{Segoe UI} 11")
        top = tk.Frame(root, bg=NAVY, padx=28, pady=17)
        top.pack(fill="x")
        def label(parent, text, size=11, color=NAVY, bold=False, mono=False):
            w = tk.Label(parent, text=text, fg=color, bg=parent["bg"], anchor="w",
                         font=("Consolas" if mono else "Segoe UI", size, "bold" if bold else "normal"),
                         padx=0, pady=2, justify="left")
            w.pack(anchor="w", fill="x")
            return w
        label(top, "PROJECT ROBOT 2     /     PYTHON LAB", 10, "#8fe2da", True)
        label(top, "Face data protection", 22, "white", True)
        label(top, "Use a cropped image from a recognized frame. The sample stays on this computer.", 11, "#e0edf4")
        panel = tk.Frame(root, bg=LIGHT, padx=28, pady=14)
        panel.pack(fill="both", expand=True)
        controls = tk.Frame(panel, bg=LIGHT)
        controls.pack(fill="x", pady=(0, 10))
        def button(text, callback, primary=False):
            b = tk.Button(controls, text=text, command=callback, relief="flat", cursor="hand2",
                          padx=14, pady=7, font=("Segoe UI", 11, "bold"), borderwidth=0,
                          bg=TEAL if primary else "#dce9ec", fg="white" if primary else NAVY)
            b.pack(side="left", padx=(0, 10))
            return b
        button("1   Open face crop", self.open_file, True)
        self.check = button("2   Verify integrity", self.test, True)
        button("Try sample", lambda: self.load(HERE / "sample.png", True))
        button("Clear", self.clear)
        self.origin = label(panel, "", 11, TEAL, True)
        self.status = label(panel, "", 10, MUTED)
        results = tk.Frame(panel, bg="white", padx=18, pady=11)
        results.pack(fill="x", pady=(10, 9))
        label(results, "PBKDF2-HMAC-SHA256    /    200,000 iterations", 11, TEAL, True)
        self.salt = label(results, "", 10, MUTED, mono=True)
        label(results, "Original digest", 10, MUTED)
        self.first = label(results, "", 12, NAVY, True, True)
        label(results, "Digest after changing one pixel with the same salt", 10, MUTED)
        self.second = label(results, "", 12, NAVY, True, True)
        self.ok = label(panel, "", 12, NAVY, True)
        self.bad = label(panel, "", 12, NAVY, True)
        label(panel, "Fernet encryption uses a temporary key in memory. No image or key is written by this app.", 10, MUTED)
        label(panel, "The K210 keeps its own data. This independent check covers only the selected image.", 10, MUTED)
        self.clear()
        root.update_idletasks()
        root.geometry(str(max(810,root.winfo_reqwidth()))+"x"+str(root.winfo_reqheight()))

    def clear(self):
        self.record = None
        self.check.configure(state="disabled")
        self.origin.configure(text="Select a face crop with permission or try the built-in drawing.")
        self.status.configure(text="The window hides the image and file name during recording.")
        self.salt.configure(text="Random salt    —")
        self.first.configure(text="—")
        self.second.configure(text="—")
        self.ok.configure(text="Original sample     /     Waiting", fg=MUTED)
        self.bad.configure(text="One-pixel edit        /     Waiting", fg=MUTED)

    def open_file(self):
        path = filedialog.askopenfilename(parent=self.root, title="Select a cropped face image",
                    filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp *.webp")])
        if path:
            self.load(Path(path),False)

    def load(self, path, sample=False):
        self.clear()
        try:
            record = protect(read_pixels(path))
        except (ValueError, OSError, cv2.error) as err:
            self.status.configure(text=str(err) if isinstance(err,ValueError) else "Cannot read this file. Try a PNG or JPEG.")
            return
        self.record = record
        self.origin.configure(text=("Practice drawing" if sample or path.resolve()==(HERE/"sample.png").resolve()
                                    else "User-selected image") + "     /     160 x 160 grayscale pixels")
        self.salt.configure(text="Random salt    "+record[0].hex())
        self.first.configure(text=record[1].hex())
        self.status.configure(text="Encrypted in memory. Click Verify integrity to decrypt and test a one-pixel edit.")
        self.check.configure(state="normal")

    def test(self):
        if not self.record:
            return
        try:
            valid, changed, second = verify(self.record)
        except InvalidToken:
            self.status.configure(text="Encrypted sample failed authentication. Load the image again.")
            return
        self.second.configure(text=second.hex())
        self.status.configure(text="Both checks use the original salt. Only the test copy has one altered pixel.")
        self.ok.configure(text="Original sample     /     "+("MATCH" if valid else "MISMATCH"), fg=TEAL if valid else "#9e3319")
        self.bad.configure(text="One-pixel edit        /     "+("CHANGE DETECTED" if changed else "MATCH"), fg="#a0421f")


if __name__ == "__main__":
    window = tk.Tk()
    app = Demo(window)
    if "--self-test" in sys.argv:
        window.withdraw()
        app.load(HERE / "sample.png", True)
        app.test()
        assert app.ok["text"].endswith("/     MATCH") and app.bad["text"].endswith("CHANGE DETECTED")
        assert app.first["text"] != app.second["text"]
        salt, ref, cipher, token = app.record
        original = read_pixels(HERE / "sample.png")
        assert cipher.decrypt(token) == original
        assert salt != protect(original)[0]
        try:
            cipher.decrypt(token[:30]+b"!"+token[31:])
        except InvalidToken:
            pass
        else:
            raise AssertionError("Tampered ciphertext accepted")
        print("Checks passed: PNG decoding, encryption, restoration, original match, changed pixel, tamper rejection, fresh salt.")
        print(app.ok["text"], app.bad["text"])
        app.clear()
        assert app.record is None
        window.destroy()
    else:
        window.mainloop()
