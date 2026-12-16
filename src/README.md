# Python programs

| Program | Runtime | Purpose |
| --- | --- | --- |
| `main.py` | micro:bit MicroPython | Show 1, 2 and 3, one second per digit, as a standalone display test. |
| `k210_face_display.py` | micro:bit MicroPython | Read face results produced by the K210 and display recognized IDs 0 to 2. This supplementary receiver has only been checked with simulated serial input. |
| `face_protection.py` | Desktop Python with Tk | Check the integrity of a consented face crop. The built-in drawing supports rehearsals. |

The two board scripts are alternative programs. Loading either replaces the active board program. Keep the MakeCode export for the live demonstration with sound. The receiver expects the serial format from [Yahboom v1.0.1](https://github.com/YahboomTechnology/K210-Module/blob/v1.0.1/main.ts). The K210 performs the face match.

## Image integrity exercise

From the repository root on Windows, run the following in a terminal with Python 3.10 or later.

```bat
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r src\requirements.txt
src\Run_Demo.cmd
```

Use **Try sample** for a drawing. To check a real image, select **Open face crop** and choose a private image cropped from a recognized frame with permission. Click **Verify integrity**. Decryption restores the original sample, and changing one pixel changes the salted PBKDF2-HMAC-SHA256 digest. Both comparisons use the same salt. **Clear** releases the sample in the app. The app does not edit or protect the source photo or K210 enrollment database. Keep private images and passwords outside Git.
