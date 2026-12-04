# Fixed-cadence output equivalence

## Access and parameters

A qubit mediator $`S`$ and each fresh qubit probe have known common energy gap $`\omega>0`$. Each probe enters in $`|0\rangle`$. A resonant exchange pulse of unknown, stable transfer probability $`s\in(0,1)`$ sends

```math
|0,0\rangle\longmapsto |0,0\rangle,
\qquad
|1,0\rangle\longmapsto \sqrt{1-s}|1,0\rangle-i\sqrt{s}|0,1\rangle .
```

The mediator is the first tensor factor. Between pulses, the mediator alone relaxes toward excited population $`p\in(0,1/2)`$ at unknown rate $`\Gamma>0`$. A wait of duration $`r\tau`$, with known nominal duration $`\tau>0`$, has survival factor $`\lambda^r`$ for $`\lambda=e^{-\Gamma\tau}`$. For any mediator operator $`X`$, the bath map $`\mathcal B_r`$ obeys

```math
\operatorname{Tr}(\mathcal B_r X)=\operatorname{Tr}X,\qquad
(\mathcal B_r X)_{11}=\lambda^r X_{11}+p(1-\lambda^r)\operatorname{Tr}X,\qquad
(\mathcal B_r X)_{01}=\lambda^{r/2}X_{01}.
```

The $`10`$ component scales by the same factor. We work in the resonant interaction frame. The bath is Markovian and its environment is inaccessible. The mediator starts in the stationary state of one nominal collision–bath cycle after the probe has been traced out. Only emitted probes are accessible. Their joint readout may use quantum memory, and an instrument on emitted probes may provide classical outcomes for choosing subsequent waits. The input probes, pulses and bath cannot otherwise be changed. With Boltzmann constant $`k_B`$, the temperature is $`T=\omega/[k_B\log((1-p)/p)]`$.

## Transfer identity

Define $`a_r=s p(1-\lambda^r)`$ and $`R_r=(1-s)\lambda^r`$, with $`a=a_1`$ and $`R=R_1`$. An emitted $`|i\rangle\langle j|`$ coefficient acts on the mediator by $`\mathcal B_r(K_iXK_j^\dagger)`$, where

```math
K_0=|0\rangle\langle0|+\sqrt{1-s}|1\rangle\langle1|,
\qquad K_1=-i\sqrt{s}|0\rangle\langle1|.
```

Use the invertible linear coordinates

```math
(t,E,U,V)=(\operatorname{Tr}X,s X_{11},\sqrt{s}X_{01},\sqrt{s}X_{10}).
```

These formulas apply to every complex operator $`X`$. Direct substitution gives the four maps

```math
\begin{aligned}
T_{00}(t,E,U,V)&=(t-E,\ a_r t+(R_r-a_r)E,\ \sqrt{R_r}U,\ \sqrt{R_r}V),\\
T_{11}(t,E,U,V)&=(E,\ a_r E,\ 0,\ 0),\\
T_{01}(t,E,U,V)&=(iU,\ ia_r U,\ 0,\ i\sqrt{R_r}E),\\
T_{10}(t,E,U,V)&=(-iV,\ -ia_r V,\ -i\sqrt{R_r}E,\ 0).
\end{aligned}
```

Summing the $`00`$ and $`11`$ maps at $`r=1`$ sends a normalized mediator's $`E`$ coordinate to $`a+RE`$ and scales both coherences by $`\sqrt R`$. The stationary starting vector is therefore $`(1,a/(1-R),0,0)`$.

For a fixed sequence of wait ratios, compose the maps for the successive probe indices and take the final $`t`$ component. This gives the coefficient of the full probe density matrix. A bath can be included after the last coefficient without changing this contraction because it is trace preserving. At the nominal cadence all maps and the initial vector depend only on $`a,R`$. Consequently the output density matrices at every length are identical across parameter triples on the same $`(a,R)`$ fiber.

Equality also holds as a controlled process when two representations have the same $`a_r,R_r`$ for every allowed wait and the same initial coordinates. To see this, tensor the coordinate change with the identity on any retained probe memory. The coefficient maps intertwine the emissions and waits in the two representations, while any known instrument on the memory commutes with the mediator coordinate change. The unnormalized states on every classical branch remain intertwined by induction, including branches whose next wait depends on their previous outcomes. The final mediator trace is the $`t`$ coordinate in both representations. Thus probabilities and retained probe states agree for every adaptive protocol.

## What energy readout identifies

Measure probes in the energy basis and write $`Y_j=1`$ for an excited probe. At nominal stationarity,

```math
\mu=\Pr(Y_j=1)=\frac{a}{1-R},
\qquad
\Pr(Y_{j+1}=1\mid Y_j=1)=a.
```

The second equality follows because a click leaves the mediator in its ground state before the next bath. Hence a two-probe energy record identifies $`a,R`$ in the interior, while the complete probe output cannot identify any further combination at fixed cadence. For example, the triples

```math
(p,s,\lambda)=(1/4,1/3,1/2),\qquad (3/10,5/9,3/4)
```

give $`a=1/24,\ R=1/3`$, with different temperatures. The exact equivalence applies to collective measurements on arbitrarily many probes.

[Timing theorem and proof](timing.md)
