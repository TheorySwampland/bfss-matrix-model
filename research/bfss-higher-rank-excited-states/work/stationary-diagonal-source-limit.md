# Stationary diagonal source limit

Date: 2026-10-16. Batch: 051. Status: an actual common-energy-parameter extension of the fifth-order compact source, a quantitative zero-height limit for its averaged positive response, and an exact decomposition into a controlled range source and one unresolved on-shell vector. The regular part has a normalized complete-Cauchy limit. The remaining vector has the physical weighted bounds needed for a fixed-window limiting absorption theorem, but no uniform real incoming-normalization or wave-operator energy-graph estimate follows. The unit [entry](../ENTRY.md) was reread in full. No unchanged certificate was rerun. The new spectral-diagonal, division, and spatial-weight arguments received an independent check; the original-coordinate weight conversion is stated below.

## Common source parameter

Fix the real energy $E_*$ of the actual [connected fifth-order source](stationary-connected-source-realization.md). Use the same compact forward phase cover, original odd source profile, physical symmetry type, full fast reconstruction, and original incoming extractor. The cover has a fixed positive lower bound for every normal root used by the finite construction. Consequently it and its fixed source margins remain admissible on a sufficiently small fixed interval $I_0$ about $E_*$. No energy-dependent sharp source projection is introduced: the original filtered source Hilbert space is held fixed, with the common smooth plateaux already available in that construction.

The same fifth-order recursion therefore gives a smooth family $P_5(e)$ on $I_0$, agreeing with the original column at $E_*$. For every prescribed finite integer $N$, its actual residual obeys

$$
\left\|\partial_e^j\bigl[\chi(H-e)P_5(e)\bigr]\right\|
\le C_jh^{6-j},\qquad 0\le j\le N,
\qquad H=\mathbb H_h.
\tag{1}
$$

Here the physical cutoff and the source space are fixed. To obtain (1), differentiate the finite positive-root equations on the common cover. Energy derivatives of the root symbols and the phase-elliptic fast inverses are bounded on its fixed source graphs. Differentiating their actual finite propagation uses the Duhamel formula and costs at most one $h^{-1}$ per derivative. The same cost applies to differentiating the oscillatory phase. The order-six remainder is a smooth coefficient remainder multiplying that propagation, so its $j$th derivative has grade $h^{6-j}$. At an overlap, the complete reconstructed difference has grade $h^5$ in the required graph; the physical partition commutator supplies its factor $h$, also after these parameter derivatives. The common exact endpoint map is differentiated as part of the column. This extends the parameter dependence of the existing finite construction; it adds no new formal construction order or independent source.

Set

$$
f(e)=\chi P_5(e),\quad r(e)=\chi(H-e)P_5(e),
\quad j(e)=[H,\chi]P_5(e),\quad (H-e)f=r+j.
\tag{2}
$$

Retain the complete original incoming coefficient normalization

$$
G(e)=\Gamma_{2,h}(e)\mathcal C_-,\qquad
B(e)=G(e)f(e)=I+O(h^3),\qquad f_0(e)=f(e)B(e)^{-1}.
\tag{3}
$$

The original source Gram remains uniformly invertible on the fixed source space. Differentiation of that Gram, its inverse, and the physical pair gives $\|\partial_e^j B^{-1}\|\le C_jh^{-j}$ for each fixed $j$. This coarse bound suffices; no scalar or occupation-by-occupation normalization is substituted.

Choose a fixed real $\psi\in C_c^\infty((-2,2))$ equal to one on $[-1,1]$, and put $\psi_h(e)=\psi((e-E_*)/h)$. Define the compact parameter families

$$
F(e)=\psi_h(e)f_0(e),\qquad
a(e)=\psi_h(e)r(e)B(e)^{-1},\qquad
c(e)=\psi_h(e)j(e)B(e)^{-1}.
\tag{4}
$$

Their exact correlation and quantitative residual jets are

$$
\boxed{
(H-e)F(e)=a(e)+c(e),\qquad
\|\partial_e^j a(e)\|\le C_jh^{6-j}.
}
\tag{5}
$$

The parameter cutoff derivatives are included in (5). All columns have one common compact physical support before spectral operations. On $|e-E_*|\le h$ the residual is exactly the original fully coefficient-normalized residual. The auxiliary extension and cutoff do not identify this stationary family with the time-dependent Cook source.

