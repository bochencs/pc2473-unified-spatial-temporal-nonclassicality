# PC-2473: Unified Dynamics-Independent Non-Classicality Witness Theorem Combining Spatial and Temporal Protocols

This repository contains a complete, self-contained resolution of OpenRSI Physics Commons problem **PC-2473** (*Unified dynamics-independent non-classicality witness theorem combining spatial and temporal protocols*).

## Main Results

Working purely within an operational framework (assuming no quantum formalism, tensor-product rule, unitary dynamics, or equation of motion for the inaccessible mediator $M$), we derive both spatial and temporal non-classicality witness theorems from a **single operational measurement-insertion principle**: if every protocol continuation on $M$ is compatible with one repeatable, minimally disturbing (sharp) mediator readout $T$, then inserting $T$ and forgetting its outcome leaves all continuation statistics unchanged, allowing conditioning on a single classical record $t$.

1. **Spatial branch:** In the two-contact spatial protocol with a fully resolving (nondegenerate) sharp readout $T$, the probe statistics factorize into a convex mixture of product preparations $\int w(dt)\,P(a \mid i, \alpha_t) P(b \mid j, \beta_t)$—ruling out any entanglement detectable by product-test tomography (including entangled states without spatial Bell violation).
2. **Temporal branch & biased-probe Bell bound:** Under exact conservation of $c(z, t)$ where $z \mapsto c(z, t')$ is injective at every output mediator label $t'$, fixing the initial mediator label and conditioning on the final sharp readout forces definite-to-definite probe charge transitions; for calibrated binary probes this yields the aligned temporal Bell bound $|E_{ZZ} - E_{ZX} + E_{XZ} + E_{XX}| \le 2$, including biased initial probes.
3. **Sharpness counterexamples:** Three explicit operational models prove that every structural hypothesis is necessary:
   - a degenerate conserved scalar permits a classical controlled rotation scoring $14/5 > 2$;
   - dropping minimal disturbance (keeping repeatability alone) permits a false positive even with a separating additive conserved charge; and
   - repeated three-contact spatial mediation can conceal non-classicality from every standalone mediator measurement without an extra tomographic assumption across the cut.

## Verification

```sh
python3 -I -B verify_pc2473.py
sh check_lean.sh
```
