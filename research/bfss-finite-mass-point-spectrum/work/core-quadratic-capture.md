# Actual capture in the quadratic slice

## Result

The actual quadratic-radius slice admits fast-line norm capture at fixed peeled rank, radius and spectral gap. The captured line uses a specified fermion rotation and a curvature correction to the frozen selected charge. Both are forced by the exact horizontal momentum. The estimate retains the complete Gauss generator and the coarea half-density.

Let

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\lambda=hs\asymp N^{-3/2}.
\tag{1}
$$

Fix $K,\rho,\gamma>0$. Use a binary quadratic slice with block ranks $k,\ell$, where $1\le k\le K$ and $k+\ell=N$, background radius $|b|\le\rho$, quadratic gap at least $\gamma$, and internal commutator bound $\kappa$ tending to zero. Restrict to

$$
|z|\le r_0=C_0s^{-3/2}.
\tag{2}
$$

Use an active selected spinor from [the selected-charge frame](core-quadratic-spinor-frame.md), with a fixed positive lower singular-value bound. Decreasing its curvature threshold by a fixed amount if necessary is sufficient for the construction below. There is an explicit unitary transformation $\mathcal U_v$, comprising the exact half-density and a fermion Spin rotation, and a modified frozen selected charge $E'_v(b)$ with

$$
\ker E'_v(b)=\mathbb C\Omega'_v(b),\qquad
E'_v(b)^2\ge c\lambda(1-P'_v(b)).
\tag{3}
$$

The line is even, block-gauge covariant and trivial under every color stabilizer. If $\psi$ is a physical form vector supported in the patch and collar, and $u=\mathcal U_v\psi$, then

$$
\boxed{
\|E'_v u\|^2
\le C\bigl(q_{\rm phys}(\psi)+N^{-2}\|\psi\|^2\bigr),
}
\tag{4}
$$

where the constants depend only on the fixed geometric bounds and the selected-symbol lower bound. Consequently,

