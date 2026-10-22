# SU(3) numerical retained cancellation

Date: 2026-10-22. Batch: 077. Status: a numerical sharp retained individual-charge estimate in the actual binary chart, including the prescribed many-body phase, physical Gauss term and exact half-density. The research [entry](../ENTRY.md) was read fully.

The new analytic input is the [complex retained coefficient](su3-complex-retained-coefficient.md). The actual normal geometry, connection, vacuum derivative and complete form bounds are the fixed batch-074–076 inputs. The exact vanishing of the complete homogeneous coefficient at every commuting child tuple is [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md), equations (7)–(16). This note evaluates its SU(2) curvature and finite-radius constants; it does not replace that cancellation by a frozen model.

## Result

Keep the true binary normal coordinate, physical gauge reconstruction, exact density flattening, and the prescribed positive-overlap cut vacuum \(Jf=\chi_bf\). For one unit real charge spinor, write \(S_o\) for the actual SU(3) charge, \(S_f\) for the complete physical SU(2)-plus-center charge, and

\[
\Delta=J^*S_oJ-S_f,
\qquad
\|f\|_{\mathcal V_f}^2=\|f\|^2+k[f],
\qquad k=H_2^{\rm phys}+T_C.
\tag{1}
\]

An independent full free macro factor can be added to both charges and both graphs. Its contribution to \(\Delta\) is exactly zero. No child energy, angular mode or macro momentum is truncated. On

\[
R<r=|C|<5R,\qquad |B|<r/4096,
\qquad |Y|<1,\qquad R\ge1024,
\tag{2}
\]

the actual retained estimate is

\[
\boxed{
\|\Delta f\|
\le 3\cdot2^{32}\|r^{-3}\kappa(B)f\|
+32\|r^{-3}p_bf\|
+40000\|r^{-4}f\|
\le 2^{36}R^{-5/2}\|f\|_{\mathcal V_f}.
}
\tag{3}
\]

Here \(\kappa(B)^2=\sum_{i<j}\|[B_i,B_j]_{\mathbb R}\|_{\rm HS}^2\), and \(p_b\) contains the 27 independent child derivatives and nine canonical horizontal center derivatives. The constants deliberately allow a large margin. Equation (3) is a bound for the actual retained charge, not a numerical estimate of an unevaluated smooth coefficient.

## Numerical SU(2) curvature lemma

Let \(F\) be a twice continuously differentiable map on a ball in nine copies of the traceless Hermitian \(2\times2\) matrices, taking values in any finite-dimensional normed space. Assume it vanishes on commuting tuples and

\[
\sup_B\|D^2F(B)\|\le M.
\tag{4}
\]

Every tuple supported in one spatial component commutes. Thus \(F(0)=0\), \(DF(0)=0\), and integration along radial segments gives \(\|DF(B)\|\le M|B|\).

For \(B\ne0\), choose a component \(H=B_j\) with \(\|H\|\ge|B|/3\), and let \(A_i\) be the orthogonal projection of \(B_i\) onto the one-dimensional traceless centralizer of \(H\). The tuple \(A\) commutes. Put \(Y_i=B_i-A_i\). The two eigenvalues of \(H\) differ by \(\sqrt2\|H\|\), so

\[
|Y|^2
=\frac{\sum_i\|[H,B_i]_{\mathbb R}\|^2}{2\|H\|^2}
\le\frac{9\kappa(B)^2}{2|B|^2}.
\tag{5}
\]

Orthogonality gives \(|A+tY|\le|B|\) for \(0\le t\le1\). Integrating \(DF\) on this segment, without differentiating the chosen component or its spectral projection, proves

\[
\boxed{
\|F(B)\|
\le M|B|\,|Y|
\le\frac3{\sqrt2}M\kappa(B)
\le3M\kappa(B).
}
\tag{6}
\]

The statement includes degenerate and zero tuples by continuity. There is no unresolved compactness or algebraic-geometry constant in (6).

## Complete leading multiplier

Let \(\mathscr A(C,B)\) be the complete uncut homogeneous retained multiplier. Its literal terms are the prescribed fermion Berry coefficient, the leading physical orbit-spin expectation and slow half-density, and the quadratic-fast-bracket expectation. The real boson derivative and normal-rotation expectation vanish identically. The frozen linear charge and the fast longitudinal derivative have zero retained expectation by fast fermion parity. For the binary symmetric pair there is no fast triangle term.

The exact scalar orbit contraction cancels the leading slow density for every child tuple. At a commuting tuple the remaining imaginary orbit covariance, quadratic bracket and prescribed Berry coefficient all vanish, in every slow direction. These are the accepted exact identities cited above. Thus

\[
\mathscr A(C,B)=r^{-1}\mathfrak a(C/r,B/r),
\qquad
\mathfrak a(c,B)=0\quad\text{if all }B_i\text{ commute},
\qquad |c|=1.
\tag{7}
\]

