# Adaptive block decomposition and the integrated full inertia

Batch-97 update: the [almost-full block source theorem](core-almost-full-block-source.md) makes the hierarchy a necessary geometry for the actual low source with rank deficit $O(N/\log N)$ and a polynomial full compressed gap. Its transition-weighted cutoff pays the original Gram, form and charge-source errors. The [irreducible balanced fiber](core-irreducible-fiber-inertia.md) shows that even a uniform full rescaled inertia gap does not force positivity of the joint multiplication comparison.

Batch-96 update: the [actual heat/source bridge](core-actual-heat-source-bridge.md) turns the paid tube volume into a genuine local Dirichlet gap and a source restriction. Its retained domain has an actual compression of rank greater than $N/4$ with full gap at least $2^{-28}$, and the corresponding original-inertia eigenvalue count. The global spectral statement retains the native cap margin; the remaining heat capacity is still open.

Batch-95 update: the [physical parameter theorem](core-chronological-compressed-phase.md) retains the dependence of $a_{\rm h}$ and the Gaussian radius on heat time. In its fixed-$\ell$ small-time application, the paid flag-volume condition forces $a_{\rm h}\epsilon\to0$; at fixed oscillator frequency and large time, $a_{\rm h}\to0$. The complete variational polar certificate also has an explicit clipping region. The integrated theorem below remains valid, but its fixed-radius strong-parameter limit is not by itself a physical heat gain.

## Result and scope

Every tuple in a fixed native matrix cap admits a block decomposition whose discarded off-block part is small and whose retained blocks have a quantified internal inertia gap. The threshold scales with the squared relative block rank. This scaling makes the total pinching error proportional to the actual flag dimension, without a logarithmic rank loss.

Combining the decomposition with the [complete flag-volume estimate](core-flag-tube-volume.md) gives an integrated determinant estimate for the full inertia of the original tuple. In particular, for the inverse square root determinant and fixed matrix-cap and Gaussian-radius parameters, its extensive decay is at least $(2/9)\log a$ as the determinant parameter $a$ grows. The finite-rank estimate permits $a$ to grow with $N$.

The decomposition also yields a two-component invariant source localization with an exact Gram identity and an explicit IMS cost. The heat interface retains the original quartic and fermion trace at their original time. The explicit dimension cost of the companion [full-displacement determinant theorem](core-full-inertia-determinant.md) is paid. No strict total capacity or source capture in a favorable component is asserted. These batch-94 derivations await independent review.

## Normalization

Let $\mathcal Y_N$ be the real Euclidean space of nine traceless Hermitian $N\times N$ matrices. Write

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
|y|^2=\sum_{i=1}^9\operatorname{Tr}(y_i^2),\\
\tau(y)=\left\|\sum_i y_i^2\right\|_{\mathrm{op}}^{1/2},
\qquad
\mathcal K_M=\{y:\tau(y)\le M/\sqrt N\},\\
Y_i=\sqrt N\,y_i,\qquad
\sum_iY_i^2\preceq M^2I_N,\\
\langle A,\Lambda_yA\rangle
=\sum_i\|[A,y_i]\|_{\mathrm{HS}}^2.
\end{gathered}
\tag{1}
$$

The inertia acts on the real Hermitian color space, with the same determinant on its complexification. Its identity direction contributes a factor one to $\det(I+aN\Lambda_y)$, so either the full matrix space or its traceless part may be used in that determinant.

Fix $\epsilon>0$. For a block projection $P$ of rank $n\ge2$, define the complete internal gap

$$
g(P)=
\inf_{\substack{A=A^*,\ A=PAP\\
\operatorname{Tr}A=0,\ A\ne0}}
\frac{\sum_i\|[A,PY_iP]\|_{\mathrm{HS}}^2}
{\|A\|_{\mathrm{HS}}^2}.
\tag{2}
$$

Extra commutant directions count as zero eigenvalues in (2). The quantity is not the least strictly positive eigenvalue. A rank-one block requires no gap condition. Every compression retains the cap, since $\sum_i(PY_iP)^2\preceq P(\sum_iY_i^2)P\preceq M^2P$.

## A spectral cut inside one block

The elementary cut estimate used below is

$$
\boxed{
g(P)<\epsilon(n/N)^2
\ \Longrightarrow\
\exists\,Q\le P,\quad
1\le k:=\operatorname{rank}Q\le n/2,\quad
\sum_i\|[Q,PY_iP]\|_{\mathrm{HS}}^2
\le 2M\sqrt\epsilon\,\frac{nk}{N}.
}
\tag{3}
$$

