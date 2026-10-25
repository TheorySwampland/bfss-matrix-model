# Binary frozen ground evolution

Date: 2026-10-25. Batch: 103. The [entry](../ENTRY.md) was reread fully. The actual frozen family $H_\lambda=H_2+\lambda\mathcal M$, $\lambda>0$, has a canonical closed-form realization. Its exact unitary evolution on the complete child space stays close to the ground phase for a quantitative interval, with every repeated ground/complement transition included.

Let $G=\mathbf1_{\{0\}}(H_2)$, $P=1-G$, and define
$$
H=H_2,\qquad
A_0=G\mathcal M G,\qquad
S=P\mathcal M G,\qquad
b=\|H^{-1/2}S\|<\infty.
\tag{1}
$$
The inverse power in (1) is the actual spectral domain supplied by the [threshold susceptibility theorem](binary-ground-threshold-response.md). It is not a bounded inverse on $P\mathcal H$. The complete positive point and continuous spectrum, as well as every center Clifford spectator, remain in $P$.

For a fixed sufficiently large scalar $c$, put $A=A_0+cG$ and $a=\|A\|$. The exact theorem is
$$
\boxed{
\begin{aligned}
\|G e^{-itH_\lambda}G-e^{-i\lambda tA_0}G\|
&\le 2b^2\lambda\,D(\lambda|t|),\\
\|P e^{-itH_\lambda}G\|
&\le 2b\sqrt{\lambda\,D(\lambda|t|)},\\
D(\tau)&=\tau+\frac a2\tau^2.
\end{aligned}}
\tag{2}
$$
The norms are from the full finite ground space to the stated full output. In particular the complete norm difference from $e^{-i\lambda tA_0}G$ is at most the sum of the two bounds. These are estimates for the exact form-sum propagator, not a first Dyson insertion.

## Actual form realization

The completed multiplier is
$$
\mathcal M(B)=\frac14\left(|\nabla U(B)|^2+
\nabla U(B)\cdot\nabla V_F\right).
\tag{3}
$$
It is a finite Hermitian matrix polynomial in the physical child Cartesian coordinates and preserves the physical Gauss kernel. The [sharp force bound](binary-force-yukawa-bound.md) gives $\mathcal M\ge-32I/3$. Fix, for example,
$$
c=\frac{35}{3},\qquad N=\mathcal M+cI\ge I.
\tag{4}
$$
The value of this harmless shift is kept in the constants; it is removed from the final evolution phase.

The actual Clifford bound also gives $\mathcal M\ge |F|^2/8-64/3$, $F=\nabla U$, while $N\le C(1+|F|^2)$. Combining the former bound with $N\ge I$ gives $|F|^2\le(256/3)N$. Consequently $D(N^{1/2})=D(|F|)$ with equivalent graph norms. The new form domain is therefore the physical charge-form domain intersected with the actual force-multiplier domain, rather than a generic third spatial moment.

Let $q_H$ be the actual nonnegative physical Hamiltonian form. Define
$$
\begin{aligned}
\mathcal V_\lambda&=D(H^{1/2})\cap D(N^{1/2}),\\
q_\lambda[u,v]&=q_H[u,v]+\lambda\langle N^{1/2}u,N^{1/2}v\rangle
-c\lambda\langle u,v\rangle .
\end{aligned}
\tag{5}
$$
For every $\lambda>0$ this is a densely defined closed lower-semibounded form, with lower bound $-c\lambda$. Completeness follows directly from the sum of the two nonnegative form norms. Compactly supported smooth physical vectors are dense in the intersection: first use proper spatial cutoffs in the charge-form norm and in the multiplication norm, then local smoothing and compact gauge averaging. The scalar charge product rule controls the first cutoff, while dominated convergence controls the second. This also identifies the expected physical form core.

The representation theorem gives a unique self-adjoint operator denoted by $H_\lambda$. No relative boundedness of $\mathcal M$ with respect to $H$ is assumed. The intersection in (5), rather than all of $D(H^{1/2})$, is its form domain.

The established [full ground multiplier domain](binary-ground-force-domain.md) gives $\mathcal M G\in L^2$. Consequently
$$
\boxed{G\mathcal H\subset D(H_\lambda),\qquad H_\lambda G=\lambda\mathcal M G.}
\tag{6}
$$
Indeed the $H$ form vanishes in a ground slot, and the remaining form pairing in (5) is the Hilbert pairing with $\lambda\mathcal M G$. This justifies (6) without requiring $\mathcal M$ to act separately on every later evolved vector.

