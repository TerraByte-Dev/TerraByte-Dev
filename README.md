<!-- The daily job updates the hero URLs and five inline release links.
     Edit the project descriptions here. See tools/README.md for the renderers. -->
<p>
<a href="https://t8.dev/">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-blueprint.svg?v=20261216b">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-online.svg?v=20261216b">
    <img src="assets/hero-globe.webp?v=20261216b" width="100%" alt="TerraByte · AI systems, real-time audio and graphics">
  </picture>
</a>
</p>

I'm **Tate Wolfgramm**, a software engineer and founder of [TerraByte Solutions](https://terrabytesolutions.com/). I build [MCP](https://t8.dev/guides/mcp-the-room-gets-a-door/) servers that enforce each user’s existing database permissions. I also write shaders and build music software.

[**t8.dev**](https://t8.dev/) · [Demos](https://t8.dev/lab/) · [Writing](https://t8.dev/blog/) · [Contact](https://terrabyte.page/)

### [Passage](https://t8.dev/passage/) &nbsp;·&nbsp; 32,768 points

<p>
<a href="https://t8.dev/passage/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/passage-still.webp">
    <img src="assets/passage.webp" width="100%" alt="Three views of Passage. An amber black hole, the Pantheon in blue and a violet piano playing falling notes.">
  </picture>
</a>
</p>

[**Spin it mid-transformation ↗**](https://t8.dev/passage/) &nbsp; My WebGL 2 renderer moves the same 32,768 zeros and ones through eight shapes. Pause halfway and switch from **Transport** to **Shuffle** to see how the paths change.

I based the orbit on my CUDA ray tracer for spinning black holes. The dome comes from [Gravity](https://t8.dev/passage/?solo=gravity), where I turned a Gaussian splat of the Pantheon into a cloud of characters.

<sub>Adapted from <a href="https://superspl.at/scene/dac6e508">The Pantheon Interior</a> by David Fletcher · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> · sampled, recolored and animated.</sub>

## Selected projects

**[OpenEdu](https://github.com/TerraByte-Dev/OpenEdu)** &nbsp; [`v0.4.0`](https://github.com/TerraByte-Dev/OpenEdu/releases/tag/v0.4.0) &nbsp; Offline AI tutor

OpenEdu turns a topic into a course and tutors you locally with Ollama. In a blind evaluation, a retrieval change helped a small model pass **42 of 64** lookup cases, up from **12**. It also started borrowing facts from the wrong notes. [Why I left that change out](https://github.com/TerraByte-Dev/OpenEdu/blob/master/src/lib/eval/results/2026-11-09-rag-blind-lookup-note-window.md).

**[Keys](https://github.com/TerraByte-Dev/Keys)** &nbsp; [`v0.16.0`](https://github.com/TerraByte-Dev/Keys/releases/tag/v0.16.0) &nbsp; MIDI piano for Windows

When the piano display falls behind, it drops a frame. The music keeps playing because FluidSynth renders audio on its own thread. On my machine, WASAPI exclusive mode ran with a [**3 ms buffer** at 48 kHz](https://github.com/TerraByte-Dev/Keys/blob/main/docs/HARDWARE.md).

**[RADAR](https://github.com/TerraByte-Dev/RADAR)** &nbsp; [`v3.1.0`](https://github.com/TerraByte-Dev/RADAR/releases/tag/v3.1.0) &nbsp; Developer tools

I wanted to find a decision even when I couldn't remember which repo it came from. My coding agents write to a plain `BLIP.md` file per project. RADAR's desktop app and [TypeScript CLI](https://github.com/TerraByte-Dev/RADAR/tree/main/packages/blip-core/src/cli) search them all.

### More work

- **[TerraPlayer](https://github.com/TerraByte-Dev/TerraPlayer)** [`v2.8.0`](https://github.com/TerraByte-Dev/TerraPlayer/releases/tag/v2.8.0) picks a [visualizer](https://github.com/TerraByte-Dev/TerraPlayer/blob/main/VISUALIZER.md) for each track by analyzing the music offline.
- **[SideMic](https://github.com/TerraByte-Dev/sidemic)** [`v0.1.0`](https://github.com/TerraByte-Dev/sidemic/releases/tag/v0.1.0) mixes your mic with an AI voice and turns it down as soon as you speak.
- **[TapMap](https://github.com/TerraByte-Dev/tapmap)** maps an Android app and turns a route you pick into a Python script that checks every screen.
- **[Velocireader](https://github.com/TerraByte-Dev/speedread)** is an offline RSVP speed reader for the web, your phone, Firefox and Chromium. It shows one word at a time.
- **[Hold the Spin](https://github.com/TerraByte-Dev/hold-the-spin)** is a [wireframe that only turns one way](https://t8.dev/spin/) but seems to flip. The kit shows you how to recreate it with your own object.
- **[The Soft DSL](https://doi.org/10.5281/zenodo.23608371)** is my preprint on what happens when a language model interprets the instructions in files like `AGENTS.md`.

---

<sub>Every day, GitHub Actions rebuilds the banner with my Blender globe, a fresh starfield and the latest star count. <a href="https://github.com/TerraByte-Dev/TerraByte-Dev/blob/main/.github/workflows/regen-hero.yml">See the workflow</a> · <a href="https://github.com/TerraByte-Dev/TerraByte-Dev/blob/main/assets/CREDITS.md">Credits</a></sub>
