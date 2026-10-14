# Quantitative pole conormal

Date: 2026-10-14. Batch: 035. Status: a new quantitative lower bound for the complete conormal of an actual BFSS Dirichlet eigenvector, with explicit semiclassical and interface-radius dependence. A direct full-boundary integration-by-parts estimate gives an exponential bound, and also applies to an exponentially narrow spectral window. No positive BFSS eigenvalue is constructed or excluded. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the fixed physical norm and negative-resolvent identity in [core conormal obstruction](core-conormal-obstruction.md), the admissible smooth homogeneous interface in [finite core radiation matrix](finite-core-radiation-matrix.md), the fixed conic radius construction in [global exterior Feshbach reduction](global-exterior-feshbach.md), and the actual rate and smooth filter in [polynomial-time core quasimode](polynomial-time-core-quasimode.md) and [narrow-window core conormal](narrow-window-core-conormal.md). Their unchanged constructions are used as inputs. The quantitative boundary argument below is derived directly; no additional unique-continuation theorem is imported.

The batch-036 [core Fano reduction](core-fano-reduction.md) identifies the additional overlap needed to turn this complete conormal bound into an on-shell width: its distance from $A_b\ker T_b$. The same conormal Gram is the total mass of an actual positive background spectral measure, which does not fix the density at the target energy.

## Result

Fix one smooth positive invariant homogeneous radius $\widetilde r$ used by the matching construction. Write

$$
\Omega=\{\widetilde r<1\},\qquad
\Omega_R=R\Omega,\qquad \Sigma_R=\partial\Omega_R.
\tag{1}
$$

The shape $\Omega$ is fixed while $R$ changes. Constants below may depend on this fixed smooth shape and on the specified SU(3) Hamiltonian, but not on $h,R$, the retained window dimension, or its pole multiplicity. The result also applies to any uniformly controlled family of such shapes; no uniformity for degenerating interface geometry is asserted.

Let

$$
P_h=-\frac{h^2}{2}\Delta+V_4+hV_F\ge0,
\qquad 0<h\le1,\quad R\ge1,
\tag{2}
$$

and let $D$ be the actual Dirichlet operator retained in $Z=\mathbf1_{[1-w,1+w]}(P_{h,D})\mathscr H_{\rm int}$, with $0<w\le1/2$. Use the same constrained physical trace norm $\beta$ as the adapted matching chart. For every $e\in[1/2,3/2]$ and $a\in\ker(D-e)$,

$$
\boxed{
\|C_Z^*a\|_{\beta^*}
\ge c\,h^2R^{-4}
\exp\!\left[-C\left(1+\frac{R^3}{h}\right)\right]\|a\|.
}
\tag{3}
$$

This is a lower bound for the **complete** conormal, not its projection onto the radiation space. It quantifies pure-pole exclusion but supplies no lower bound for the full transverse residual of a mixed core-boundary constrained zero.

In the notation $G=R_\beta^{-1}C_Z^*$, $J:Z\to\mathscr H$ for zero extension, and $K_-=J^*(P_h+1)^{-1}J$, define

$$
\Lambda_{h,R}=1+R^3/h,\qquad
k_{h,R}=c h^2R^{-4}e^{-C\Lambda_{h,R}}.
\tag{4}
$$

The exact negative-resolvent identity from the preceding batch now has the quantitative pole consequence

$$
\boxed{
\left.\Pi_e\,[D+1-K_-^{-1}]\,\Pi_e\right|_{\ker(D-e)}
\ge k_{h,R}^{\,2}I.
}
\tag{5}
$$

Thus its positive difference has an explicit, though very small, lower bound on every exact pole space. Numerical subtraction would still need errors below this scale to certify that bound directly.

## Actual coefficient

The ambient configuration dimension is $72$, and the actual fermion fiber is finite-dimensional. With the trace-normalized coordinate norm $|X|$, the quartic potential obeys the elementary estimates

$$
0\le V_4(X)\le |X|^4,
\qquad |\nabla V_4(X)|\le4|X|^3.
\tag{6}
$$

For example, use $\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}$ in $V_4=\frac14\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2$, and differentiate that sum. Write the actual linear Hermitian fermion multiplier as $V_F(X)=\sum_{I,a}x_I^a F_{Ia}$. The fixed finite constant

