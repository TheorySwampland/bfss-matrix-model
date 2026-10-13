# Fixed-type shell calculation

Date: 2026-10-14. Status: exact normalized preparation and finite angular calculation for the frozen normal model. The unit [ENTRY](../ENTRY.md) was read in full. This calculation supplies the packet estimates required by the fixed-type crossing calculation; it does not assert a full BFSS propagation theorem.

## Coefficient

Use the fixed body coefficient from [the angular crossing seed](angular-crossing-seed.md):

$$
\lambda_0=(6,6,6,0),\qquad \sigma_0=(6,0,0),\qquad
T_0=\frac1{\sqrt{714}}J_ui_CI_0^*.
$$

Here $G_0=\operatorname{Spin}(8)$ fixes the long axis, $H=\operatorname{Spin}(7)$ fixes $u$, and $T_0$ has Hilbert–Schmidt norm one. For $\omega=ku$, set

$$
C(\omega)=\frac1{\sqrt{714}}U_P(k)i_CI_0^*D_{\lambda_0}(k)^{-1},\qquad
T(\omega)=U_T(k)T_0D_{\lambda_0}(k)^{-1}=J_\omega C(\omega).
\tag{1}
$$

The $H$ intertwining identities make these definitions independent of $k$. Both coefficients have pointwise Hilbert–Schmidt norm one. All operators below act on their fast-fiber values and trivially on their right $V_{\lambda_0}$ index.

The coefficient $C$ is a pure spherical harmonic of degree six. Indeed, its source lies in the $G_0$ representation $\tau=(6,0,0,0)$, and its right index lies in $\mu=(6,6,0,0)\subset V_{\lambda_0}|_{G_0}$. The two-row constituents of $\tau\otimes\mathcal H_l$ have weights $(6+l-2r-s,s)$ with $r+s\le\min(6,l)$. Obtaining $\mu$ forces $s=6$, $r=0$, and $l=6$. Write $C=C_6|_{S^7}$ with $C_6$ homogeneous harmonic degree six.

The pointwise-dark coefficient $T$ has exactly two spherical degrees:

$$
T=T_5+T_7,\qquad
T_5=\frac1{18}\sum_iJ_i\partial_iC_6\big|_{S^7},\qquad
\|T_5\|_{\rm HS}^2=\frac13,\quad
\|T_7\|_{\rm HS}^2=\frac23.
\tag{2}
$$

The decomposition follows from $\Delta(|x|^2H_5)=36H_5$ and $\Delta(J_xC_6)=2\sum_iJ_i\partial_iC_6$. The norm follows from $J_i^*J_j=\delta_{ij}I$ and $\|\nabla C_6\|^2=6(12+6)\|C_6\|^2$ on the sphere. Equivariance makes each displayed Hilbert–Schmidt norm independent of direction.

## Normalization

Fix $\nu>0$. Choose a nonnegative $\chi_0\in C_c^\infty((\nu/2,3\nu/2))$ equal to one near $\nu$. Define the real radial half-density

$$
a_h(s)=Z_h^{-1/2}(\pi h)^{-1/4}
\chi_0(s)e^{-(s-\nu)^2/(2h)},\qquad
Z_h=(\pi h)^{-1/2}\int_0^\infty\chi_0(s)^2e^{-(s-\nu)^2/h}\,ds.
\tag{3}
$$

Then $\int a_h^2ds=1$ exactly and $Z_h=1+O(h^\infty)$. Put $\Omega_7=|S^7|=\pi^4/3$ and

$$
f_h(s)=\Omega_7^{-1/2}s^{-7/2}a_h(s),\qquad
\widehat F_h(p)=f_h(|p|)T(p/|p|),
\tag{4}
$$

using the unitary semiclassical Fourier transform. Thus $\|F_h\|_{L^2(\mathbb R^8;\operatorname{Hom}(V_{\lambda_0},\mathcal F_T))}=1$ exactly. This is a normalization within the fixed body space, with no full-group coherent projection and no shrinking projection norm.

For $m_k=\int s^ka_h(s)^2ds$,

$$
\|a_h'\|^2=\frac1{2h}+O(h^\infty),\qquad
m_2=\nu^2+\frac h2+O(h^\infty),\qquad
m_{-2}=\nu^{-2}+\frac{3h}{2\nu^4}+O(h^2).
\tag{5}
$$

