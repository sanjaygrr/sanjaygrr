<p align="center">
  <img src="assets/night.svg" alt="Night in the mountains: a lit tent, a guitar and an open laptop. Every star is a neuron firing. The mountains are all of them at once." width="100%">
</p>

I studied physics, left before finishing and became a software engineer. Programming stuck. I still get a small kick when something I wrote runs on the first try, partly because it's rare.

These days I simulate neurons, teach small networks to read brain signals, and fix things in scientific software I like. Away from the keyboard there's a guitar, a piano, and any place dark enough to see the stars.

That sky is real data, by the way: 327 spikes from 40 of the 12,500 neurons in [my Brunel (2000) network](https://github.com/sanjaygrr/brunel-2000). The mountains are the firing rate of the whole network. The tent is artistic license.

### Neurons

<p>
  <a href="https://github.com/sanjaygrr/spikemoabb"><img src="assets/card-spikemoabb.svg" width="49%" alt="spikemoabb: EEG events turned into spikes for a small network"></a>
  <a href="https://github.com/sanjaygrr/brunel-2000"><img src="assets/card-brunel-2000.svg" width="49%" alt="brunel-2000: spikes of 24 simulated neurons firing in fast waves"></a>
</p>

- **[spikemoabb](https://github.com/sanjaygrr/spikemoabb)** puts spiking neural networks inside [MOABB](https://github.com/NeuroTechX/moabb), the standard benchmark for brain-computer interfaces. On 9 people it tied with the classic method (AUC 0.836 vs 0.837). Then I ran it on 109 and it lost, 0.620 to 0.647. That's in the README too. Best lead so far: it struggles when each person has few trials.
- **[brunel-2000](https://github.com/sanjaygrr/brunel-2000)** rebuilds a classic network paper in Brian2, then again from scratch in NumPy, because I didn't trust myself the first time. The firing rates match the paper. One number depended on how I had wired the network, and the README says so.
- **[abejas-spikes](https://github.com/sanjaygrr/abejas-spikes)** listens to 53 beehives to guess how strong each colony is. The microphone works. Counting the boxes works better. The bees were not consulted.

### Before the neurons

<p>
  <a href="https://github.com/sanjaygrr/pypsa-chile"><img src="assets/card-pypsa-chile.svg" width="32.5%" alt="pypsa-chile: a power line running down Chile"></a>
  <a href="https://github.com/sanjaygrr/flotation-benchmark"><img src="assets/card-flotation-benchmark.svg" width="32.5%" alt="flotation-benchmark: an inflated score next to an honest one"></a>
  <a href="https://github.com/sanjaygrr/qe-inspect"><img src="assets/card-qe-inspect.svg" width="32.5%" alt="qe-inspect: a simulation output under inspection"></a>
</p>

- **[pypsa-chile](https://github.com/sanjaygrr/pypsa-chile)** models Chile's power grid with public data and compares it with what really happened that week.
- **[flotation-benchmark](https://github.com/sanjaygrr/flotation-benchmark)** takes a popular mining dataset where a model scores R² 0.98, and shows it was peeking at the answers. Without the peeking and with shuffled hours, the same model gets 0.34.
- **[qe-inspect](https://github.com/sanjaygrr/qe-inspect)** reads the output of a failed Quantum ESPRESSO run and tells you what broke, so you don't have to scroll through thousands of lines at 2 am.

### Strangers who let me touch their code

| Project | What I did | Status |
| :-- | :-- | :-- |
| [PyPSA-Earth](https://github.com/pypsa-meets-earth/pypsa-earth-status), energy models of the planet | Chilean reference data ([#81](https://github.com/pypsa-meets-earth/pypsa-earth-status/pull/81)) and a CI fix ([#82](https://github.com/pypsa-meets-earth/pypsa-earth-status/pull/82)) | Merged |
| [GSW-Python](https://github.com/TEOS-10/GSW-Python), the seawater equations | Packaging fix ([#303](https://github.com/TEOS-10/GSW-Python/pull/303)) | Merged |
| | Masked arrays without the warning ([#305](https://github.com/TEOS-10/GSW-Python/pull/305)) | In review |
| [Norse](https://github.com/norse/norse), spiking networks in PyTorch | Izhikevich neurons and STDP notebook ([#470](https://github.com/norse/norse/pull/470)) | In review |
| | Neurons that were quietly sharing one reset value ([#482](https://github.com/norse/norse/pull/482)) | In review |
| [pybioclip](https://github.com/Imageomics/pybioclip), names species from photos | Faster taxonomic aggregation ([#206](https://github.com/Imageomics/pybioclip/pull/206)) | In review |

### Also in the drawer

- **[A Guitar Hero for a glove](https://github.com/sanjaygrr/Guante)** (2024). Rhythm games to practice hand coordination, made for a special glove. It finds the beat of any song you give it. The menu has one game and eight slots called "Empty". I had plans.
- **[A world you can drive around](https://sanjaygrr.github.io/perfil-juego-3d/)** (2025). My CV, but you need a car to read it.
- **[Tic-tac-toe in 3D](https://sanjaygrr.github.io/Gato3D/)** (2025). Up to three players, 27 cubes, and an option to remove the middle one because it was too good.
- **[The programs I learned with](https://github.com/sanjaygrr/Cosas-python)**. One estimates pi by throwing darts at random. Another makes you guess a number and, when you get it, shouts GANASTE with 31 E's. I'm not fixing that.

I'm looking for a master's where I can do this during daylight. If you work on spikes, brains or hardware that sleeps when nothing happens, I'm [@sanjaygrr on X](https://x.com/sanjaygrr).