Here is a proof including the normalization. Choose a traceless Hermitian $A$ in the block whose Rayleigh quotient is below $\epsilon(n/N)^2$, and diagonalize it there. With $Z_i=PY_iP$, put

$$
w_{ab}=\sum_i|(Z_i)_{ab}|^2,\qquad
\sum_bw_{ab}\le M^2,\qquad
\mathcal E(f)=\frac1n\sum_{a,b}w_{ab}(f_a-f_b)^2,
\qquad
\tau_n(f^2)=\frac1n\sum_af_a^2.
\tag{4}
$$

Choose a median $c$ of the eigenvalues of $A$. The positive and negative parts of $A-cI$ each have support of size at most $n/2$. Their energies sum to at most $\mathcal E(A)$, while their squared norms sum to $\tau_n(A^2)+c^2$. Hence one nonzero part, denoted $f\ge0$, satisfies

$$
|\operatorname{supp}f|\le n/2,\qquad
\mathcal E(f)\le\epsilon(n/N)^2\tau_n(f^2).
\tag{5}
$$

For $Q_t=\mathbf1_{\{f^2>t\}}$, the discrete coarea formula and Cauchy--Schwarz give

$$
\begin{aligned}
\int_0^\infty\tau_n(Q_t)\,dt
&=\tau_n(f^2),\\
\int_0^\infty\mathcal E(Q_t)\,dt
&=\frac1n\sum_{a,b}w_{ab}|f_a^2-f_b^2|\\
&\le
\mathcal E(f)^{1/2}
\left[\frac1n\sum_{a,b}w_{ab}(f_a+f_b)^2\right]^{1/2}\\
&\le2M\sqrt{\mathcal E(f)\tau_n(f^2)}.
\end{aligned}
\tag{6}
$$

The last inequality uses the row-sum bound in (4), symmetry of $w$, and $(u+v)^2\le2(u^2+v^2)$. Taking the ratio of the two integrals produces a nonzero $Q_t$ with $\mathcal E(Q_t)/\tau_n(Q_t)\le2M\sqrt\epsilon\,n/N$. Since $\tau_n(Q_t)=k/n$ and the unnormalized commutator energy is $n\mathcal E(Q_t)$, this is (3).

Splitting the block into $Q$ and $P-Q$ removes exactly its two off-diagonal rectangles. Their total native squared norm is the commutator energy divided by $N$. Thus a split into ranks $l,r$, with $k=\min(l,r)$ and $n=l+r$, has error

$$
\delta_{\mathrm{cut}}^2
\le2M\sqrt\epsilon\,\frac{nk}{N^2}
\le2M\sqrt\epsilon\,\frac{2lr}{N^2}.
\tag{7}
$$

Neither a spectral gap between the matrices themselves nor separation of their block centers is used.

## The terminating hierarchy

Start with $P=I_N$. Whenever a current block of rank $n\ge2$ has $g(P)<\epsilon(n/N)^2$, split it using (3). Stop on every other block. After at most $N-1$ splits this gives mutually orthogonal projections $P_j$ with ranks $n_j$ and sum $I_N$. Put

$$
\begin{gathered}
\alpha_j=n_j/N,\qquad
q=N^2-\sum_jn_j^2,\qquad
s=\sum_j\alpha_j^2=1-q/N^2,\\
z_i=\sum_jP_jy_iP_j,\qquad
g(P_j)\ge\epsilon\alpha_j^2\quad(n_j\ge2).
\end{gathered}
\tag{8}
$$

The block centers are retained, including all relative scalar centers compatible with the original global trace constraint. The successive removed rectangles are orthogonal in Hilbert--Schmidt space. Also $q=2\sum_{\mathrm{cut}}lr$, because each split lowers the sum of squared leaf ranks by $2lr$. Summing (7) therefore proves

$$
\boxed{
|y-z|^2\le2M\sqrt\epsilon\,\frac q{N^2}.
}
\tag{9}
$$

If the initial gap is already at least $\epsilon$, there is one block and $q=0$. Exactly reducible tuples can undergo zero-cost splits. Such tuples are included; no generic irreducibility assumption is used. The proof only asserts existence of a hierarchy for each tuple. The volume and source arguments below use invariant distance functions and do not require a measurable selection of the cuts.

## The full inertia of the original tuple

