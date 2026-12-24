<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/attractor.jpg">
  <img src="assets/attractor.webp" width="100%" alt="What 12,500 neurons do when they agree. A slowly turning tangle of light: 500 ms of a simulated network drawn from its firing rate, its recent past and its mean voltage.">
</picture>

Hi, I'm Sanjay. I started in physics, ended up in software, and in my free time I'm learning about spiking neural networks and brain-computer interfaces. I'm an enthusiast, not an expert: most of what's here is me trying to understand something by building it. If you spot a mistake, please tell me.

The figure comes from my attempt at reproducing the network in [Brunel (2000)](https://github.com/sanjaygrr/brunel-2000), a paper I was studying. It draws the path followed by the activity of its 12,500 simulated neurons. Every loop is one wave of firing through the network, about 180 per second. Orange is where it fires hardest. The code is in [figure](figure).

### Things I'm learning

<p>
  <a href="https://github.com/sanjaygrr/spikemoabb"><img src="assets/spikemoabb.png" width="32%" alt="109 brains, two decoders: one line per person, orange for the 42 where the spiking network won"></a>
  <a href="https://github.com/sanjaygrr/brunel-2000"><img src="assets/brunel.png" width="32%" alt="12,500 neurons, one rhythm: spikes of 700 neurons over 36 ms, firing in vertical bands"></a>
  <a href="https://github.com/sanjaygrr/abejas-spikes"><img src="assets/abejas.png" width="32%" alt="53 hives, one microphone: the microphone lowers the error, counting boxes lowers it more"></a>
</p>

**[spikemoabb](https://github.com/sanjaygrr/spikemoabb)** &nbsp; I wanted to see if a spiking network could read intentions from EEG as well as the classic method. On 9 people it tied, on 109 it lost (0.620 to 0.647). I'm still trying to understand why; it may be the few trials per person.

**[brunel-2000](https://github.com/sanjaygrr/brunel-2000)** &nbsp; A classic paper I'm learning from, reproduced in Brian2 and then again in NumPy to make sure I understood what the simulator was doing.

**[abejas-spikes](https://github.com/sanjaygrr/abejas-spikes)** &nbsp; Can a microphone tell how strong a beehive is? A bit, in the data I tried. Counting the boxes still worked better.

**[flotation-benchmark](https://github.com/sanjaygrr/flotation-benchmark)** &nbsp; An exercise on data leakage with a public mining dataset: my model went from R² 0.98 to 0.34 once it could no longer see the answers.

**[pypsa-chile](https://github.com/sanjaygrr/pypsa-chile)** &nbsp; A simplified model of Chile's power grid, made with public data to learn how PyPSA works.

**[qe-inspect](https://github.com/sanjaygrr/qe-inspect)** &nbsp; A small tool that reads a failed Quantum ESPRESSO run and tries to point to what went wrong.

### Open source

I also send small fixes to projects I use, and learn a lot from the people who review them. So far, a few have been merged in [PyPSA-Earth](https://github.com/pypsa-meets-earth/pypsa-earth-status) ([#81](https://github.com/pypsa-meets-earth/pypsa-earth-status/pull/81), [#82](https://github.com/pypsa-meets-earth/pypsa-earth-status/pull/82)) and [GSW-Python](https://github.com/TEOS-10/GSW-Python) ([#303](https://github.com/TEOS-10/GSW-Python/pull/303)).

### Just for fun

<p>
  <a href="https://guante-production.up.railway.app"><img src="assets/yema.jpg" width="49%" alt="A night in the desert made of cubes: four woven lanes of notes and a hand with painted fingertips"></a>
  <a href="https://perfil-3d-production-bde6.up.railway.app"><img src="assets/island.jpg" width="49%" alt="A low-poly island seen from the air, with an explorer in a green hat"></a>
  <a href="https://sanjaygrr.github.io/Gato3D/"><img src="assets/tictactoe.jpg" width="49%" alt="A 3 by 3 by 3 wireframe tic-tac-toe with one X placed"></a>
  <a href="https://sanjaygrr.github.io/pocket-cube/"><img src="assets/pocket-cube.jpg" width="49%" alt="A scrambled 2 by 2 cube, 10 moves away from solved"></a>
</p>

**[Yema](https://guante-production.up.railway.app)** &nbsp; A rhythm game you play with your bare hand. Point a webcam at it, paste a YouTube song, and each finger is a note. Keyboard works too.

**[The island](https://perfil-3d-production-bde6.up.railway.app)** &nbsp; My CV as a place. Six stations, day and night, and you can fly.

**[Tic-tac-toe in 3D](https://sanjaygrr.github.io/Gato3D/)** &nbsp; 27 cells, up to three players, and a switch that removes the center.

**[Pocket cube](https://sanjaygrr.github.io/pocket-cube/)** &nbsp; A 2x2 cube that tells you how many moves you are from solving it. I made it to understand how a program can know that: it visits all 3,674,160 positions. ([code](https://github.com/sanjaygrr/pocket-cube))

---

I'd love to study this properly, in a master's in neuromorphic computing or brain-computer interfaces. [@sanjaygrr on X](https://x.com/sanjaygrr)
