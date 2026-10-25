# Thermal determinant refinement

## Result and scope

Retaining the Gaussian determinant gives a spin partial-trace reduction, a conditional quadratic improvement of the integrated mixedness deficit, and an exact extensive rate for a weakly mixed scalar family. These statements complement the [invariant-moment comparison](core-thermal-invariant-moment.md); they do not replace its exact finite-rank scalar group integral or its spectral clipping argument.

There are also two distinct limitations. Color isotropization at fixed trace is false for the integrated determinant upper bound. An exact Haar lower bound at zero covariance limits any universal total-mixedness coefficient to

$$
c\le c_{\rm arc}:=\frac{\log2}{2}-\frac{133\zeta(3)}{64\pi^2}
\approx0.0934707909821.
\tag{1}
$$

In particular a universal coefficient $1/8$ is impossible. A separate abstract probability model shows why the weakened derangement moment majorant alone cannot improve the coefficient $1/16$; that model is not a Haar or Gaussian counterexample.

Unless explicitly specialized, the statements below concern all even Gaussian covariances on the $16(N^2-1)$ Majorana space with the actual adjoint gauge action. The nonzero scalar covariance family and the anisotropic example need not be BFSS Yukawa thermal covariances. Their properties therefore do not by themselves obstruct a stronger theorem restricted to the actual BFSS thermal family. New conclusions in this note await independent review.

## Determinant and spin reduction

