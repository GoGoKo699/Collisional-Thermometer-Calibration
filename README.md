# Collisional Thermometer Calibration

**Can an indirect quantum thermometer determine an absolute temperature when both of its couplings are uncalibrated?** A qubit mediator relaxes toward a thermal bath and exchanges excitations with successive ground-state probes. The receiver can measure the outgoing probes together. At a fixed cadence, even the entire quantum state of the outgoing stream can be identical for distinct temperatures.

Let $`p`$ be the bath's equilibrium excitation probability at a known energy gap, $`s`$ the probe's excitation-transfer probability, and $`\lambda`$ the mediator's retention over the nominal wait $`\tau`$. The stationary stream depends only on

```math
a=s p(1-\lambda),\qquad R=(1-s)\lambda.
```

These two numbers are identifiable from the mean and adjacent coincidences of energy clicks. Calibrating temperature requires an additional resource. A controlled change in the duration of some waits supplies it.

| Timing control | Parameter regime | Optimal worst-case squared error for $`p`$ |
| --- | --- | --- |
| At most $`m`$ waits lengthened by a fraction up to $`\eta`$ | Fixed neighborhood of an interior operating point | $`\Theta\big((1+m\eta^2)^{-1}\big)`$ |
| At most $`m`$ waits lengthened by a fraction up to $`\eta`$ | Weak transfer $`s\in[\varepsilon,2\varepsilon]`$ and fixed interior bath parameters | $`\Theta\big((1+m\varepsilon^3\eta^2)^{-1}\big)`$ |

Both lower bounds cover arbitrary collective probe readout and causal timing choices from the receiver's classical record. Fixed schedules with energy measurements on individual probes attain the respective rates. At fixed known gap these squared-error rates also apply to temperature on the corresponding compact ranges.

## Read the science

- [Model and exact fixed-cadence equivalence](science/model.md) derives the complete output state from two transfer parameters.
- [Timing calibration and the interior minimax law](science/timing.md) gives a two-cadence estimator and a converse that charges only the changed waits.
- [Fermionic Gaussian representation](science/gaussian.md) proves an excitation bound for the hidden mediator after any measurement of emitted probes.
- [Weak-transfer calibration](science/weak-transfer.md) gives a two-cadence estimator and proves the cubic dependence on transfer strength.
- [Related work](references/RELATED_WORK.md) identifies the inherited collisional model, waiting-time methods and channel proof tools.

The timing laws charge every probe and limit how many waits may change. The mediator and its thermal output are inaccessible. Probes begin in the ground state and the exchange strength is held fixed throughout a run. The allowed contrast is at most one, so no wait is longer than twice the nominal duration. The [scientific guide](science/README.md) describes the relation between the two regimes.

## Learn the project

The educational anchor is John Watrous, *The Theory of Quantum Information* (2018). The [Watrous bridge](learning/BRIDGE.md) connects channel representations, distinguishability and purification to the two converses. The [30-milestone map](learning/MILESTONES.md) covers the prerequisites and the project's main arguments. The [LLM reading guide](llms.txt) maps specific questions to the proofs and checks.

## Reproduce the checks

With Python and NumPy installed, run from the repository root.

```bash
python verification/verify.py
```

The [verification guide](verification/README.md) lists the deterministic tests and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
