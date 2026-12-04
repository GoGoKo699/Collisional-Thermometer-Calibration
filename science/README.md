# Scientific account

The thermometer observes qubit probes that exchange excitations with a hidden mediator between thermal waits. The probe stream is correlated. A calibration experiment must distinguish a change in bath temperature from changes in the exchange pulse and the thermal relaxation rate.

| Question | Account |
| --- | --- |
| What information survives at one cadence? | [Model and transfer tensors](model.md) |
| How much calibrated timing is needed with couplings in an interior range? | [Timing calibration](timing.md) |
| How much excitation can a probe measurement condition into the mediator? | [Fermionic Gaussian representation](gaussian.md) |
| What sets the calibration rate for weak exchange? | [Weak-transfer law](weak-transfer.md) |

At one cadence, the transfer tensors contain two combinations of three unknowns. On a fixed interior neighborhood, changing a wait by a fraction $`h`$ contributes at most order $`h^2`$ to the relative-entropy bound for a fixed displacement along the locally unidentifiable direction. The fixed-collision realization lets the converse simulate those changes with a classical program. A two-cadence energy measurement attains the resulting minimax rate.

In the weak-transfer regime, fixed-cadence equivalence also ties a change in temperature to a small change in the effective bath. The virtual mediator stays weakly excited even after conditioning on any probe measurement. This bounds the information provided by an adaptively chosen long wait. Energy counts at two cadences attain the resulting cubic dependence on the transfer probability.

The model fixes the energy gap, ground-state probe inputs and the couplings during each run. The estimators use ideal energy readout of the probes. The hidden mediator and the thermal output are inaccessible. The constants in the interior law are for its compact neighborhood. The weak-transfer law isolates the transfer-strength dependence for the specified timing range.

[Source comparisons](../references/RELATED_WORK.md) and [finite checks](../verification/README.md) accompany the proofs.