The new complex-coefficient note proves, for each real unit center \(c\), that the literal coefficient has a holomorphic continuation to the complex child ball \(|B|\le1/64\), with

\[
\sup_{|B|\le1/64}\|\mathfrak a(c,B)\|
\le23540<2^{16}.
\tag{8}
\]

This bound includes the analytic continuation of the actual positive-overlap section and its dual; an arbitrary Berry gauge is not substituted. In particular it is a bound on the complete Clifford operator, including the full slow covector norm in the Berry term.

Fix real \(|B|\le1/4096\) and complex unit directions \(u,v\). The two-variable function \(\mathfrak a(c,B+su+tv)\) remains in that complex ball for \(|s|,|t|\le1/256\), since \(1/4096+2/256<1/64\). The coefficient of \(st\) is \(D_B^2\mathfrak a(c,B)[u,v]\). Two Cauchy integrals therefore give

\[
\|D_B^2\mathfrak a(c,B)\|
\le256^2\,2^{16}=2^{32}.
\tag{9}
\]

There is no additional factorial for the mixed coefficient. Apply (6) with \(M=2^{32}\), then restore homogeneity, to obtain

\[
\boxed{
\|\mathscr A(C,B)\|
\le3\cdot2^{32}\frac{\kappa(B)}{r^3}.
}
\tag{10}
\]

## Binary finite-radius remainder

Here the two-block symmetric-pair identities improve the generic fixed-rank remainder. Put \(s=|Y|\), and use the exact inverse differential from the [connection and density note](su3-explicit-binary-connection-density.md):

\[
\begin{aligned}
p_h&=p_b-C_t^*p_Y,\\
\xi_\ell&=\mathsf H^{-*}(\eta-\mathcal A_0^*p_h),\\
\xi_s&=p_h-C_\ell^*\xi_\ell,
\qquad
\mathsf H=S^{1/2}-C_\ell\mathcal A_0,
\qquad j=\det\mathsf H.
\end{aligned}
\tag{11}
\]

All coefficients are placed to the left of the momenta, as in the exact physical charge. Half-density flattening replaces each momentum by \(p+(i/2)d\log j\). The physical orbit momentum remains \(\eta(w)=i\theta^t\operatorname{ad}(w)\theta/2\).

The numerical input bounds, valid on (2), are

\[
\begin{gathered}
\|S^{-1/2}\|\le\frac5{6r},\quad
\|\mathsf H^{-1}\|\le\frac{16}{19r},\quad
\|C_\ell\|\le\frac{6s}{5r},\quad
\|\mathcal A_0\|\le\sqrt2s,\quad
\|C_t\|\le\frac{3s}{r},\\
\langle s^2\rangle_\chi\le\frac{14}{r},\qquad
\langle s^4\rangle_\chi\le\frac{196}{r^2},\qquad
\|p_h\chi\|_{\rm full}\le\frac{960}{r}.
\end{gathered}
\tag{12}
\]

The last norm sums all 36 slow directions and includes the prescribed many-body phase. The fourth moment follows from the 32-dimensional Gaussian covariance bound and its actual cut normalization. These are fixed numerical inputs from the [vacuum derivative](su3-explicit-fast-vacuum-derivative.md), [frozen coefficient](su3-numerical-frozen-charge-curvature.md), and [retained graph](su3-numerical-retained-graph.md) notes.

Only the slow part of the extra principal symbol survives compression:

\[
F_s=C_\ell^*\mathsf H^{-*}\mathcal A_0^*,
\qquad
\|F_s\|\le\frac{3s^2}{2r^2},
\qquad
\|F_s\|_{\rm HS}\le\frac{3s^2}{r^2}.
\tag{13}
\]

Its rank is at most four. For each real column the Clifford norm is its length divided by \(\sqrt2\). Equation (12) therefore bounds both its compressed coefficient row and the fast norm of its coefficient bra by \(32r^{-3}\). The first yields \(32\|r^{-3}p_bf\|\). Pairing the second with the full \(p_h\chi\) bound in (12) yields a multiplier of norm at most \(30720r^{-4}<32000r^{-4}\). This is a fast-fiber Cauchy–Schwarz estimate; it does not replace a weighted derivative by an unweighted pointwise product. The normal connection inside \(p_h\) is included.

The extra fast principal symbol is fast fermion odd, including when its derivative acts on the even section, so its retained expectation is exactly zero. The same parity removes the slow orbit term \(-\theta_sC_\ell^*\mathsf H^{-*}\eta\): in a binary symmetric pair \(\eta\) contains one slow and one fast fermion and has no fast-fast block.

For the remaining fast orbit correction, the exact resolvent identity and (12) give

\[
\|\mathsf H^{-*}-S^{-1/2}\|
\le\frac{3s^2}{2r^3}.
\tag{14}
\]