The fixed cutoff gives smoothness at $p=0$ and changes the uncut Gaussian asymptotics only by $O(h^\infty)$. Every finite Cartesian derivative of the Fourier packet is controlled on an annulus. Consequently, for fixed multiindices,

$$
\|q^\beta p^\gamma F_h\|\le C_{\beta\gamma}h^{|\beta|/2},\qquad
\|(p^2-\nu^2)^mF_h\|\le C_mh^{m/2}.
\tag{6}
$$

Here $p=-ih\nabla_q$ and $q=ih\nabla_p$ in Fourier variables. The angular derivatives are bounded finite-dimensional coefficients; they do not acquire inverse powers of $h$.

## Angular defect

Let $L_i=L_{P\oplus D,e_i}$ be the unnormalized-bend derivative used in [the radial model](angular-radial-crossing-dynamics.md). The physical normal-coordinate vertex includes a further factor $\sqrt\chi$. The identities $L_\omega T(\omega)=0$ give

$$
L_pF_h=0,\qquad
\widehat{L_qF_h}=ih\frac{f_h(s)}sA(\omega),\qquad
A(\omega)=\sum_iL_i\nabla_{S,i}T(\omega).
\tag{7}
$$

Thus radial differentiation cancels exactly, while angular differentiation remains. Using $L_iJ_j=-L_jJ_i$,

$$
A=\sum_iL_iJ_\omega\nabla_{S,i}C
=-18L_\omega T_5,
\qquad L_\omega T_7=-L_\omega T_5.
\tag{8}
$$

This is pure degree six: the homogeneous extension $A_6(x)=\sum_iL_iJ_x\partial_iC_6(x)$ is harmonic by the antisymmetry of $L_iJ_j$.

Write the two short lengths as $a,b>0$, $s_0=a+b$, and set $\Lambda=s_0^3/(2a^3b^3)$. The actual decorated transverse Gram identity, equation (29) in [the transverse wavepacket calculation](transverse-crossing-wavepacket.md), gives

$$
J_\omega^*L_{D,i}^*L_{D,j}J_\omega
=\Lambda(\delta_{ij}-\omega_i\omega_j)I,
\qquad L_{P,i}J_\omega=0.
\tag{9}
$$

Since $-\Delta_SC=72C$ and $\|C(\omega)\|_{\rm HS}=1$, the pointwise spherical gradient norm is $72$. Therefore

$$
\boxed{
L_{P,q}F_h=0,\qquad
\|L_{D,q}F_h\|^2=72\Lambda h^2m_{-2}
=\frac{72\Lambda}{\nu^2}h^2+O(h^3).
}
\tag{10}
$$

In particular, the fixed-type spatial defect is nonzero and of order $h$, whereas its momentum defect vanishes exactly. Weighted differentiation of (7) also gives

$$
\|q^\beta p^\gamma L_qF_h\|\le C_{\beta\gamma}h^{1+|\beta|/2}.
\tag{11}
$$

For comparison, the full position moment is

$$
\|qF_h\|^2=h^2\left(\|a_h'\|^2+
\left[\frac{35}{4}+\frac{55}{3}+\frac{182}{3}\right]m_{-2}\right)
=\frac h2+\frac{351h^2}{4\nu^2}+O(h^3).
\tag{12}
$$

The angular Casimir average is $79$, from the degree-five and degree-seven fractions in (2).

## Scalar propagation

For the free propagator $G_0(t)=e^{-itp^2/(2h)}$,

$$
L_pG_0(t)F_h=0,\qquad
L_qG_0(t)F_h=G_0(t)L_qF_h.
\tag{13}
$$

For $G_\alpha(t)=e^{-it(p^2/2+\alpha q^2)/h}$ and $\omega_\alpha=\sqrt{2\alpha}$, its exact Heisenberg identities instead give

$$
\begin{aligned}
L_qG_\alpha(t)F_h
&=\cos(\omega_\alpha t)G_\alpha(t)L_qF_h,\\
L_pG_\alpha(t)F_h
&=-\omega_\alpha\sin(\omega_\alpha t)G_\alpha(t)L_qF_h.
\end{aligned}
\tag{14}
$$

