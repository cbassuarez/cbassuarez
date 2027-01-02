<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/masthead-night-still.webp">
    <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/masthead-still.webp">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/masthead-night.webp">
    <img width="548" src="https://raw.githubusercontent.com/cbassuarez/cbassuarez/main/type/masthead.webp" alt="Sebastian Suarez-Solis">
  </picture>
</p>

I’m a software engineer, composer and percussionist. At CalArts I wrote about [second-order cybernetics and artmaking](https://cbassuarez.com/chu).

I scored [*CONSTRUCTIONS*](https://cbassuarez.com/papers/concerning-human-understanding.pdf) for four people operating light switches and a percussion soloist. Each relay clicks at a slightly different pitch. From the green room the four players could see the lights but couldn’t hear the microtonal clusters they were playing.

I trained **[ContinuoNet](https://github.com/cbassuarez/continuonet)** on [recorded harpsichord performances](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/player/SOURCES.md#aligned-performance-midi) to improvise over a figured bass. Two chords can each fit the hand perfectly well and be impossible to play in succession, so I wrote a [fingering solver](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/player/FINGERING.md) that checks the whole passage.

[<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/continuonet/318791b391dee5082589669aadf6634c6c126fd6/docs/passacaglia-still.png"><img width="100%" alt="ContinuoNet improvising over Bach’s Passacaglia in C minor. Play the video with sound." src="https://raw.githubusercontent.com/cbassuarez/continuonet/318791b391dee5082589669aadf6634c6c126fd6/docs/passacaglia.gif"></picture>][film]

<sub><i><a href="https://huggingface.co/cbassuarez/ContinuoNet/resolve/v1.0.0/passacaglia-r183.mp4">Four variations on a bass by J. S. Bach</a></i>, organ, 1′37″. The <a href="https://cbassuarez.com/labs/continuonet/">player</a> runs in the browser. The <a href="https://huggingface.co/cbassuarez/ContinuoNet">model and weights</a> are on Hugging Face.</sub>

**[nus](https://github.com/cbassuarez/nus)** is a terminal emulator, browser and editor I’m writing in Rust. When a coding agent asks permission to run a command, I can answer from the sidebar. [nus writes the keystrokes](https://github.com/cbassuarez/nus/blob/3566ee53c6ea4059da47ebfa05848db785a90bbe/spikes/composite/src/agent.rs#L404-L446) to that agent’s pseudoterminal.

I also make [dmosh](https://dmosh.com/about/#example) for datamoshing video and [Retwin](https://retwin.app/?example=room#start) for laying out a 3D model at full scale in masking tape.

### Selected contributions

I sped up the chat list in **[Ollama](https://github.com/ollama/ollama/pull/21169)** by simplifying the SQLite query and checking for duplicates only against open chats. With 10,000 synthetic chats on my Mac, the median wait for the first chat to appear in the sidebar fell from 735 ms to 216 ms.

---

[cbassuarez.com](https://cbassuarez.com/portfolio)   [contact@cbassuarez.com](mailto:contact@cbassuarez.com)  
`ssh portfolio@ssh.cbassuarez.com`

[film]: https://huggingface.co/cbassuarez/ContinuoNet/resolve/v1.0.0/passacaglia-r183.mp4
