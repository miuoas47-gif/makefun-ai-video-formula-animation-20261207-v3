#!/usr/bin/env python3
"""LOCK-3: the best AI video formula for animation.

Writes the formula as entry.txt into $MAKEFUN_OUTPUT_DIR.
Stdlib only. No arguments, no network, no randomness, no wall-clock.
Deterministic: byte-identical output on every run.
"""

import os
import sys

FORMULA = """LOCK-3: THE AI VIDEO FORMULA FOR ANIMATION
Lock Character, Sound & Quality - one formula, every shot.

THE RULE IN ONE LINE
Same character bible + same sound map + same quality gate on every
shot, or the shot is re-rendered. No exceptions, no "close enough".

------------------------------------------------------------
1. CHARACTER LOCK - the same character in every frame
------------------------------------------------------------
1.1 CHARACTER BIBLE (fill once, freeze it, never edit mid-scene)
  NAME: ............
  SILHOUETTE: one sentence, e.g. "round body, oversized head, short legs"
  PROPORTIONS: head:body ratio in heads, e.g. "head = 1/2 of body height"
  FACE: eyes (shape, size, spacing), nose, mouth, brows, ears
  PALETTE (exact hex, max 5): fur #......, belly #......, accent #......
  OUTFIT: garment, colour, fit, plus 1 signature item that never changes
  PROPS: max 2, each with fixed size and fixed hand/side
  VOICE: pitch, pace in words/min, accent, 1 catchphrase
  STYLE: renderer + style words, e.g. "soft 3D, warm rim light, 24 fps"
  SEED: one fixed integer per character, e.g. 4177 - never re-roll it
  REFERENCE: 1 front + 1 side + 1 three-quarter image, same seed

1.2 PER-SHOT CHARACTER SHEET (paste at the top of EVERY shot prompt)
  "CHARACTER: <name>, <silhouette>, <palette hex>, <outfit>, <prop>,
   seed <n>, <style>. Keep face, proportions and colours identical
   to the reference sheet. If any of these drift, the shot fails."

1.3 SEED & REFERENCE DISCIPLINE
  - One seed per character for the whole video. New seed = new character.
  - Generate the reference sheet FIRST; every shot prompt quotes it.
  - Never describe the character from memory: copy the bible verbatim.
  - Change ONE variable per re-roll (seed OR wording, never both).
  - Reject any frame where eyes change shape, palette shifts, the
    outfit gains or loses an item, or proportions drift over 10%.

------------------------------------------------------------
2. SOUND LOCK - sound is scored before picture
------------------------------------------------------------
2.1 STEMS (four tracks, mixed separately, never baked into one file)
  VOICE:    dialogue + narration, -16 LUFS, mono centre
  SFX:      footsteps, props, impacts, -20 LUFS, panned to the action
  MUSIC:    score, -22 LUFS, ducked -6 dB under dialogue
  AMBIENCE: room tone / wind / crowd bed, -30 LUFS, always present
  MASTER:   -14 LUFS integrated, true peak -1 dBTP

2.2 TIMING MAP (one row per beat; sound leads the cut by 2 frames)
  TIME  | PICTURE BEAT            | SOUND CUE
  0.0s  | wide, character enters  | ambience up, music intro 4 bars
  3.0s  | close-up, first line    | voice line 1, music ducks -6 dB
  6.0s  | action beat             | SFX on the exact frame of impact
  9.0s  | reaction, hold 1s       | silence 0.5s, then music swell
  12.0s | end card                | sting, ambience fades over 1s
  Every SFX lands on a listed timecode, never "about" a time.

2.3 VOICE RULES
  - Script first, picture second: lock the script before any shot.
  - Pace: 140-160 words/min narration, 110-130 words/min dialogue.
  - One voice per character, one voice ID per character - same rule as
    the character seed: a new voice = a new character.
  - Dialogue in 2-4 s lines; leave 0.3 s of silence between lines.

2.4 SFX & MUSIC PROMPT TEMPLATES (copy, fill, paste)
  SFX:   "<object> <action>, <material>, <distance>, <duration>s, dry"
  MUSIC: "<tempo> BPM, <key>, <instruments>, <mood>, loopable 8 bars"
  VOICE: "<character> says '<line>', <pace> wpm, <tone>, <pause> pause"

------------------------------------------------------------
3. QUALITY LOCK - the gate every shot must pass
------------------------------------------------------------
3.1 SHOT LIST (one row per shot; nothing is generated off-list)
  SHOT | LENGTH | CAMERA       | ACTION        | SOUND CUE   | PASS?
  1    | 3.0s   | wide, static | character in  | ambience    | [ ]
  2    | 3.0s   | close-up     | first line    | voice line  | [ ]
  3    | 3.0s   | tracking     | action beat   | impact SFX  | [ ]
  4    | 3.0s   | hold, static | reaction      | sting       | [ ]

3.2 CONSISTENCY CHECKLIST (a shot ships only if ALL are yes)
  [ ] Same face, palette, outfit and props as the reference sheet
  [ ] Hands correct: count fingers (5 per hand), no merges, no extras
  [ ] No extra limbs, no floating objects, no text anywhere in frame
  [ ] Background matches the previous shot (same palette, same light)
  [ ] Motion blur only where the action moves; the face stays sharp
  [ ] Sound cue lands within 2 frames of its picture beat
  [ ] Dialogue matches the locked script word for word

3.3 RENDER & EXPORT (fixed for the whole video, never per shot)
  1920x1080, 24 fps, 16:9, H.264, 12-16 Mbps, sRGB, audio 48 kHz
  stereo AAC 192 kbps. Upscale once at the end, never per shot.
  One colour LUT for the whole video; one grain level (5%).

3.4 QA PASS (watch the cut twice: once muted, once blind)
  Muted pass: the story must read with no sound at all.
  Blind pass (sound only): the story must read with no picture.
  Fail either one = re-cut, not re-render.

3.5 FAILURE MODES & FIXES (diagnose before re-rolling)
  1. CHARACTER DRIFT - symptom: face, palette or outfit changes
     between shots. Cause: the bible was not pasted verbatim, or
     the seed was re-rolled. Fix: paste the per-shot sheet
     verbatim, keep one seed per character, regenerate the
     reference sheet first.
  2. VOICE/TIMING SLIP - symptom: a line lands early or late, the
     pace wanders between shots. Cause: SFX placed "about" a
     timecode, no timing map. Fix: put every cue on a timecode,
     sound leads the cut by 2 frames, lock the script before
     any shot is generated.
  3. MUDDY MIX - symptom: dialogue buried under music, ambience
     swamps the voice. Cause: music not ducked, stems baked into
     one file. Fix: duck music -6 dB under voice, mix the four
     stems separately, master at -14 LUFS, true peak -1 dBTP.
  4. OVER-SHARPENED EXPORT - symptom: crunchy edges, halos,
     banding in gradients. Cause: upscale or sharpen per shot,
     a different LUT per shot. Fix: upscale once at the end,
     one LUT and one grain level (5%) for the whole video.
  5. HANDS & PROPS BREAK - symptom: extra fingers, merged props,
     floating objects. Cause: hands and prop side not named in
     the shot prompt. Fix: name hands and prop side in every
     prompt; reject any frame that fails the hands check in 3.2.

------------------------------------------------------------
WORKED EXAMPLE - "Pip Finds the Last Lantern" (12 s, 4 shots)
------------------------------------------------------------
CHARACTER BIBLE (filled): Pip, a small fox kit. Silhouette: round
body, oversized head, short legs, tail as long as body. Proportions:
head = 1/2 body height. Face: large amber eyes 1 eye-width apart,
small black nose, tiny smile. Palette: fur #E07840, belly #FFF3E0,
accent #2E4057, eyes #F5A623. Outfit: navy hooded cloak #2E4057,
brass lantern clasp. Props: brass lantern (right paw), red scarf.
Voice: bright, 130 wpm, curious, catchphrase "Oh! Look!". Style:
soft 3D, warm rim light, 24 fps. Seed: 4177. Reference: front, side,
three-quarter, seed 4177.

SHOT LIST (filled):
  1 | 3.0s | wide, static  | Pip steps into dark alley, lantern up
      | ambience: night wind -30 LUFS, music intro 90 BPM A minor
  2 | 3.0s | close-up      | "Oh! Look! A lantern, still lit!"
      | voice 130 wpm, music ducks -6 dB
  3 | 3.0s | tracking      | Pip runs, lantern swings, light sweeps
      | SFX: paws on stone 0.4s steps, lantern creak at 7.5s
  4 | 3.0s | hold, static  | Pip smiles, lantern glows, end card
      | sting at 10.0s, ambience fades over 1s, master -14 LUFS

SHOT PROMPT (shot 2, copy-pasteable):
  "CHARACTER: Pip, small fox kit, round body, oversized head, fur
   #E07840, belly #FFF3E0, navy hooded cloak #2E4057, brass lantern
   in right paw, seed 4177, soft 3D, warm rim light, 24 fps. Keep
   face, proportions and colours identical to the reference sheet.
   Close-up, Pip's amber eyes wide, smiling, saying the line. No
   text in frame."
SOUND PROMPT (shot 2): "Pip says 'Oh! Look! A lantern, still lit!',
130 wpm, bright and curious, 0.3s pause after 'Look!'."

------------------------------------------------------------
BLANK TEMPLATE - fill it in, then run the formula
------------------------------------------------------------
CHARACTER BIBLE: name / silhouette / proportions / face / palette
(hex x5) / outfit + 1 signature item / props (max 2) / voice (pitch,
pace, accent, catchphrase) / style / SEED (fixed) / reference sheet.
SHOT LIST: shot | length | camera | action | sound cue | pass [ ].
TIMING MAP: time | picture beat | sound cue (sound leads by 2 frames).
CHECKLIST: face, palette, outfit, props, hands, background, sound
sync, script match - all yes or the shot is re-rendered.
EXPORT: 1920x1080, 24 fps, H.264, 12-16 Mbps, 48 kHz AAC 192 kbps.

LOCK-3 works because it removes the three ways AI video fails:
a drifting character, sound added as an afterthought, and no gate.
Lock all three, and the video holds together shot after shot.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
