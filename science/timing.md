# Optimal timing calibration near an interior operating point

Use the [exchange model and nominal stationary initialization](model.md). For $`N`$ probes, at most $`m\le N-1`$ of the waits may differ from $`\tau`$. Those waits may take any value in $`(\tau,(1+\eta)\tau]`$, with $`0\le\eta\le1`$. The count cap holds on every classical history. Feedback may choose a wait after any instrument on already emitted probes, and a final measurement may be collective.

On a fixed sufficiently small compact neighborhood of $`(p,s,\lambda)=(1/4,1/3,1/2)`$ containing that point in its interior, the minimax root-mean-square error for $`T`$ is

```math
\Theta\!\left((1+m\eta^2)^{-1/2}\right).
```

Constants can depend on the neighborhood, the energy gap and the temperature units. They are independent of $`N,m,\eta`$. We prove the claim for $`p`$ because the temperature map is smooth with derivative bounded above and away from zero on this neighborhood.

## Lower bound for adaptive waits and collective measurements

Fix $`a=1/24,\ R=1/3`$ and compare the two values $`\lambda_\pm=1/2\pm\delta`$. Along this fiber,

```math
s=1-R/\lambda,
\qquad p=\frac{a}{(1-R/\lambda)(1-\lambda)}.
```

The derivative of $`p`$ with respect to $`\lambda`$ is $`-1/2`$ at the center, so the population separation is at least a constant times $`\delta`$ for all sufficiently small $`\delta\gt 0`$. For any allowed ratio $`r`$,

```math
a_r=a f_r(\lambda),\qquad R_r=R\lambda^{r-1},\qquad
f_r(\lambda)=\frac{1-\lambda^r}{1-\lambda}.
```

