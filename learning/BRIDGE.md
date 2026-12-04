# From quantum channels to collisional thermometry

A qubit thermometer is often described as a system that equilibrates with a bath and then gets measured. Here the qubit in contact with the bath is hidden. We send ground-state qubits through it one at a time and measure only the outgoing probes. A warmer bath can excite the hidden qubit more often, while a weaker exchange pulse makes any one excitation less likely to reach a probe. The question is whether the entire probe stream can separate these effects when the bath relaxation rate is also unknown.

## Educational anchor

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The author's manuscript and the publisher's contents identify the following sections. [Author's manuscript](https://cs.uwaterloo.ca/~watrous/TQI/) · [Publisher's table of contents](https://assets.cambridge.org/97811071/80567/toc/9781107180567_toc.pdf)

| Watrous | How it enters the experiment |
| --- | --- |
| §§2.1.2–2.1.3, quantum states, reductions, and purifications | The accessible state is the reduced density operator on the outgoing probes. The hidden mediator and reservoir can still matter through the process that generates this state. |
| §§2.2.1–2.2.3, quantum channels and their representations | A single collision has Kraus operators indexed by the outgoing probe basis. A wait is a thermal channel on the mediator. Choi positivity identifies valid virtual channels, and a Stinespring representation gives a convenient way to bound distinguishability. |
| §§2.3.1–2.3.2, measurements | Reading probe energy selects a conditional mediator update. Keeping the probes allows a joint POVM, and previously released probes can be measured to choose later waits. |
| §3.1.1, binary state discrimination | Equal probe density operators give equal probabilities for every POVM. Two nearby temperatures whose outputs stay close also give a lower bound on worst-case estimation error. |
| §§3.2.2–3.2.3, characterizations and further properties of fidelity | An overlap calculated on a pair of purifications bounds the accessible separation after the inaccessible reservoir degrees of freedom are discarded. |
| §3.3.1, channel discrimination | The unknown object acts repeatedly through a channel. Here access is restricted by the hidden mediator, identical input probes, and the budget on changed waits. |

Read the reductions, channel representations, and measurement sections first. Return to state discrimination and fidelity when reading the converse arguments. The project develops the thermal collision model, control budget, minimax rates, and fermionic Gaussian conditioning in its own scientific account.

## From one probe to a whole stream

Let $`S`$ be the hidden mediator and $`A_i`$ the $`i`$th probe. The known energy gap $`\omega`$ relates temperature $`T`$ to the equilibrium excited population $`p=(1+\exp(\omega/(k_{\rm B}T)))^{-1}`$. The bath retains a fraction $`\lambda=\exp(-\Gamma\tau)`$ of the population deviation from equilibrium during a nominal wait $`\tau`$. The exchange pulse transfers a mediator excitation to a ground probe with probability $`s`$. A complete experimental cycle consists of one exchange and one subsequent wait.

If a probe is measured to be excited, its excitation came from the mediator. The conditional mediator state immediately after that collision is ground. After a nominal wait, its excited population is $`p(1-\lambda)`$, so the probability that the next probe clicks is

```math
a=s p(1-\lambda).
```

If the current probe outcome is ignored, let $`E`$ be its click probability before measurement. The ensemble-averaged click probability of the next probe is $`a+RE`$, where $`R=(1-s)\lambda`$. The stream's stationary click probability is consequently $`\mu=a/(1-R)`$. These relations illustrate how the observed numbers combine bath and pulse parameters. They also give a way to recover $`a`$ and $`R`$ from the one-probe click rate and the probability of a click after a click. [Model](../science/model.md)

For an exact example, use $`(p,s,\lambda)=(1/4,1/3,1/2)`$ or $`(3/10,5/9,3/4)`$. In both cases $`a=1/24`$, $`R=1/3`$, and $`\mu=1/16`$. The transfer matrices of the quantum output admit common scaled coordinates depending on $`a`$ and $`R`$ only. This is the additional step beyond matching the click statistics. It gives the same entire stationary output density operator for the two tuples, including all off-diagonal matrix elements. Since the tuples have different $`p`$ at the same known gap, the temperatures differ. [Model and exact equivalence](../science/model.md)

## What changing a wait reveals

After a wait of length $`r\tau`$, the corresponding factors are $`a_r=s p(1-\lambda^r)`$ and $`R_r=(1-s)\lambda^r`$. If the whole sequence used that spacing, its stationary click probability would be $`\mu_r=a_r/(1-R_r)`$. For a doubled wait the example above gives $`\mu_2=3/40`$ and $`7/72`$, respectively. A long-wait click rate can therefore separate the two cases. The general estimator uses ordinary waits to recover $`a,R`$ and a long-wait block to estimate the new population. Across the admitted interior neighborhood, a contrast of size $`\eta=r-1`$ gives an inverse sensitivity of order $`\eta^{-1}`$. With at most $`m`$ modified waits, the resulting squared temperature error scales as $`(1+m\eta^2)^{-1}`$. [Interior timing theorem](../science/timing.md)

The converse asks how a receiver could possibly do better using all output qubits and selecting waits from earlier measurements. For two parameter choices on the same fixed-cadence equivalence curve, one can simulate a hidden mediator using the same virtual collision at both choices. Nominal waits have a common virtual bath. At a modified wait, the two virtual baths can be expressed as mixtures of the same pair of channels with slightly different classical weights. The outcome of the whole receiver can be generated by consuming one such classical program bit per changed wait. Data processing then limits the distinction any receiver can extract. [Interior timing converse](../science/timing.md)

## Why weak transfer has a different rate

When $`s`$ is between $`\epsilon`$ and $`2\epsilon`$, each click probability is of order $`\epsilon`$. Write $`d=\lambda-R=s\lambda`$. At the altered wait ratio $`r=1+\eta`$, the relative change of the stationary click mean has the form $`\mu_r/\mu_1-1=\eta d H`$, where $`H`$ and its derivatives remain bounded on the admitted ranges and $`H`$ is bounded away from zero. An estimate of the baseline retention combination $`R`$ can therefore be coarse: its error affects the normalized change only through a factor of order $`\eta d`$. Recover $`d`$ by inverting that normalized change and then recover $`p`$ from the baseline mean. The uncertainty in $`d`$ is amplified by order $`\epsilon^{-1}`$ in the last step. At full contrast there is also a three-cadence method that subtracts reciprocals of stationary click means to eliminate the common $`1/(sp)`$ term. [Weak-transfer estimators](../science/weak-transfer.md)

For the weak-transfer converse, losing information because the average mediator excitation is small is insufficient by itself. Feedback could try to identify histories that leave it highly excited and target only those histories for long waits. The virtual realization is number-conserving fermionic Gaussian for any fixed schedule. The relevant density-operator blocks satisfy an order bound which keeps the virtual mediator's conditional excited population of order $`\epsilon`$ even after a joint measurement on the outgoing probes. The bound controls the overlap loss of two purified processes on each branch of a timing protocol. With at most $`m`$ waits lengthened by a fraction up to $`\eta`$, the weak-transfer squared-error law is $`(1+m\epsilon^3\eta^2)^{-1}`$. A fixed two-cadence schedule and local energy readout attain it. [Gaussian conditioning](../science/gaussian.md) · [Weak-transfer converse](../science/weak-transfer.md)

The [30-milestone map](MILESTONES.md) connects these steps from individual channels and readouts to both timing laws.
