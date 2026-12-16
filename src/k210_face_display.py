"""Optional MicroPython receiver for a micro:bit V2 connected to a K210.
The K210 performs recognition. This script parses the result and drives LEDs.
Protocol reference: YahboomTechnology/K210-Module v1.0.1, face_reg().
This alternative does not run at the same time as the MakeCode program.
"""
from microbit import display, pin1, pin2, running_time, sleep, uart


def parse_result(packet):
    if packet.startswith(b"$08Y"):
        digits = packet[4:6]
        if digits in (b"00", b"01", b"02", b"0", b"1", b"2"):
            return int(digits)
    return None


def run():
    uart.init(baudrate=115200, tx=pin1, rx=pin2)
    display.clear()
    buf = b""
    last = None
    while True:
        if uart.any():
            for value in uart.read() or b"":
                if value == 36:
                    buf = b"$"
                elif value == 35:
                    face = parse_result(buf)
                    buf = b""
                    if face is None:
                        display.clear()
                        last = None
                    else:
                        display.show(str(face))
                        last = running_time()
                elif buf and len(buf) < 48:
                    buf += bytes([value])
                else:
                    buf = b""
        if last is not None and running_time() - last > 2000:
            display.clear()
            last = None
        sleep(10)


if __name__ == "__main__":
    run()
