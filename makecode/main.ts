k210_models.initialization()
music.setBuiltInSpeakerEnabled(true)
let face = -2
basic.clearScreen()
basic.forever(function () {
    if (face == 0) {
        music._playDefaultBackground(music.builtInPlayableMelody(Melodies.PowerUp), music.PlaybackMode.UntilDone)
        basic.clearScreen()
    }
    if (face == 1) {
        music._playDefaultBackground(music.builtInPlayableMelody(Melodies.JumpUp), music.PlaybackMode.UntilDone)
        basic.clearScreen()
    }
    if (face == 2) {
        music._playDefaultBackground(music.builtInPlayableMelody(Melodies.JumpDown), music.PlaybackMode.UntilDone)
        basic.clearScreen()
    }
})
basic.forever(function () {
    face = k210_models.face_reg()
    if (face >= 0) {
        basic.showNumber(face)
    }
})
