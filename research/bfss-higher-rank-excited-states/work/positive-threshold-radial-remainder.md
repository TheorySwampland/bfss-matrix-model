# Positive threshold radial remainder

Date: 2026-10-14. Batch: 044. Status: the actual annular Schur expansion extends to a uniform $L^2$ operator estimate with bounded physical radial momentum cutoffs on both sides. The proof uses the actual fast inverse, then the complete high-child elimination and the existing comparison with the one global exterior inverse. It does not prove an unsandwiched tail expansion or analytic continuation. These deductions await independent review.

The unit [ENTRY.md](../ENTRY.md) was read in full. The coefficient is the one determined in [positive threshold radial symbol](positive-threshold-radial-symbol.md). The finite source construction is [positive threshold Schur coefficient](positive-threshold-schur-coefficient.md), and the global domain and collar comparison are those of [global exterior Feshbach](global-exterior-feshbach.md).

## Statement

Fix one finite ordinary reducing sum with third row greater than four, a color-conjugation sign, and the complete finite child window $\Pi_\Lambda$. Every admitted child eigenspace and its multiplicity is retained, including every lower open channel in the fixed bounded energy neighborhood. Write $A_\Lambda=\Pi_\Lambda H_2\Pi_\Lambda$.

Use the canonical center radius $\rho=|y|$ and the physical root separation $d(\rho)=\omega\rho$, where $\omega=\sqrt{3/2}$. After the radial unitary to $L^2(d\rho)$ and the fixed angular reduction, set

$$
\rho=Rx,\qquad h=R^{-1},\qquad \eta=R^{-1/2},\qquad
p=hD_x,
\qquad D_x=-i\partial_x.
\tag{1}
$$

Here $x$ is one radial variable. The finite angular enlargement required by the source jets is retained; its physical transverse derivatives are $O(R^{-1})$. A generic full nine-dimensional momentum cutoff admitting arbitrary transverse momentum of order one is not intended.

Choose real $\chi\in C_c^\infty((1,2))$ and $\psi\in C_c^\infty(\mathbb R)$, and put

$$
\mathsf A_h=\chi(x)\psi(hD_x)\chi(x).
\tag{2}
$$

The cutoff $\psi$ may equal one on any fixed bounded interval containing all real radial momenta of the retained open channels in the chosen energy neighborhood. Its support and all constants are fixed as $R\to\infty$; in particular no division by an opening channel momentum occurs.

Let $\widehat V_{z,R}$ be the actual global exterior interaction $V_z$, conjugated by radial dilation. Define the finite coefficient

$$
\begin{aligned}
c_3(x,p;z)=d_0(x)^{-3}\bigg[&
48\left(A_\Lambda+\frac{p^2}{2}-z\right)
+\Pi_\Lambda\left[H_2,-i\left(D_e+\frac12D_\perp\right)\right]\Pi_\Lambda
-3p^2\bigg],\\
&d_0(x)=\omega x.
\end{aligned}
\tag{3}
$$

The angular dependence in the child dilations is compressed with the same complete fixed ordinary channel space. Their finite matrix elements are defined on the Schwartz child core before this final compression. The result is

$$
\boxed{
\left\|\mathsf A_h
\left[\widehat V_{z,R}-R^{-3}\operatorname{Op}_h^{\rm W}(c_3(\cdot,\cdot;z))\right]
\mathsf A_h\right\|_{L^2\to L^2}
\le C R^{-4}.
}
\tag{4}
$$

The estimate is uniform for $z$ in the fixed bounded neighborhood below the complementary gap, including nonreal $z$ and the retained real thresholds. The Weyl quantization in (4) gives the symmetric radial ordering. In physical variables its symbol is

$$
d(\rho)^{-3}\left[
48\left(A_\Lambda+\frac{D_\rho^2}{2}-z\right)
+\Pi_\Lambda\left[H_2,-i\left(D_e+\frac12D_\perp\right)\right]\Pi_\Lambda
-3D_\rho^2\right],
\tag{5}
$$

with the outer coefficient and radial derivatives symmetrically quantized. Equation (5) is not a claim that the uncut full interaction is a local differential operator.

## Uniform source class

For every fixed nonnegative integer $j$,

$$
\|(hD_x)^j\mathsf A_h\|_{L^2\to L^2}\le C_j.
\tag{6}
$$

Indeed, commute the $j$ derivatives through the left $\chi$. Every resulting term contains a bounded multiplier $h^m\chi^{(m)}$ and the bounded Fourier multiplier $p^{j-m}\psi(p)$, followed by the right $\chi$. This proves (6) without an assumption that the unscaled $x$ derivatives remain bounded. The range of $\mathsf A_h$ has compact radial support inside the larger annular problem.

The old smooth-profile seminorm estimate cannot simply be applied with its profile replaced by $\mathsf A_hf$: its unscaled derivatives can grow like $h^{-j}$. Instead redo the finite source construction with the physical derivative $p=hD_x$.