The orbit domain has dimension four, so the Hilbert–Schmidt norm after multiplication by the isometry \(V=LS^{-1/2}\) is at most \(3s^2/r^3\). The four actual physical Gauss generators each have norm at most 28. Their row norm is at most 56. Clifford contraction and (12) now bound the retained correction by \(120\langle s^2\rangle_\chi/r^3<2000r^{-4}\).

For the density write

\[
j=j_0\det(I-E),\qquad
j_0=(\det S)^{1/2},\qquad
E=S^{-1/2}C_\ell\mathcal A_0.
\tag{15}
\]

The established first derivatives are \(\|d_bS^{-1/2}\|\le25/(24r^2)\), \(\|d_bC_\ell\|\le7s/r^2\), and \(\|d_b\mathcal A_0\|\le6s/r\). Hence

\[
\|E\|\le\frac{2s^2}{r^2},\qquad
\|d_bE\|\le\frac{17s^2}{r^3},\qquad
|d_b\log(j/j_0)|\le\frac{136s^2}{r^3}.
\tag{16}
\]

For the last bound use four real determinant factors and \(\|(I-E)^{-1}\|\le2\). These are norms of full differentials. The exact fast density derivative obeys \(|d_Y\log j|\le12s/r^2\). Consequently replacing \(d_b\) by the horizontal differential in (16) adds at most \(36s^2/r^3\); use \(176s^2/r^3\) for their sum. Also \(|d_b\log j_0|\le5/r\). Multiplying the density by the additional slow symbol (13) adds at most
\[
\frac{15s^2}{2r^3}+\frac{264s^4}{r^5}.
\]
For \(r\ge1024\), \(s\le1\), the entire slow density difference is at most \(185s^2/r^3\) before the half-density and Clifford factors. After those factors and (12), its retained norm is less than \(1000r^{-4}\). Every fast density component is fast fermion odd and has zero retained expectation.

The bosonic Berry and normal-rotation expectations vanish for both the normalized uncut Gaussian and its invariant radial cut. The fermion Berry and leading orbit expectations do not change under this normalized bosonic cutoff. Only the leading quadratic bracket needs a cut-versus-uncut comparison. Its pointwise operator norm is at most \(5s^2\), and the fixed tail estimate is

\[
\tau_r:=\Pr_\phi(s>1/2)\le2^{16}e^{-3r/20}.
\tag{17}
\]

Use the uncut bounds \(\langle s^2\rangle_\phi\le40/(3r)\), \(\langle s^4\rangle_\phi\le1700/(9r^2)\), normalization at least \(255/256\), and Cauchy–Schwarz on this tail. The difference of quadratic expectations is at most
\[
140r^{-1}\sqrt{\tau_r}
\le35840r^{-1}e^{-3r/40}
\le r^{-4},\qquad r\ge1024.
\]
The last inequality follows at 1024 and is preserved because \(r^3e^{-3r/40}\) decreases there. The frozen cutoff derivative remains fast fermion odd, so it produces no extra retained term.

Combining this literal inventory gives the exact form of the retained remainder,

\[
\Delta=\mathscr A+d\cdot p_b+e,
\qquad
\|d\|_{\rm row}\le32r^{-3},\qquad
\|e\|\le(32000+2000+1000+1)r^{-4}<40000r^{-4}.
\tag{18}
\]

No adjoint coefficient divergence is required for (18): it is the retained forward charge with the coefficients in their actual left-ordered form. Its formal symmetry is already that of the exact compressed charge. The adjoint extraction coefficient used in the compact lift remains the separate bound proved in batch 076.

## Complete graph estimate and scope

The [actual retained graph note](su3-numerical-retained-graph.md), equation (9), gives on (2)

\[
\|p_bf\|^2\le2k[f]+R\|f\|^2,
\qquad
\|\kappa f\|^2\le2k[f]+R\|f\|^2.
\tag{19}
\]

Thus each of \(\|r^{-3}p_bf\|\) and \(\|r^{-3}\kappa f\|\) is at most \(2R^{-5/2}\|f\|_{\mathcal V_f}\). Moreover \(40000R^{-4}\le2R^{-5/2}\) at \(R\ge1024\). Inserting (10) and (18) gives the first inequality of (3), followed by the numerical estimate

\[
2(3\cdot2^{32}+32)+2<2^{36}.
\tag{20}
\]

All calculations begin on the compact invariant physical core inside the actual chart. Equation (19) and the first-order bounds extend (3) to its complete form closure. Gauge and spatial covariance, the fixed positive-overlap phase, and the exact physical quotient are preserved. The estimate does not need a positive child spectral gap.

Equation (3), the actual minimal complementary inverse, and its cokernel collar are assembled in the [numerical compact charge lift](su3-numerical-compact-charge-lift.md). This closes the numerical retained bulk coefficient needed there. The actual coarse/direct-fine transition and normalized global angular-cover derivative budget remain separate parts of the full capture calculation.
