# Nonthermal covariance susceptibility and Bures metric

The covariance of an arbitrary finite-Fock density gives a valid lower bound on its Bures metric, but the quasifree metric cannot be assigned to it. The exact correction is the connected four-point tensor. A quadratic-observable dual formula retains this correction and is optimal among all such tests. A covariance-only estimate has an unavoidable inverse-dimension loss; an explicit family in actual BFSS force directions exhibits a susceptibility enhancement proportional to the color dimension.

These are batch-84 results, pending independent review. They concern allowed full-Fock densities at a fixed configuration. They neither construct an actual spatial source nor claim that the counterexample density satisfies the BFSS charge or balance equations. All zero modes and the complete Clifford module remain present.

The subsequent [adaptive covariance calibration](core-adaptive-moment-calibration.md) proves the sharp relative bound $V_\rho(A,A)\le(m/2)V_{\rho_K}(A,A)$ and uses coefficients centered on the actual density to obtain the positive gain $\mathcal E_K^2/(\mathcal E_K+\mathcal W_K)$ while retaining the full scalar Fisher energy. A rank-uniform bound on the required actual fourth-moment ratio remains unproved.

## Actual covariance and quadratic susceptibility

Let $m$ be even, let $\{c_a,c_b\}=2\delta_{ab}$, and let $\rho$ be any normalized density on the full irreducible Fock module. In the BFSS application $d=N^2-1$ and $m=16d$. Define

$$
K_{ab}=\operatorname{Tr}(\rho c_ac_b)-\delta_{ab},
\qquad
Q(A)=\frac14\sum_{a,b}c_aA_{ab}c_b,
\quad A\in i\mathfrak{so}(m).
\tag{1}
$$

The matrix $K$ is Hermitian, purely imaginary and antisymmetric, with $-I\le K\le I$. Indeed the Majorana Gram matrices $I+K$ and $I-K=(I+K)^\mathsf T$ are positive. The complete quadratic mean is

$$
\mu_A:=\operatorname{Tr}(\rho Q(A))
=-\frac14\operatorname{Tr}(AK).
\tag{2}
$$

Let $\rho_K$ be the even quasifree state with this same covariance. It exists for every such contraction $K$, by the product construction in a canonical Majorana-pair basis, including the pure endpoints. Put $M=I+K$ and define the Wick defect

$$
\kappa_{abcd}
=\operatorname{Tr}(\rho c_ac_bc_cc_d)
-\left(M_{ab}M_{cd}-M_{ac}M_{bd}+M_{ad}M_{bc}\right).
\tag{3}
$$

The CAR make this a completely alternating four-tensor. It vanishes for $\rho_K$ and is zero whenever two indices coincide. The term “connected” below means this explicit defect from the same-covariance even quasifree state; no hypothesis on odd Majorana means is needed.

For the actual real symmetrized susceptibility

$$
V_\rho(A,B)
=\operatorname{Re}\operatorname{Tr}\rho
\bigl(Q(A)-\mu_A\bigr)\bigl(Q(B)-\mu_B\bigr),
\tag{4}
$$

expanding four Majoranas gives the exact formula

$$
\boxed{
V_\rho(A,B)
=\frac18\operatorname{Tr}(AB-AKBK)
+\frac1{16}\operatorname{Re}
\sum_{a,b,c,d}A_{ab}B_{cd}\kappa_{abcd}.
}
\tag{5}
$$

The first Wick contraction is precisely the product of means and cancels. The other two give the first trace in (5). That trace is real because $KAK$ is Hermitian. Thus the quasifree susceptibility is the positive operator

$$
\mathscr V_K^{\rm qf}(A)=\frac18(A-KAK),
\qquad
V_{\rho_K}(A,B)=\operatorname{Tr}\bigl(B\mathscr V_K^{\rm qf}(A)\bigr).
\tag{6}
$$

The defect in (5) need not have either sign as a quadratic form. There is no assumption here that higher correlations are determined by $K$.

