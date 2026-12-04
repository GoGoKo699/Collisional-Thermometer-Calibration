# The cost of calibration at weak exchange

Fix nondegenerate intervals $`[p_-,p_+]\subset(0,1/2)`$ and $`[\lambda_-,\lambda_+]\subset(0,1)`$. For a known range parameter $`\epsilon>0`$, the unknown transfer probability lies in $`[\epsilon,2\epsilon]`$. The mediator starts at baseline stationarity. Each of $`N`$ probes enters in the ground state and exchanges with the mediator at the same unknown strength. The nominal wait between probes is $`\tau`$. At most $`m\le N-1`$ waits may be lengthened, each to at most $`(1+\eta)\tau`$ with $`0\le\eta\le1`$. Those choices may depend on the preceding record, with a hard cap of $`m`$ on every history. Arbitrary probe measurements and private quantum memory are available. The wait duration chosen at any step is classical.

There are constants $`c,C,\epsilon_0>0`$, depending only on the two fixed intervals, such that for $`0<\epsilon\le\epsilon_0`$, the optimal squared-error risk for estimating $`p`$ satisfies

```math
\frac{c}{1+m\epsilon^3\eta^2}
\;\le\;
\inf_{\mathrm{protocol}}\;
\sup_{\substack{p\in[p_-,p_+],\;\lambda\in[\lambda_-,\lambda_+]\\s\in[\epsilon,2\epsilon]}}
\mathbb E_{p,s,\lambda}[(\widehat p-p)^2]
\;\le\;
\frac{C}{1+m\epsilon^3\eta^2}.
```

The same order holds for temperature or log temperature. At a known nonzero energy gap, the Gibbs occupation and those temperature coordinates have derivatives bounded above and away from zero on the fixed thermal interval. For $`\eta>0`$, the number of altered waits needed for a sufficiently small fixed RMSE is of order $`\epsilon^{-3}\eta^{-2}`$. The total wait time lies between $`(N-1)\tau`$ and $`(N-1+m\eta)\tau`$.

## Attainment with two wait durations

For $`m\epsilon^3\eta^2\le1`$, a constant estimate suffices. Otherwise use $`K=\min(m,\lfloor(N-1)/2\rfloor)`$ long waits at ratio $`r=1+\eta`$, after a nominal segment of $`L=N-K`$ probes. The $`K`$ additional probes follow the long waits. Measure every probe in the occupation basis. This schedule spends $`K`$ modified waits, with $`K`$ of order $`m`$ and $`L`$ of order $`N`$ in this regime.

Let $`\mu=a/(1-R)`$ be the nominal occupation mean, with $`a=sp(1-\lambda)`$ and $`R=(1-s)\lambda`$. Let $`v`$ be the probability of two adjacent nominal clicks. A click leaves the mediator in its ground state, so the next nominal click has conditional probability $`a`$. Hence $`v=\mu a=\mu^2(1-R)`$. Write $`\widehat\mu`$ for the nominal empirical mean and $`\widehat v`$ for the mean of the adjacent pair indicators. The direct bounds are

```math
\mathbb E(\widehat\mu-\mu)^2\le C\epsilon/L,\qquad
\mathbb E(\widehat v-v)^2\le C\epsilon^2/L.
```

