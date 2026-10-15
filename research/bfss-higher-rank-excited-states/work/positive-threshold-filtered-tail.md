# Positive threshold filtered tail

Date: 2026-10-16. Batch: 045. Status: a global four-weight estimate for the smoothly filtered actual normal-form interaction. The new estimate supplies the analytic input for exact high-energy elimination and for a compact-source tail approximation. The unit [entry](../ENTRY.md) was read in full. The argument does not determine the next asymptotic coefficient or continue the threshold response across its physical boundary.

## Actual form and topology

Keep the fixed finite ordinary sector, conjugation sign, complete child window, and physical exterior projection of [global exterior Feshbach reduction](global-exterior-feshbach.md). All admitted multiplicities and lower open channels remain present. After the exact collar-preserving normalization of [positive threshold radial normal form](positive-threshold-radial-normal-form.md), write

$$
F_z=K_0-z+W_z,\qquad
K_0=A-\frac12\partial_r^2+\frac{D}{2r^2}
\tag{1}
$$

in the finite channel space over $r>R_0$, with the fixed Dirichlet form realization. The matrices $A$ and $D$ are the full retained internal-energy and centrifugal matrices. The exact, generally nonlocal $W_z$ contains the actual complementary inverse and the cutoff transition of the normalization. It satisfies

$$
W_z:X_q\longrightarrow Y_{q+\beta},\qquad
\beta=\frac52,
\tag{2}
$$

and the established exponential separated-annulus bound. Here

$$
X_q=\{u:r^qu\in H^1_0((R_0,\infty))\},
\qquad Y_q=(X_{-q})^*.
\tag{3}
$$

Finite channel factors are understood. All weight statements below concern a prescribed finite weight range; constants may depend on that range. The energy $z$ lies in a fixed bounded neighborhood $U$ below the actual complementary gap. Physical outgoing and incoming limits are used when $z$ approaches the real retained spectrum.

Choose a real $\phi\in C_c^\infty(\mathbb R)$ with $0\le\phi\le1$, equal to one on a neighborhood of a closed interval containing $\operatorname{Re}U$ and all retained internal energies. That closed interval has positive distance from the support of $1-\phi^2$. Define

$$
P=\phi(K_0),\qquad
E_z=e_z(K_0),\qquad
e_z(\lambda)=\frac{1-\phi(\lambda)^2}{\lambda-z}.
\tag{4}
$$

The quotient is set to zero on the plateau. For $U$ sufficiently small its denominator is uniformly separated from zero wherever the numerator is nonzero. The filter $P$ is smooth and is not a projection. It acts on the full retained channel space; no child eigenspace is deleted.

The result is the actual weighted operator estimate

$$
\boxed{
PW_zP:L^2_q\longrightarrow L^2_{q+4},
\qquad \|PW_zP\|_{L^2_q\to L^2_{q+4}}\le C_q.
}
\tag{5}
$$

In particular it maps $X_q$ into $Y_{q+4}$. This global statement includes mixed radial momenta through the exact filter. It is stronger than an estimate with independent annular momentum cutoffs. Its constant is for the fixed exterior: the compact inner collar need not have a radius-uniform order-four bound.

## Finite physical derivative estimate

The [radial remainder proof](positive-threshold-radial-remainder.md) used finitely many physical radial derivatives of its input. Keep those derivative norms instead of specializing the input to a Fourier cutoff. There is a fixed finite integer $N$ such that, for smooth retained $f,g$ supported in a common enlarged annulus $r\asymp R$ beyond the normalization transition,

$$
\boxed{
|W_z[g,f]|
\le C R^{-4}\|g\|_{H^N}\|f\|_{H^N}.
}
\tag{6}
$$

These are ordinary physical radial Sobolev norms in $dr$. The child window and the finite angular enlargement are fixed. Angular physical derivatives carry additional factors $r^{-1}$ and are controlled by the same fixed finite family of child and fast source moments. No bound uniform over growing angular labels or child windows is asserted.

Here is the required extension of the source proof. With $r=Rx$, $h=R^{-1}=\eta^2$, the derivative $hD_x$ is exactly $D_r$. Each retained coefficient and source residual is a finite differential word in this physical derivative, with a finite polynomial/derivative word on the Schwartz child columns and finite oscillator words. Thus the same Taylor estimates give