## Exact quadratic-observable dual

Let $X=d\rho$ be a self-adjoint trace-zero tangent and use the actual Bures metric convention

$$
\mathfrak g_\rho(X)
=\frac12\sum_{a,b:\lambda_a+\lambda_b>0}
\frac{|X_{ab}|^2}{\lambda_a+\lambda_b}.
\tag{7}
$$

The supported-form convention is the same as in [the actual density calibration](core-thermal-bures-calibration.md): a nonzero zero/zero block has infinite metric, and singular limits use lower semicontinuity. At positive $\rho$, solve $X=\rho L+L\rho$ with $L=L^*$. Then $\operatorname{Tr}\rho L=0$ and $\mathfrak g_\rho(X)=\operatorname{Tr}\rho L^2$.

For a fixed test matrix $A$, differentiation of (2), followed by Cauchy–Schwarz in the actual symmetrized covariance inner product, gives

$$
-\frac14\operatorname{Tr}(A\,dK)
=\operatorname{Tr}(XQ(A))
=2\operatorname{Re}\operatorname{Tr}\rho L(Q(A)-\mu_A),
\qquad
\boxed{
\mathfrak g_\rho(X)
\ge\frac{[\operatorname{Tr}(A\,dK)]^2}{64V_\rho(A,A)}.
}
\tag{8}
$$

A zero denominator is interpreted by the corresponding supported limit. On a finite-metric tangent, zero variance forces the numerator to vanish. Let $\mathscr V_\rho$ be the actual positive susceptibility operator on the real Hilbert space $i\mathfrak{so}(m)$ with inner product $\operatorname{Tr}(AB)$. Taking the supremum of (8) yields

$$
\boxed{
\mathfrak g_\rho(X)
\ge\frac1{64}\sup_{A\ne0}
\frac{[\operatorname{Tr}(A\,dK)]^2}{V_\rho(A,A)}
=\frac1{64}\operatorname{Tr}
\bigl(dK\,\mathscr V_\rho^+(dK)\bigr).
}
\tag{9}
$$

Here $\mathscr V_\rho^+$ is the Moore–Penrose inverse on its range. Formula (9) is the exact optimal lower bound obtained from quadratic observables: it is the squared norm of the projection of $L$ onto their centered span in the actual covariance inner product. Equality holds when the supported logarithmic derivative $L$ belongs to that span. It does not assert that every density tangent is quadratic.

For a quasifree density tangent, the logarithmic derivative is quadratic, as can be checked separately on single-mode probability changes, hopping transitions and pairing transitions. These span the covariance tangent space. Therefore (6) and (9) recover the full quasifree metric in an eigenbasis of $K$:

$$
\boxed{
\mathfrak g_{\rho_K}(d\rho_K)
=\frac18\sum_{a,b}
\frac{|(dK)_{ab}|^2}{1-k_ak_b}.
}
\tag{10}
$$

The connected term in (5) is exactly what prevents replacing (9) by (10) for an arbitrary density. Equality of two-point covariances alone is insufficient.

## Covariance-only bound and dimension loss

The canonical frequencies of $A\in i\mathfrak{so}(m)$ are $\pm a_j$, with $a_j\ge0$. The eigenvalues of $Q(A)$ are the sums of $\pm a_j/2$. Hence its spectrum lies in $[-L_A,L_A]$, where $L_A=\operatorname{Tr}|A|/4$. Using (2),

$$
\boxed{
V_\rho(A,A)
\le\frac{(\operatorname{Tr}|A|)^2-[\operatorname{Tr}(AK)]^2}{16}
\le\frac{m\operatorname{Tr}A^2-[\operatorname{Tr}(AK)]^2}{16}.
}
\tag{11}
$$

The first inequality follows from $Q(A)^2\le L_A^2I$ before subtracting the mean square. It is optimal at $K=0$ for every fixed $A$: mix its two extreme seas equally and leave its zero modes maximally mixed. The second inequality is the trace Cauchy–Schwarz inequality. In particular,