The projection $G$ preserves the form domain in (5), because its finite range lies in both domains. Hence so does $P$. All block-form manipulations below are therefore legitimate on the exact evolved state. They do not require $\mathcal M e^{-itH_\lambda}G$ as a separate Hilbert-space operator.

## Scaled evolution and form coupling

Set
$$
B_\lambda=\lambda^{-1}H+N
=\lambda^{-1}H_\lambda+cI,\qquad
\psi(\tau)=e^{-i\tau B_\lambda}g_0,
\qquad g_0\in\operatorname{Ran}G,\quad\|g_0\|=1.
\tag{7}
$$
Write $g=G\psi$, $p=P\psi$, and $h=\|H^{1/2}p\|$. Since $g_0\in D(B_\lambda)$, the evolution preserves its operator domain and form energy. In particular $p$ lies in $D(H^{1/2})\cap D(N^{1/2})$ for all finite $\tau$.

The actual susceptibility gives the full-output form-duality identity
$$
S^*p=(H^{-1/2}S)^*H^{1/2}p,\qquad
\|S^*p\|\le bh.
\tag{8}
$$
There is no small denominator or child-gap assumption in (8). It is exactly the use for which a finite $H^{-1/2}$ susceptibility suffices.

The finite ground amplitude is continuously differentiable. Using (6) on the left slot gives
$$
i g'(\tau)=Ag(\tau)+S^*p(\tau),
\qquad A=GNG=A_0+cG.
\tag{9}
$$
This identity needs only the bounded finite-rank operator $B_\lambda G=NG$. It does not apply an unbounded $\mathcal M$ to $p$.

The conserved energy has the exact block-form expansion
$$
E:=q_{B_\lambda}[\psi]
=\langle g,Ag\rangle
+\lambda^{-1}h^2+\|N^{1/2}p\|^2
+2\operatorname{Re}\langle Sg,p\rangle,
\qquad E=\langle g_0,Ag_0\rangle .
\tag{10}
$$
The cross term is an ordinary Hilbert pairing because $NG$ is bounded on its finite input. It agrees with the multiplication-form pairing by (6). In particular every complementary branch is included in (10).

## Closed energy estimate

Subtract the instantaneous ground energy and add a fixed nonnegative correction:
$$
\mathcal F(\tau)=E-\langle g(\tau),Ag(\tau)\rangle+2\lambda b^2.
\tag{11}
$$
By (8), $\|g\|\le1$ and $N\ge I$,
$$
\begin{aligned}
2|\langle Sg,p\rangle|
&\le2bh\le \frac{h^2}{2\lambda}+2\lambda b^2,\\
\boxed{\mathcal F(\tau)
&\ge \frac{h(\tau)^2}{2\lambda}+\|N^{1/2}p(\tau)\|^2\ge0,}
\qquad
\mathcal F(0)=2\lambda b^2 .
\end{aligned}
\tag{12}
$$
The derivative of the subtracted ground energy has no contribution from $A$ itself. Equation (9) and (8) give
$$
|\mathcal F'(\tau)|
\le2ab\,h(\tau)
\le2\sqrt2\,ab\,\sqrt\lambda\,\sqrt{\mathcal F(\tau)}.
\tag{13}
$$
Integrating the inequality for $(\mathcal F+\epsilon)^{1/2}$ and then letting $\epsilon\downarrow0$ proves, for either sign of time,
$$
\boxed{
\sqrt{\mathcal F(\tau)}
\le\sqrt2\,b\sqrt\lambda(1+a|\tau|),
\qquad
\|H^{1/2}p(\tau)\|
\le2b\lambda(1+a|\tau|).
}
\tag{14}
$$
Thus the full complementary charge energy is smaller than the crude estimate from $q_{B_\lambda}[\psi]\le a$ alone. The improvement comes from retaining the exact ground energy and its feedback equation.

Equation (12) also gives $\|N^{1/2}p(\tau)\|\le\sqrt2\,b\sqrt\lambda(1+a|\tau|)$. It controls the actual force multiplier $F p(\tau)$ and the positive multiplication-form norm $\mathcal M_+^{1/2}p(\tau)$ by the same order. Thus the comparison includes a full complementary form-domain estimate. It still does not assert that $\mathcal M p(\tau)$ is a Hilbert-space vector.