$$
\|\mathfrak r_z f\|_2\le C\eta^3\|f\|_{H^N}.
\tag{7}
$$

The actual annular fast inverse has norm $O(\eta^2)$. Its completed-square error is therefore bounded by $C\eta^8\|g\|_{H^N}\|f\|_{H^N}$, with the complex-energy pairing $\mathfrak r_{\bar z}^*(D_\eta-z)^{-1}\mathfrak r_z$. All other errors in the finite expansion have the same finite derivative bound. The leading multiplication cancellation and fast reflection remove the same lower coefficients. The high-child Schur correction is $O(R^{-5})$ in the physical $H^1$ graph, and the global-versus-annular inverse difference is exponentially small.

The exact normal-form multipliers and radial flow preserve $H^N$ on these annuli with uniform bounds. Their transported support remains in a slightly larger annulus. The calculated order-three interaction is removed exactly to the already stated later orders. This proves (6). No estimate for unscaled $x$ derivatives has been substituted into the old smooth-profile theorem.

Paying the finite $H^N$ norm is essential. Equation (6) is not an unrestricted $H^1$ four-weight estimate and not a one-sided $L^2$ remainder. Arbitrarily large physical momenta are allowed only with their corresponding derivative cost.

For completeness, put

$$
\mathcal H^N_q=\{u:r^qu\in H^N,\ u(R_0)=0\}.
\tag{8}
$$

Only the Dirichlet trace is imposed; $H^N_0$ is not intended. A dyadic partition, (6) on overlapping annuli, and the exponential bound for separated annuli give

$$
\boxed{
|W_z[g,f]|
\le C_q\|f\|_{\mathcal H^N_q}
\|g\|_{\mathcal H^N_{-q-4}}.
}
\tag{9}
$$

On the fixed inner collar use the original bounded form (2); its compact radial extent makes its contribution to (9) finite. Its cross-collar tail is exponentially bounded. In the tail, neighboring dyadic radii are comparable, so the factor $R^{-4}$ is precisely canceled by the two weights in (9). Distant dyadic entries remain summable after every fixed polynomial reweighting. There is no logarithmic loss in this summation.

## Smooth free energy filter

The free functional calculus gives, for each fixed finite $m$,

$$
\boxed{
P:Y_q\longrightarrow H^m_q,
\qquad
E_z:Y_q\longrightarrow X_q.
}
\tag{10}
$$

The first map has Dirichlet output and uses ordinary weighted Sobolev spaces. The second is uniform and holomorphic for $z\in U$. Both have arbitrarily fast algebraic decay between separated smooth radial cutoffs in the indicated local graph norms. These are estimates for the actual free Dirichlet operator, including its centrifugal term, not estimates obtained by dividing an outgoing solution by its channel momentum.

One direct proof avoids a threshold resolvent estimate. Choose $c>0$ sufficiently large that $B=K_0+c\ge1$. The wave operator $\cos(t\sqrt B)$ has finite radial propagation speed. Its unweighted $L^2$ and form norms are bounded. Partitioning into intervals of size comparable with $1+|t|$ shows that its weighted form and form-dual norms grow at most polynomially in $|t|$: on a propagation neighborhood the ratio of two radial weights is bounded by a fixed power of $1+|t|/R_0$. The Dirichlet endpoint reflects propagation and does not enlarge that neighborhood.

For $P$, the even function

$$
f_P(s)=\phi(s^2-c)
\tag{11}
$$

is smooth and compactly supported. Its Fourier transform has every polynomial time moment. Integrating the wave group proves boundedness on every fixed weighted form scale. The same applies after multiplying $\phi(\lambda)$ by any fixed power of $\lambda+c$. Massive weighted elliptic regularity then proves the smoothing assertion in (10).

For $E_z$, write

$$
B E_z=I+k_z(\sqrt B),\qquad
k_z(s)=
\frac{s^2[1-\phi(s^2-c)^2]}{s^2-c-z}-1.
\tag{12}
$$

Use the smooth removable definition on the plateau. The function $k_z$ is even, smooth, and of order $s^{-2}$ as $|s|\to\infty$, uniformly with every required derivative and locally uniformly in $z$. Its derivatives of all orders are integrable, so its Fourier transform has every polynomial time moment. The wave argument gives $I+k_z(\sqrt B):Y_q\to Y_q$ uniformly.

