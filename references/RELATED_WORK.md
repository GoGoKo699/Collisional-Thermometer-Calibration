# Related work

## Collisional thermometry

Seah, Nimmrichter, Grimmer, Santos, Scarani and Landi introduce the mediator–probe model and study its temperature Fisher information with apparatus parameters specified. Their equations (9)–(10) give the two-probe coherence and the marginal excitation for ground-state exchange probes. In the present notation these become the marginal $`\mu`$ and coherence $`\sqrt{R}\mu`$. We use the same collision and extend the reduction to the full output state at every length, with both the collision strength and relaxation rate unknown. [Collisional Quantum Thermometry](https://doi.org/10.1103/PhysRevLett.123.180602)

O’Connor, Vacchini and Campbell show that stochastic waits can enlarge the regime of thermometric advantage. Their Section 2.5 also studies unknown bath coupling through multiparameter Fisher information in the dephasing setting. The present timing theorem concerns controlled interventions in an exactly unidentifiable ground-state exchange model and prices the number and allowed contrast of altered waits. [Stochastic Collisional Quantum Thermometry](https://doi.org/10.3390/e23121634)

## Output equivalence and channel simulation

Guţă and Kiukas establish stationary output equivalence classes for quantum Markov chains with isometric output access. Here the thermal dilation is inaccessible. The transfer calculation gives an explicit two-coordinate parameterization of the observable dynamics and an exact virtual realization of each timing experiment. [Equivalence Classes and Local Asymptotic Normality in System Identification for Quantum Markov Chains](https://arxiv.org/abs/1402.3535)

Demkowicz-Dobrzański, Kołodyński and Guţă represent nearby noisy channels as mixtures of common channels to bound metrological enhancement. The adaptive timing converse uses this classical simulation technique after constructing virtual baths for which the entire nominal process is shared. The perturbation vanishes linearly with the contrast of each altered wait, and a common Bernoulli program covers a continuum of waits selected by feedback. [The Elusive Heisenberg Limit in Quantum-Enhanced Metrology](https://doi.org/10.1038/ncomms2067)

## Related repository results

- Boundary Calibration Thermometry uses a known end-site potential to calibrate the temperature-to-hopping ratio from independent fermionic Gibbs copies. The present intervention changes the duration of an inaccessible bath channel between correlated probes. [Boundary-Calibration-Thermometry](https://github.com/GoGoKo699/Boundary-Calibration-Thermometry/blob/6491b861d1796c815f7c8f59f5dc367d9f91a4a3/science/model_and_main_theorem.md)
- Quantum Collision Memory Readout uses the rank-one reset induced by a flip under exchange and supplies signed Pauli probes to identify a broader bath map. The present model uses identical ground probes and asks which apparatus and temperature parameters their stationary output can identify with a limited timing budget. [Quantum-Collision-Memory-Readout](https://github.com/GoGoKo699/Quantum-Collision-Memory-Readout/blob/960dc14e9963d6eda8665358ebe3648c584e96a6/science/retained-bath-tomography.md)
- Thermal Fisher Time Resolution reconstructs a frequency-weighted observable from short-time autocorrelations. The present model fixes Markov thermal dynamics and estimates the unknown equilibrium population. [Thermal-Fisher-Time-Resolution](https://github.com/GoGoKo699/Thermal-Fisher-Time-Resolution/blob/1c09505ff829480a642a1b613429b8d97855a44a/science/README.md)

## Gaussian output states

Alves, Santos and Landi use Gaussian methods to study collisional thermometry for bosonic systems with fixed bath coupling. The present representation is fermionic and applies to the qubit exchange experiment. It gives a bound on the hidden qubit's excitation conditional on any outgoing-probe effect. That bound is used to control the information in rare timing changes at weak exchange. [Collisional Thermometry for Gaussian Systems](https://arxiv.org/abs/2405.12030)

The fermionic linear-optics representation and covariance-to-density reconstruction use standard Gaussian state methods. The model-specific steps are the ordered implementation of the hidden channel and the comparison of the excited and ground blocks of the resulting state. [Bravyi](https://arxiv.org/abs/quant-ph/0404180) · [Peschel](https://arxiv.org/abs/cond-mat/0212631)

The [bibliography](references.bib) includes the primary sources and the educational anchor.