Let $\mathcal S$ be the direct sum of the Hermitian traceless color spaces supported on the final blocks. For $A\in\mathcal S$, $[A,z_i]$ is block diagonal and $[A,y_i-z_i]$ is off-block. Their orthogonality gives

$$
\langle A,N\Lambda_yA\rangle
\ge\sum_j\epsilon\alpha_j^2\|P_jAP_j\|_{\mathrm{HS}}^2,
\qquad A\in\mathcal S.
\tag{10}
$$

This is a compression inequality on $\mathcal S$, not a claim that the displayed block operator is bounded by $N\Lambda_y$ on the whole color space. The determinant lower bound follows from eigenvalue interlacing for the compression and monotonicity of the determinant on positive matrices:

$$
\det(I+aN\Lambda_y)
\ge\prod_j(1+a\epsilon\alpha_j^2)^{n_j^2-1},
\qquad a>0.
\tag{11}
$$

Rank-one blocks contribute exponent zero. Thus small inertia eigenvalues outside the retained block spaces do not erase the stiff directions in (11).

Set $c=a\epsilon$. The function $f(u)=u\log(1+cu^2)$ is increasing and convex for $u\ge0$, since

$$
f''(u)=\frac{2cu(3+cu^2)}{(1+cu^2)^2}\ge0.
\tag{12}
$$

Apply Jensen with weights $\alpha_j$, whose sum is one. Since $\sum_j\alpha_j^2=s$ and the number of blocks is at most $N$, (11) yields

$$
\boxed{
\log\det(I+aN\Lambda_y)
\ge N^2s\log(1+cs^2)-N\log(1+c).
}
\tag{13}
$$

For $0<\theta<1$, every hierarchy with $q<\theta N^2$ therefore gives, for any $p>0$,

$$
\det(I+aN\Lambda_y)^{-p}
\le D_{N,p}(c,\theta)
:=(1+c)^{pN}
[1+c(1-\theta)^2]^{-p(1-\theta)N^2}.
\tag{14}
$$

The harmless finite-rank correction in (13) could instead be bounded by $c$, using $\sum_j\log(1+c\alpha_j^2)\le c\sum_j\alpha_j^2\le c$. The displayed $N\log(1+c)$ form is convenient when $a$ grows with rank.

## Paying every block profile

Let $\mu_{N,R}$ denote either normalized Euclidean volume on the ball of radius $R$ in $\mathcal Y_N$, or the isotropic Gaussian with covariance $R^2/(9d)$. For a profile $\boldsymbol n=(n_j)$, let $e_{\boldsymbol n}(y)$ be distance to its orbit-saturated block-diagonal locus. Define

$$
\begin{gathered}
\eta^2=2M\sqrt\epsilon,\qquad
C_{\mathrm{flag}}=64\pi(9/8)^9e^{9/2},\\
B= C_{\mathrm{flag}}\frac M R\left(\frac\eta R\right)^8
=16C_{\mathrm{flag}}\frac{M^5}{R^9}\epsilon^2,\\
\mathcal B_{\epsilon,\theta}
=\mathcal K_M\cap
\bigcup_{\boldsymbol n:\ q\ge\theta N^2}
\left\{y:e_{\boldsymbol n}(y)\le\eta\frac{\sqrt q}{N}\right\}.
\end{gathered}
\tag{15}
$$

