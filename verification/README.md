# Reproduce the finite checks

From the repository root, run the verifier with Python 3 and NumPy.

```sh
python -m pip install numpy
python verification/verify.py
```

The verifier runs deterministically on a CPU and reads no data files. It checks the following calculations.

| Calculation | Finite check |
| --- | --- |
| Exact fixed-cadence ambiguity | Direct Kraus propagation compares complete output density matrices for two parameter triples with different temperatures, through seven probes. The maximum entry difference is about `1.1e-16`. |
| Virtual model for changed waits | A schedule with four distinct waits gives the same output in the physical and virtual realizations. The same schedule separates two points that agree at fixed cadence, with trace distance about `0.005857`. |
| Gaussian representation and conditional excitation | A separate one-particle calculation reconstructs the joint probe–mediator state through exterior-power minors. It compares that density matrix with the direct Kraus result and tests the mediator block inequality on the virtual state. |
| Three-cadence estimator | The reciprocal stationary occupancies recover the retention and thermal population at three sample points. |
| Weak-transfer timing contrast | The stable mean contrast agrees with the direct ratio of stationary occupancies. The check verifies its two exact cancellations and bounds its scaled derivatives over the sampled grid. |
| Weak-transfer overlap | Four transfer scales and six wait lengths test the diagonal overlap losses of the two bath dilations. The loss is zero at the baseline, and the changed-wait losses stay bounded after scaling by the predicted transfer and contrast factors. |
| Interior lower-bound simulation | The extended Choi matrices are positive and trace-preserving at the sampled points, and both bath channels are recovered as mixtures with the common Bernoulli program. |

The finite checks complement the analytic arguments in the [scientific account](../science/README.md).