$$
\boxed{
\mathfrak g_\rho(X)\ge\frac1{4m}\|dK\|_{\rm HS}^2.
}
\tag{12}
$$

If $\|K\|_{\rm HS}^2<m$, keeping the subtracted mean in (11) and inverting its rank-one quadratic form gives the stronger bound

$$
\boxed{
\mathfrak g_\rho(X)
\ge\frac1{4m}\left[
\|dK\|_{\rm HS}^2
+\frac{[\operatorname{Tr}(K\,dK)]^2}{m-\|K\|_{\rm HS}^2}
\right].
}
\tag{13}
$$

At the pure-covariance boundary this has its supported limiting interpretation. At $K=0$, the trace-norm version in (11) also gives $\mathfrak g_\rho(X)\ge\|dK\|_{\rm op}^2/4$, by trace/operator-norm duality on imaginary skew matrices. This can improve (12) for a particular tangent.

There is a useful full-matrix data-processing version. The map

$$
W\psi=\frac1{\sqrt m}\sum_a|a\rangle\otimes c_a\psi,
\qquad W^*W=I,
\qquad
\mathcal E(\rho)=\operatorname{Tr}_{\mathcal F}(W\rho W^*)
=\frac{I-K}{m}
\tag{14}
$$

is a genuine quantum channel. Its output has trace one and includes the entire one-particle covariance. For completeness, the finite-dimensional variational formula is

$$
\mathfrak g_\rho(X)
=\sup_{H=H^*}\left\{
\operatorname{Tr}(HX)-\operatorname{Tr}(\rho H^2)
\right\}.
\tag{15}
$$

The optimizer at positive $\rho$ is $H=L$. Since the adjoint channel is unital and $\mathcal E^*(H^2)\ge\mathcal E^*(H)^2$, (15) proves metric contraction under $\mathcal E$. In the explicit dilation (14), this last inequality is the positive compression of $I-WW^*$ between two copies of $H\otimes I$. Thus no separate data-processing premise is needed. Applying (7) to the output proves

$$
\boxed{
\mathfrak g_\rho(X)
\ge\frac1{2m}\sum_{a,b}
\frac{|(dK)_{ab}|^2}{2-k_a-k_b}.
}
\tag{16}
$$

The denominator uses the output covariance channel and differs from the quasifree denominator $1-k_ak_b$. At $K=0$, (16) is exactly (12). These covariance-only bounds keep the actual density arbitrary but cannot avoid dimension loss in general.

## Sharp non-Gaussian family

Let $S\in i\mathfrak{so}(m)$ satisfy $S^2=I$. The two opposite pure quasifree seas with covariances $S$ and $-S$ are orthogonal. Let their densities be $\rho_+$ and $\rho_-$ and define

$$
\rho_s=\frac{1+s}{2}\rho_++\frac{1-s}{2}\rho_-,
\qquad -1<s<1,
\qquad K_s=sS.
\tag{17}
$$

This is an allowed full-Fock density of rank two. Its Bures metric is the ordinary two-probability metric, whereas the quasifree density with the same covariance independently changes all $m/2$ mode probabilities:

$$
\boxed{
\mathfrak g_{\rho_s}(d\rho_s)=\frac{ds^2}{4(1-s^2)},
\qquad
\mathfrak g_{\rho_{K_s}}(d\rho_{K_s})
=\frac{m\,ds^2}{8(1-s^2)}.
}
\tag{18}
$$

Equations (13) and (16) are equalities on this family. At $s=0$, (12) is also an equality because $\|dK\|_{\rm HS}^2=m\,ds^2$. Thus the factor $1/(4m)$ is the best universal Hilbert–Schmidt coefficient, and the quasifree metric can exceed the actual metric by exactly $m/2$.

