# Point penalty continuum scale

Date: 2026-10-20. Batch: 056. Status: a quantitative separation of true parent levels from continuum levels in the confinement-penalty diagnostic, including a sharp threshold exponent at rank three. No parent eigenspace is shown to be nonzero. New deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [confinement-penalty criterion](point-spectrum-confinement-penalty.md), the unrestricted [SU(3) critical threshold estimate](su3-positive-threshold-endpoint.md), and the actual [dressed threshold packet](threshold-lap-scaling-obstruction.md#dressed-annular-packet). The [SU(4) nonthreshold reduced estimate](su4-nonthreshold-point-removal.md) gives a separate application. No old numerical certificate or derivation is rerun.

## Result

At a fixed positive SU(2) child threshold $\tau$ of $H_3$, let

$$
d=\dim\ker(H_3-\tau).
$$

This number is finite and may be zero. For the auxiliary form

$$
\mathfrak a_{\delta,\tau}[u]
=\|(H_3-\tau)u\|^2+\delta\langle u,\rho u\rangle,
\qquad \rho=\langle X\rangle,
\tag{1}
$$

write its compact-resolvent eigenvalues as $\lambda_j(\delta,\tau)$. Then, for every fixed $k\ge1$,

$$
\boxed{
\begin{aligned}
\lambda_j(\delta,\tau)&=\delta\mu_j+O(\delta^{6/5}),
&&1\le j\le d,\\
c_\tau\delta^{4/5}
&\le\lambda_{d+k}(\delta,\tau)
\le C_{\tau,k}\delta^{4/5},
&&\delta\downarrow0.
\end{aligned}
}
\tag{2}
$$

Here $\mu_j$ are the eigenvalues of the first position-moment matrix on the actual parent eigenspace. Thus the continuum exponent $4/5$ previously supplied only as an upper bound is sharp. The low penalty spectral projection converges to the parent projection at rate $O(\delta^{1/5})$.

For the polynomial penalty $\delta\rho^2$, the corresponding conclusions are

$$
\boxed{
\begin{aligned}
\widetilde\lambda_j(\delta,\tau)
&=\delta\widetilde\mu_j+O(\delta^{4/3}),
&&1\le j\le d,\\
c_\tau^{(2)}\delta^{2/3}
&\le\widetilde\lambda_{d+k}(\delta,\tau)
\le C_{\tau,k}^{(2)}\delta^{2/3}.
\end{aligned}
}
\tag{3}
$$

Its low spectral projection converges at rate $O(\delta^{1/3})$. All constants concern a fixed physical threshold; no increasing-energy rate is inferred. Neither (2) nor (3) establishes $d>0$.

## Resolvent to residual inequality

The useful abstract hypothesis is a reduced physical weighted resolvent bound at a fixed real energy $e$. Let $H$ be self-adjoint, $\rho\ge1$ a positive position multiplication operator, and $P$ a finite-rank reducing projection. Write $Q=1-P$. Suppose for some $s>0$,

$$
\sup_{0<\eta\le1}
\|\rho^{-s}Q(H-e-i\eta)^{-1}Q\rho^{-s}\|
\le C_s.
\tag{4}
$$

No commutation between $\rho$ and $P$ is assumed. Put

$$
R_Q(\eta)=Q(H-e-i\eta)^{-1}Q.
$$

The exact self-adjoint resolvent identity gives

$$
R_Q(\eta)R_Q(\eta)^*
=\eta^{-1}\operatorname{Im}R_Q(\eta).
$$

Consequently

$$
\|\rho^{-s}R_Q(\eta)\|
\le(C_s/\eta)^{1/2}.
\tag{5}
$$

Let $u\in D(H)\cap Q\mathcal H$ be normalized, with finite

$$
m_p(u)=\langle u,\rho^p u\rangle,\qquad p>0,
\qquad r=\|(H-e)u\|.
$$

For $0<r\le1$, apply (5) with $\eta=r$ to

$$
u=R_Q(r)\bigl((H-e)u-ir u\bigr).
$$

It follows that

$$
\|\rho^{-s}u\|^2\le4C_s r.
\tag{6}
$$

If $r=0$, the same argument with arbitrary $\eta\downarrow0$ contradicts normalization, so this case is impossible under (4). Jensen's inequality for the probability measure $|u(X)|^2\,dX$, including the full finite coefficient fiber, gives

$$
\|\rho^{-s}u\|^2
=\langle(\rho^p)^{-2s/p}\rangle_u
\ge m_p(u)^{-2s/p}.
\tag{7}
$$

For $r>1$, the trivial bound $r\ge1\ge m_p(u)^{-2s/p}$ suffices. Thus with

$$
c_s=\min\{1,(4C_s)^{-1}\}
$$

the global normalized inequality is

$$
\boxed{
\|(H-e)u\|\ge c_s\,m_p(u)^{-2s/p},
\qquad u\in Q\mathcal H,\quad \|u\|=1.
}
\tag{8}
$$

This uses only the actual reduced resolvent and the unweighted residual. No weighted residual, time-integrated trace theorem, or spatial domain invariance of $P$ is inserted.

## Continuum penalty lower bound

Define the original physical penalty form with exponent $p$,

$$
\mathfrak a_{\delta,e}^{(p)}[u]
=\|(H-e)u\|^2+\delta m_p(u).
\tag{9}
$$

Set

$$
\alpha=\frac{4s}{p},\qquad
\nu=\frac{\alpha}{\alpha+1}=\frac{4s}{p+4s}.
$$

For normalized $u\in Q\mathcal H$, (8) gives

$$
\mathfrak a_{\delta,e}^{(p)}[u]
\ge c_s^2m_p(u)^{-\alpha}+\delta m_p(u)
\ge K_{s,p}\delta^\nu,
\tag{10}
$$

where the explicit minimization over $m>0$ yields

$$
K_{s,p}
=(\alpha+1)\alpha^{-\alpha/(\alpha+1)}
c_s^{2/(\alpha+1)}>0.
\tag{11}
$$

Using all $m>0$ rather than $m\ge1$ only weakens the lower bound and is valid for every $\delta>0$. Homogeneity makes (10) a form inequality on the unnormalized $Q$ subspace.

The actual penalty form has compact resolvent at fixed rank by the physical elliptic and moment argument in the preceding note. If $d_P=\operatorname{rank}P$, every $(d_P+1)$-dimensional trial space contains a nonzero vector in $Q\mathcal H$. Min-max therefore proves

$$
\boxed{
\lambda_{d_P+1}^{(p)}(\delta,e)\ge K_{s,p}\delta^\nu.
}
\tag{12}
$$

The same lower bound holds for every subsequent auxiliary eigenvalue. This argument does not require the penalty multiplication to preserve the orthogonal decomposition.

At rank three, the critical reduced estimate has $s=1$ throughout each compact positive energy window, including positive child thresholds. If $P_I$ contains the entire actual parent point spectrum in a slightly larger window, (12) is uniform for $e$ in the smaller window, with $d_P=\operatorname{rank}P_I$. Its constants depend on that fixed window and the actual matching inverse.

At rank four, on a fixed nonthreshold neighborhood, the new reduced estimate permits any $s>1/2$. Thus the first-moment penalty has $\nu=4s/(1+4s)>2/3$, and the same codimension lower bound holds after removal of the finite parent point band. The threshold endpoint $s=1$ is not thereby proved for rank four. These nonthreshold bounds also do not attain the endpoint exponent $2/3$ merely by sending $s\downarrow1/2$: the constants may diverge.

## Quantitative parent-level splitting

For the sharper fixed-energy conclusion, take $P=\mathbf1_{\{e\}}(H)$ and suppose (4) holds with this exact eigenspace removed. Assume also

$$
\rho^pP\in\mathcal B(\mathcal H).
\tag{13}
$$

This stronger moment is available at rank three for $p=1,2$ from [all-label polynomial decay](su3-all-label-polynomial-decay.md); the eigenvectors have every physical weight strictly below $5/2$. It is not inferred from the unrestricted SU(4) first moment alone.

Let

$$
M=P\rho^pP\big|_{P\mathcal H},\qquad
B=Q\rho^pP.
$$

They are bounded, and $M$ is a positive $d\times d$ matrix. Restrict (9) to $Q\mathcal H$ and denote its associated operator by $T_\delta$. Because $P$ commutes with $H$, the complete auxiliary operator is exactly the bounded off-diagonal form sum

$$
A_{\delta,e}^{(p)}
=
\begin{pmatrix}
\delta M&\delta B^*\\
\delta B&T_\delta
\end{pmatrix},
\qquad
T_\delta\ge K_{s,p}\delta^\nu.
\tag{14}
$$

The decomposition of the form domain is justified by the finite moments of $P\mathcal H$. Hypothesis (13) makes the off-diagonal block a bounded Hilbert-space map, so (14) does not assert an unproved operator-sum domain for $\rho^p$.

Min-max on $P\mathcal H$ gives $\lambda_j\le\delta\mu_j$ for $1\le j\le d$, where $\mu_j$ are the eigenvalues of $M$. For small $\delta$, this entire band lies below $\tfrac12K_{s,p}\delta^\nu$. If $A_{\delta,e}^{(p)}u=\lambda u$ there, write $u=x+y$ with $x=Pu$, $y=Qu$. The second row gives

$$
y=-\delta(T_\delta-\lambda)^{-1}Bx,
\qquad
\|y\|\le C\delta^{1-\nu}\|x\|.
\tag{15}
$$

The first row becomes the finite-dimensional exact equation

$$
\left[
\delta M-\delta^2B^*(T_\delta-\lambda)^{-1}B
\right]x=\lambda x.
\tag{16}
$$

The subtracted matrix is positive and has norm at most $C\delta^{2-\nu}$. Finite-dimensional min-max, or counting the inertia of the Schur complement as $\lambda$ increases, yields

$$
\boxed{
\delta\mu_j-C\delta^{2-\nu}
\le\lambda_j^{(p)}(\delta,e)
\le\delta\mu_j,\qquad 1\le j\le d.
}
\tag{17}
$$

There are exactly $d$ eigenvalues in this band by (12). Applying (15) to an orthonormal basis of the low auxiliary eigenspace gives, for its orthogonal projection $\Pi_\delta$,

$$
\boxed{
\|\Pi_\delta-P\|\le C\delta^{1-\nu}.
}
\tag{18}
$$

Equality of the finite dimensions converts the one-sided angle bound into the projection bound. Degeneracies of the moment matrix cause no difficulty; no individual eigenbasis convergence is asserted within a degenerate moment eigenspace.

## Sharp threshold upper scale

Now specialize to an actual positive child threshold $\tau$ of $H_3$. The endpoint theorem allows $P=\mathbf1_{\{\tau\}}(H_3)$ after choosing a small neighborhood with no other parent eigenvalue. Set $s=1$. For $p=1,2$, the accepted dressed packets give

$$
\|v_R\|=1,\qquad
\|(H_3-\tau)v_R\|\le C_\tau R^{-2},
\qquad
m_p(v_R)\le C_{\tau,p}R^p.
\tag{19}
$$

The last inequality uses the actual output cutoffs: the full physical position is on the annular scale $R$, including the internal and fast components. It is not a moment estimate only in the relative center.

For any fixed $k$, choose $k$ packets with widely separated annular supports at fixed multiples of $R$. Their residual supports are disjoint as well because the Hamiltonian is differential and the cut dressing is local in the center. On their span,

$$
\mathfrak a_{\delta,\tau}^{(p)}[v]
\le C_{\tau,p,k}(R^{-4}+\delta R^p)\|v\|^2.
\tag{20}
$$

Add the $d$ actual parent eigenvectors to this trial space. Their Hilbert overlaps with the annular packets tend to zero, so the combined Gram matrix stays uniformly invertible for large $R$. The residual of every parent vector is zero. Cauchy–Schwarz for the positive penalty form controls all mixed moment terms, giving the same upper estimate with an additional $O(\delta)$ term. For small $\delta$ this is absorbed at the optimized scale.

Choose $R=\delta^{-1/(p+4)}$. Then min-max gives

$$
\lambda_{d+k}^{(p)}(\delta,\tau)
\le C_{\tau,p,k}\delta^{4/(p+4)}.
\tag{21}
$$

Equation (12) with $s=1$ has exactly the same exponent. Equations (17)–(18) provide the low-band expansions and projection rates. For $p=1$ they prove (2); for $p=2$ they prove (3).

Thus the distinction between linear point levels and slower-decaying continuum levels is quantitatively preserved even when the parent eigenvalue lies exactly at an open child threshold. The packets producing the continuum upper bounds do not determine whether the parent block in (14) exists.

## Counting interpretation and limitation

For any fixed exponent $\zeta$ with

$$
\frac4{p+4}<\zeta<1,
$$

the sharp threshold separation implies, for all sufficiently small $\delta$,

$$
\boxed{
\operatorname{rank}
\mathbf1_{[0,\delta^\zeta)}
\!\left(A_{\delta,\tau}^{(p)}\right)
=\dim\ker(H_3-\tau).
}
\tag{22}
$$

The exact equality includes the case where both sides vanish. It supplies a stronger diagnostic than observing that auxiliary eigenvalues tend to zero: arbitrarily many continuum levels do so at the explicit scale in (21).

Equation (22) is an asymptotic theorem with a threshold-dependent onset. It is not a certificate obtained from one unconverged finite matrix. The constants in (4), the true point-space moments, and lower enclosures for the auxiliary spectrum have not been evaluated numerically here. Ordinary trial upper bounds still cannot certify absence of the low band.

For a numerical or analytic lower-bound construction, the polynomial penalty now has a concrete continuum benchmark $\delta^{2/3}$ and parent-level correction $O(\delta^{4/3})$. A successful strict canonical/Clifford lower certificate above a linear moment budget would still exclude a physical eigenvalue as in the preceding note. Conversely, finding certified linear levels at arbitrarily small penalties, with the required tightness, would still need actual BFSS data.

No such nonzero parent level is constructed. The rank-three and rank-four reduced resolvent estimates remain fixed-window statements, and the present constants do not control unbounded physical energy. The higher-rank unbounded-positive-point-spectrum assertion is therefore unchanged.
