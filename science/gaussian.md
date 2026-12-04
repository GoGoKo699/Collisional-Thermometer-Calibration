# A fermionic representation of the probe stream

Let $`p`$ be the thermal excited-state probability, $`s=\sin^2\theta`$ the probe transfer probability with $`0<\theta<\pi/2`$, and $`\lambda=e^{-\Gamma\tau}`$ the population retention of the mediator over the nominal wait $`\tau`$. The wait after probe $`i`$ is $`r_i\tau`$. Define

```math
a_r=s p(1-\lambda^r),\qquad R_r=(1-s)\lambda^r.
```

These formulas use the interaction picture of the resonant qubits. During a wait, the mediator population $`z`$ becomes $`\lambda^r z+p(1-\lambda^r)`$ and the coherence is multiplied by $`\lambda^{r/2}`$. The input probes are in the ground state and the mediator starts in the baseline stationary state unless specified otherwise.

## Mode ordering and covariance

Use the qubit occupation basis for the fermion modes. After each collision the chronological probe modes $`A_1,\ldots,A_i`$ precede the mediator mode $`S`$. Insert the next vacuum probe immediately before $`S`$. The insertion preserves the occupation basis signs because the new occupation is zero. The exchange gate on the adjacent pair has Hamiltonian proportional to $`f_A^\dagger f_S+f_S^\dagger f_A`$ in this ordering. It acts as the identity on the zero- and two-excitation sectors and as a partial iSWAP on the one-excitation sector.

To implement the wait, append a mode $`B`$ after $`S`$ in the diagonal occupation state with mean $`p`$. Apply the same adjacent-mode exchange to $`S,B`$, now with retention $`\lambda^r`$, and trace out $`B`$. The resulting channel has the population and coherence actions given above. Tracing the last mode restricts the covariance to the retained modes. These insertions, exchanges, and partial traces preserve number-conserving fermionic Gaussian states. The initial diagonal mediator state is itself Gaussian. The representation therefore applies to the actual joint qubit density matrix of the outputs and mediator for any fixed wait schedule.

Let $`z_i`$ be the mediator occupation immediately before probe $`i`$, and $`\mu_i=s z_i`$ the mean occupation of that probe upon emission. Then

```math
\mu_{i+1}=a_{r_i}+R_{r_i}\mu_i.
```

Use the one-particle covariance convention $`C_{ij}=\operatorname{Tr}(\rho f_j^\dagger f_i)`$ in the ordered occupation basis. Immediately after collision $`i`$, the probe's amplitude from the incoming mediator is $`-i\sqrt{s}`$ and the mediator's retained amplitude is $`\sqrt{1-s}`$. Propagation to each subsequent collision multiplies the mediator amplitude by $`\sqrt{R_{r_k}}`$. The vacuum probe inputs and fresh independent bath modes give no cross term with the earlier output. The resulting output covariance is real in this convention and obeys

```math
C_{ii}=\mu_i,\qquad
C_{ij}=\mu_i\prod_{k=i}^{j-1}\sqrt{R_{r_k}}\quad(i<j).
```

At baseline stationarity $`\mu_i=\mu=a_1/(1-R_1)`$, so $`C_{ij}=\mu R_1^{|i-j|/2}`$. The full stationary probe state at every finite length is determined by $`(a_1,R_1)`$. Conversely, occupation readout of adjacent outputs determines the two invariants. Wick's rule gives $`P(11)=\mu^2(1-R_1)=\mu a_1`$, and a single occupation has mean $`\mu`$. For any deterministic schedule and distinct $`i,j`$, the same rule gives

```math
\operatorname{Cov}(Y_i,Y_j)=-|C_{ij}|^2
```

for the two binary occupation outcomes.

## A different hidden realization of the same outputs

Fix an exchange probability $`s_*`$ and introduce virtual bath parameters

```math
\lambda_r^*=\frac{R_r}{1-s_*},\qquad
x_r^*=\frac{a_r}{s_*},\qquad
p_r^*=\frac{x_r^*}{1-\lambda_r^*}.
```

