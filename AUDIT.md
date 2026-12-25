# Proof audit

This is a record of internal checks. The six-page manuscript contains the proof. Sections 3 and 4 of the manuscript are separate constructions with local notation.

## 1. Scope and the upper bound

The two null assumptions concern the source set. At $d=1$ the same compact set satisfies both, and the same bounded normalized starlike map sends it to a set of Hausdorff dimension two. Either null assumption would have implied zero length if Pommerenke's proposed implication were true.

A starlike map has $zf'/f$ of positive real part, normalized to 1 at zero. Its Herglotz measure has total mass 1. The bound on the logarithmic potential follows from Schwarz's lemma applied to $f/\|f\|_\infty$. Fatou applies to a nonnegative integrand after adding $\log 2$. The boundary potential is finite pointwise, excluding atoms. For radii $\rho\ge1/2$ the radial integrand is dominated at each fixed boundary point by its boundary value plus an absolute constant. The imaginary part is bounded by the branch choice.

The lift of the image argument is continuous even when the modulus might be discontinuous. For the imaginary kernel $-2\arg(1-e^{iu})$, a continuous increase of $u$ contributes slope $-1$ between jumps and a jump of $2\pi$ at a multiple of $2\pi$. The linear angular term cancels the slope after integration. This gives the sector bound without assuming boundary continuity of a general map. A sector of fixed radius and small angle $\eta$ can be covered along its central radius by $O(1/\eta)$ balls of radius comparable to $\eta$. Short chordal covers and arc covers give equivalent null tests.

## 2. Limits of the logarithmic kernels

With $K=K_{m,c}$, $\rho=1-e^{-m}$ and $u=t-c$, differentiation gives

$$
\operatorname{Re}(e^{it} K'(e^{it}))=\frac{P_\rho(u)-1}{2m}.
$$

Inside the disk the analogous formula has $\rho|z|$ in place of $\rho$. The summability of $\sum a/m$ makes the derivatives of the partial boundary angles Cauchy in $L^1$, because $\int_0^{2\pi}P_\rho=2\pi$. The angles converge uniformly. Passing to the limit in the integral of each derivative gives absolute continuity and (2). The uniform positive lower bound implies strict increase. The angle winds once and the boundary radius is everywhere positive. The argument principle on circles tending to the boundary identifies the image with the inside of this Jordan curve. All smallness requirements are met by decreasing a single positive $\lambda$ after constructing $H$.

## 3. Prescribed Borel set

An uncountable Borel subset of the circle meets some short arc in an uncountable Borel set. The classical perfect set theorem supplies a compact perfect subset. All chosen closed intervals contain a point of that subset in their interior. Perfectness guarantees two more distinct centers in the interior. Their limit points stay in the subset.

On even levels the target increases by either $b_n$ or $2b_n$. The inherited error is at most $b_n/4$. Thus every coefficient is positive. The off-disk kernel bound is a uniform limit on a compact set away from the individual peak. Only finitely many centers are involved at any one level. The order of choices is centers, disjoint disks, common kernel parameter, then small child intervals. The correction has norm at most $2(9/4)b_n+b_n/16<5b_n$. On odd levels no correction is needed.

Different fixed sequences of odd digits give disjoint compact images by boundary injectivity. Each has length at least $e^{2\lambda}-e^\lambda>0$. In a finite measure space there are at most countably many disjoint measurable sets of positive measure, by sorting them according to a positive lower bound on their measures. A countable cover by sets of finite Hausdorff length would give the same conclusion. One can take Borel hulls of the covering sets. This contradiction proves the stronger claim.

## 4. Geometry of the explicit Cantor construction

Here $B_n\ge 2B_{n-1}$, $m_n=3B_n/4$ and $w_n=e^{-m_n}$. For $n\ge1$,

$$
r_n/w_n=e^{-B_n/4}\le e^{-16},\qquad
w_n/r_{n-1}\le e^{-B_n/4}.
$$

The minimal value of $B_1$ is 64. Two subtrees separating immediately after a common prefix of length $k$ have mutual angular distances between $r_k-2r_{k+1}$ and $r_k+2r_{k+1}$. In the initial arc chordal and angular distances are comparable. For a general point in the closed disk, choose a nearest center on the circle at the specified level. Its distance to any other center is at most twice the distance of that other center to the given point. The estimate used in Section 4 follows from

$$
|1-\rho z|^2-\rho|1-z|^2=(1-\rho)(1-\rho|z|^2)\ge0.
$$

In a depth-$n$ cover, pairs from the same cylinder have mass $\sum_v p_v^2\ge2^{-n}$ under any product probability $\mu\times\mu$ supported on the set. On those pairs the shifted logarithmic kernel is at least $B_n$, and elsewhere it is nonnegative. The bound $2^{-n}B_n\to\infty$ proves infinite energy for every probability, which is exactly the required capacity test. Separately, the $h_d$ cover cost is $O((n+1)^{-d})$.

## 5. The estimate that needs cancellation

For a branch $\omega$, the kernel with the same length-$n$ prefix has real part $1+O(1/m_n)$. Every other kernel has real part $B_k/m_n+O(1/m_n)$ where $k$ is the common prefix length. In the replacement model, sibling signs cancel except in the one pair containing $\omega|_n$. Its residual is $b_n\theta_n(1-B_{n-1}/m_n)(2\omega_n-1)$, explaining the denominator and the choice of square positions.

A bound on the total approximation error would not by itself imply (4). For two branches agreeing through level $N$, the first $N$ levels and later centers outside their common interval have **identical replacement values** on both branches. The oscillation of their true contributions is bounded using derivatives, respectively by $2S e^{-B_N/4}$ and $C S e^{-B_N+B_{N-1}}$. Only the $2^{n-N}$ centers inside the common interval at each later level need the individual approximation errors. Their sum is $O(2^{-N/d})$ even when $d=1$, because $\sum b_n/(n+1)$ converges.

## 6. Angular separation and the dimension estimate

Between points of opposite children, the subinterval used on page 5 has width at least $w_n/2$. On it the denominator of $P_{1-w_n}$ is at most $w_n^2+u^2\le2w_n^2$ and its numerator is at least $w_n$. All other Poisson contributions are nonnegative. The constant part of the derivative is positive. This gives the stated lower bound for the actual argument difference, with no cancellation. Restricting the total argument range to less than $\pi$ prevents wraparound.

A ball at scale $\delta_N$ meets at most one cylinder of mass $2^{-N}$. Its possible log radii occupy an interval of length $O(\delta_N)$ by the uniform lower bound on the radius. Equation (4) enlarges that interval for the ideal binary series to length $O(2^{-N/d})$. This step uses an oscillation bound only, with no independence assumption on the error. The conditional density of the ideal series is $4\cdot 2^{\lfloor\sqrt N\rfloor}$. Multiplication by $2^{-N}$ gives (5). The estimate at the next scale extends the result to arbitrary radii. The constants may depend on fixed $d$ and $\lambda$.

## 7. What the computation covers

The standard-library script checks 24,570 rows for $d=1,1/2,1/4$ and levels 1 through 12. It evaluates the algebraic replacement model by direct prefix comparisons or independent sums of sibling subtrees. It also counts 131,071 conditional histograms across all prefixes of length at most 16 using the binary digits at square positions. All comparisons are exact. These finite tests do not establish the analytic estimates, capacity or Hausdorff dimension.