Variation of constants in the finite equation (9) now gives
$$
\|g(\tau)-e^{-i\tau A}g_0\|
\le\int_0^{|\tau|}b\,h(s)\,ds
\le2b^2\lambda\left(|\tau|+\frac a2\tau^2\right).
\tag{15}
$$
Unitarity of the complete evolution supplies the complementary norm without any propagation assumption on $p$:
$$
\begin{aligned}
\|p(\tau)\|^2
&=1-\|g(\tau)\|^2\\
&\le2\|g(\tau)-e^{-i\tau A}g_0\|\\
&\le4b^2\lambda\left(|\tau|+\frac a2\tau^2\right).
\end{aligned}
\tag{16}
$$
The constants are uniform over the unit sphere of the finite ground space. Equations (15)--(16), followed by $\tau=\lambda t$ and removal of the scalar phase $c$, prove (2).

For comparison, there is also the exact short-time identity
$$
e^{-itH_\lambda}G-G e^{-i\lambda tA_0}
=-i\lambda\int_0^t
e^{-i(t-s)H_\lambda}S e^{-i\lambda sA_0}\,ds.
\tag{17}
$$
Its left propagator is the full coupled evolution. It yields the elementary bound $\lambda|t|\|S\|$ and can be combined with (2) at short times. Replacing that propagator by a free complementary evolution would produce a first insertion and would be a different expression. The proof of (2) does not make that replacement.

## Time range and feedback

At the natural phase time $|t|\le T/\lambda$, (2) gives
$$
\boxed{
\sup_{|t|\le T/\lambda}
\|e^{-itH_\lambda}G-e^{-i\lambda tA_0}G\|
\le C_T\sqrt\lambda .
}
\tag{18}
$$
The complete finite matrix $A_0$ is retained, including coherent ground multiplicities. Its strict positive lower bound is compatible with this comparison but is not needed to prove the energy estimate.

More generally, the right side of (2) tends to zero uniformly whenever
$$
\lambda\,D(\lambda T_\lambda)\longrightarrow0.
\tag{19}
$$
A useful sufficient range is $T_\lambda=o(\lambda^{-3/2})$. With the frozen binary parameter $\lambda=m^{-5}$, this permits every fixed polynomial time
$$
\boxed{
\sup_{|t|\le m^k}
\|e^{-itH_{m^{-5}}}G-e^{-it\,m^{-5}A_0}G\|
\longrightarrow0
\qquad\text{for each }k<\frac{15}{2}.
}
\tag{20}
$$
The stricter power than a previously estimated first insertion is not a contradiction. Equation (20) controls the exact coupled model, including its diagonal complementary term and arbitrarily many transitions; the earlier longer range concerned one specified linear insertion.

The estimate also bounds the actual feedback into the ground amplitude:
$$
\|S^*P e^{-itH_\lambda}G\|
\le2b^2\lambda(1+a\lambda|t|).
\tag{21}
$$
It follows directly from (8) and (14). No separate domain for $\mathcal M X_\kappa$ is used.

## Physical scope

This theorem concerns the globally defined frozen retained form $H+\lambda\mathcal M$. Its full polynomial potential is used only through the lower bound and domain in (4)--(6), together with the actual susceptibility. It does not use a confinement-induced spectral gap, compact resolvent or a gap above the ground sector of this global model.

In a binary channel, $\lambda=m^{-5}$ and the established physical expansion requires $|B|\ll m$. Global confinement or spectral gaps that develop at $|B|\asymp\lambda^{-1/5}=m$ cannot be interpreted as a physical child gap. Equations (18)--(20) do not make that interpretation.

There is a limited useful localization consequence. For any proper cutoff $\chi_K$ and any admitted time interval, the exact model obeys
$$
\|(1-\chi_K)e^{-itH_\lambda}G\|
\le\|(1-\chi_K)G\|
+\|e^{-itH_\lambda}G-e^{-i\lambda tA_0}G\|.
\tag{22}
$$
The first term uses the actual ground spatial tail and the finite unitary on its right. Thus the model remains predominantly inside a sublinear cone in ordinary norm over the times in (20), if $K=m^\alpha$ with $0<\alpha<1$. This is not a weighted derivative or physical fast-graph source estimate on the evolved complementary part.

The [normalized parent preparation](binary-ground-fast-graph-comparison.md) has an actual one-time source comparison on ground-supported annular profiles with the full $\mathcal M G$ output. Applying that result to the evolution in (20) would additionally require its intertwining error on the evolved $P$ component, its unbounded source weights and a varying center separation. Ordinary smallness of that component in (2) does not supply these graph bounds. No parent long-window propagator theorem, invariant prepared window, higher-rank eigenvalue or point-spectrum conclusion is asserted.

The result is a closed-form realization and an exact repeated-transition estimate for a concrete actual multiplier. No prior coefficient or resolvent calculation was rerun. These new deductions await independent review.
