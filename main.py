basic.show_number(0)
music.ring_tone(262)
music.rest(music.beat(BeatFraction.WHOLE))
music.ring_tone(262)
music.rest(music.beat(BeatFraction.WHOLE))
music.ring_tone(392)
music.rest(music.beat(BeatFraction.WHOLE))
music.ring_tone(392)
music.rest(music.beat(BeatFraction.WHOLE))
music.ring_tone(440)
music.rest(music.beat(BeatFraction.WHOLE))
music.ring_tone(440)
music.rest(music.beat(BeatFraction.WHOLE))
music.ring_tone(392)
music.rest(music.beat(BeatFraction.DOUBLE))

def on_forever():
    pass
basic.forever(on_forever)