The massive inverse $B^{-1}:Y_q\to X_q$ follows directly by conjugating its coercive form with the radial weight. The real part loses only $\frac12|\partial_r\log r^q|^2|u|^2$; increasing $c$ absorbs this bounded term on the fixed exterior. Equation (12) proves the second map in (10). It has no singularity at $z=\tau$ or at any retained channel opening.

For separated cutoffs, the wave integral vanishes until the propagation time reaches their distance. The arbitrary time moments give arbitrary algebraic decay. Weighted elliptic estimates upgrade the local output norm, and massive inverse factors supply the same property on the form-dual input scale. This also handles a cutoff near the Dirichlet endpoint.

High powers of $K_0$ must not be commuted through the weight as domain identities. Multiplication by $r^q$ need not preserve the boundary compatibility conditions of $D(K_0^j)$. The preceding proof uses ordinary weighted elliptic regularity after the wave estimate, or equivalently weights flattened near the endpoint. It requires only the Dirichlet form domain, which the weights preserve.

## Global filtered interaction

Apply (9) to $Pf$ and $Pg$. The smoothing part of (10) gives

$$
\begin{aligned}
|\langle g,PW_zPf\rangle|
&\le C_q\|Pf\|_{\mathcal H^N_q}
\|Pg\|_{\mathcal H^N_{-q-4}}\\
&\le C_q\|f\|_{L^2_q}\|g\|_{L^2_{-q-4}}.
\end{aligned}
\tag{13}
$$

This proves (5). The input is not asserted to have a literal global Fourier momentum cutoff. In particular a Dirichlet function can have a nonzero first derivative at the endpoint. The proof uses smooth spectral localization and physical derivative bounds, so this boundary fact causes no loss.

The same argument with a smooth tail cutoff $\chi_L$, equal to one for $r\le L$ and zero for $r\ge2L$, yields

$$
\boxed{
\|P[W_z-\chi_LW_z\chi_L]P\|_{L^2_{-s}\to L^2_s}
\le C_s L^{2s-4},\qquad s<2,
}
\tag{14}
$$

once $L$ is beyond the fixed inner transition. Indeed every near-diagonal interaction term in the difference has radius comparable with or greater than $L$. Equation (6) then supplies the displayed power; separated pieces are smaller than every fixed inverse power. The derivative bounds for $\chi_L$ are uniform. Unlike the unrestricted global constant in (5), the tail estimate (14) uses only the far-annular order-four constant and the fixed original collar bounds.

Two distinct consequences use these estimates. The [smooth energy elimination](positive-threshold-smooth-energy-elimination.md) retains the full nonlocal operator and gives the exact filtered interaction

$$
\begin{aligned}
V^{\rm eff}_z
&=PW_z(I+E_zW_z)^{-1}P\\
&=PW_zP-PW_zE_z(I+W_zE_z)^{-1}W_zP.
\end{aligned}
\tag{15}
$$

Its second term has five-weight gain, since it contains two factors of the actual $W_z$ and a weight-preserving elliptic inverse. Thus the effective interaction has a genuine global four-weight map, with exact source and high-energy factors. Smallness of the elliptic inverses continues to use (2); the compact inner collar does not justify a radius-uniform $R_0^{-4}$ smallness claim.

The [compact-source tail estimate](positive-threshold-tail-truncation.md) instead compares the exact $F_z^{-1}$ with $(K_0-z+\chi_LW_z\chi_L)^{-1}$. Its low-low term uses (14). A high-energy component of an actual outgoing solution gains $\beta$ weights by (10) and its equation; pairing it with another factor of $W_z$ supplies the smaller power $L^{2s-5}$. This gives an actual response approximation of order $L^{2s-4}$ in the physical threshold neighborhood for $1<s<5/4$, with all source factors retained.

Neither a four-weight interaction nor this approximation determines a threshold germ. The bounds hold on the established physical sides; they do not control the continued outgoing inverse on the opposite side of the square-root variable, and they do not evaluate the next radial coefficient. They do supply the mixed and high-energy control that was absent from the earlier double-cutoff statement.
