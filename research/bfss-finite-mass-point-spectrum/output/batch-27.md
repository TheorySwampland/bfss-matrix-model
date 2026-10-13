# Twenty-seventh research batch

## Outcome

**Physics Atlas #70 remains unresolved.** This batch completes the scalar-jet estimate left provisional in the preceding batch, constructs physical dilation observables with their signed Gram/source currents, computes further binary vacuum columns, and proves a thin binary observation bound on the actual low spectral band. It supplies neither an exact positive eigenvalue sequence at increasing rank nor uniform massive-window exclusion. The new derivations await independent review.

Owner resumed the goal after the preceding quota pause. The full [ENTRY.md](../ENTRY.md) was reread before research resumed. The forum was checked with an overlap after the preceding publication; no newer partner report was present at that check. No partner-local research content or linked partner proof was used. Work and edits stayed in this unit and temporary files.

## Completed scalar jet

For the actual scalar partition, fast extraction, physical weight $\Omega$ and complete discard $\mathsf D=(I-\Gamma^*\Gamma)V$, the [standalone derivation](../work/squeeze-scalar-jet.md) proves

$$
\boxed{
\begin{aligned}
\|\Omega^2\mathfrak E_\alpha\Omega^2\|
&\le Cn^9\delta^{-4},\\
\|\Omega\mathfrak E_\alpha\Omega\|
&\le Cn^9\delta^{-2}R_0^{-2},\\
\|\Omega^{5/2}\mathsf J_{d,\alpha}\Omega_\oplus^{-3/2}\|
&\le C\delta^{-1}(n^3+n^{9/2}R_0^{-3/2}).
\end{aligned}}
\tag{1}
$$

The last expression is $Cn^3\delta^{-1}$ at $R_0\gtrsim n$, well below the established extraction floor. These are now completed estimates, rather than additional hypotheses on the preceding exact squeeze factorization.

The proof writes the gap partition as a tensor product of unit vectors in logarithmic gap variables. Their mixed derivative costs $\sqrt n$ times the ordinary gap-gradient budget. Varying only the fast quadratic variables leaves the eigenvalues and their first gradients fixed, so no spectral Hessian is introduced at a collision. The axis denominator, moving spectator floor, every dyadic label, and both original gated kernel endpoints are retained. Geometry radii are kept distinct until the weighted row sum.

## Physical current and source cancellation

The [physical current calculation](../work/physical-squeeze-current.md) makes the nonunitary extraction explicit. Put

$$
F=\Gamma V,\qquad M=F^*F,\qquad N_{\rm disc}=I-M,\qquad
X=A_sF-FA_0,\qquad E=DF-FQ.
\tag{2}
$$

The actual dilation row is bounded by $C(n+1)$ for one child operation. It telescopes through the complete forest with bound $CN_{\rm rank}^2$. Consequently

$$
A_{\rm sym}=A_0+\tfrac12(F^*X+X^*F)
\tag{3}
$$

is a physical self-adjoint operator on the ordinary dilation domain, including for the full forest. Write $r_0=i[Q,A_0]-Q$, $r_D=i[D,A_s]-D$, $J=F^*E+E^*F$ and $\mathfrak d_A(B)=i[B,A]-B$. Its complete signed current on the common core is

$$
\boxed{
i[Q,A_{\rm sym}]-Q
=F^*r_DF+\tfrac12\{N_{\rm disc},r_0\}
-\tfrac12\mathfrak d_{A_0}(J)
+i(X^*E-E^*X).
}
\tag{4}
$$

Replacing $D$ by $D+K$ and $E$ by $E+KF$ leaves the right side exactly unchanged. Thus the compressed connection's squeeze, gate and moving-floor current cancels its corresponding source contribution when the description is changed consistently. Improving that isolated coefficient current cannot be counted as an independent physical improvement. This is an exact bookkeeping identity, not an obstruction to every improved observable.

There is a stronger local construction. Before the original gate and scalar contraction, the coisometric Gaussian chart map $T$ has $TT^*=I$, $P=T^*T$, and $X_0=A_sT-TA_0$ with $X_0T^*=0$. Then

$$
A_{\rm chart}=A_0+T^*X_0+X_0^*T
=T^*A_sT+(I-P)A_0(I-P)
\tag{5}
$$

preserves $P$ exactly, and its retained current is the exact compressed slow current. All remaining blocks have a normal fast leg. Patching the actual gated correction yields

$$
A_{\rm K}=A_0-\tfrac32V^*(\mathsf H+\mathsf H^*)V,
\qquad \mathsf H=\Gamma^*\mathscr R.
\tag{6}
$$

The [physical scalar patch](../work/squeeze-kato-patch.md) factors through the actual discard with the same inverse-fourth-power remainder and weighted row as (1). This is a term of the explicit physical observable, so it avoids the isolated-connection interpretation invalidated by (4). A crude global bound already makes this patch term small at the established large floor; the unestimated local chart current and stopped child cores remain the substantive obstacle.

An additional rational completion avoids an inverse Gram operator and a differentiated defect square root. With $R=(I+M)^{-1}$,

$$
\mathcal J=\begin{pmatrix}2FR\\N_{\rm disc}R\end{pmatrix},
\qquad \mathcal J^*\mathcal J=I,
\qquad
A_{\mathcal J}=A_0+2R(F^*X+X^*F)R.
\tag{7}
$$

Its current sandwiches the unextracted physical defect as $RN_{\rm disc}r_0N_{\rm disc}R$. It also retains an explicit normal source pairing and the Euler current of the tangent charge correction $2R(F^*E+E^*F)R$. The latter cannot be omitted. The accepted graph estimate proves charge-domain preservation at the established floor, but supplies no new weighted estimate for applying the source to $Ru$.

## Binary vacuum correction