$$
C_F=\left(\sum_{I,a}\|F_{Ia}\|_{\rm op}^2\right)^{1/2}
\tag{7}
$$

gives

$$
\|V_F(X)\|\le C_F|X|,
\qquad \|\partial_\xi V_F\|\le C_F|\xi|.
\tag{8}
$$

The indefinite sign of $V_F$ is retained. The boundary estimate below uses its Hermiticity and derivative bound, not pointwise positivity of the matrix potential.

For a normalized Dirichlet eigenfunction $a$, put $u(y)=R^{36}a(Ry)$. Then $\|u\|_{L^2(\Omega)}=1$, $u|_{\partial\Omega}=0$, and

$$
(-\Delta_y+W_{h,R,e}(y))u=0,
\tag{9}
$$

where the exact rescaled Hermitian matrix is

$$
W_{h,R,e}
=\frac{2R^6}{h^2}V_4(y)
+\frac{2R^3}{h}V_F(y)
-\frac{2eR^2}{h^2}I.
\tag{10}
$$

On the fixed bounded domain,

$$
\begin{aligned}
\|W_{h,R,e}\|_\infty
&\le C\left(R^6/h^2+R^3/h+eR^2/h^2\right),\\
\|\nabla W_{h,R,e}\|_\infty
&\le C\left(R^6/h^2+R^3/h\right).
\end{aligned}
\tag{11}
$$

The energy term has no derivative. Since $R\ge1$, $h\le1$, and $e\le3/2$, the first line is at most $C\Lambda_{h,R}^2$; the same holds for the second line.

## Boundary estimate

Choose $y_0$ outside $\overline\Omega$ at positive distance and put

$$
\phi(y)=\tfrac12|y-y_0|^2.
\tag{12}
$$

Its gradient has a positive minimum on $\overline\Omega$, its Hessian is $I$, and all its relevant bounds are fixed shape constants. No convexity of $\Omega$ is needed. For $z=e^{t\phi}u$ and $L=-\Delta+W$, decompose

$$
e^{t\phi}Le^{-t\phi}=S_t+A_t,
\qquad
S_t=-\Delta+W-t^2|\nabla\phi|^2,
\quad
A_t=2t\nabla\phi\cdot\nabla+t\Delta\phi.
\tag{13}
$$

The potential belongs to the symmetric part because it is Hermitian. Componentwise integration by parts, using $z=0$ on the boundary, gives the exact identity

$$
\begin{aligned}
\|(S_t+A_t)z\|^2
={}&\|S_tz\|^2+\|A_tz\|^2
+4t\|\nabla z\|^2
+4t^3\||\nabla\phi|z\|^2\\
&-2t\int_\Omega
\langle z,(\nabla\phi\cdot\nabla W)z\rangle
-2t\int_{\partial\Omega}
\partial_n\phi\,|\partial_n z|^2.
\end{aligned}
\tag{14}
$$

In particular there is no term involving the undifferentiated size of $W$ in the commutator. This is why the indefinite fermion potential and the constant energy shift do not force a $\|W\|^{2/3}$ Carleman parameter.

Choose

$$
t=A\Lambda_{h,R}
\tag{15}
$$

with fixed sufficiently large $A$. The positive $t^3$ term absorbs the potential-derivative term in (14), by (11). Bounding the signed boundary coefficient by its maximum absolute value gives

$$
c t^3\|e^{t\phi}u\|^2
\le\|e^{t\phi}Lu\|^2
+C t\|e^{t\phi}\partial_nu\|_{L^2(\partial\Omega)}^2.
\tag{16}
$$

For the exact eigenfunction $Lu=0$. Since $\partial_nz=e^{t\phi}\partial_nu$ on the boundary, comparison of the minimum and maximum of $\phi$ yields

$$
\|\partial_nu\|_{L^2(\partial\Omega)}
\ge c t e^{-C t}\|u\|.
\tag{17}
$$

This observes the whole boundary. It does not provide an equally strong estimate on a prescribed small interface patch. The weight need not preserve the physical symmetry subspace: (9) is the actual ambient matrix differential equation for the physical eigenfunction, so componentwise integration by parts is legitimate.

To pass to a dual trace norm, the fixed-domain Dirichlet elliptic estimate gives