Use a virtual mediator with the same fixed exchange strength $`s_0=1/3`$ in both hypotheses. Its bath after ratio $`r`$ has excited-population offset $`x'_r=a_r/s_0`$ and survival $`\ell'_r=R_r/(1-s_0)`$, with coherence multiplier $`\sqrt{\ell'_r}`$. Its initial excited population is $`a/[s_0(1-R)]`$. The [controlled transfer identity](model.md#transfer-identity) shows exact agreement with the physical protocol. This includes conditional outputs after instruments on past probes.

At $`\lambda=1/2`$ the virtual bath coincides with the physical bath. For $`r\in[1,2]`$, it lies in a uniformly interior set with $`0\lt \ell'_r\lt 1`$ and $`0\lt x'_r\lt 1-\ell'_r`$. Indeed, the two singleton eigenvalues of the unnormalized Choi matrix are $`x'_r`$ and $`1-\ell'_r-x'_r`$, and its remaining block has positive diagonal and determinant $`x'_r(1-\ell'_r-x'_r)`$. By continuity and compactness the virtual Choi matrices remain bounded below by a fixed positive multiple of the identity for $`\lambda`$ sufficiently near $`1/2`$, uniformly in $`r\in[1,2]`$.

For $`r=1`$, the bath is exactly common to both hypotheses. Moreover, the $`\lambda`$ derivative of the virtual Choi matrix vanishes at $`r=1`$ and is smooth in $`r,\lambda`$ on the chosen compact set. Thus the two matrices $`J_{r,+},J_{r,-}`$ differ by $`O(\delta(r-1))`$ in operator norm. Write $`\bar J_r=(J_{r,+}+J_{r,-})/2`$ and $`D_r=(J_{r,+}-J_{r,-})/2`$. For $`\eta\gt 0`$ choose $`b=C\delta\eta`$, with $`C`$ a sufficiently large fixed constant. Then $`J_r^{(0,1)}=\bar J_r\mp D_r/(2b)`$ are Choi matrices of channels. The perturbation preserves the trace-preserving constraint and its norm is smaller than the uniform positivity margin. Choose $`\delta`$ sufficiently small that $`b\le1/4`$. The mixtures with bit-one probabilities $`1/2\pm b`$ are exactly $`J_{r,\pm}`$.

The two hypotheses can now be simulated by the same quantum processor supplied with $`m`$ independent classical program bits, biased by $`+b`$ or $`-b`$. It reads the next bit only when a modified wait is requested and applies the corresponding common channel at the requested $`r`$. The baseline bath and the initial virtual mediator are common. The bit for a wait is fresh even after conditioning on the previous history. Unused bits are discarded. The complete recorded output of any fixed adaptive protocol is therefore a channel of the bit string. Data processing and Pinsker's inequality bound the final measurement's total variation distance by

```math
\sqrt{\tfrac12 m\,D_{\mathrm{KL}}
  (\mathrm{Bern}(1/2+b)\Vert\mathrm{Bern}(1/2-b))}
=O(\sqrt m\,\delta\eta).
```

Set $`\delta=c(1+m\eta^2)^{-1/2}`$ for a sufficiently small fixed $`c\gt 0`$. The two final laws then have variation distance bounded away from one. The two-point testing bound for squared loss gives root-mean-square error at least a constant times the temperature separation. If $`m=0`$ or $`\eta=0`$, the exactly equivalent fixed-cadence outputs give the same constant-order lower bound directly.

## Attainment with two fixed segments

Let $`L=\lfloor(N-1)/2\rfloor`$ and $`K=\min(m,L)`$. Take the last $`K`$ waits at $`r=1+\eta`$ and use nominal waits before them. Measure every emitted probe in its energy basis. The $`N-K`$ probes before the first longer wait form a stationary nominal segment. Estimate the moments

```math
\mu=\frac{a}{1-R},
\qquad w=\mathbb E(Y_jY_{j+1})=\mu a
```

from its click and adjacent-pair means. The resulting estimates are $`\widehat a=\widehat w/\widehat\mu`$ and $`\widehat R=1-\widehat a/\widehat\mu`$, with the denominators and output estimates clipped to fixed interior ranges containing the allowed true values. For the $`K`$ probes following longer waits, use their mean as an estimate of

```math
\nu(a,R,\lambda;r)
=\frac{a f_r(\lambda)}{1-R\lambda^{r-1}}.
```

For this readout the mediator has a classical two-state realization. Forgetting a probe outcome updates its excitation probability by an affine map with multiplier $`R_r`$. A click resets the mediator to ground immediately after the pulse. On the compact parameter neighborhood all $`R_r`$ are bounded above by a fixed constant below one. Conditional expectations of a bounded future one-probe or adjacent-pair observable therefore lose dependence on the current hidden state geometrically in the number of intervening gaps. In particular the covariance at separation $`h\ge2`$ is bounded by a constant times this contraction bound to the power $`h-2`$. Summing covariances gives $`O(1/N)`$ mean-square error for the nominal moments and $`O(1/K)`$ variance for the longer-wait mean, uniformly even with its nonstationary start. That start contributes $`O(1/K)`$ bias by summing the geometric transient in the click probability. Clipping and the interior denominator bounds preserve the nominal $`O(1/N)`$ mean-square rate for $`a,R`$.

At fixed $`a,R`$, the slope of $`\nu`$ with respect to $`\lambda`$ is at least $`c_1\eta`$ on the compact ranges. In fact,

```math
f'_r(\lambda)
=r(r-1)\int_0^1(1-u)(\lambda+(1-\lambda)u)^{r-2}\,du,
```

and the reciprocal denominator of $`\nu`$ is nondecreasing in $`\lambda`$. The derivatives of $`\nu`$ in $`a,R`$ are uniformly bounded. Invert $`\nu(\widehat a,\widehat R,\lambda;r)`$ over a fixed interior $`\lambda`$ interval, clipping the empirical $`\nu`$ to its image. The slope and derivative bounds give

```math
\mathbb E|\widehat\lambda-\lambda|^2
\le \frac{C_1}{\eta^2}\left(\frac1K+\frac1N\right).
```

The ranges can be chosen so that $`\lambda\gt R`$ throughout. Recover $`p=a/[(1-R/\lambda)(1-\lambda)]`$ using the estimates and clip the recovered $`p`$ to the physical temperature interval. This last map is Lipschitz on the chosen ranges. When $`K\eta^2`$ is bounded, a constant estimator on the compact parameter set suffices. For all other cases $`K`$ is comparable to $`m`$, giving the claimed uniform upper bound. At $`r=2`$, the untruncated inversion simplifies to $`\lambda=(\nu-a)/(\nu R+a)`$.

The schedule uses ordinary energy readout and no feedback. The matching lower bound applies even when the intervention times and readout are chosen adaptively.