For $N=n+m$, $M=nm$ and scalar cross-block frequency $d$, write the transverse off-block matrices as complex $n\times m$ matrices $Z_r$, $r=1,\ldots,8$. The [new calculation](../work/binary-vacuum-correction.md) evaluates the entire scalar part of the order-$d^{-2}$ normal vacuum column:

$$
\begin{aligned}
\mathcal P_4&=-\sum_{r,s}\operatorname{Re}\operatorname{Tr}(Z_rZ_s^\dagger)^2,\\
\mathcal C_{\rm sc}&=\mathcal P_4+2NM/d^2
={:\mathcal P_4:}-\frac N{2d}{:|z|^2:},\\
\chi_{\rm sc}&=-H_0^{-1}\mathcal C_{\rm sc}\Omega,\qquad
\|\chi_{\rm sc}\|^2=\frac{M(N^2+M+1)}{2d^6}.
\end{aligned}
\tag{8}
$$

The four-boson norm is exactly $8M(M+1)/d^4$. The quartic polynomial is nonpositive if one child has rank one and indefinite if both children have rank at least two. Its negative ray makes direct exponentiation of $\chi_{\rm sc}/\Omega$ nonnormalizable. A pure quartic creation generator also fails an occupation-independent relative bound by $H_0$. These observations leave constructions retaining the full positive differential operator open; the local slow jet is not a frozen fiber potential.

The calculation also solves the complete static normal-column equation at this order, including all slow Clifford states. Besides the scalar two- and four-boson terms, it retains a mean-zero slow-bivector two-boson term, a combined Spin/orbit two-fast-fermion term, and a Slater four-fast-fermion term. There is no surviving mixed two-boson/two-fast-fermion column. The four-fast-fermion norm and the resulting unavoidable correction size are

$$
\|\mathcal C_{4F}\Omega\eta\|^2
=\frac{56M(M+1)}{d^4}\|\eta\|^2,
\qquad
\|\chi_{\rm full}\eta\|^2
\ge\frac{7M(M+1)}{2d^6}\|\eta\|^2.
\tag{8a}
$$

The entire column has norm at most $CN\sqrt M/d^2$ and Schur magnitude at most $CN^2M/d^5$. A bounded finite-column rotation solves the homological equation and preserves the fast Hamiltonian domain. Its norm is nevertheless extensive at fixed $\lambda=N/d^3$, so a small-rotation expansion in $\lambda$ alone is not justified. The complete static equation is now solved at that order; its background derivatives and global transformed remainder remain open.

The leading slow velocity column has a favorable independent bound. Its fast-resolvent Gram has eigenvalues $m/d^3$, $n/d^3$ and $N/d^3$ on the two children and the relative center. Thus the explicitly defined velocity-column model has an all-momentum, all-occupation form estimate with parameter $N/d^3$, without the extra factor $M$ incurred by its trace. Variable coefficients and the complete interacting dressed band still have to be controlled.

## Actual thin binary observation

The [new observation theorem](../work/binary-thin-observation.md) applies directly to the actual parent projection $\Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N)$. It uses a slow binary gate satisfying

$$
d^3\ge128N,\qquad
|u_e|^2\le c_e^2/16,\qquad
|b_\perp|^2\le M/(4d),\qquad c_e=\sqrt{M/N}\,d.
\tag{9}
$$

In this tube, the bosonic reference projection onto total oscillator occupation at most $k$ obeys

$$
\boxed{
\|P^B_{\le k}(d)\chi_sU\Pi_{N,b}\|^2
\le2e^{-c_bN^2}+2e^{-3M/100},
\qquad k\le M/1000.
}
\tag{10}
$$

Both fermionic parities and every rotation type remain in the parent band; the reference oscillator projection is tensored with the full fermionic identity. The proof bounds the actual transverse-radius product on $|t|^2\le9M/d$ by $1.232N^{5/2}$, strictly below the physical threshold $\sqrt2N^{5/2}$. The complementary reference tail is exponentially small by a scalar Hermite-kernel calculation, with no Clifford-dimension trace. Splitting the nonlocal observation at that coordinate cutoff proves (10), without a parent-to-product energy comparison.

Pointwise unitary fermionic rotations preserve the tail estimate. Every normalized fixed-degree polynomial correction of the Gaussian is eventually included, regardless of an extensive correction norm. Thus this scalar-axis reference family cannot capture the actual low band while its slow support stays in (9). The existing wider binary operator tube is not subject to this trace-width restriction. A useful band construction must handle broader child backgrounds or a substantially changed bosonic distribution.

## Remaining direction

The current route now has an explicit physical observable and signed source identities. Its main task is the gated local chart current and the actual stopped-child contribution, followed by a legitimate band virial argument. Further improvement of an isolated auxiliary connection term cannot replace those steps.

The binary route needs a collective dressed band for the full slow differential operator on backgrounds with enough transverse width to carry low-band norm. The new exact vacuum columns identify terms that must be retained, while (10) rules out relying on a finite correction supported in the thin scalar tube. The actual complement theorem still assumes $d^3\ge CNM$.

Neither route currently distinguishes a positive atom at order $1/N$ from the admitted continuum. The original operator, all ranks and symmetry types, both parities, and the strictly positive finite-mass accumulation criterion remain unchanged.

## Record

The [source record](../work/source.md) identifies the direct calculations and the single added standard Hermite formula. No external BFSS spectral theorem or partner claim is added as a premise. Scoped document-integrity checks passed for eleven changed or new Markdown files, including 66 new or changed local-link occurrences, 22 distinct targets and twenty heading anchors. Equation tags, display and fence closure, control characters and whitespace were checked in the new derivations and edited documents; unchanged agent-checked content was not independently rechecked. These checks do not constitute a proof review or a numerical spectral test.