Hence the spatial annihilator is $O(h)$ uniformly on bounded time intervals, and the momentum annihilator is $O(h|t|)$ near zero. The same identities and (6), (11) yield weighted bounds with $q$ moments $O((\sqrt h+|t|)^m)$ and an additional factor $h$ for $L_qG_\alpha(t)F_h$. A direct first-action integral of the scalar defect on $[-\rho,\rho]$ is therefore $O(h\rho)$. For $\rho=h^{5/16}$ this is $O(h^{21/16})$, smaller than the $h^{7/6}$ Yukawa-driven term and the previously used $h^{19/16}$ error.

## Yukawa output

Keep the complete collinear matrix $Y_T$. Define

$$
B(\omega)=L_{D,\omega}Y_TT(\omega),\qquad
A_Y(\omega)=\sum_iL_{D,i}Y_T\nabla_{S,i}T(\omega),\qquad
D_Y=A_Y-\frac72B.
\tag{15}
$$

The operator identity proved in [the internal crossing algebra](internal-crossing-algebra.md) applies to every source coefficient, including $C(\omega)$, and yields

$$
\|B(\omega)\|_{\rm HS}^2=b_Y^2,\qquad
b_Y^2=\frac{4\Lambda}{s_0}\left(\frac ab+\frac ba+1\right)>0.
\tag{16}
$$

Direct differentiation gives

$$
\widehat{L_{D,q}Y_TF_h}
=ih\left(f_h'B+\frac{f_h}sA_Y\right)
=ih\Omega_7^{-1/2}s^{-7/2}\left(a_h'B+\frac{a_h}sD_Y\right).
\tag{17}
$$

Let angular brackets denote normalized sphere integration and the Hilbert–Schmidt inner product. Since $\int a_h'a_h/s\,ds=m_{-2}/2$, the norm identity is

$$
\begin{aligned}
\|L_{D,q}Y_TF_h\|^2
&=h^2\left[b_Y^2\|a_h'\|^2
+m_{-2}\left(\langle\|D_Y\|^2\rangle
+\operatorname{Re}\langle B,D_Y\rangle\right)\right]\\
&=\boxed{\frac{b_Y^2}{2}h+O(h^2)}.
\end{aligned}
\tag{18}
$$

The possible cross term costs $O(h^2)$, not $O(h^{3/2})$, because the real radial Gaussian permits the displayed integration by parts. The positive leading coefficient follows directly on the normalized fixed-type packet.

Finally put $\mathscr D=q\cdot p+p\cdot q$. On the Fourier annulus, $\mathscr D=ih(2s\partial_s+8)$, so

$$
\widehat{(p^2)^{-1}\mathscr D L_{D,p}Y_TF_h}
=ih\left(2f_h'B+10\frac{f_h}sB\right).
\tag{19}
$$

It follows, with the order of the operators retained, that

$$
\boxed{
\left[(p^2)^{-1}\mathscr D L_{D,p}-L_{D,q}\right]Y_TF_h
=L_{D,q}Y_TF_h+O_{L^2}(h).
}
\tag{20}
$$

The exact Fourier remainder is $ihf_h(10B-2A_Y)/s$. Thus the ordered bulk identity from the invariant radial packet extends to this nonconstant body coefficient without a full projection estimate.

## Cartesian endpoint

The annular Fourier packet is smooth and compactly supported, hence its inverse transform is Schwartz. More explicitly, with $r=|q|$ and $n=q/r$,

$$
F_h(q)=\frac1{\sqrt{\Omega_7}hr^3}
\sum_{l=5,7}i^lT_l(n)
\int_0^\infty s^{1/2}a_h(s)J_{l+3}(rs/h)\,ds.
\tag{21}
$$

The power series of the Bessel function gives, exactly, $F_{h,l}(r)=r^lg_{h,l}(r^2)$ with smooth $g_{h,l}$. The flattened radial components therefore behave as $r^{l+7/2}$, namely $r^{17/2}$ and $r^{21/2}$. This is the regular Cartesian endpoint of the compensated angular operator, with centrifugal coefficient $(l+3)^2-1/4$. No singular endpoint branch or extra boundary condition has been introduced.

All normal-shell norms above use the Hilbert–Schmidt body convention. A full ordinary-type column reconstructed over normalized orbit Haar measure has the usual fixed Schur factor $1/d_{\lambda_0}$; multiplying the lifted column by $\sqrt{d_{\lambda_0}}$ makes its norm one. This factor is independent of $h$ and preserves the stated leading normalized ratios. Tangential normalization, shape connection terms and actual BFSS evolution require their own comparison in the full crossing construction.