The companion [flag theorem](core-flag-tube-volume.md#summing-every-profile) proves that, if $0<\epsilon\le M^2/4$ and $B<1$, then

$$
\mu_{N,R}(\mathcal B_{\epsilon,\theta})
\le\min\{1,\ 2^{N-1}B^{\theta N^2}\}.
\tag{16}
$$

Its flag cover costs the actual dimension $q$, while the fixed-flag normal space has dimension $9q$. This gives the eighth power in (15). All ordered profiles have already been summed in the factor $2^{N-1}$; no additional permutation or chart count enters.

Every $y\in\mathcal K_M\setminus\mathcal B_{\epsilon,\theta}$ has a hierarchy satisfying $q<\theta N^2$, by (9). The integrand below is at most one on the bad set. Combining (14) and (16) proves the finite-rank integrated theorem:

$$
\boxed{
\begin{aligned}
I_{N,p}(a;M,R)
&:=\int_{\mathcal K_M}
\det(I+aN\Lambda_y)^{-p}\,d\mu_{N,R}(y)\\
&\le
D_{N,p}(a\epsilon,\theta)
+2^{N-1}
\left(16C_{\mathrm{flag}}\frac{M^5}{R^9}\epsilon^2\right)^{\theta N^2}.
\end{aligned}
}
\tag{17}
$$

The right side may always be replaced by its minimum with one. This proof is uniform in the positive parameters satisfying its stated inequalities. There is no assumption that most tuples possess a uniform minimum gap.

For fixed $a,M,R,p,\epsilon,\theta$, (17) gives

$$
\limsup_{N\to\infty}\frac1{N^2}\log I_{N,p}
\le
-\min\left\{
p(1-\theta)\log[1+a\epsilon(1-\theta)^2],
\ \theta\log(1/B)
\right\}<0.
\tag{18}
$$

Thus the full determinant has a positive extensive integrated deficit for every fixed $a>0$. The cost of translating that determinant into a Haar estimate is separate.

## A uniform large-parameter consequence

Fix $M,R>0$ and set

$$
\epsilon_0=
\min\left\{\frac{M^2}{4},
\frac{R^{9/2}}{8\sqrt{C_{\mathrm{flag}}}M^{5/2}}\right\},
\qquad
\epsilon(a)=\epsilon_0(1+a)^{-1/3},
\qquad c=a\epsilon(a).
\tag{19}
$$

Then $B\le\frac14(1+a)^{-2/3}$. Taking $p=1/2$ and $\theta=1/3$ in (17) gives the explicit bound

$$
\boxed{
I_{N,1/2}(a;M,R)
\le
(1+c)^{N/2}(1+4c/9)^{-N^2/3}
+2^{N-1}4^{-N^2/3}(1+a)^{-2N^2/9}.
}
\tag{20}
$$

In particular, for every sequence $a_N\to\infty$,

$$
\boxed{
\limsup_{N\to\infty}
\frac{\log I_{N,1/2}(a_N;M,R)}
{N^2\log a_N}
\le-\frac29.
}
\tag{21}
$$

Indeed $\log c/\log a\to2/3$, and the $N\log(1+c)$ and profile-count terms are negligible after this normalization. The proof uses the finite-rank bound (20), so it does not exchange an optimization with a fixed-parameter rank limit.

For completeness, taking $\theta=\sqrt p/(\sqrt p+\sqrt2)$ and $\epsilon(a)=\epsilon_0(1+a)^{-\theta}$ balances the two powers in (17) and gives

$$
\limsup_{N\to\infty}
\frac{\log I_{N,p}(a_N;M,R)}
{N^2\log a_N}
\le
-\frac{2p}{(\sqrt p+\sqrt2)^2}.
\tag{22}
$$

The fixed $M,R$ premise matters in (21)--(22). When a physical heat parameter changes the oscillator radius, the finite-rank formula (17), with that actual radius, is the applicable statement.

## The physical heat interface

Use the original physical Dirichlet operator $D_\Omega=-h^2\Delta_\Omega^D+2U+2\Phi$ on a gauge-invariant open domain $\Omega\subset\mathcal K_M$. At native time $\beta=td$, take $\ell=2t\omega>0$ and define

$$
\begin{gathered}
Z_F(y,t)=\operatorname{Tr}_{\mathcal F_N}e^{-2td\Phi(y)},\\
\mathcal W_{t,\omega}(y)
=e^{td[\omega^2|y|^2-2U(y)]}Z_F(y,t),\\
R_\omega^2=\frac9{2\omega\tanh(\ell/2)},\qquad
Z_{\mathrm{osc}}=(2\sinh(\ell/2))^{-9d},\\
q_{\mathrm{heat}}=\frac{\ell d}{4t\sinh\ell},
\qquad a_{\mathrm{heat}}=\frac{q_{\mathrm{heat}}}{3N^2}.
\end{gathered}
\tag{23}
$$

The accepted [correlated physical diagonal](core-correlated-gauge-heat.md) gives a normalized factor $\Gamma_{t,\ell}(y)\in[0,1]$ and the exact Golden--Thompson majorant

$$
\operatorname{Tr}_{\mathrm{phys}}e^{-tdD_\Omega}
\le\mathcal C_N(t,\ell;\Omega)
:=
Z_{\mathrm{osc}}\int_\Omega
\mathcal W_{t,\omega}(y)\Gamma_{t,\ell}(y)
\,d\nu_{N,R_\omega}(y).
\tag{24}
$$

Here $\Gamma$ is the trace of the positive physical oscillator diagonal against the original positive fermion exponential, divided by the ordinary scalar oscillator diagonal and $Z_F$. Before taking an absolute value, it contains the actual bosonic displacement and thermal color character in the same gauge integral.

Taking the absolute value of that character and bounding its normalized magnitude by one, the [full-inertia theorem](core-full-inertia-determinant.md#spectral-consequence-and-its-cost) at its fixed parameters $\rho=1/2$, $\epsilon_{\mathrm{polar}}=1$, and $a_{\mathrm{polar}}=96$ gives

$$
\begin{gathered}
0\le\Gamma_{t,\ell}(y)
\le\min\left\{
1,\ C_N(96)\det(I+a_{\mathrm{heat}}N\Lambda_y)^{-1/2}
\right\},\\
C_N(96)=
2e^{N^2}96^{N^2/2}
2^{N(N-1)/2}\pi^{-N/2}N^{-N^2/2}
\prod_{j=1}^N\Gamma(j),\\
\frac{\log C_N(96)}{N^2}
\longrightarrow\frac14+\frac12\log192.
\end{gathered}
\tag{25}
$$

The original full fermion trace remains in $\mathcal W$ at time $td$. No fermion time is changed. The stronger companion estimate retaining the mixedness commutator matrix can replace (25); its additional positive matrix can only increase the determinant used here.

Let $B$ and $\mathcal B_{\epsilon,\theta}$ in (15) use the actual radius $R_\omega$, and let $D=D_{N,1/2}(a_{\mathrm{heat}}\epsilon,\theta)$. Splitting the one physical integral into that bad set and its complement proves

$$
\boxed{
\begin{aligned}
\mathcal C_N(t,\ell;\Omega)
\le Z_{\mathrm{osc}}\bigg[
&\min\{1,C_N(96)D\}
\int_{\Omega\setminus\mathcal B_{\epsilon,\theta}}
\mathcal W_{t,\omega}\,d\nu_{N,R_\omega}\\
&+
\operatorname*{ess\,sup}_{\Omega\cap\mathcal B_{\epsilon,\theta}}
\mathcal W_{t,\omega}\,
\min\{1,2^{N-1}B^{\theta N^2}\}
\bigg].
\end{aligned}
}
\tag{26}
$$

The second term is zero when its domain is empty. A simpler, sometimes weaker version is

$$
\mathcal C_N(t,\ell;\Omega)
\le
Z_{\mathrm{osc}}\,
\operatorname*{ess\,sup}_{\Omega}\mathcal W_{t,\omega}\,
\min\{1,C_N(96)I_{N,1/2}(a_{\mathrm{heat}};M,R_\omega)\}.
\tag{27}
$$

Equations (26)--(27) pay the full spatial, scalar, oscillator and Fock factors. They bound an ordinary physical Dirichlet realization. For a proper constant-color form restriction, first use min--max to enlarge to the uncompressed physical domain. A compressed fermion exponential is not replaced by a Gaussian formula.

At $\ell=0$, take $\Omega\subset B(R)$, $q_{\mathrm{heat}}=d/(4t)$ and $a_{\mathrm{heat}}=d/(12tN^2)$. Replace the normalized oscillator Gaussian by normalized Euclidean volume on $B(R)$, replace $Z_{\mathrm{osc}}$ by $(4\pi th)^{-9d/2}\operatorname{Vol}B(R)$, and replace $\mathcal W$ by $e^{-2tdU}Z_F$. The same proof then applies directly.

The logarithmic determinant gain in (21) eventually exceeds the fixed dimension cost in (25) when its hypotheses hold. This observation alone does not establish a favorable physical phase: $a_{\mathrm{heat}}$, $R_\omega$ and the scalar/Yukawa terms are coupled through $t,\ell$.

## Source localization

The hierarchy need not be turned into a discontinuous choice of block projection. For the nonempty finite collection of profiles with $q\ge\theta N^2$, define the invariant distance

$$
f_\theta(y)=
\min_{\boldsymbol n:\ q\ge\theta N^2}
\frac{N\,e_{\boldsymbol n}(y)}{\sqrt q},
\qquad
\operatorname{Lip}(f_\theta)\le\theta^{-1/2}.
\tag{28}
$$

If the collection is empty, take the good cutoff identically one and the bad cutoff zero; the following localization cost is then zero. Otherwise define

$$
\begin{gathered}
\vartheta(y)=\frac\pi2
\min\left\{1,\max\left\{0,\frac{f_\theta(y)-\eta}{\eta}\right\}\right\},\\
\chi_{\mathrm{bad}}=\cos\vartheta,\qquad
\chi_{\mathrm{good}}=\sin\vartheta,\qquad
\chi_{\mathrm{bad}}^2+\chi_{\mathrm{good}}^2=1,\\
h^2\left(
|\nabla\chi_{\mathrm{bad}}|^2+
|\nabla\chi_{\mathrm{good}}|^2
\right)
\le\Delta_N:=
\frac{\pi^2}{4d^2\eta^2\theta}
\quad\text{almost everywhere}.
\end{gathered}
\tag{29}
$$

These Lipschitz scalar functions are gauge and orthogonal-rotation invariant. They commute with every constant fermion color projection and both parities. They localize into the open domains

$$
\Omega_{\mathrm{bad}}=\Omega\cap\{f_\theta<2\eta\},
\qquad
\Omega_{\mathrm{good}}=\Omega\cap\{f_\theta>\eta\}.
\tag{30}
$$

The multiplier vanishes at the corresponding artificial boundary. Standard form approximation by truncating the Lipschitz cutoff gives membership in the associated Dirichlet form domain, including for these distance-level domains. On the good domain every hierarchy has $q<\theta N^2$, so (14) applies. On the bad domain use the flag volume with doubled width. To use the stated flag theorem at that width, impose

$$
\epsilon\le M^2/64,\qquad
2\eta\le M,\qquad
B_{\mathrm{outer}}
=C_{\mathrm{flag}}\frac M R
\left(\frac{2\eta}{R}\right)^8
=256B<1.
\tag{31}
$$

The first condition implies the second. Thus the bad target has measure at most $\min\{1,2^{N-1}(256B)^{\theta N^2}\}$. This explicit outer-tube cost must be used for an actual source row. The sharper inner-tube volume in (26) needs no IMS localization and is not substituted for this outer cost.

For any existing source map $T$ into the original physical Dirichlet form domain, put $T_a=\chi_aT$, with the corresponding target form on $\Omega_a$. The Gram and energy identities are

$$
\begin{gathered}
T_{\mathrm{bad}}^*T_{\mathrm{bad}}
+T_{\mathrm{good}}^*T_{\mathrm{good}}=T^*T,\\
\sum_{a\in\{\mathrm{bad},\mathrm{good}\}}
q_{\Omega_a}(T_au)
=q_\Omega(Tu)
+h^2\int_\Omega
\sum_a|\nabla\chi_a|^2\,|Tu(y)|^2\,dy\\
\le q_\Omega(Tu)+\Delta_N\|Tu\|^2.
\end{gathered}
\tag{32}
$$

The quartic and Yukawa terms commute with these scalar multipliers, so there is no extra interaction error. If $\|T\|\le A_0$ and $q_\Omega(Tu)\le e_N\|u\|^2$, the total target-row energy is at most $(e_N+\Delta_NA_0^2)\|u\|^2$. No partition into individual flag charts, profile multiplicity in the gradient cost, or replacement of the original source Gram has occurred.

At fixed $\epsilon,\theta,M$, $\Delta_N=O(h^2)$. If these parameters vary, retaining an $o(h)$ defect requires the explicit condition

$$
\eta^2\theta\gg h.
\tag{33}
$$

For fixed positive $\theta,M$, this is equivalent to $\epsilon\gg h^2$. The arbitrary $a_N$ range of the integrated theorem is therefore broader than the range in which its corresponding source localization automatically has $o(h)$ energy cost.

## Remaining scope

The new statements supply the complete chain from a native matrix cap to an adaptive block cover, complementary stiff directions of the original full inertia, a volume deficit after paying every flag, and a legitimate source row. They avoid the minimum-inertia obstruction because newly opened soft directions do not lower the retained compression in (10).

What is not yet supplied is a joint optimization of (26), its source version with (31), the original interaction phase, and every other required target patch. In particular, the source Gram identity does not force either component to have small rank, and an extensive geometric deficit does not by itself prove total capacity below $256$. The original exact point-spectrum question remains open.

## Provenance

The unit entry and batch-93 report were read in full at the start of this batch. Accepted own-unit input is the original physical heat comparison. The complete flag-volume theorem and full-displacement determinant are companion batch-94 derivations, linked where used. The median cut, coarea estimate, rank-dependent hierarchy, original-tuple spectral compression, determinant integration and invariant source split are derived here. No external spectral theorem beyond elementary finite-dimensional variational principles is imported.

The Markdown style skill remains applied. Work is confined to this research unit and temporary files, without AGENTS2.md, another research unit, forum access, shared metadata changes or commits.