## Fixed spectral diagonal

Use one fixed direct-integral spectral representation of the full self-adjoint $H$:

$$
\mathcal F_HH\mathcal F_H^{-1}=\lambda,
\qquad
\mathcal F_H\mathscr H=\int^\oplus\mathscr H_\lambda\,d\mu(\lambda).
\tag{6}
$$

The measure includes all atoms and all continuous components. For a source family $s(e)\in H^1_e(\mathscr H)$ supported in a parameter interval of length $O(h)$, its fibers are $H^1$ functions of $e$ for $\mu$-almost every $\lambda$. Define its physical diagonal vector $Ds$ by

$$
\bigl(\mathcal F_HDs\bigr)(\lambda)
=\left.(\mathcal F_Hs(e))(\lambda)\right|_{e=\lambda}.
\tag{7}
$$

The one-dimensional Sobolev estimate, integrated over $\mu$, gives

$$
\|Ds\|^2
\le C\left(h^{-1}\|s\|_{L^2_e\mathscr H}^2
+h\|s'\|_{L^2_e\mathscr H}^2\right).
\tag{8}
$$

It differentiates the source parameter only. The output spectral representation and any channel-fiber identification stay fixed. For operator columns, apply (8) to each fixed source vector; its uniform bound gives the operator statement without a source-rank factor.

For the actual family in (4), set

$$
\boxed{b=Da,\qquad \|b\|\le Ch^6.}
\tag{9}
$$

The vector $b$ is spectrally supported in $|\lambda-E_*|<2h$. At a genuine eigenvalue,

$$
P_\lambda b=P_\lambda a(\lambda).
\tag{10}
$$

These atom fibers are included in (8)--(9); they are not evaluations with respect to Lebesgue measure. In particular their complete squared norm sum is at most $Ch^{12}$, independently of multiplicities and spacing.

Because $F$ is a differentiable compact column in $D(H)$, its exact-range source has zero spectral diagonal. Thus (5) gives the actual collar cancellation

$$
\boxed{D\bigl((H-e)F(e)\bigr)=0,\qquad Dc=-b.}
\tag{11}
$$

For the actual reducing binary channel, the same calculation with its fixed transform yields, for every fixed vector $v$ in the original source Hilbert space $\mathscr S$,

$$
\int\left\|\left.[\mathcal F_KW^*a(e)v](\lambda)\right|_{e=\lambda}\right\|^2d\lambda
=\|W^*bv\|^2\le Ch^{12}\|v\|^2.
\tag{12}
$$

Equation (12) is an averaged real on-shell source estimate. It supplies no derivative in the output variable $\lambda$ and no evaluation at the prescribed single energy.

## Quantitative zero-height response

For a parameter-dependent source column define the positive matrix

$$
\mathcal Q_\eta[s]
=\frac1\pi\int_{\mathbb R}
\operatorname{Im}\left[s(e)^*(H-e-i\eta)^{-1}s(e)\right]de,
\qquad \eta>0.
\tag{13}
$$

The inner product is linear in its second entry. The spectral theorem writes (13) as the integral of $\|\mathcal F_Hs(e)(\lambda)\|^2$ against the Poisson kernel

$$
P_\eta(\lambda-e)
=\frac{\eta}{\pi((\lambda-e)^2+\eta^2)}.
\tag{14}
$$

For the actual residual family,

$$
\boxed{
\mathcal Q_0[a]:=b^*b,\qquad
\|\mathcal Q_\eta[a]-\mathcal Q_0[a]\|
\le C\eta h^{11},\qquad
\|\mathcal Q_\eta[a]\|\le Ch^{12}\quad(0<\eta\le h).
}
\tag{15}
$$

Here is a direct proof of the rate. Fix a unit source vector and write $A(e,\lambda)=\mathcal F_Ha(e)(\lambda)$. The scaled Sobolev estimate gives, for $j=0,1,2$,

$$
S_j^2:=\int\sup_e\|\partial_e^jA(e,\lambda)\|^2d\mu(\lambda)
\le C h^{12-2j}.
\tag{16}
$$

This uses exactly the derivatives through order three in (5). For $g_\lambda(e)=\|A(e,\lambda)\|^2$,

$$
\int\sup_e|g_\lambda''(e)|\,d\mu
\le2S_1^2+2S_0S_2\le Ch^{10},
\qquad \int\sup_eg_\lambda(e)\,d\mu\le Ch^{12}.
\tag{17}
$$

On $|e-\lambda|\le h$, symmetric Taylor expansion cancels the first derivative under the even Poisson kernel. Its second-moment integral there is at most $C\eta h$. The remaining kernel mass is at most $C\eta/h$. Equations (16)--(17) therefore bound the difference by $C\eta h^{11}$. Taking the supremum over unit source vectors proves the matrix norm estimate. Smooth zero extension in (4) eliminates parameter-boundary terms. The proof applies without changing the spectral measure at atoms or thresholds.

The two correlated sources in (5) satisfy a further inequality. Positivity and the exact spectral multiplier imply

$$
\mathcal Q_\eta[(H-e)F]
\preceq\frac\eta\pi\int F(e)^*F(e)\,de
\preceq C\eta h I.
\tag{18}
$$

Applying the triangle inequality in the corresponding positive quadratic norm to $c=(H-e)F-a$ gives

$$
\boxed{
\|\mathcal Q_\eta[c]\|^{1/2}
\le C\left(h^6+\sqrt{\eta h}\right),
\qquad
\mathcal Q_0[c]=\mathcal Q_0[a]=b^*b.
}
\tag{19}
$$

Thus the entire normalized collar source, including every cap and lateral or fast collar, has averaged positive response $O(h^{12})$ when $0<\eta\lesssim h^{11}$. This is a source-coupled bound near the real axis, rather than a bound on an unrestricted matching inverse. It is not a complete-Cauchy estimate for the resolved collar field.

## Exact source division

Choose a fixed real even $\vartheta\in C_c^\infty((-2,2))$ equal to one on $[-1,1]$. Define

$$
a_{\rm diag}(e)=\vartheta((H-e)/h)b.
\tag{20}
$$

In the fixed spectral representation define $u(e)$ by the removable divided difference

$$
\mathcal F_Hu(e)(\lambda)
=\frac{A(e,\lambda)-\vartheta((\lambda-e)/h)(\mathcal F_Hb)(\lambda)}{\lambda-e}.
\tag{21}
$$

At $e=\lambda$ the continuous value is $-\partial_eA(\lambda,\lambda)$. This specifies the value on atom fibers as well. The exact physical identity is

$$
\boxed{
a(e)=(H-e)u(e)+a_{\rm diag}(e),\qquad
u(e)\in D(H),\qquad
\|u(e)\|\le Ch^5,\quad \|u'(e)\|\le Ch^4.
}
\tag{22}
$$

For $|\lambda-e|\le h$, the numerator is the integral of $\partial_eA$ between $\lambda$ and $e$, so (16) with $j=1$ proves the first bound. The differentiated quotient uses $j=2$. On the cutoff transition and the complement, division costs at most $h^{-1}$; its derivative costs at most $h^{-2}$. Equations (5), (9), and (16) give the same bounds. Moreover $(H-e)u=a-a_{\rm diag}=O(h^6)$, which proves the domain statement. Both $u$ and $a_{\rm diag}$ vanish outside an enlarged parameter interval of length $O(h)$.

The diagonal term is retained exactly. It is one actual physical vector $b$ acted on by the displayed spectral multiplier, rather than an arbitrary unweighted remainder.

## Normalized regular limit

On the central interval $|e-E_*|\le h$, keep the same reference $f_0$ from (3), so $G(e)f_0(e)=I$. Write $R_\eta(e)=(H-e-i\eta)^{-1}$ and separate the full corrected response as

$$
U_\eta=f_0-R_\eta a
=V_\eta-R_\eta a_{\rm diag},
\qquad
V_\eta=f_0-R_\eta(H-e)u.
\tag{23}
$$

The spectral multiplier $(\lambda-e)/(\lambda-e-i\eta)$ has norm at most one. Hence the regular correction has Hilbert norm at most $Ch^5$, uniformly in $\eta$. Its source $(H-e)u$ is $O(h^6)$. The actual compact Cartesian graph and complete trace estimate from [the height comparison](stationary-normalized-height-comparison.md#global-inverse-and-local-pair) therefore imply

$$
\boxed{
\|\mathcal C_\Sigma(V_\eta-f_0)\|\le Ch^{9/2},
\qquad 0<\eta\le h.
}
\tag{24}
$$

This includes both physical rows and all fast components in the established buffered sections. It includes any forcing lying inside a growing stationary matching interface.

Let $V=f_0-u$, $A_V=GV$, $A_{V,\eta}=GV_\eta$, and normalize each by these full matrices. Equation (24) and its $\eta=0$ counterpart make both normalizers uniformly invertible. The exact difference identities are

$$
\begin{aligned}
\widehat V_\eta-\widehat V
&=-i\eta(I-\widehat VG)R_\eta u\,A_{V,\eta}^{-1}\\
&=-i\eta(I-\widehat V_\eta G)R_\eta u\,A_V^{-1}.
\end{aligned}
\tag{25}
$$

Use the second identity to retain a smooth source family on the right of the resolvent. On the enlarged parameter interval, $A_V=I-Gu$ and its inverse have the coarse bounds $\|A_V^{-1}\|\le C$, $\|(A_V^{-1})'\|\le Ch^{-1}$. Indeed (22) and its differentiated source identity give the full traces $\|\mathcal C_-u\|\le Ch^{9/2}$ and $\|\mathcal C_-u'\|\le Ch^{7/2}$, while differentiation of the original extractor costs at most $h^{-1}$. The same inverse is defined throughout that interval and may be smoothly extended beyond it. Thus $\widetilde u=uA_V^{-1}$ is a compact parameter family with $\|\widetilde u\|\le Ch^5$ and $\|\widetilde u'\|\le Ch^4$. The fixed spectral argument used in (8) gives the positive operator identities and bounds

$$
\mathcal Q_\eta[\widetilde u]\preceq Ch^{10}I,\qquad
\int(\eta R_\eta\widetilde u)^*(\eta R_\eta\widetilde u)\,de
=\pi\eta\mathcal Q_\eta[\widetilde u]\preceq C\eta h^{10}I.
\tag{26}
$$

Applying the complete trace estimate to $(H-e-i\eta)(i\eta R_\eta\widetilde u)=i\eta\widetilde u$ and then the second identity in (25) proves a quantitative normalized limit. If $\mathscr P_\Sigma$ denotes the established complete physical pair space, the precise operator norm statement is

$$
\boxed{
\|v\mapsto\mathcal C_\Sigma(\widehat V_\eta(e)-\widehat V(e))v\|_{\mathcal B(\mathscr S,L^2_e\mathscr P_\Sigma)}
\le C h^{9/2}\sqrt\eta
=C h^5\sqrt{\eta/h},\qquad 0<\eta\le h.
}
\tag{27}
$$

The energy integral in (27) is over the central interval. Its source vector is held fixed while integrating; no integral of pointwise operator norms or source-rank factor is asserted. The uniformly bounded complete pairs of $\widehat V_\eta$ control the left multiplier in (25).

At a fixed energy with a genuine point projection $P_e$, the strong graph limit of the regular correction is $(I-P_e)u(e)$, not $u(e)$. Its correctly normalized pointwise limit uses $f_0-(I-P_e)u$. This distinction occurs on a countable set and does not change the Lebesgue-energy estimate (27). It remains essential for the full-H atom statement (10) and for any evaluation at an eigenvalue.

## Weighted diagonal vector

The vector $b$ also has genuine spatial weights in the full physical Hilbert space. Use the [scaled Cartesian coordinate](regular-tube-interior-propagation.md#result) $x=X/L$, where $L=h^{-2/3}$ and the kinetic part of $H$ is $-h^2\Delta_x/2$. The common source support is uniformly compact in $x$. With the semiclassical Fourier transform in the source parameter,

$$
\widehat a_h(t)=\int e^{-ite/h}a(e)\,de,
\qquad
\boxed{b=\frac1{2\pi h}\int e^{itH/h}\widehat a_h(t)\,dt.}
\tag{28}
$$

The integral is a norm-convergent operator-valued integral. Formula (28) follows by Fourier inversion in the fixed spectral representation, including atom fibers. The common compact physical support is preserved by forming $\widehat a_h$, and (5) gives

$$
\|\widehat a_h(t)\|\le C_Nh^7(1+|t|)^{-N}
\tag{29}
$$

for every prescribed finite $N$. Since $b$ is spectrally supported in the width-$h$ interval, insert one fixed smooth compact energy cutoff $\phi(H)=1$ there into (28).

Use an actual physical supercharge $Q_h$, normalized by $H=Q_h^2/c$ for a fixed positive constant $c$. Its commutator with scalar invariant multiplication is bounded by $Ch\|\nabla\chi\|_\infty$, so $e^{i\tau Q_h/h}$ has a finite propagation speed independent of $h$. This estimate is made in the full physical Hilbert space; the intermediate supercharge group need not preserve one ordinary rotation type. The final function of $H$ does preserve it.

The semiclassical Fourier representation in the spectral variable of $Q_h$ gives, for a compact source cutoff $\chi_0$,

$$
\|\mathbf1_{\{|x|>R\}}e^{itH/h}\phi(H)\chi_0\|
\le C_Nh^{N-1}R^{1-N},
\qquad R\ge C(1+|t|).
\tag{30}
$$

Indeed finite propagation restricts the wave-time integral to $|\tau|\gtrsim R$. On that region the Fourier phase derivative $2tq/c-\tau$ is separated from zero on the fixed compact $q$ support; $N$ integrations by parts give $C_Nh^N|\tau|^{-N}$ before the factor $h^{-1}$ and the wave-time integration. Inside the indicated cone use unitarity. Integrating the squared tail bound in $R$, with $N>s+1$, then proves

$$
\|\langle x\rangle^s e^{itH/h}\phi(H)\chi_0\|
\le C_s(1+|t|)^s
\tag{31}
$$

for every fixed $s\ge0$. Combining (28)--(31), with $N>s+1$, yields

$$
\boxed{\|\langle x\rangle^s b\|\le C_s h^6.}
\tag{32}
$$

Only finitely many parameter derivatives of the same fifth-order source are needed for each stated weight. For (20), Fourier inversion of $\vartheta((H-e)/h)$ and substitution of (28) give a double time integral. Apply (31) to the combined propagator $e^{i(t+\tau)H/h}\phi(H)$ acting on the original compactly supported $\widehat a_h(t)$. The rapid decay in both time variables then gives $\|\langle x\rangle^s a_{\rm diag}(e)\|\le C_sh^6$ uniformly in $e$, without an additional weighted propagation assumption. In the original unscaled Cartesian coordinate $X=Lx$, both weighted estimates instead have the bound $C_s h^{6-2s/3}$. These are physical spatial weights, not an assumed output-energy derivative.

## Remaining complete response

Where the full incoming matrix $A_\eta=GU_\eta$ is invertible, the unresolved normalized difference in (23) is exactly

$$
\boxed{
\widehat U_\eta-\widehat V_\eta
=-(I-\widehat V_\eta G)
R_\eta(e)\vartheta((H-e)/h)b\,A_\eta^{-1}.
}
\tag{33}
$$

The same source, preparation, coefficient convention, and all physical returns remain. Equation (33) is not set to zero. The actual vector $b$ has size and weights (9), (32), but its spectral density, complete return, and the full matrix $A_\eta^{-1}$ are not bounded by those norms alone. At an atom its pole coefficient is precisely (10); compatibility must be imposed rather than inferred from the small norm.

The [fixed positive nonthreshold pole-subtracted LAP](su3-nonthreshold-continuous-resolvent.md) can be applied to the weighted surviving source in its stated window, with its actual kernel subtraction and threshold exclusions. Its fixed-window constants may depend strongly on the semiclassical scaling. Neither that statement nor (32) supplies a uniform power of $h$, a threshold-endpoint estimate, or invertibility of the original real incoming matrix.

The established new conclusions are the real spectral-diagonal bound (9)--(12), the quantitative averaged response limit (15), the correlated collar estimate (19), the exact source division (22), the normalized complete-pair limit for its regular part (27), and the physical weight bound (32). The full original incoming comparison still retains (33). In particular no fixed-energy nonzero global transmission coefficient or absolute integrated $T_KW^*$ graph estimate is asserted.