Every coefficient involved there is a finite polynomial or derivative word applied to a fixed child eigenspace and to a finite fast oscillator word, with smooth bounded dependence on $x$ in the annulus. The existing child Schwartz bounds and fast moment bounds control any prescribed finite list of such words. The fast inverse $L(x)^{-1}$ on a source word and its required finite $x$ derivatives have the same control, since the scalar-center fast gap is bounded below uniformly in $x$.

Physical derivatives of a coefficient are $h\partial_x$, and therefore do not lower an order in $\eta$. Combining product differentiation with (6) gives uniform $L^2$ bounds for every finite source word needed below, on inputs $\mathsf A_hf$, in terms of $\|f\|_2$. Taylor remainders in the small child parameter $\eta^2B$ have the same bound: on its small region use the finite coefficient derivatives, and on its complement use sufficiently many fixed child moments. Fast and child cutoff errors remain smaller than any prescribed inverse power after choosing those finitely many moments. These estimates concern the known source words, not arbitrary vectors in the fast complement.

## Actual fast inverse

First work on a larger Dirichlet annular product tube, with the support of (2) separated from its artificial boundaries by a collar comparable with $R$. Flatten its actual density and use the smooth Kato identification of the covariant fast line, exactly as in the finite-profile construction. Write its fast diagonal and coupling as

$$
\begin{aligned}
D_\eta&=\eta^{-2}L+C_0(p)+\eta C_1(p)+\eta^2C_2(p)+\cdots,\\
B_\eta&=\eta B_1+\eta^2B_2(p)+\eta^3B_3(p)+\eta^4B_4(p)+\cdots.
\end{aligned}
\tag{7}
$$

Here $B_1$ and $L$ have no radial momentum dependence; $B_2(p)$ contains the radial breathing source and is at most affine in $p$. The common radial kinetic energy $p^2/2$ is part of $C_0(p)$. All operator products in (7) use their actual differential ordering; Weyl symbols are only a later way to express the finite retained coefficient.

The actual annular fast compression has its physical growing gap. Thus, for the stated bounded energy set,

$$
\|(D_\eta-z)^{-1}\|_{L^2\to L^2}\le C\eta^2.
\tag{8}
$$

This is the annular fast inverse, not the full exterior inverse with a fixed inner radius and not the complete high-child inverse. Those other inverses are handled separately below. No global Neumann expansion of $C_0$ against $L$ is used.

Set

$$
X_\eta=\eta^3L^{-1}B_1+\eta^4L^{-1}B_2(p),
\qquad
\mathfrak r_z=B_\eta-(D_\eta-z)X_\eta.
\tag{9}
$$

The $\eta$ and $\eta^2$ terms cancel exactly. The first remaining term is

$$
\eta^3\bigl[B_3(p)-(C_0(p)-z)L^{-1}B_1\bigr].
$$

Its physical second derivatives are bounded by (6). Coefficient commutators carry the additional factor $h=\eta^2$. The finite-source estimates therefore give

$$
\boxed{
\|\mathfrak r_z\mathsf A_h\|_{L^2\to L^2}\le C\eta^3,
\qquad
\|[(D_\eta-z)^{-1}B_\eta-X_\eta]\mathsf A_h\|
\le C\eta^5.
}
\tag{10}
$$

The exact source approximation is for the full actual fast inverse. It does not replace that inverse by its scalar fiber value. The second estimate in (10) alone would be too weak to infer (4) by applying the unbounded coupling adjoint; the next identity is what gives the stronger Schur estimate.

## Completed square and coefficient

For complex as well as real $z$, the exact operator-form identity is

$$
\begin{aligned}
B_\eta^*(D_\eta-z)^{-1}B_\eta
={}&B_\eta^*X_\eta+X_\eta^*B_\eta
-X_\eta^*(D_\eta-z)X_\eta\\
&+\mathfrak r_{\bar z}^*(D_\eta-z)^{-1}\mathfrak r_z.
\end{aligned}
\tag{11}
$$

It follows by substituting (9) into the last line and expanding. At nonreal energy the residual on the left must be $\mathfrak r_{\bar z}^*$, as displayed. Initially use smooth inputs in the stated source domain; the uniform estimates then extend the sandwiched forms to all of $L^2$.

Equations (8) and (10) give the direct operator estimate

$$
\|\mathsf A_h\mathfrak r_{\bar z}^*
(D_\eta-z)^{-1}\mathfrak r_z\mathsf A_h\|
\le C\eta^8.
\tag{12}
$$

The other terms of (11), together with the actual retained diagonal, involve only finitely many explicit source words. Expand $B_\eta$ through $B_4$, $D_\eta$ through $C_1$, and the retained diagonal through order $\eta^7$. The uniform source argument above gives an $O(\eta^8)$ remainder for their sandwiched forms.