Whenever $`0<\lambda_r^*<1`$ and $`0\le p_r^*\le1`$, these are valid generalized amplitude damping channels. Start the virtual mediator at excited occupation $`\mu_1/s_*`$, when this lies in $`[0,1]`$. The virtual and physical streams have the same $`\mu_i`$ and $`R_{r_i}`$ at all steps, so their output density matrices agree for each fixed choice of waits. A virtual channel can have a different bath occupation at different waits. It represents the original experiment on the accessible probes.

Consider an adaptive protocol that uses private memory and operations on emitted probes to select a classical wait duration. Fix a history up to a specified step and use the waits on that history as a deterministic schedule. The conditional operations for that history act on probes after emission. They commute with all subsequent gates on the mediator and fresh modes. The unnormalized accessible state on this history is the same history's completely positive map applied to the fixed-schedule probe output state, with private memory initialized independently. This identifies the entire adaptive protocol's accessible output under the two realizations. The same argument, retaining $`S`$ in the fixed-schedule state, expresses the mediator's conditional state in either realization by a positive effect on the earlier probe outputs. These facts allow arbitrary probe instruments, including collective measurements on previously emitted probes.

## Occupation bound after conditioning on probe outcomes

Suppose a frozen schedule has a Gaussian state on the earlier probes $`A`$ and the final mediator $`S`$, with covariance $`0\preceq C\preceq d I`$ for $`d<1`$. Put

```math
B=C(I-C)^{-1}
=\begin{pmatrix}B_A&b\\ b^\dagger&u\end{pmatrix},
\qquad
\mathcal F(M)=\bigoplus_{k\ge0}\wedge^k M.
```

Here $`\mathcal F(M)`$ acts on the finite Fock space and its vacuum block is $`1`$. Diagonalizing $`C`$ gives the density matrix $`\rho=\det(I-C)\mathcal F(B)`$, also when $`C`$ has zero eigenvalues. Write $`G=\langle0|\rho|0\rangle_S`$ and $`E=\langle1|\rho|1\rangle_S`$. In the same scalar normalization their block formulas are

```math
G=\det(I-C)\mathcal F(B_A),\qquad
E=\det(I-C)\,u\,\mathcal F(B_A-bb^\dagger/u)
\quad(u>0).
```

To see the second identity, an entry in the $`k`$-probe occupation sector is the determinant of the submatrix with the chosen $`k`$ row and column indices and with $`S`$ included as the final row and column. Taking the Schur complement of the scalar $`u`$ gives the displayed minor. When $`u=0`$, positivity of $`B`$ gives $`b=0`$ and $`E=0`$.

The Schur complement lies between zero and $`B_A`$ in positive matrix order. For positive $`M\preceq M'`$, tensoring positive factors gives $`M^{\otimes k}\preceq(M')^{\otimes k}`$, and compression to the antisymmetric subspace preserves this order. Hence

```math
E\preceq uG,\qquad 0\le u\le\frac{d}{1-d}.
```

For any probe effect $`F`$ with nonzero probability, the conditional mediator excitation obeys

```math
\Pr(S=1\mid F)
=\frac{\operatorname{Tr}(FE)}{\operatorname{Tr}(F(G+E))}
\le\frac{u}{1+u}\le d.
```

This bound holds on adaptive classical histories of positive probability by the frozen schedule argument, or almost surely for continuous outcome records by applying the inequality to the probe effect density for each history. In particular, if every incoming bath and mediator mode has occupation at most $`d`$, the covariance remains bounded by $`dI`$ throughout a fixed schedule. The vacuum insertions and independent bath insertions form direct sums, passive exchanges conjugate the covariance by a one-particle unitary, and tracing a last mode takes a principal submatrix.

Sources for the Gaussian formalism are [Bravyi, *Lagrangian representation for fermionic linear optics*](https://arxiv.org/abs/quant-ph/0404180) and [Peschel, *Calculation of reduced density matrices from correlation functions*](https://arxiv.org/abs/cond-mat/0212631). The application to the exchange thermometer and the conditional occupation bound above use the explicit mode order of this experiment.
