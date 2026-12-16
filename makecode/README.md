# MakeCode face recognition project

Import `microbit-face-rec.hex` into the micro:bit MakeCode editor to open the saved program. The current block layout and TypeScript source are included alongside it. The exported program and the local source have the same TypeScript logic. The block positions can differ.

With the K210 in face recognition mode, `face_reg()` supplies a numeric result. The micro:bit displays nonnegative results. ID 0 uses Power Up, ID 1 uses Jump Up and ID 2 uses Jump Down. The music loop clears the screen after playback. A negative result selects no melody. The last displayed digit may remain visible briefly.

The extension is [Yahboom K210 Module v1.0.1](https://github.com/YahboomTechnology/K210-Module/tree/v1.0.1). See the [vendor's enrollment guide](https://www.yahboom.net/study/Tinybit-Pro/7724/).
