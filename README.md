<p align="center">
  <img src="assets/banner.svg" alt="Figure 1 — Sanjay Ramchandani: Chilean software engineer, former physics student, moving into neuromorphic computing and brain-computer interfaces" width="100%">
</p>

**Software engineer from Chile; former physics student; currently making the very reasonable career move toward neuromorphic computing, spiking neural networks, and brain–computer interfaces.** By daylight I run a boutique hotel and write its software. After hours I try to make computers stop being on all the time.

**Fig. 1. Subject of a double shift.** Self-report: *I'm doing my best xd.* `n = 1`.

### Current experiment

- **[spikemoabb](https://github.com/sanjaygrr/spikemoabb)** puts spiking neural networks into [MOABB](https://github.com/NeuroTechX/moabb), the standard EEG/BCI benchmark, where nobody had put them before. First pass: CSP + LDA still wins by a hair on 9 subjects (**AUC 0.836 vs 0.837**), while the SNN uses only **~230 spikes/trial**. The neurons have excellent work-life balance.
- I left physics before it could leave me, became an engineer, and am now plotting my way back into science—one reproducible benchmark and polite PR at a time. I occasionally pester the neuromorphic crowd at [Norse](https://github.com/norse/norse) and [Brian2](https://github.com/brian-team/brian2).
- I’m aiming for a master’s in AI and neurotechnology. Future professors: the graphs are in the repo.

### Figure panels

| Panel | Repository | Readout |
| :-- | :-- | :-- |
| <img src="assets/card-spikemoabb.svg" width="220" alt="Raster events becoming a spiking neural network"> | **[(a) spikemoabb](https://github.com/sanjaygrr/spikemoabb)** | EEG events, turned into spikes, then given to an SNN inside MOABB. |
| <img src="assets/card-pypsa-chile.svg" width="220" alt="A north to south power-system bus across Chile"> | **[(b) pypsa-chile](https://github.com/sanjaygrr/pypsa-chile)** | A north–south Chilean power-system sketch: one long bus, several places to put load. |
| <img src="assets/card-flotation-benchmark.svg" width="220" alt="A striped inflated benchmark bar compared with a lower solid bar"> | **[(c) flotation-benchmark](https://github.com/sanjaygrr/flotation-benchmark)** | Benchmark splits under inspection. The suspiciously tall striped bar is not invited to inflate the result. |
| <img src="assets/card-qe-inspect.svg" width="220" alt="A measured output plot with an inspection mark"> | **[(d) qe-inspect](https://github.com/sanjaygrr/qe-inspect)** | Quantum ESPRESSO outputs, inspected before they become a very confident-looking plot. |

### Stuff other people accepted (they actually merged it)

- **TEOS-10 / GSW-Python** — the seawater equations oceanographers use: packaging fix merged ([#303](https://github.com/TEOS-10/GSW-Python/pull/303)); masked-array fix under review ([#305](https://github.com/TEOS-10/GSW-Python/pull/305)).
- **PyPSA-Earth** — energy models for the whole planet: Chilean datasets ([#81](https://github.com/pypsa-meets-earth/pypsa-earth-status/pull/81)) and a CI fix ([#82](https://github.com/pypsa-meets-earth/pypsa-earth-status/pull/82)), both merged.
- **Norse** — Izhikevich neuron + STDP learning notebook ([#470](https://github.com/norse/norse/pull/470)), waiting on review.
- **pybioclip** — AI that names species from photos: faster taxonomic aggregation ([#206](https://github.com/Imageomics/pybioclip/pull/206)).

### Side quests

Booking engines, dashboards, mobile apps, and a questionable amount of browser nonsense: a 3D cat, a scorpion that follows your cursor, a lamp you can pull. Browse the repos at your own risk.

**Stack:** Python · PyTorch · Norse · MNE · scikit-learn · TypeScript · React · Railway

*Still doing my best.*

Want to collaborate on neuromorphic computing or BCI, or just argue about spikes? Find me on X: [@sanjaygrr](https://x.com/sanjaygrr)