$$
\|u\|_{H^2(\Omega)}
\le C(1+\|W\|_\infty)\|u\|
\le C\Lambda_{h,R}^2\|u\|.
\tag{18}
$$

All geometry constants here belong to the fixed smooth domain. Hence $g=\partial_nu$ satisfies $\|g\|_{H^{1/2}(\partial\Omega)}\le C\Lambda_{h,R}^2\|u\|$. Boundary Sobolev duality gives

$$
\|g\|_{L^2}^2
\le\|g\|_{H^{-1/2}}\|g\|_{H^{1/2}}.
\tag{19}
$$

Combining (15), (17), (18), and (19), and adjusting $c,C$,

$$
\boxed{
\|\partial_nu\|_{H^{-1/2}(\partial\Omega)}
\ge c e^{-C\Lambda_{h,R}}\|u\|.
}
\tag{20}
$$

This step is needed: an $L^2$ lower bound alone would not be a lower bound in the weaker physical dual trace norm.

## Physical trace norm

For a boundary value $b$ on $\Sigma_R$, use its boundary-unitary rescaling

$$
\widetilde b(y)=R^{71/2}b(Ry).
\tag{21}
$$

A fixed bounded $H^{1/2}\to H^1$ extension on a compact collar of $\partial\Omega$, rescaled by (21), has global physical energy norm bounded by

$$
\|E_Rb\|_{\mathscr V_h}^2
\le C\left(h^2/R+R^5+hR^2+R\right)
\|\widetilde b\|_{H^{1/2}}^2
\le C R^5\|\widetilde b\|_{H^{1/2}}^2.
\tag{22}
$$

Here $\|v\|_{\mathscr V_h}^2=q_{P_h}[v]+\|v\|^2$. The potential bounds (6)–(8) give (22), with the fermion term bounded above by its norm. Projecting the extension onto the physical signed ordinary sum preserves its trace and does not increase its scalar Sobolev bound: the symmetry projection commutes with the invariant metric and the scalar Sobolev operators.

Subtract the zero-extended vector $P_Z(E_Rb)_{\rm int}$ to impose the defining constraint of $\beta$. Its squared $\mathscr V_h$ norm is at most $(2+w)\|E_Rb\|^2\le(2+w)\|E_Rb\|_{\mathscr V_h}^2$, since the global physical form is nonnegative. The triangle inequality therefore changes (22) only by a uniform constant. Thus

$$
\beta(b)\le C R^{5/2}\|\widetilde b\|_{H^{1/2}}.
\tag{23}
$$

The actual conormal normalization and the volume/boundary scalings give

$$
\langle b,C_Z^*a\rangle
=\frac{h^2}{2}R^{-3/2}
\langle\widetilde b,\partial_nu\rangle_{\partial\Omega},
\tag{24}
$$

up to the common orientation sign. Taking the dual norm in (23),

$$
\|C_Z^*a\|_{\beta^*}
\ge c h^2R^{-4}
\|\partial_nu\|_{H^{-1/2}(\partial\Omega)}.
\tag{25}
$$

The physical conormal is in the same symmetry subspace as $a$. The supremum in its Sobolev dual norm may consequently be restricted to that subspace without loss, using its orthogonal invariant Sobolev projection. Equations (20) and (25) prove (3), including its radius and $h$ factors.

## Window consequence

The same calculation gives a genuine, albeit extremely narrow, window statement. Let $a\in Z$ be normalized and put

$$
\delta=\|(D-e)a\|,\qquad e\in[1/2,3/2].
\tag{26}
$$

In the rescaled equation, $\|Lu\|=2R^2h^{-2}\delta$. The weighted source term in (16) can be absorbed into half of its left side whenever

$$
\boxed{
\delta\le\delta_{h,R}:=
c\frac{h^2}{R^2}\Lambda_{h,R}^{3/2}
e^{-C\Lambda_{h,R}}.
}
\tag{27}
$$

The $H^2$ upper bound remains $C\Lambda_{h,R}^2$: on $Z$, $\|P_{h,D}a\|\le3/2$. After adjusting the constants in (3) and (27) once, their conclusion is

$$
\boxed{\delta\le\delta_{h,R}\quad\Longrightarrow\quad
\|Ga\|\ge k_{h,R}.}
\tag{28}
$$

