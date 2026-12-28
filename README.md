<details>
<summary><picture><source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line1-night-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line1-still.webp"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line1-night.webp"><img src="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line1.webp" width="89%" align="middle" alt="Sebastian Suarez-Solis. Which finger do you lift?"></picture></summary>

<p align="center"><a name="finger"></a><br><br><sub>A   B   <i>A</i></sub></p>

*Which finger do you lift?*

I play A, then B, then A again. My hands are where B left them. I still remember how I played A.

I wanted to know if [ContinuoNet](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/pretrain/round167/README.md) could do both. I kept the hand at the end of B fixed and withheld the record of which upper notes it had played in A and when. In [32 of 60 trials](#user-content-type) the second A changed.

To isolate the effect of a single note, I required the hands to agree right up to the instant the new note sounded. [Nothing passed.](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/pretrain/round167/MEMORY.md) I looked a little earlier. In [two takes](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/pretrain/round167/sound.json), the first difference was which finger lifted, a tenth of a second before the strike.

[What else can you play with one key?](#user-content-lamp)

</details>

<details>
<summary><picture><source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line2-night-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line2-still.webp"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line2-night.webp"><img src="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line2.webp" width="89%" align="middle" alt="Sebastian Suarez-Solis. What does a light let you do?"></picture></summary>

<p align="center"><a name="lamp"></a><br><br><sub>■   ◆   ●</sub></p>

*What does a light let you do?*

I sketched [three ways](https://cbassuarez.com/portfolio/nus) to see what a coding agent is doing when its terminal is tucked away. In [nus](https://github.com/cbassuarez/nus), a pulsing **■** means the agent is working. A solid **◆** means it needs you. **●** means it’s finished.

Say Claude Code asks to run `cargo test`. You can answer from the sidebar. Your [answer is a keystroke](https://github.com/cbassuarez/nus/blob/3566ee53c6ea4059da47ebfa05848db785a90bbe/spikes/composite/src/agent.rs#L404-L446) sent to the waiting terminal.

In [*CONSTRUCTIONS*](https://cbassuarez.com/chu), four performers played six light sculptures from their phones. They read a score of *on* and *off*. The light that told them the switch had worked was also the piece.

[What happens when everyone leaves?](#user-content-room)

</details>

<details>
<summary><picture><source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line3-night-still.webp"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line3-still.webp"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line3-night.webp"><img src="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/line3.webp" width="89%" align="middle" alt="Sebastian Suarez-Solis. How do you tell an empty room from a broken sensor?"></picture></summary>

<p align="center"><a name="room"></a><br><br><sub>12 s   0.12 s   8 s</sub></p>

*How do you tell an empty room from a broken sensor?*

In [*THE TUB*](https://github.com/cbassuarez/the-tub-harness), a sound installation I co-created, the room calls out when nobody’s playing. The [Swift controller](https://github.com/cbassuarez/the-tub-harness/blob/3d027a661079fd1226662cb4f0cd00d7d45056f0/TheTubHarness/TheTubHarness/SirenSongCoordinator.swift#L103-L162) waits for all three pedestals to report idle for twelve seconds. If one goes silent for more than 1.2 seconds, [the count starts over](https://github.com/cbassuarez/the-tub-harness/blob/3d027a661079fd1226662cb4f0cd00d7d45056f0/TheTubHarness/TheTubHarnessTests/SirenSongCoordinatorTests.swift#L176-L219).

Press a button. The call dies away in [120 milliseconds](https://github.com/cbassuarez/the-tub-harness/blob/3d027a661079fd1226662cb4f0cd00d7d45056f0/TheTubHarness/TheTubHarness/SirenSongCoordinator.swift#L12-L23). The live sound takes eight seconds to swell back in.

[What happens when you lift your finger?](#user-content-finger)

</details>

<sub><i>Each letter is <a href="#user-content-type">one trial</a>. Open a name. Leave it open.</i></sub>

I’m a software engineer and composer. I study [second-order cybernetics](https://cbassuarez.com/papers/concerning-human-understanding.pdf) through the instruments I build.

I built [nus](#user-content-lamp), a terminal, browser and editor in Rust, and trained [ContinuoNet](https://huggingface.co/cbassuarez/ContinuoNet) to improvise at the keyboard.

[<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/continuonet/318791b391dee5082589669aadf6634c6c126fd6/docs/passacaglia-still.png"><img width="100%" alt="Watch ContinuoNet play four organ variations with sound. One minute, 37 seconds." src="https://raw.githubusercontent.com/cbassuarez/continuonet/318791b391dee5082589669aadf6634c6c126fd6/docs/passacaglia.gif"></picture>][film]

[Four variations on a bass by Bach][film]  <sub>organ, 1′37″</sub>  
At 0:45 the chord holds. At 1:08 the bass begins again. Listen to the voice that dips and climbs back.

<sub>Try the [player](https://cbassuarez.com/labs/continuonet/), inspect the [fingering solver](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/player/FINGERING.md) or get the [weights on Hugging Face](https://huggingface.co/cbassuarez).</sub>

<details>
<summary><i>How the names were set</i></summary>

<p align="center"><a name="type"></a><br><br><sub>4 × 5 × 3</sub></p>

My name has twenty letters. I set it three times. Each letter stands for one [comparison](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/pretrain/round167/verify167.py#L34-L57). I played A–B–A with and without a record of the first A’s keystrokes.

In the first line, B lasts eight events. In the second, sixteen fit into the same span. In the third, those sixteen take twice as long. Read four letters at a time, skipping the space and hyphen. Each group represents [one passage at four settings](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/pretrain/round167/returns167.py#L25-L42).

In 29 trials the sequence of pitches changed. Those letters lift off the page in blue, red or green. Three changed only in timing. Those turn in place, in gold. The 28 upright letters stand for identical performances. A dot marks a trial where the player never consulted the earlier keys.

You can read [the same three lines in Python](https://github.com/cbassuarez/cbassuarez/blob/main/type/score.py).

[Which finger moved first?](#user-content-finger)

</details>

You can [browse my portfolio](https://cbassuarez.com/portfolio), open it with `ssh portfolio@ssh.cbassuarez.com`, or [write to me](mailto:contact@cbassuarez.com).

[film]: https://huggingface.co/cbassuarez/ContinuoNet/resolve/v1.0.0/passacaglia-r183.mp4