Fast-boson reflection supplies the exact relation $\widehat H_{-\eta}=\Gamma_t\widehat H_\eta\Gamma_t$. The covariant line and cutoffs commute with $\Gamma_t$, while the line itself has reflection eigenvalue $+1$. Also $h=\eta^2$ and $\mathsf A_h$ are unchanged under $\eta\mapsto-\eta$. Thus the retained coefficients at orders $\eta^5$ and $\eta^7$ vanish, including their differential-ordering contributions. This conclusion uses the finite expansion with its $O(\eta^8)$ remainder; evenness by itself would not exclude an absolute-value odd power.

At order $\eta^4$, the actual supersymmetric cancellation is the exact multiplication identity

$$
A_4-B_1^*L^{-1}B_1=0.
\tag{13}
$$

There is no hidden order-$\eta^6$ contribution from Weyl composition of (13): all three factors $B_1^*,L^{-1},B_1$ are independent of $p$, so their Weyl product equals their ordinary multiplication product. The same cancellation holds inside the cutoffs without commuting those cutoffs through the factors.

The first surviving coefficient is order $\eta^6$. Its momentum-dependent part is exactly the radial coefficient (3): the common kinetic energy in $C_0(p)-z$ gives $48d_0^{-3}p^2/2$, and the radial breathing source gives $-3d_0^{-3}p^2$. The full child part is the already calculated child dilation commutator plus $48d_0^{-3}(A_\Lambda-z)$. The simultaneous charge calculation in the radial-symbol note excludes an additional child-center term linear in $p$.

Reordering a factor in this $\eta^6$ coefficient introduces at least one additional $h=\eta^2$, and hence contributes at most $O(\eta^8)$ after the cutoffs. The symmetric quantization of (3) is therefore valid with exactly the remainder claimed. The leading multiplication cancellation and the extra $h$ are the specific reasons that radial oscillation does not create an omitted order-$R^{-3}$ ordering term.

This proves the fast Schur version of (4) as an operator estimate: for arbitrary $f,g\in L^2$, its residual form on $\mathsf A_hg,\mathsf A_hf$ is bounded by $C\eta^8\|g\|_2\|f\|_2$. At complex energy this mixed estimate follows directly from (11); real-energy polarization is not used to infer a bound at a different energy.

## Complete complement and global exterior

The preceding step eliminates the fast complement only. On the remaining slow orthogonal complement of the complete child window, the established form inverse has a fixed positive gap on the energy neighborhood. The exact mixed low-to-high Schur block has size $O(R^{-5/2})$ in the physical slow form graph. For (2), this graph is uniformly bounded by (6), since the child input window and angular enlargement are fixed. The second Schur elimination consequently contributes at most

$$
C R^{-5}\|g\|_2\|f\|_2
\tag{14}
$$

to the retained sandwiched form. This is smaller than $R^{-4}$. No expansion of the high-child inverse is required, and intermediate child states have not been projected back onto one selected eigenspace.

Finally compare the actual annular complement with the one global exterior complement. The established radial and transverse collar estimate applies to these sources: their spatial support has the same macroscopic separation as before, and all physical derivatives entering the source and collar commutator are uniformly bounded by (6). The global inverse therefore changes the local sandwiched form by an exponentially small term, together with the arbitrarily high-order child and fast cutoff errors. The global gap alone is not used to claim the growing fast bound (8). This comparison, after the fast and high-child steps, proves (4) for the actual $V_z$.

## Compact-source scope

Equation (4) is stronger than the earlier fixed smooth-profile form estimate: it is uniform over all $L^2$ inputs behind the fixed bounded-physical-momentum cutoffs. It includes oscillatory lower open channels and momenta tending to zero, with every retained multiplicity unchanged.

It remains an estimate with cutoffs on both sides. The source construction gives a fast reconstruction error of order $\eta^5$ in (10), while its completed-square pairing gives the order-$\eta^8$ Schur error. It does not by itself give $\|[V_z-V_z^{(3)}]\mathsf A_h\|=O(\eta^8)$ with unrestricted output, or a global norm bound without the radial momentum cutoffs.

In particular a compactly supported physical source is not momentum band-limited, and its propagated exterior field is not known to lie in the range of $\mathsf A_h$. Inserting (4) into a full compact-source tail response requires either an exact change-of-variable identity that retains the complete transformed remainder, or additional estimates for the high-momentum and mixed-cutoff terms. A near-characteristic double-cutoff bound alone does not supply an asymptotic expansion of that response. No coefficient of a compact-source threshold germ, meromorphic continuation, or unbounded positive point spectrum follows from (4).

All constants depend on the fixed energy neighborhood, child window, finite ordinary sum, chosen cutoffs, and finitely many established child and fast source moments. No uniformity over growing angular sectors or child windows is asserted.