In particular, if a retained subwindow is contained in $[e-\delta_{h,R},e+\delta_{h,R}]$, then

$$
G^*G\ge k_{h,R}^2 I
\tag{29}
$$

on that whole subwindow, including combinations of different eigenvalues. Its complete conormals are linearly independent, and any adapted boundary projection containing their range must have dimension at least that subwindow dimension. This claim uses the actual spectral width (27); it does not assert injectivity for the polynomial-width window already constructed.

There is also a quantitative test for concentration on one pole. For normalized $a\in Z$, let $\rho=\|(1-\Pi_e)a\|$ and $\tau=\|Ga\|$. The pole lower bound (3) and the already proved $G^*G\le D\le(1+w)I$ imply

$$
k_{h,R}\sqrt{1-\rho^2}
\le\tau+\sqrt{1+w}\,\rho.
\tag{30}
$$

Using $\sqrt{1-\rho^2}\ge1-\rho$ gives the explicit bound

$$
\boxed{
\operatorname{dist}(a,\ker(D-e))
\ge\frac{(k_{h,R}-\tau)_+}{k_{h,R}+\sqrt{1+w}}.
}
\tag{31}
$$

It becomes informative only after a conormal upper bound smaller than the exponential floor has actually been obtained. The notation $O(h^\infty)$ alone does not give that comparison.

## Fixed-rank extension

The boundary argument itself applies at every fixed rank $N\ge2$, with constants depending on $N$ and the fixed smooth invariant interface shape. Replace the ambient dimension $72$ by $m_N=9(N^2-1)$, and use the corresponding finite Clifford fiber and actual nonnegative physical operator. The volume normalization becomes $R^{m_N/2}$ and the boundary normalization $R^{(m_N-1)/2}$; their conormal pairing still has factor $R^{-3/2}$. The extension energy still has leading factor $R^5$. Thus the same bound $c_Nh^2R^{-4}e^{-C_N(1+R^3/h)}$ holds for the complete Dirichlet conormal in the constrained physical trace norm, and the narrow-window argument applies as well. The bound is not uniform in $N$. This extension uses only a bounded interior spectral window and does not assert the finite exterior radiation-matrix reduction at higher rank.

## Matching scale

For the current core construction the interface contains a ball of radius comparable to $h^{-1}$ in scaled coordinates. At the smallest such scale, $R\asymp h^{-1}$, (3) has the form

$$
k_{h,R}\ge c h^6e^{-C h^{-4}}.
\tag{32}
$$

For the existing sufficient physical matching radius $R_{\rm phys}\asymp E^6$, the exact dilation $h=E^{-3/4}$ gives $R\asymp E^{23/4}=h^{-23/3}$. The bound becomes

$$
k_{h,R}\ge c h^{98/3}e^{-C h^{-24}}.
\tag{33}
$$

These substitutions are for radii comparable to the stated scales. A further enlargement uses its actual larger $R$ in (3). More generally the exponent has the simple physical expression

$$
\frac{R^3}{h}=R_{\rm phys}^3,
\qquad R_{\rm phys}=E^{1/4}R.
\tag{34}
$$

The lower bound is consequently very weak at the interface required by the present exterior construction, but it is strictly positive with explicit actual-model dependence.

The known filtered vector has $\delta_h=O(h^{1+\epsilon})$, window width $w_h=h^{1+\epsilon/2}$, and conormal $O(h^\infty)$. Its residual and window upper estimates are much larger than the exponentially small scale (27), for either (32) or (33). Its superalgebraic conormal estimate supplies no comparison with (3). Thus the current estimates do not place it in the uniformly observable window (29), do not activate the one-pole separation bound (31), and do not contradict exact-pole uniqueness.

## Remaining obstruction

The exact-pole modulus now has an explicit lower bound, obtained from the actual polynomial matrix operator and the actual physical trace norm. It is not merely a finite-dimensional positivity assertion. The proof also identifies a width on which cancellation between different Dirichlet levels cannot make the complete conormal smaller than that bound.

The exponential scale is too small to resolve the present polynomial-residual core construction. It also bounds complete pure-core leakage, whereas a full constrained zero may cancel that source against a boundary reconstruction. No sign or lower bound for the resulting total transverse source is obtained here. Establishing its exact vanishing, or excluding that cancellation, remains the central matching problem.
