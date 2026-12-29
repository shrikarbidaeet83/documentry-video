# Style study and rules

Studied 28 Dec 2026 from real frames (contact sheets), captions, scene-cut times and loudness readings.
**Limit:** I cannot listen to audio the way you do. Loudness and pauses below are measured. Words like "tense" about the music are not claimed. Frame times are accurate to about 1.5 s unless a tenth is given.

## Reference 1: The Infographics Show, "The AI bubble is about to pop" (first 3:00)

| What | What it does | Where |
|---|---|---|
| Hook, first 15 s | One absurd fact ("billions on machines they can't plug in"), then the promise, then the turn: "But they forgot one thing". No greeting | 0:00, 0:04, 0:08 |
| Hook ends on an image, not a summary | "Multi-billion dollar graveyard", drawn as a data centre with a gravestone | 0:17–0:22 |
| Average shot | About 5 s, counted from frames. Very few hard cuts; most joins are drawn shapes | whole section |
| How flat art moves | Layers slide at different speeds; one slow camera pull starts tight on a face and ends on a full scene | stage pull-back 0:05–0:12 |
| Text | Short labels only: place, number, name. White cards, black type. Full-screen text appears only for the turning-point line | 0:22, 1:14–1:22, 1:27–1:31, 2:22 |
| Transitions | Liquid strokes and radial bursts that grow out of the picture | 0:04, 0:49, 1:52, 2:03 |
| Music and silence | Voice and music stay within about 3 dB for three minutes. Only one pause over 0.25 s, at 0:04 | measured |
| Topic to topic | Last line of a section opens the next: "America is caught in the crossfire" → Zuckerberg | 2:22 → 2:24 |

## Reference 2: aidoesitall Short, "watch this edit build itself" (0:46)

| What | What it does | Where |
|---|---|---|
| Hook | A fast flash of the whole piece, then the first line: "You have 1 second" | 0:00–0:05 |
| Average shot | About 1.6 s (29 detected changes in 46 s) | whole |
| Stills | Black-and-white cut-out person on flat red, white, blue or black | 0:08–0:20 |
| Text | One huge condensed word per spoken word, a small italic word beside it. Words sit behind the head | "STOP" 0:13 |
| Broken pattern | The sentence stops mid-word, screen goes black, **0.83 s of near silence**, two eyes open: "See, you're still here" | 0:19.6–0:20.4 |
| Topic to topic | Each line is an instruction the picture performs at that moment | "Then move" 0:25 |

## Reference 3: kaye.creatives, "Insane Motion Graphics" (intro)

| What | What it does | Where |
|---|---|---|
| Hook | 9 s of torn-paper collage before any speech, then a "What if" question | 0:00–0:09, 0:09 |
| Average shot | Collage changes scene about every 1.5 s; the talking part holds 2–4 s | 0:00–0:09, after 0:09 |
| Stills | Cut-out objects with paper edges, tiny shakes at a low frame rate | 0:00–0:08 |
| Transitions | Match move: into a camera lens → endless tunnel → out onto a laptop | 0:02–0:04 |
| Text | Orange italic serif headline plus one small white line, placed beside the person, never on the face | 0:09 onward |
| Versus card | Two colour worlds split by a diagonal | about 0:19–0:27 |
| Music and silence | Loudest at 0:06–0:10 (about 3 dB up), then drops under the voice | measured |

## Your earlier videos
- **YMG rideshare reel** (I watched its frames): moving camera through 3D cards, extreme zoom-ins, blur on fast moves, numbers that count up.
- **Azroo**: the file is not on the PC. I used the frame notes in Reelsmith's docs: lines that draw themselves and branch, dots gathering into a ring that becomes a logo, a timeline whose active point travels.

## 10 rules for our video
1. **Start on the clash.** First words are a month, not a hello. One question opens at 0:20 and closes only in the last minute.
2. **One new idea per shot.** Usually 2–5 s. DAN DA DAN runs at about 1–1.5 s. Frieren holds 6–9 s.
3. **Every still becomes a set.** Character cut out, background rebuilt behind, one light or particle layer, one camera move with a purpose.
4. **A line carries us between chapters.** One hand-drawn line travels the 2027 calendar: it becomes a rope, a sword edge, a pull-cord, a scribble, a blank, then a horizon.
5. **Clean or match cut by default.** One special transition per chapter change, a different one each time.
6. **Words on screen: one to four.** Names, numbers and dates only. Beside or behind a character, never across a face.
7. **Each anime owns its look.** Table below. No shared template.
8. **The date is a payoff.** It comes after we care. One exception, Chainsaw Man, where the window comes first on purpose.
9. **Silence is a tool, used seven times in 11 minutes.** Before: "Why would you do that?", the seventh sword, Denji's heart, "October", and Himmel. After: Frieren's question, and the final answer. Everywhere else the talk keeps moving.
10. **The voice is never flat.** Pitch, speed and pause change line by line, as marked in script.md.

## Visual worlds

| Chapter | Colour | Type | Motion | Sound |
|---|---|---|---|---|
| Calendar motif | Off-white paper, ink line, one red dot | Clean grotesque | Line draws, dot travels | Pencil, soft tick |
| THE ONE PIECE | Sea blue, sun yellow, old paper | Woodcut poster | Rolling, like a deck | Waves, rope, wood |
| Kagurabachi | Black, white, one goldfish red | Thin, wide spacing | Dead still, then one slash | Water drop, steel |
| Chainsaw Man | Dirty orange, concrete, blood red | Heavy, badly printed | Handheld, target markers | Idling engine |
| DAN DA DAN | Acid green, magenta | Mixed, crooked | Fast cuts, collage | Drums, radio noise |
| No date yet | Empty calendar grey | Typewriter | Pages tear off | Clock |
| October | One accent each: copper, mint, violet, gold | Changes per show | Camera moves down one long wall | Builds, then drops out |
| Frieren | Pale gold, dusk blue | Small serif | Almost still, drifting petals | Wind, one piano note |

## What Reelsmith really has (read from its code)
- **Library:** 76 transitions, 116 effects, colour looks, 13 layered scenes, 26 kinetic text presets, 3D text paths, keyframes, masks, auto-duck, beat sync, photo cut-out.
- **We will use:** `tr.ink`, `tr.smooth-zoom`, `tr.glass-cut`, `tr.paper-tear`, `tr.gallery-flight`, `tr.eclipse`; `fx.speed-lines`, `fx.impact-frame`, `fx.chalk-scribble`, `fx.sketch`, `fx.god-rays`, `fx.petal-swirl`, `fx.film-grain`; scenes `memory-wall`, `collage`, `hit-cuts`, `quiet-line`, `curved-screen`.

**Missing, and my way round it**

| Missing | Way round |
|---|---|
| Sound effects: none ship with the app | I make simple ones, or use licensed ones you approve |
| Narrator has one speed per video and fixed gaps (0.28 s after every sentence). No pitch control. That is the flat sound you want to avoid | I build the voice line by line outside the narrator tool and import it |
| Travelling calendar line and route maps | I write them as code scenes; the app supports these |
| Rebuilt background behind a cut-out | I prepare the layers before import |
| Open project is vertical 9:16 | A new 16:9 project is needed; the app will ask you to confirm |