Stationarity and the [Gaussian occupation covariances](gaussian.md#mode-ordering-and-covariance) prove the first bound. For the second, a pair of adjacent clicks occurs with probability of order $`\epsilon^2`$. For pair indicators whose starting indices differ by $`k\ge2`$, conditioning on the first pair resets the mediator immediately after its second click. The occupation recursion gives the conditional probability of the second pair as $`v(1-R^{k-1})`$. Thus disjoint pair indicators have covariance $`-v^2 R^{k-1}`$. Overlapping pairs contribute at most the probability $`\mu a^2=O(\epsilon^3)`$ of three successive clicks. This gives the variance bound for the empirical pair mean.

In a segment with wait ratio $`r`$, the stationary probe occupation mean is

```math
\nu=\frac{s p(1-\lambda^r)}{1-(1-s)\lambda^r}.
```

Let $`\widehat\nu`$ be the long-segment empirical mean. All probe occupations are at most $`2\epsilon`$ in mean. The affine recursion contracts at $`R_r\le\lambda_+`$, so the transient contributes at most $`C\epsilon/K`$ to the empirical bias. The nonpositive occupation covariances give variance at most $`2\epsilon/K`$, and hence $`\mathbb E(\widehat\nu-\nu)^2\le C\epsilon/K`$.

Both true means lie in an interval $`[c_0\epsilon,C_0\epsilon]`$ with fixed positive endpoints after scaling by $`\epsilon`$. Clip their estimates to that interval. Clip the pair estimate to a fixed interval of order $`\epsilon^2`$ containing the true pair probabilities. From $`R=1-v/\mu^2`$, obtain a clipped $`\widehat R`$ with

```math
\mathbb E(\widehat R-R)^2\le\frac{C}{L\epsilon^2}.
```

Here the derivative with respect to the pair probability is $`O(\epsilon^{-2})`$, and the derivative with respect to the single-probe mean is $`O(\epsilon^{-1})`$. The final clipping can use $`[\lambda_-/2,\lambda_+]`$ for $`R`$.

For a stable inversion at weak exchange, use $`d=\lambda-R=s\lambda`$ and estimate $`F=\nu/\mu-1`$ from the ratio of the two clipped means. The ratio estimate has squared error at most $`C/(K\epsilon)`$. The exact formula is

```math
F(R,d;r)=
\frac{d[1-(R+d)^{r-1}]}{(1-R-d)[1-R(R+d)^{r-1}]}.
```

Use the known interval $`I_\epsilon=[\lambda_-\epsilon,2\lambda_+\epsilon]`$ for $`d`$. For $`R\in[\lambda_-/2,\lambda_+]`$ and $`d\in I_\epsilon`$, the quantity $`R+d`$ stays in a fixed compact subinterval of $`(0,1)`$ when $`\epsilon_0`$ is small enough. With $`r=1+\eta`$, the fraction multiplying $`d`$ is bounded above and below by constant multiples of $`\eta`$. Its first derivatives with respect to $`R`$ and $`d`$ are $`O(\eta)`$. This follows by writing $`1-x^\eta=\eta\int_x^1 t^{\eta-1}\,dt`$ and differentiating on the compact interval. Thus $`\partial_d F\ge c\eta`$ and $`|\partial_R F|\le C\eta d`$ throughout the rectangle after reducing $`\epsilon_0`$ if necessary.

With $`\widehat R`$ fixed, project the observed ratio minus one onto $`F(\widehat R,I_\epsilon;r)`$ and invert for $`\widehat d`$. The projection and the two derivative bounds give

```math
\mathbb E(\widehat d-d)^2
\le C\left(\frac{1}{K\epsilon\eta^2}
+\epsilon^2\mathbb E(\widehat R-R)^2\right).
```

Recover $`p`$ by substituting the three estimates into

```math
p=\frac{\mu(1-R)(R+d)}{d(1-R-d)}
```

and clip to its stipulated interval. The derivatives with respect to $`\mu,d`$ are $`O(\epsilon^{-1})`$ and the derivative with respect to $`R`$ at fixed $`d`$ is $`O(1)`$ on the inversion rectangle. Combining the bounds gives squared error at most $`C/(m\epsilon^3\eta^2)`$ in the regime where the schedule is used.

For $`\eta=1`$, three fixed segments at $`r=1,3/2,2`$ provide an alternative based on single-probe means alone. Their reciprocals $`B_r=1/\mu_r`$ satisfy

```math
B_r=\frac1{sp}+\frac1p\frac{\lambda^r}{1-\lambda^r}.
```

The differences $`D_1=B_1-B_{3/2}`$ and $`D_2=B_{3/2}-B_2`$ cancel $`1/(sp)`$. With $`q=\sqrt\lambda`$ they give

```math
\frac{D_2}{D_1}=\frac{q}{1+q^2},
\qquad
p=\frac{q^2/(1-q^2)-q^3/(1-q^3)}{D_1}.
```

Use $`\lfloor m/3\rfloor`$ waits per segment. The clipped reciprocal has Lipschitz constant $`O(\epsilon^{-2})`$, giving mean squared error $`O((m\epsilon^3)^{-1})`$ in each $`B_r`$ for $`m\ge3`$. The positive differences and the strictly increasing map $`q/(1+q^2)`$ can be inverted with fixed Lipschitz constants on the relevant compact ranges.

## A pair of temperatures with a common nominal stream

Choose fixed interior points $`p_0,\lambda_0`$ in the two intervals. Use the reference transfer $`3\epsilon/2`$ to define

```math
a=\tfrac32\epsilon p_0(1-\lambda_0),\qquad
R=(1-\tfrac32\epsilon)\lambda_0.
```

Along the equal-output family set

```math
s(\lambda)=1-\frac R\lambda,\qquad
p(\lambda)=\frac{a}{s(\lambda)(1-\lambda)}
=\frac{a\lambda}{(\lambda-R)(1-\lambda)} .
```

Take retention values $`\lambda^{\pm}=\lambda_0\pm\epsilon\delta`$ for $`0<\delta\le\delta_0`$. One may choose $`\delta_0,\epsilon_0`$ depending only on the fixed intervals so that the two parameter points stay in the prescribed ranges. Indeed $`\lambda-R=\epsilon(3\lambda_0/2\pm\delta)`$ at the two ends of the segment, so $`s(\lambda)`$ lies in $`[\epsilon,2\epsilon]`$ throughout for small enough $`\delta_0`$ and $`\epsilon_0`$. The logarithmic derivative

```math
\frac{p'(\lambda)}{p(\lambda)}
=\frac1\lambda-\frac1{\lambda-R}+\frac1{1-\lambda}
```

is negative with magnitude of order $`\epsilon^{-1}`$ on the segment. Consequently $`|p(\lambda^+)-p(\lambda^-)|`$ is bounded above and below by constant multiples of $`\delta`$. Taking $`\delta_0`$ small keeps the pair in the thermal interval. Their stationary nominal streams agree exactly.

## Compare the channels in a common virtual experiment

Use the [virtual realization](gaussian.md#a-different-hidden-realization-of-the-same-outputs) with a fixed $`s_*\in(0,1-\lambda_+)`$ independent of $`\epsilon`$, such as $`(1-\lambda_+)/2`$. For $`r\in[1,1+\eta]`$ the invariants along the comparison family are

```math
a_r=a\frac{1-\lambda^r}{1-\lambda},\qquad
R_r=R\lambda^{r-1}.
```

The two virtual realizations have the same initial mediator occupation $`a/[s_*(1-R)]`$ and the same nominal bath channel. Across both hypotheses and all admissible waits, the virtual retention $`\lambda_r^*`$ stays in a fixed compact subinterval of $`(0,1)`$. The virtual bath occupation $`p_r^*`$ is bounded above and below by constants times $`\epsilon`$. Differentiation along the comparison family shows that

```math
|\lambda_r^{*,+}-\lambda_r^{*,-}|\le C\epsilon\delta\eta,\qquad
|p_r^{*,+}-p_r^{*,-}|\le C\epsilon^2\delta\eta.
```

The factors $`(1-\lambda^r)/(1-\lambda)`$ and $`\lambda^{r-1}`$ have derivatives in $`\lambda`$ of order $`r-1`$ on the indicated ranges. For the first factor use $`r\int_0^1[\lambda+(1-\lambda)t]^{r-1}\,dt`$. The factor $`a`$ is of order $`\epsilon`$, and the denominator $`1-\lambda_r^*`$ is bounded below. These facts give the two difference bounds. Both differences vanish at $`r=1`$.

All incoming bath occupations, and the common initial virtual mediator occupation, are $`O(\epsilon)`$. The [conditional occupation bound](gaussian.md#occupation-bound-after-conditioning-on-probe-outcomes) then gives $`\Pr(S=1\mid h)\le C\epsilon`$ immediately before a wait, on every history $`h`$ of positive probability under either hypothesis. This applies even when a collective probe measurement was used to select the current wait.

## Bound distinguishability with adaptive timing

A generalized amplitude damping channel with retention $`\ell`$ and occupation $`u`$ is the mixture of pure damping and pure excitation with weights $`1-u`$ and $`u`$. Purify the mixture with an orthogonal flag. In the damping branch the isometry sends $`|0\rangle`$ to $`|0\rangle|0_e\rangle`$ and $`|1\rangle`$ to $`\sqrt\ell|1\rangle|0_e\rangle+\sqrt{1-\ell}|0\rangle|1_e\rangle`$. The excitation branch interchanges the system labels. The two branch isometries use the same environment basis for both hypotheses.

For a selected wait let $`u_\pm=p_r^{*,\pm}`$, $`\ell_\pm=\lambda_r^{*,\pm}`$, $`\phi_\pm=\arccos\sqrt{\ell_\pm}`$, and $`b=\cos(\phi_+-\phi_-)`$. The product of the two flagged isometries $`V_+^\dagger V_-`$ is diagonal on the mediator:

```math
V_+^\dagger V_-=
\sqrt{(1-u_+)(1-u_-)}\operatorname{diag}(1,b)
+\sqrt{u_+u_-}\operatorname{diag}(b,1).
```

For $`D=I-V_+^\dagger V_-`$, the entries are nonnegative. By the bounds on $`u_\pm,\ell_\pm`$,

```math
1-\sqrt{(1-u_+)(1-u_-)}-\sqrt{u_+u_-}
\le C\frac{(u_+-u_-)^2}{\epsilon}
\le C\epsilon^3\delta^2\eta^2,qquad
1-b\le C\epsilon^2\delta^2\eta^2.
```

The first expression equals half the sum of squared differences of the two Bernoulli square-root probabilities. In the ground entry of $`D`$ the additional loss $`1-b`$ is weighted by $`\sqrt{u_+u_-}=O(\epsilon)`$. In the excited entry its weight is at most one. Thus $`D_{00}\le C\epsilon^3\delta^2\eta^2`$ and $`D_{11}\le C\epsilon^2\delta^2\eta^2`$. For a nominal wait $`D=0`$.

Purify the common tester operations and retain the classical histories as branches. Each hypothesis starts in the same virtual purification. Use the flagged bath isometry on its mediator at every wait. Write $`|\psi_{\pm,h}\rangle`$ for the unnormalized branch vectors just before a given wait. The decrease in the sum of branch overlaps at that step is a sum over histories of $`\langle\psi_{+,h}|(D_h\otimes I)|\psi_{-,h}\rangle`$, where $`D_h`$ describes that history's selected wait. By positivity, each absolute value is bounded by the mean of the two quadratic forms with $`D_h`$. On an active branch the conditional occupation bound gives

```math
\langle\psi_{\pm,h}|(D_h\otimes I)|\psi_{\pm,h}\rangle
\le C\epsilon^3\delta^2\eta^2\,\|\psi_{\pm,h}\|^2.
```

The branch weights are the probabilities of those histories under the respective virtual experiment. Summed across all active histories and times, these probabilities give the expected number of altered waits, at most $`m`$ for each hypothesis. Every common instrument preserves the sum of overlaps after adding the new branches. For continuous records, work with branch vector densities under a common reference measure and replace the sums by integrals. An instrument's isometric dilation preserves the corresponding integrated overlap. Telescoping gives

```math
1-\operatorname{Re}\sum_h\langle\psi_{+,h}^{\mathrm{fin}}|\psi_{-,h}^{\mathrm{fin}}\rangle
\le C m\epsilon^3\delta^2\eta^2
```

for the final branch vectors, whose squared norms sum to one under each hypothesis. The trace distance of the accessible outputs is at most the square root of twice the left-hand side. For each branch use

```math
\big\| |v\rangle\langle v|-|w\rangle\langle w|\big\|_1
\le (\|v\|+\|w\|)\|v-w\|.
```

Sum or integrate and apply Cauchy–Schwarz, using the two normalization identities. Tracing purifying registers and performing a final collective measurement cannot increase the distance.

Take $`\delta`$ to be a sufficiently small interval-dependent constant times $`(1+m\epsilon^3\eta^2)^{-1/2}`$. The two hypotheses then have trace distance bounded below one by a fixed amount and temperatures separated by order $`\delta`$ in the chosen coordinate. Assigning an estimate to the nearer of the two true values converts squared error into a binary testing risk. The minimum average testing error is at least half of one minus the trace distance, which yields the stated squared-error lower bound.
