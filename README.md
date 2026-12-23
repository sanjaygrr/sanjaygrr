<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/attractor.jpg">
  <img src="assets/attractor.webp" width="100%" alt="What 12,500 neurons do when they agree. A slowly turning tangle of light: 500 ms of a simulated network drawn from its firing rate, its recent past and its mean voltage.">
</picture>

I started in physics, became a software engineer, and now spend my free hours on spiking neural networks and brain-computer interfaces. I like questions that end in a number, including when the number says I was wrong.

The figure is data. I simulated the network from [Brunel (2000)](https://github.com/sanjaygrr/brunel-2000), all 12,500 neurons, and drew the path its activity follows. Every loop is one wave of firing through the network, about 180 per second. Orange is where it fires hardest. The code is in [figure](figure).

### Research

<p>
  <a href="https://github.com/sanjaygrr/spikemoabb"><img src="assets/spikemoabb.png" width="32%" alt="109 brains, two decoders: one line per person, orange for the 42 where the spiking network won"></a>
  <a href="https://github.com/sanjaygrr/brunel-2000"><img src="assets/brunel.png" width="32%" alt="12,500 neurons, one rhythm: spikes of 700 neurons over 36 ms, firing in vertical bands"></a>
  <a href="https://github.com/sanjaygrr/abejas-spikes"><img src="assets/abejas.png" width="32%" alt="53 hives, one microphone: the microphone lowers the error, counting boxes lowers it more"></a>
</p>

**[spikemoabb](https://github.com/sanjaygrr/spikemoabb)** &nbsp; Can a spiking network read intentions from EEG as well as the classic method? On 9 people it tied. On 109 it lost, 0.620 to 0.647. The best lead so far: it struggles when each person has few trials.

**[brunel-2000](https://github.com/sanjaygrr/brunel-2000)** &nbsp; A classic of theoretical neuroscience, rebuilt in Brian2 and again from scratch in NumPy, to check that the result belongs to the physics and not to the simulator.

**[abejas-spikes](https://github.com/sanjaygrr/abejas-spikes)** &nbsp; Can a microphone tell how strong a beehive is? Yes. Can it beat counting the boxes? No.

**[flotation-benchmark](https://github.com/sanjaygrr/flotation-benchmark)** &nbsp; A popular mining dataset where models score R² 0.98 by seeing the answers. Without the leak, the same model gets 0.34.

**[pypsa-chile](https://github.com/sanjaygrr/pypsa-chile)** &nbsp; Chile's power grid from public data, compared with what the grid really did that week.

**[qe-inspect](https://github.com/sanjaygrr/qe-inspect)** &nbsp; Reads a failed Quantum ESPRESSO run and says what broke.

### Open source

| Project | Contribution | |
| :-- | :-- | :-- |
| [PyPSA-Earth](https://github.com/pypsa-meets-earth/pypsa-earth-status) | Chilean reference data, CI fix | merged [#81](https://github.com/pypsa-meets-earth/pypsa-earth-status/pull/81) [#82](https://github.com/pypsa-meets-earth/pypsa-earth-status/pull/82) |
| [GSW-Python](https://github.com/TEOS-10/GSW-Python) | Packaging fix, masked arrays | merged [#303](https://github.com/TEOS-10/GSW-Python/pull/303), open [#305](https://github.com/TEOS-10/GSW-Python/pull/305) |
| [Norse](https://github.com/norse/norse) | Neurons that shared one reset value, STDP notebook | open [#482](https://github.com/norse/norse/pull/482) [#470](https://github.com/norse/norse/pull/470) |
| [pybioclip](https://github.com/Imageomics/pybioclip) | Faster taxonomic aggregation | open [#206](https://github.com/Imageomics/pybioclip/pull/206) |

### Play

<p>
  <a href="https://sanjaygrr.github.io/Guante/"><img src="assets/guante.jpg" width="49%" alt="Four lanes of glowing notes running between two ridges drawn from sound"></a>
  <a href="https://perfil-3d-production-bde6.up.railway.app"><img src="assets/island.jpg" width="49%" alt="A low-poly island seen from the air, with an explorer in a green hat"></a>
  <a href="https://sanjaygrr.github.io/Gato3D/"><img src="assets/tictactoe.jpg" width="49%" alt="A 3 by 3 by 3 wireframe tic-tac-toe with one X placed"></a>
  <a href="https://sanjaygrr.github.io/the-cube-tcw/"><img src="assets/cube.jpg" width="49%" alt="A Rubik's cube halfway through a turn"></a>
</p>

**[Guante](https://sanjaygrr.github.io/Guante/)** &nbsp; A rhythm game you play with your bare hand. Point a webcam at it, paste a YouTube song, and each finger is a note. Keyboard works too.

**[The island](https://perfil-3d-production-bde6.up.railway.app)** &nbsp; My CV as a place. Six stations, day and night, and you can fly.

**[Tic-tac-toe in 3D](https://sanjaygrr.github.io/Gato3D/)** &nbsp; 27 cells, up to three players, and a switch that removes the center.

**[The cube](https://sanjaygrr.github.io/the-cube-tcw/)** &nbsp; Based on [Boris Šehovac's](https://github.com/bsehovac/the-cube) beautiful Rubik's cube. The design is his. The slow times are mine.

---

Looking for a master's in neuromorphic computing or brain-computer interfaces. [@sanjaygrr on X](https://x.com/sanjaygrr)