For $A=aS$, the actual susceptibility is $(1-s^2)m^2a^2/16$, while its same-covariance quasifree value is $(1-s^2)ma^2/8$. At $s=0$ the actual enhancement is the maximal factor $m/2$ permitted by (11) relative to the tracial variance. In contrast, a commuting diagonal test whose mode coefficients sum to zero has zero variance on the same two seas and positive quasifree variance. Thus the Wick defect can both increase and decrease quadratic susceptibility.

## Enhancement in actual BFSS force directions

The large enhancement is not confined to an arbitrary diagonal one-particle test. Let $p,q\ge1$, $p+q=N$, and choose the actual trace-normalized color direction

$$
t=\operatorname{diag}\left(
\sqrt{\frac q{pN}}I_p,
-\sqrt{\frac p{qN}}I_q\right),
\qquad
\operatorname{Tr}t=0,
\quad \operatorname{Tr}t^2=1,
\qquad
A=\gamma_1\otimes\operatorname{ad}_t.
\tag{19}
$$

This is one allowed linear combination of the original BFSS force directions. The nonzero color eigenvalues are $\pm\sqrt{N/(pq)}$, each with multiplicity $pq$. The complete spin factor gives

$$
r:=\operatorname{rank}A=32pq,
\qquad
\operatorname{Tr}A^2=32N,
\qquad
\operatorname{Tr}|A|=32\sqrt{Npq}.
\tag{20}
$$

Retain every zero mode by giving its Fock factor the maximally mixed density. On the nonzero modes mix the two opposite extreme seas with weights $(1\pm s)/2$, choosing the sign so that $K_s=s\operatorname{sgn}A$. The zero block of $K_s$ is zero. The two supports are orthogonal, and the common zero-mode density changes neither the metric nor the active susceptibility. Direct calculation gives

$$
\boxed{
\begin{aligned}
V_{\rho_s}(A,A)&=64Npq(1-s^2),\\
V_{\rho_{K_s}}(A,A)&=4N(1-s^2),\\
\frac{V_{\rho_s}(A,A)}{V_{\rho_{K_s}}(A,A)}
&=16pq,\\
\mathfrak g_{\rho_s}(d\rho_s)&=\frac{ds^2}{4(1-s^2)},
\qquad
\mathfrak g_{\rho_{K_s}}(d\rho_{K_s})
=\frac{r\,ds^2}{8(1-s^2)}.
\end{aligned}
}
\tag{21}
$$

The single observable $Q(A)$ makes the exact dual bound (8) an equality on this curve. For balanced block sizes $p=\lfloor N/2\rfloor$, $q=\lceil N/2\rceil$, the enhancement is

$$
\boxed{
16pq=
\begin{cases}
4N^2=4(d+1),&N\text{ even},\\
4(N^2-1)=4d,&N\text{ odd}.
\end{cases}
}
\tag{22}
$$

Multiplying $A$ by the actual native thermal-force scalar leaves these ratios unchanged. The construction therefore gives an order-$d$ obstruction to a uniform replacement of actual quadratic susceptibility by its quasifree value even along an original BFSS force direction. It does not show that all force directions are simultaneously enhanced, or that this density is realized by an actual low-energy source. Additional charge, balance, spatial or connected-correlation information can still improve the general bounds.

## Scope and provenance

The exact own-unit entry was reread in full. The quadratic normalization agrees with [the sharp force Casimir calculation](core-sharp-force-casimir.md), and (7) uses the established actual-density Bures convention. Equations (3)–(22) are elementary finite-dimensional derivations retaining the complete Fock space. No thermal closeness is assumed; the actual connected tensor is explicit in the optimal quadratic dual.

The new results supply a valid covariance route and a precise limitation of that route without further state information. They do not provide a spatial kinetic floor, heat estimate or finite-mass point-spectrum conclusion by themselves. No other research unit, forum or AGENTS2.md was accessed, and no earlier file, shared metadata or commit was changed.