$$
\boxed{
\|(1-P'_v)u\|^2
\le C\lambda^{-1}q_{\rm phys}(\psi)
+CN^{-1/2}\|\psi\|^2.
}
\tag{5}
$$

Here $q_{\rm phys}$ is the actual charge form, including localization errors already present in $\psi$. A version with a leading constant tending to one is

$$
\|E'_v u\|^2
\le (1+O(N^{-1/4}))q_{\rm phys}(\psi)
+CN^{-7/4}\|\psi\|^2.
\tag{6}
$$

Equation (4), rather than (6), gives the better norm-capture rate when the observed physical energy is much smaller than $N^{-2}$. These estimates apply after integration over the scalar spinor frame and any retained scalar observation row, using its actual summed charge bound.

The result supplies physical equivariant coefficients by contracting $u$ against $\Omega'_v$. It does not bound their canonical block energy at the original mass scale $h^{5/3}$. In particular, no replacement of $\mathcal U_v^{-1}P'_v\mathcal U_v$ by the unrotated frozen projector is asserted. This is a fiftieth-batch direct derivation, pending independent review.

## Exact graph identity

Use the notation of [the exact quadratic slice](core-quadratic-slice.md). Thus $\mathfrak k$ and $\mathfrak n$ are the block-diagonal and rectangular real color spaces,

$$
m=\dim_{\mathbb R}\mathfrak n=2k\ell,\qquad
Lz=\sum_i\{b_i,z_i\},\qquad z=E_bt\in\ker L,
\tag{7}
$$

and

$$
Vq=([q,b_i])_i,\qquad
Zq=([q,z_i])_i,\qquad
R_z\beta=\sum_i\{\beta_i,z_i\}.
\tag{8}
$$

The maps $V,L^*$ take values in $\mathfrak n^9$, whereas $Z$ takes values in $\mathfrak k^9$. Put

$$
\mathcal A_0=LV,\qquad
\mathcal A_y=\mathcal A_0+R_zZ,\qquad
H=L^*\mathcal A_0^{-*},\qquad C=LL^*.
\tag{9}
$$

The identity for $\mathcal A_y$ is exact, since $DF_y=(R_z,L)$ and $V_y=(Z,V)$. All inverses in (9) have bounded norm on the specified region. In particular,

$$
\|H\|\le C_{\rho,\gamma},\qquad
\|Z\|+\|R_z\|\le C|z|.
\tag{10}
$$

For a real unit spinor $v$, define isometries from the slow and fast nine-tuples to their respective real fermion coefficient spaces by

$$
C_s\beta=\sum_i\gamma^iv\otimes\beta_i,\qquad
C_fw=\sum_i\gamma^iv\otimes w_i.
\tag{11}
$$

They are isometries because $v^t\gamma^i\gamma^jv=\delta_{ij}$. Work with the intrinsic slow derivative

$$
\mathscr D_\beta
=\partial_\beta-\bigl(E_b^*\partial_\beta E_b\,t\bigr)\cdot\partial_t.
\tag{12}
$$

It removes arbitrary rotation of the orthonormal frame of $\ker L$. From the exact momentum formula, the slow-momentum coefficient has slow and fast fermion components

$$
M_s=C_s B^*,\qquad
M_f=-C_fL^*\mathcal A_y^{-*}Z^*,\qquad
B=I-Z\mathcal A_y^{-1}R_z.
\tag{13}
$$

Woodbury gives

$$
B^{-1}=I+Z\mathcal A_0^{-1}R_z,
\qquad
\mathcal A_y^{-*}Z^*(B^*)^{-1}
=\mathcal A_0^{-*}Z^*.
\tag{14}
$$

Hence the following exact graph relation holds:

$$
\boxed{
M_f=T_v(z)M_s,\qquad
T_v(z)=-C_fHZ^*C_s^*.
}
\tag{15}
$$

The graph map is exactly linear in $z$, including at noncommuting $b$. Extend it by zero on the orthogonal complement of $\operatorname{ran}C_s$. Its norm is at most $C|z|$ and its rank is at most $16m$.

Let

$$
O(T)=
\begin{pmatrix}
(I+T^*T)^{-1/2}&-T^*(I+TT^*)^{-1/2}\\
T(I+T^*T)^{-1/2}&(I+TT^*)^{-1/2}
\end{pmatrix}.
\tag{16}
$$

Then $O(T)^*$ carries the graph of $T$ onto the slow fermion space. Choose its canonical Spin lift, equal to the identity at $T=0$, with convention that conjugation rotates coefficient vectors by $O(T)^*$. After this rotation every coefficient of $\mathscr D_b$ is exactly slow-fermionic. Its slow coefficient is

$$
(I+T^*T)^{1/2}C_sB^*=C_s+O(|z|^2).
\tag{17}
$$

The difference in (17) factors through spaces of dimension $O(m)$. This rank statement is essential; the slow color space itself has dimension of order $N^2$.

## Modified fast charge

Write the curvature coefficient before the rotation as $B_s(b,z)+B_f(b,z)$, separating its slow and fast fermion components. Binary block parity gives exactly

$$
B_s(b,z)=B_{s0}(b)+B_{s2}(z),\qquad
B_f(b,z)=B_{f1}(b,z),
\tag{18}
$$

where $B_{s2}$ is quadratic and $B_{f1}$ is linear in $z$. All signs are those of the selected charge in the exact slice note. In particular $|B_{s2}(z)|\le C|z|^2$. The fast component after (16) is

$$
(I+TT^*)^{-1/2}\bigl(B_{f1}-TB_{s0}-TB_{s2}\bigr)
=B_{f1}-TB_{s0}+O(|z|^3).
\tag{19}
$$

The leading fast kinetic coefficient remains

$$
A_f(b)=C_f(I-HV^*)E_b;
\tag{20}
$$

its correction is quadratic in $z$. Define

$$
\boxed{
E'_v
=\theta_f\cdot\left[hA_f(b)(-i\partial_t)
+s\bigl(B_{f1}(b,E_bt)-T_v(E_bt)B_{s0}(b)\bigr)\right].
}
\tag{21}
$$

The correction to the old frozen symbol is $O(\kappa)$ in operator norm, uniformly in the large rank. Indeed $C_s^*B_{s0}$ is a fixed sum of the internal commutator matrices, and

$$
\|Z(z)^*C_s^*B_{s0}\|
\le C\kappa|z|.
\tag{22}
$$

This uses the operator norm of those commutators, not their aggregate Hilbert–Schmidt norm. Thus a fixed decrease of the active spinor threshold preserves invertibility of the canonical phase-to-fermion map. The exact linear Dirac oscillator theorem gives (3), uniform upper oscillator bounds, and

$$
\|E'_vu\|^2\ge c\lambda\|\mathcal N_f^{1/2}u\|^2,
\qquad
h^2\|\partial_tu\|^2
\le C\left(\|E'_vu\|^2+\lambda m\|u\|^2\right).
\tag{23}
$$

Here $\mathcal N_f(b)$ counts fermion excitations above the modified vacuum. The straight homotopy that turns on the correction in (21) remains invertible and is equivariant under the block group. The parity and full stabilizer character proved for the old selected line therefore persist. The Spin lift in (16) is itself even and equivariant.

## Rectangular Clifford estimate

The dimension estimate for the full connection can be isolated in a finite-dimensional lemma. For orthonormal bases $c\in\mathfrak k$ and $a,b\in\mathfrak n$, write

$$
f_{cab}=\langle c,[a,b]\rangle.
\tag{24}
$$

If $A:\mathfrak k\to\mathcal F$ and $B_1,B_2:\mathfrak n\to\mathcal F$ are arbitrary real linear maps into one Clifford coefficient space, then

$$
\left\|\sum_{c,a,b}f_{cab}
\theta(Ac)\theta(B_1a)\theta(B_2b)\right\|
\le CkN\|A\|\|B_1\|\|B_2\|.
\tag{25}
$$

The images need not be orthogonal. Equation (25) includes the linear contractions in the displayed ordered product.

Here is a finite-dimensional proof. First give the three factors independent Clifford spaces and put $X=\sum f_{cab}\eta(c)\xi_1(a)\xi_2(b)$. With $\xi_\pm=(\xi_1\pm\xi_2)/\sqrt2$, the corresponding relative Dirac operators satisfy $D_+-D_-=\pm iX$. For one fast spin component their Casimir calculation gives

$$
\|D_\pm\|^2
\le\frac18k\ell(2k\ell+N)+\frac32k\ell(N-2)
\le\frac{15}{8}k^2N^2.
\tag{26}
$$

For completeness, the fast Casimir bound follows by realizing each block on an exterior algebra: one centered $\mathfrak u(r)$ Fock factor has Casimir $p(r-p)+r/4\le r(r+1)/4$. The two blocks give $[\ell^2k(k+1)+k^2\ell(\ell+1)]/4$. The slow adjoint Clifford representation is a sum of copies of the representation of highest weight $\rho_r$. The fundamental-to-spin coupling has eigenvalues $(r+3-4j)/2$, $1\le j\le r$, by the highest-weight Casimir formula. Its norm is at most $3(r-1)/2$; second quantization and the two block multiplicities bound the slow-fast coupling by $3k\ell(N-2)/2$. Squaring the relative Dirac operator gives (26). A common scalar center acts trivially, so the calculation on $\mathfrak u(k)\oplus\mathfrak u(\ell)$ agrees with the special-unitary block algebra.

Consequently $\|X\|\le\sqrt{15/2}\,kN$. A real contraction of Clifford generators is implemented by an isometric dilation followed by normalized trace over the auxiliary Clifford algebra. This unital completely positive map contracts operator norm and sends exterior degree three to exterior degree three. Combining the three normalized maps $A,B_1,B_2$ has norm at most $\sqrt3$, so the pure cubic part after transport is bounded by $3\sqrt3\|A\|\|B_1\|\|B_2\|\|X\|$. Each remaining linear contraction is a trace over $\mathfrak n$, of dimension $m$, and is bounded by $Cm\|A\|\|B_1\|\|B_2\|$. For example,

$$
\left|\operatorname{Tr}_{\mathfrak n}
\bigl(\operatorname{ad}(c)B_1^*B_2\bigr)\right|
\le2m|c|\|B_1\|\|B_2\|.
\tag{27}
$$

The other two contractions use $\operatorname{ad}(b):\mathfrak n\to\mathfrak k$, whose rank is at most $m$, rather than taking a trace over all slow colors. This proves (25). A fixed constant such as $64$, before the fixed spin and spatial multiplicities are included, suffices.

The same lemma applies to the rectangular Jordan tensor. If $\beta=\operatorname{diag}(A,B)$, set $\tau\beta=\pi_{\mathfrak{su}(N)}\operatorname{diag}(A,-B)$ and let $J$ be multiplication by $i$ on the rectangular complex space. Then

$$
\{\beta,q\}=J[\tau\beta,q],\qquad\|\tau\|\le1.
\tag{28}
$$

Thus replacing a Lie tensor by a Jordan tensor only applies fixed bounded maps to two of its factors.

## Full connection bound

The exact measure is

$$
j(b,t)=\frac{|\det_{\mathbb R}\mathcal A_y|}
{\sqrt{\det_{\mathbb R}(LL^*)}}.
\tag{29}
$$

Put $Q_y=\mathcal A_y^{-1}DF_y$ and $P_y=I-V_yQ_y$. The exact charge has the full Gauss multiplier and half-density multiplier

$$
\mathcal M_v
=\sum_\mu\Theta_v(h_\mu)G(Q_yh_\mu)
+\frac i2\sum_\mu\Theta_v(h_\mu)W_{h_\mu}\log j.
\tag{30}
$$

Every term in the first sum is a rectangular Lie cubic, with bounded maps applied to its three indices. Equation (25), summed over only sixteen spin and nine spatial indices, gives a bound $C_{\rho,\gamma,K}N$. It keeps both fast and slow fermions in $G$. The once-contracted linear term is also covered by (25).

The density term can alternatively be bounded directly, without using a cancellation. If $\delta=\lambda_{\min}\Delta_S(y)\ge\gamma/2$, logarithmic differentiation gives

$$
\|d_W\log j\|
\le m\left(\frac{4|y|}{\delta}
+\frac{2\|V\|}{\gamma}\right)\|P_y\|
\le C_{\rho,\gamma,K}N.
\tag{31}
$$

Here $\sigma_{\min}(L)\ge\gamma/\|V\|$, $\|dL\|\le2|db|$, and $\|d\mathcal A_y\|\le4|y||dy|$. Thus the complete left-ordered multiplier in (30) is $O_K(N)$. Equivalently, its degree-one part combines with the density to give symmetric ordering, leaving the cubic $\frac12\sum_a\{\Theta_v(Q_y^*a),G(a)\}$.

The new Spin connection obeys the same bound. The derivative of $H$ is

$$
dH=(I-HV^*)dL^*\mathcal A_0^{-*}-H\,dV^*H,
\qquad
dT=-C_f(dH)Z^*C_s^*-C_fH(dZ)^*C_s^*.
\tag{32}
$$

Each summand is a Lie or Jordan structure tensor with bounded maps on its indices; the $dH$ terms also carry $O(|z|)$. Actual slice differentiation composes the derivative index with $P_y$, whose norm is bounded. To treat the nonlinear functions in (16), put

$$
K_T=\begin{pmatrix}0&-T^*\\T&0\end{pmatrix},\qquad
O(T)=\exp(\operatorname{atanh}K_T).
\tag{33}
$$

For $\|T\|<1$, differentiating the power series and the exponential represents $(dO)O^*$ as a sum or integral of $L_\nu(dK_T)R_\nu$, with

$$
\sum_\nu\|L_\nu\|\|R_\nu\|
\le\frac1{1-\|T\|^2}.
\tag{34}
$$

The quadratic Spin derivative, contracted with the kinetic Clifford coefficient, is therefore covered by (25). Its norm is at most $C_KN$. Combining it with (30) proves

$$
\|h\mathcal M_v^{\rm total}u\|^2
\le C_Kh^2N^2\|u\|^2.
\tag{35}
$$

Only a cruder bound is needed for the uncontracted connection row. The rectangular structure tensor satisfies $\sum_{c,a,b}f_{cab}^2=mN$: the full adjoint Casimir is $2N$, and its two symmetric-pair contributions on a unit rectangular vector are equal. Thus (32)–(34) give $\sum_\mu\|\nabla_\mu T\|_{\rm HS}^2\le C mN$. For each derivative direction, the skew derivative of the graph rotation is supported on $\mathcal F_f\oplus\operatorname{ran}T^*\oplus\operatorname{ran}(\nabla_\mu T)^*$, of dimension at most $48m$. The trace-norm bound for its Clifford quadratic then gives

$$
\sum_\mu\|\nabla_\mu U_v\|_{\rm op}^2\le C_KN^3.
\tag{36}
$$

These are intrinsic coordinate derivatives; a freely rotating frame $E_b$ is accounted for by (12).

## Leading slow charge and remainder

The leading slow coefficient of $-i\partial_t$ after the graph rotation is $C_sJ_z^*$, where

$$
J_z^*
=-R_z^*\mathcal A_0^{-*}V^*E_b
+Z\mathcal A_0^{-1}C\mathcal A_0^{-*}V^*E_b.
\tag{37}
$$

This is linear in $z$. The first summand is the original slice shear. The second is $T^*A_f$, using $LE_b=0$. Let $S_{0,v}$ be the symmetric slow-fermion charge with kinetic principal part

$$
\theta_s\cdot C_s\left[h(-i\mathscr D_b)
+hJ_z^*(-i\partial_t)\right]
\tag{38}
$$

and constant-in-$t$ curvature $s\theta_s\cdot B_{s0}(b)$. The symmetric divergence of (38) is included in $S_{0,v}$. It is an $O_K(hN)$ multiplier. More explicitly, put $U=\mathcal A_0^{-*}V^*E_b$ and $W=\mathcal A_0^{-1}CU$, so $J_z^*=-R_z^*U+Z_zW$. For a slow vector $\beta$, let $L_\beta\zeta=\sum_i\{\beta_i,\zeta_i\}$ and $V_\beta q=([q,\beta_i])_i$. Then $R_z\beta=L_\beta z$, $Z_z^*\beta=-V_\beta^*z$, and

$$
\langle\beta,\operatorname{div}_tJ_z^*\rangle
=-\operatorname{Tr}_t(U^*L_\beta E_b)
-\operatorname{Tr}_t(W^*V_\beta^*E_b).
$$

Both traces cycle to the $m$-dimensional rectangular space. Since $\|L_\beta\|+\|V_\beta\|\le4|\beta|$, taking the dual supremum over $\beta$ gives $|\operatorname{div}_tJ_z^*|\le2m(\|U\|+\|W\|)$. This bounds the whole slow coefficient vector by $Cm$ without summing over the slow dimension.

The actual transformed selected charge decomposes on a smooth chart core as

$$
\boxed{
\mathcal U_vQ_v\mathcal U_v^{-1}=E'_v+S_{0,v}+R_v.
}
\tag{39}
$$

Its differential remainder has coefficient norm $O(|z|^2)$ and rank $O(m)$. To see the rank statement directly, all differences in the inverses contain $R_zZ$ and hence factor through $\mathfrak n$; all differences in the graph rotation contain $T$, $T^*$, $T^*T$ or $TT^*$ and factor through the fast fermion space. The only frame connection is already present in $\mathscr D_b$. The slow curvature remainder is $sO(|z|^2)$; the fast one is $sO(|z|^3)$. Remaining zeroth-order terms satisfy (35), including the symmetric ordering in (38).

For a coefficient map $M$ into a Clifford space, its row norm obeys the exact identity

$$
\left\|(\theta(Me_\mu))_\mu\right\|_{\rm row}^2
=\frac12\|M\|_{\rm HS}^2
\le\frac12\operatorname{rank}(M)\|M\|^2.
\tag{40}
$$

Therefore the differential error in (39) costs $Cmr_0^4$ times the full ordinary derivative form. This step uses the rank $m=O_K(N)$; replacing it by the full slow dimension would lose the needed power of $N$.

The intrinsic slice Jacobian has bounded operator norm. Thus physical compact kinetic control transfers to the ordinary derivative form of $u$. Flattening the density costs $Ch^2N^2$ by (31), and the fermion rotation costs at most $Ch^2N^3$ by (36). The compact Cartesian form bound, including the full Yukawa operator bound $C hsN^{3/2}|y|\le C_\rho$, yields

$$
\mathcal K(u):=h^2\left(\|\mathscr D_bu\|^2
+\|\partial_tu\|^2\right)
\le C\left(q_{\rm phys}(\psi)+\|\psi\|^2\right).
\tag{41}
$$

This is an ordinary compact kinetic estimate, not an assertion of small canonical slow energy. All row norms in passing to (41) use the operator norm of the whole Jacobian, so the number of slow coordinates produces no factor.

Combining (35), (39)–(41), and the single-linear-Clifford norm bound for the curvature error gives

$$
\begin{aligned}
\|R_vu\|^2
&\le C\left[mr_0^4\mathcal K(u)
+\bigl(s^2r_0^4+h^2N^2\bigr)\|u\|^2\right]\\
&\le CN^{-2}\left(q_{\rm phys}(\psi)+\|\psi\|^2\right).
\end{aligned}
\tag{42}
$$

Indeed $mr_0^4=O(N^{-2})$, $s^2r_0^4=O(N^{-2})$, and $h^2N^2=O(N^{-2})$. Keeping the exact slow $O(z^2)\mathscr D_b$ term inside the slow square is unnecessary for this norm-capture theorem; placing it in (42) avoids a mixed term containing a slow derivative.

## Mixed-number comparison

Set $q_f(u)=\|E'_vu\|^2$ and $q_0(u)=\|(E'_v+S_{0,v})u\|^2$. Fast and slow fermions anticommute. Consequently the cross anticommutator between (21) and (38) has only mixed fermion bilinears, linear in $h^2(-i\partial_t)$ or in $hs\,t$. No slow derivative remains: the coefficient of $\mathscr D_b$ in (38) is exactly $C_s$, independent of $t$.

The required coefficient bounds are

$$
\|\mathsf C_p(b,p)\|_{\rm HS}^2\le CN|p|^2,
\qquad
\|\mathsf C_t(b,t)\|_{\rm HS}^2\le CN|t|^2.
\tag{43}
$$

These are column bounds over slow color derivatives, not bounds on each column followed by multiplication by their number. They follow from the color completeness identities

$$
\sum_a\|[e_a,w]\|^2\le CN\|w\|^2,
\qquad
\sum_a\|\{e_a,w\}\|^2\le CN\|w\|^2,
\tag{44}
$$

with $w$ rectangular and $(e_a)$ an orthonormal slow-color basis. The same bounds hold with fixed bounded maps before or after the rectangular variable. Differentiating $H$ uses (32); the covariant derivative of $E_b$ has normal part $-L^*C^{-1}(dL)E_b$ and its tangential part cancels (12). Equation (37) contributes only Lie and Jordan maps of this form. For the correction $TB_{s0}$, derivatives of $T$ again have this form; differentiating $B_{s0}$ gives fixed commutators with $b_i$, and (44) bounds the resulting column by $CN|t|^2$. All other factors and the number of spatial or spin indices are bounded independently of $N$. This proves (43) for the corrected charge as well as for the original frozen charge.

To apply (43), use fermion annihilators of the modified vacuum. A mixed bilinear can be written as $\sum_j(a_j^\dagger L_j+L_j^\dagger a_j)$, with odd slow-fermion operators $L_j$. The identity $\sum_j\|L_ju\|^2\le C\|\mathsf C\|_{\rm HS}^2\|u\|^2$ follows from the linear Clifford relation. For the momentum term it follows after Fourier transformation in $t$; for the position term it holds pointwise. Since the annihilators depend only on $b$, they commute with all $t$ and $\partial_t$ operators here. There is no derivative of their moving vacuum in this argument.

Thus

$$
|q_0-q_f-\|S_{0,v}u\|^2|
\le C\sqrt N\left(h^2\|\partial_tu\|
+hs\|tu\|\right)\|\mathcal N_f^{1/2}u\|.
\tag{45}
$$

The entire complementary square $\|S_{0,v}u\|^2$ remains nonnegative. Using (23), $|t|\le r_0$, and Young's inequality, for sufficiently small fixed $\epsilon>0$,

$$
q_0
\ge\left(1-C\epsilon-\frac{ChN}{\epsilon s}\right)q_f
-\frac C\epsilon
\left(h^2Nm+hsNr_0^2\right)\|u\|^2.
\tag{46}
$$

The two additive terms are both $O(N^{-2})$, while $hN/s=O(N^{-3/2})$. Comparing (39) with the actual charge and applying (42) proves (4) with a sufficiently small fixed $\epsilon$. Taking $\epsilon$ and the triangle-inequality parameter proportional to $N^{-1/4}$ proves (6). Finally (3) gives (5).

## Physical coefficient and scope

All identities above first hold on smooth compactly supported chart cores. The transformations are unitary with the exact density (29). The lower fast form, the nonnegative slow square and the bounds (41)–(42) extend the estimate by closure to physical localized form vectors. A vector compactly supported in the admissible slice patch can be extended by zero in the fast coordinate when applying the full-space oscillator estimate. Exhaustion inside the patch and the same charge-form closure handle the general localized vector; no boundary condition is assigned to a charge image.

The graph Spin rotation is block-gauge covariant, and the density is invariant. The residual block Gauss constraint is therefore retained after transformation. Contracting $u$ against a local equivariant normalized section $\Omega'_v$ gives an ordinary equivariant coefficient on the slow variables. Its norm obeys

$$
\|\langle\Omega'_v,u\rangle_{t,f}\|^2
=\|u\|^2-\|(1-P'_v)u\|^2.
\tag{47}
$$

Full stabilizer triviality makes such sections available locally near each orbit. No global Berry gauge is needed for (47). An exact scalar spinor frame preserves this identity after Haar integration, and (5) bounds the total lost norm by the actual summed physical charge and $CN^{-1/2}$ times the total input norm. Scalar IMS costs for that frame are the already established $C_a h^2$ at fixed $a$.

On the actual fixed-$a$ quadratic observation, the peeled rank, radius and gap are fixed, the bounded potential collar gives $\kappa=O_a(s^{-1})$, and the force-width observation gives (2). Thus all constants above are uniform for sufficiently large $N$ at fixed $a$. Whenever the scalar observation has $q_{\rm phys}=o(hs)$, equation (5) captures its full retained norm asymptotically.

There are two remaining distinctions. The physical capture projector is $\mathcal U_v^{-1}P'_v\mathcal U_v$, whose fermion rotation depends on the transverse coordinate. Small coefficient norm $\|T\|=O(|z|)$ alone does not make its many-fermion Spin lift close to the identity in operator norm. Also, (42) is an $O(N^{-2})$ charge-square error; it is much larger than the original mass window $h^{5/3}\asymp N^{-10/3}$. Canonical block energy, quantitative Berry cost for the captured coefficient and a mass-order transfer require further estimates. No positive point-spectrum exclusion follows from the present norm-capture theorem alone.

## Fifty-first-batch continuation

The [canonical slow-transfer theorem](core-quadratic-slow-transfer.md) closes the ordinary slow-form and Berry-budget questions at the current $N^{-2}$ scale. It derives the actual selected root matrix with its Gauss shift, constructs a global equivariant Slater-graph phase, and proves a full vacuum derivative budget $O(N^2)$. Exact coefficient compression and ordinary residual Gauss give $q_{\rm slow}^{h,s}(\eta)\le C_a(q_{\rm phys}+N^{-2}M)$ for both blocks and the relative center. The physical extraction map and fixed-$a$ restriction here remain. Canonical mass-order transfer is still open.