Let $d=N^2-1$, $R_g=\operatorname{Ad}_g$ on the real adjoint space, and $O_g=I_{16}\otimes R_g$. Use the covariance and implementation convention of the [mixedness determinant theorem](core-thermal-mixedness-character.md#gaussian-determinant-with-orientation). For an even Gaussian density define

$$
\begin{gathered}
S=I+K^2,\qquad 0\preceq S\preceq I,\qquad
T=\operatorname{Tr}S,\qquad M=\operatorname{Tr}_{\rm spin}S,\qquad m=M/16,\\
D_g=\frac{I-R_g}{2},\qquad Y_g=I_{16}\otimes D_g,\qquad
Q_g=Y_g^TSY_g,\qquad
\Delta_S(g)=\det(I-Q_g)^{1/4}.
\end{gathered}
\tag{2}
$$

The established noncommuting determinant inequality is

$$
|\chi_K(g)|\le\Delta_S(g),\qquad
0\preceq Q_g\preceq I.
\tag{3}
$$

Average $S$ under $V\otimes I_d$, with $V$ Haar in $O(16)$. This average is $I_{16}\otimes m$. Since $Y_g$ commutes with every such spin rotation, the corresponding matrices $I-Y_g^TSY_g$ are orthogonally conjugate and have the same determinant. Concavity of $\log\det$ therefore gives

$$
\boxed{
|\chi_K(g)|\le\Delta_S(g)
\le\det_d(I-D_g^TmD_g)^4.
}
\tag{4}
$$

Adding $\epsilon I$ before applying concavity and then taking $\epsilon\downarrow0$ covers singular determinants. The exponent $4$ is $16/4$. No color isotropization or commutation between $K$ and $O_g$ is used.

## A tangent bound and quadratic gain

Sylvester's determinant identity rewrites the determinant in (2) as that of

$$
\begin{aligned}
C_g
&=I-S^{1/2}Y_gY_g^TS^{1/2}\\
&=I-\frac S2+\frac14S^{1/2}(O_g+O_g^T)S^{1/2},
\qquad C_0:=I-S/2\succeq I/2.
\end{aligned}
\tag{5}
$$

Here $C_0$ denotes the matrix at which the tangent is taken, not the value at the identity group element. The concave tangent inequality $\log\det C_g\le\log\det C_0+\operatorname{Tr}[C_0^{-1}(C_g-C_0)]$ yields

$$
\boxed{
|\chi_K(g)|\le\exp[-A+F_H(g)],\qquad
A=-\frac14\operatorname{Tr}\log(I-S/2),\qquad
H=\frac18\operatorname{Tr}_{\rm spin}\!\left[S(I-S/2)^{-1}\right],\qquad
F_H(g)=\operatorname{Tr}(HR_g).
}
\tag{6}
$$

The two transpose terms in (5) have equal trace because $S(I-S/2)^{-1}$ is real symmetric. In particular $H\succeq0$.

For clarity, the moment input from [equations (2)--(6) of the invariant-moment note](core-thermal-invariant-moment.md#positive-tensor-moments) is

$$
\begin{gathered}
\Psi_N(z)=\int e^{z\operatorname{Tr}R_g}\,dg,\qquad
\int e^{F_H(g)}\,dg
\le\frac1d\operatorname{Tr}\Psi_N(H)\le\Psi_N(a),
\quad a=\|H\|,\\
0\le a<1\quad\Longrightarrow\quad
\Psi_N(a)\le\frac{e^{-a}}{1-a}.
\end{gathered}
\tag{7}
$$

The first line holds at every finite $a$. It follows from positive tensor-invariant moments; the second line uses the derangement count and its exponential generating function. Inserting (7) into (6) proves the all-rank comparison and its elementary subcritical consequence:

$$
\boxed{
\int|\chi_K(g)|\,dg
\le e^{-A}\frac1d\operatorname{Tr}\Psi_N(H)
\le e^{-A}\Psi_N(a),\qquad
a<1\ \Longrightarrow\
\int|\chi_K(g)|\,dg\le\frac{e^{-A-a}}{1-a}.
}
\tag{8}
$$

The retained determinant now supplies an integrated quadratic correction, since

$$
A=\frac14\sum_{j\ge1}\frac{\operatorname{Tr}S^j}{j2^j}
\ge\frac T8+\frac{\operatorname{Tr}S^2}{32},\qquad
S\preceq\mu I\ \Longrightarrow\
a\le\frac{4\mu}{2-\mu}.
\tag{9}
$$

Thus $\mu<2/5$ is a sufficient subcritical condition. For a uniform extensive conclusion, the prefactor in (8) must remain subexponential in $d$; for example, $a\le1-\epsilon$ with fixed $\epsilon>0$ suffices. No such mixedness cap has been established here for the actual BFSS thermal matrices.

Applying the same tangent argument after (4) gives another useful version depending only on $M$:

$$
\begin{gathered}
A_m=-4\operatorname{Tr}\log(I-m/2),\qquad
H_m=2m(I-m/2)^{-1},\qquad a_m=\|H_m\|,\\
\int|\chi_K(g)|\,dg
\le e^{-A_m}\frac1d\operatorname{Tr}\Psi_N(H_m)
\le e^{-A_m}\Psi_N(a_m),\\
a_m<1\ \Longrightarrow\
\int|\chi_K(g)|\,dg\le\frac{e^{-A_m-a_m}}{1-a_m},\qquad
A_m\ge\frac T8+\frac{\operatorname{Tr}M^2}{512}.
\end{gathered}
\tag{10}
$$

Here $\|m\|<2/5$ is sufficient. The conditions and gains in (8) and (10) differ: spin averaging can reduce the operator-norm condition while also losing information from the full spectrum of $S$.

## Exact weak scalar rate

Take a real orthogonal complex structure $J$ on the spin space and the commuting covariance

$$
K=\sqrt{1-s}\,J\otimes I_d,\qquad
S=sI_{16d},\qquad
q=\frac{1-\sqrt{1-s}}{1+\sqrt{1-s}},\qquad
s=\frac{4q}{(1+q)^2},\qquad 0\le q<1.
\tag{11}
$$

For this family the determinant comparison is equality. Indeed,

$$
I-sD_g^TD_g
=\frac{(I+qR_g)^T(I+qR_g)}{(1+q)^2},\qquad
|\chi_K(g)|=
\left[\frac{\det(I+qR_g)}{(1+q)^d}\right]^8
=:\Phi_s(g).
\tag{12}
$$

The determinant in the numerator is positive: conjugate eigenvalue pairs of $R_g$ contribute positive factors and real eigenvalues contribute $1\pm q>0$. Let $I_N(s)=\int\Phi_s(g)\,dg$. Since the adjoint action ignores scalar phases, its $SU(N)$ and $U(N)$ Haar integrals agree.

For $U\in U(N)$ put $p_n(U)=\operatorname{Tr}U^n$. The identity $\operatorname{Tr}R_U^n=|p_n(U)|^2-1$ and the convergent logarithmic series give

$$
\log\Phi_s(U)
=-8N^2\log(1+q)
+8\sum_{n\ge1}\frac{(-1)^{n+1}q^n}{n}|p_n(U)|^2.
\tag{13}
$$

The following finite-dimensional moment bound supplies the required upper estimate. For a finite sequence of nonnegative integers $a_n$, let $\lambda$ be the partition with $a_n$ parts equal to $n$, and write $z_\lambda=\prod_n n^{a_n}a_n!$. The power-sum expansion in Schur characters and their unitary orthogonality give

$$
\begin{aligned}
\int_{U(N)}\prod_n|p_n(U)|^{2a_n}\,dU
&=\sum_{\substack{\nu\vdash|\lambda|\\\ell(\nu)\le N}}
|\chi^\nu(\lambda)|^2\\
&\le\sum_{\nu\vdash|\lambda|}|\chi^\nu(\lambda)|^2
=z_\lambda.
\end{aligned}
\tag{14}
$$

Here $\chi^\nu(\lambda)$ is the symmetric-group character on the cycle class $\lambda$. The expansion follows by taking the trace of a permutation of cycle type $\lambda$ on the tensor power of $\mathbb C^N$ and decomposing its commuting unitary and permutation actions. The final equality is the column orthogonality identity for that finite group. Thus (14) remains an inequality when the unitary rank is below the polynomial degree.

Discard the negative even terms of (13), expand the remaining positive exponentials, and apply (14) term by term. Finite truncations increase to the infinite product, so monotone convergence gives, for $q<1/8$,

$$
I_N(s)\le C(q)e^{-8N^2\log(1+q)},\qquad
C(q):=\prod_{\substack{n\ge1\\n\ {\rm odd}}}(1-8q^n)^{-1}<\infty.
\tag{15}
$$

To obtain the matching exponential lower bound, the single-cycle expansion $p_n=\sum_{j=0}^{n-1}(-1)^j s_{(n-j,1^j)}$ and unitary orthogonality show that $\int|p_n|^2=\min(n,N)$. The sequence $q^n\min(n,N)/n$ decreases with $n$, so its alternating sum starting with a positive term is nonnegative. Jensen applied to (13) therefore proves

$$
\boxed{
e^{-8N^2\log(1+q)}\le I_N(s)
\le C(q)e^{-8N^2\log(1+q)},\qquad
0\le q<\frac18\ \Longleftrightarrow\ 0\le s<\frac{32}{81}.
}
\tag{16}
$$

For fixed $0<s<32/81$, this identifies the exact extensive rate:

$$
\lim_{N\to\infty}\frac{-\log I_N(s)}{16s(N^2-1)}
=\frac{\log(1+q)}{2s}
=\frac18+\frac{3s}{64}+O(s^2)
\quad(s\downarrow0).
\tag{17}
$$

The quadratic gain is therefore present in an actual integrated Gaussian character, not only in its mean logarithm. This scalar family is a comparison family of Gaussian covariances; no claim is made that its nonzero members arise from a BFSS Yukawa matrix.

## Exact Haar obstruction from a uniform arc

At $K=0$, one has $S=I$, $T=16(N^2-1)$, and the exact modulus is

$$
\Phi_1(U)=\prod_{a<b}\cos^{16}\frac{\theta_a-\theta_b}{2},\qquad
I_N(1)=\frac1{N!}\int\prod_{a<b}W(\theta_a-\theta_b)\,dm^N,
\tag{18}
$$

where $dm=d\theta/(2\pi)$ and $W(\delta)=|e^{i\delta}-1|^2\cos^{16}(\delta/2)$. The second identity is Weyl integration, including its $1/N!$ normalization.

Restrict every eigenangle to $[-\pi/4,\pi/4]$ and let $\mu$ be the uniform probability measure on this arc. Its density relative to $m$ is $4$ on the arc, and

$$
\widehat\mu(n)=\frac{\sin(n\pi/4)}{n\pi/4}.
\tag{19}
$$

The logarithmic singularity of $W$ at coincident angles is integrable under $\mu\otimes\mu$; the other zero of $W$ lies outside the interior of the possible difference interval. The elementary Fourier series of $\log|2\sin(\delta/2)|$ and $\log|2\cos(\delta/2)|$ give

$$
\begin{aligned}
\log W(\delta)
&=-16\log2+2\sum_{n\ge1}
\frac{8(-1)^{n+1}-1}{n}\cos(n\delta),\\
\iint\log W(\theta-\phi)\,d\mu(\theta)d\mu(\phi)
&=-16\log2+2\sum_{n\ge1}
\frac{8(-1)^{n+1}-1}{n}|\widehat\mu(n)|^2.
\end{aligned}
\tag{20}
$$

One may first use Abel-regularized Fourier series and then take the limit. The final series is absolutely convergent, with terms of order $n^{-3}$, and the logarithmic kernels converge in the required integral.

For odd $n$, $\sin^2(n\pi/4)=1/2$ and the coefficient in the numerator is $7$. For $n\equiv2\pmod4$ the sine square is $1$ and the coefficient is $-9$; multiples of four contribute zero. Therefore

$$
\begin{aligned}
\sum_{n\ge1}\frac{8(-1)^{n+1}-1}{n}|\widehat\mu(n)|^2
&=\frac{16}{\pi^2}\left[
\frac72\sum_{n\ {\rm odd}}\frac1{n^3}
-9\sum_{n\equiv2\ (4)}\frac1{n^3}\right]\\
&=\frac{16}{\pi^2}\left(\frac{49}{16}-\frac{63}{64}\right)\zeta(3)
=\frac{133\zeta(3)}{4\pi^2}.
\end{aligned}
\tag{21}
$$

Changing from the restricted product measure $m^N$ to $\mu^N$ costs $4^{-N}$. Jensen applied to the product in (18), followed by (20)--(21), proves the exact finite-rank lower bound

$$
\boxed{
I_N(1)\ge\frac{\exp[-rN(N-1)]}{4^NN!},\qquad
r=8\log2-\frac{133\zeta(3)}{4\pi^2}.
}
\tag{22}
$$

Since $\log(4^NN!)=O(N\log N)$, any inequality $I_N(1)\le\exp[-cT+o(T)]$ forces $c\le r/16$, which is (1). This restriction concerns the exponential coefficient and allows arbitrary subexponential prefactors.

The zero covariance is also the zero-Yukawa thermal covariance at $y=0$. Consequently a BFSS thermal estimate asserted uniformly over a family containing that fiber must pass (22). No assumption is made here that a particular physical domain contains that fiber. The bound does not rule out a stronger coefficient on a restricted family, or a stronger complete heat estimate using additional spatial and interaction information.

## Failure of color isotropization

The spin reduction (4) cannot be followed by a scalar-color Jensen upper bound at fixed trace. This has a finite-dimensional example at $N=2$, where $R_g$ is Haar in $SO(3)$.

First take $m=P=vv^T$, with $v$ a unit vector. The determinant lemma gives

$$
\det(I-D_g^TPD_g)=1-v^TD_gD_g^Tv
=\frac{1+v^TR_gv}{2}.
\tag{23}
$$

The scalar $v^TR_gv$ is uniform on $[-1,1]$. Thus the Haar integral of the right side of (4) is $1/5$.

At the same trace, take $m=I_3/3$. If $\theta$ is the rotation angle, then $D_g^TD_g$ has eigenvalues $0,x,x$, where $x=\sin^2(\theta/2)$. Haar measure makes $x$ a beta variable with parameters $(3/2,1/2)$: the angle density is proportional to $\sin^2(\theta/2)$, and the change of variable gives density proportional to $x^{1/2}(1-x)^{-1/2}$. Therefore

$$
\begin{aligned}
\int\det(I-D_g^TPD_g)^4\,dg&=\frac15,\\
\int\det(I-D_g^T(I_3/3)D_g)^4\,dg
&=\mathbb E(1-x/3)^8\\
&=\sum_{j=0}^8\binom8j\left(-\frac13\right)^j
\frac{(3/2)_j}{(2)_j}
=\frac{31446635}{214990848}
\approx0.146269645<\frac15.
\end{aligned}
\tag{24}
$$

Both mixedness choices are compatible with Gaussian covariances. For the first, take $S=I_{16}\otimes P$ and $K=J\otimes(I-P)$; for the second, take $K=\sqrt{2/3}\,J\otimes I_3$. Their even eigenvalue multiplicities are automatic. Nevertheless, (24) is a counterexample for the integrated determinant upper bound, not for an asserted extremal ordering of the exact Gaussian characters: the first noncommuting covariance can have strict inequality in (3). Neither anisotropic example is asserted to be an actual BFSS Yukawa thermal matrix.

## A separate abstract moment obstruction

The following construction concerns only the weakened moment information $\mathbb EF^k\le\alpha^k!k$. It is not a model of Haar measure, and need not satisfy the exact finite-rank invariant multiplicities or the retained $\Psi_N$ comparison in (7).

Let $t=T/\alpha\ge1$, set $p=e^{-t}/12$, and define a two-point random variable by

$$
F=\begin{cases}
T,&\text{with probability }p,\\
-Tp/(1-p),&\text{with probability }1-p.
\end{cases}
\tag{25}
$$

Then $\mathbb EF=0$ and $F\le T$. For every $k\ge2$,

$$
\begin{aligned}
\mathbb E(F/\alpha)^k
&=pt^k\left[1+(-1)^k\left(\frac p{1-p}\right)^{k-1}\right]\ge0,\\
\mathbb E(F/\alpha)^k
&\le2pt^k=\frac{e^{-t}t^k}{6}
\le\frac{k!}{6}\le !k.
\end{aligned}
\tag{26}
$$

The penultimate inequality follows from the $k$th term of $e^t$; the last follows from $!k\ge k!/3$ for $k\ge2$. Yet every nonnegative penalty $h$ with $h(0)=0$ satisfies

$$
\mathbb E\,e^{-h(T-F)}\ge p=\frac1{12}e^{-T/\alpha}.
\tag{27}
$$

For example, with any $n\ge T$, assign $Q=(T-F)I_n/(2n)$. Then $0\preceq Q\preceq I$, $\operatorname{Tr}Q=(T-F)/2$, and $Q=0$ on the atom $F=T$. Keeping $\det(I-Q)^{1/4}$, or every term of its logarithmic series, still leaves a contribution at least $p$. This assignment only illustrates compatibility with those scalar trace and positivity constraints; it does not construct a common covariance and actual group action.

Consequently the derangement majorant plus a penalty determined only by the same scalar trace cannot establish a coefficient exceeding $1/\alpha$. For $\alpha=16$ this is the $1/16$ barrier of that weakened proof strategy. Actual finite-rank Haar information, such as the exact $\Psi_N$ already retained in the invariant-moment note, is outside this obstruction.

## Remaining scope

The tangent formulas (8) and (10) may be evaluated on actual thermal matrices without changing their Yukawa time. A useful BFSS application still requires an established bound on the displayed nonlinear mixedness matrices or their spectra. The weak scalar rate supplies an exact comparison example, while (22), (24), and (27) delimit three different claims and must not be interchanged.

None of these results proves a negative complete spatial heat exponent, a strict summed source capacity below $256$, a global zero-subtracted heat estimate, or the existence or exclusion of the requested positive spectral atom. The uniform-arc lower bound uses actual Haar measure; the anisotropic example concerns an upper bound for general Gaussian covariances; the two-point construction concerns only an abstract moment majorant.

## Provenance

The full unit entry and the mixedness determinant note were read for this exploration, and the positive-moment portion of the invariant-moment note was read before recording the comparison. The Markdown style skill is applied. All new formulas above have direct derivations; no new external source was imported. Only this research unit and the stated skill were accessed, and no repository metadata was changed. Local checks are limited to the displayed rational beta integral, the numeric value of the closed-form coefficient, equation numbering, and local link targets. This note is a research derivation, not a separate independent review or a BFSS spectral computation.
