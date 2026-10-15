# Core-gap frequency dichotomy

There is a complete two-column observation of a compact-annular mass packet. The high-frequency column lies in a strict canonical two-block mass window and, up to a vanishing error, stays far from relative-center coincidence in units of its mass wavelength. The complementary column stays in the original physical Hilbert space and is captured in frequency-dependent energy intervals. Its squared norm is controlled without assuming positive probability in any one frequency band. Together the two columns retain a fixed positive norm whenever the compact-annular observed norm is bounded below, after choosing fixed output constants.

This is a fifty-sixth-batch consequence of the accepted [linear mass frame](core-gap-mass-frame.md), [weighted frequency constraint](core-frequency-tail.md), and actual radial mean transport. The new estimates are a uniform center-kernel locality bound after a strict spectral filter, a complementary full-frequency source capture, and their combined observation inequality. The two columns have different output energy scales. No conclusion about the original positive point spectrum is asserted.

## Setting

Retain

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,
\qquad m_N=hN^{-4/3},\qquad
\Pi_N=1_{[0,\Lambda m_N]}(L_N),
\tag{1}
$$

where $\Lambda>0$ is fixed and $L_N$ is the actual global physical Hamiltonian or the accepted native full Dirichlet realization. Fix a smooth real annular cutoff $0\le\chi\le1$, with $x_-\le x=|y|\le x_+$ on its support and $x_->0$. In the Dirichlet case the support is interior. Write $u=\Pi_N\psi$ and keep errors in $\|\psi\|$, before normalizing an observed image.

Let $\mu(\omega)$ be the accepted one-particle configuration frequency, $\omega=y/x$, with $\sqrt2/s\le\mu\le6$. Choose a smooth nondecreasing angle $\vartheta$ which is zero below one and $\pi/2$ above two, and put

$$
H_\nu=\sin\vartheta(\mu/\nu),\qquad
G_\nu=\cos\vartheta(\mu/\nu),\qquad
H_\nu^2+G_\nu^2=1,
\qquad 2/s\le\nu\le1.
\tag{2}
$$

This is an admissible choice of the high-pass profile in the accepted mass frame. Both functions are gauge and Spin(9) invariant and Lipschitz on the annulus, with first derivative at most $C/(\nu x)$.

The high-frequency estimates first apply at fixed $\nu>0$. They also apply to the accepted slowly decreasing sequence $\nu_N=h^{o(1)}\downarrow0$, with genuine gap $g_{\nu_N}\asymp\nu_N^3$, peeled rank $K(\nu_N)=h^{-o(1)}$, and all component constants absorbed in that sequence. The complementary estimates below are uniform throughout $2/s\le\nu\le1$ and do not require those gap hypotheses.

## Mass window with center separation

Let $\mathcal T_{\nu,N}$ be the accepted linear contraction into the direct integral of ordinary physical canonical two-block spaces. Its labels are $\zeta=(\mathfrak c,t,k)$, with signed component $\mathfrak c=(e,\sigma)$, threshold $t$, and $1\le k\le K(\nu)$; set $\ell=N-k$. Put

$$
\mathcal O_{\nu,N}=H_\nu\chi\Pi_N,
\qquad R_{\nu,N}=\|\mathcal Z_{\nu,N}\Pi_N\|\le1,
\qquad \mathsf H_{\nu,N}=\int^\oplus H^{\rm can}_{k,\ell;N}\,d\zeta.
\tag{3}
$$

For fixed $\nu$, or the accepted diagonal sequence, the preceding theorem gives

$$
\begin{aligned}
\|\mathcal T_{\nu,N}\psi\|^2
&\ge\|\mathcal O_{\nu,N}\psi\|^2-o(1)\|\psi\|^2,\\
q_{\mathsf H_{\nu,N}}[\mathcal T_{\nu,N}\psi]
&\le\left(2\Lambda m_NR_{\nu,N}^2+o(m_N)\right)\|\psi\|^2.
\end{aligned}
\tag{4}
$$

The spectral term uses the norm of the whole original scalar frame. It is not replaced by the observed norm of an individual packet vector.

The prewindow coefficient in each fiber is supported where $|b|\le B_1$ and the ordered signed component gap obeys

$$
\lambda_{\min}(\sigma b_e^{(k)})
-\lambda_{\max}(\sigma b_e^{(\ell)})\ge g_\nu/2.
\tag{5}
$$

Here $B_1$ is fixed and the cutoffs and physical residual Gauss law are exactly those in the accepted construction. Use the orthonormal relative-center coordinate $c\in\mathbb R^9$ defined by

$$
Z_0=\operatorname{diag}\left(
\sqrt{\frac{\ell}{kN}}I_k,-\sqrt{\frac{k}{\ell N}}I_\ell\right),
\quad b_I=b_I^{(k),0}\oplus b_I^{(\ell),0}+c_IZ_0,
\quad \operatorname{Tr}Z_0^2=1.
\tag{6}
$$

The difference of the two block means is $\sqrt{N/(k\ell)}\,c_e$. A minimum-to-maximum gap also separates the means. Consequently every prewindow fiber has the exact support

$$
\sigma c_e\ge d_{\nu,k,N}:=\tfrac12\sqrt{k\ell/N}\,g_\nu,
\qquad |c|\le B_1.
\tag{7}
$$

For $K(\nu)<N/2$ this gives $d_{\nu,k,N}\ge g_\nu/(2\sqrt2)$ uniformly over all labels. Thus a matrix component gap implies an actual relative-center separation; it is stronger than merely deleting fast off-block variables.

Choose $\varphi\in C_c^\infty(\mathbb R)$ with $0\le\varphi\le1$ on $[0,\infty)$, $\varphi=1$ on $[0,1]$ and $\varphi=0$ on $[2,\infty)$. For fixed $A>0$, define

$$
\mathcal Y_{\nu,A,N}
=\varphi\bigl(\mathsf H_{\nu,N}/(A m_N)\bigr)\mathcal T_{\nu,N}.
\tag{8}
$$

This is linear and contractive, with exact spectral support in $[0,2A m_N]$. Since $1-\varphi(t)^2\le t$ for $t\ge0$, equation (4) proves

$$
\boxed{\quad
\|\mathcal Y_{\nu,A,N}\psi\|^2
\ge\|H_\nu\chi u\|^2
-\frac{2\Lambda}{A}R_{\nu,N}^2\|\psi\|^2-o(1)\|\psi\|^2.
\quad}
\tag{9}
$$

The plateau is what retains the observed norm. Smoothness supplies a further locality property of this strict spectral window.

## Uniform center kernel

The accepted ordinary physical slow space is a graded tensor product of the two internal physical factors and the free relative-center factor, including its sixteen fermions. On it

$$
H^{\rm can}_{k,\ell;N}=B_{k,\ell;N}-\frac{h^2}{2}\Delta_c,
\qquad B_{k,\ell;N}=H_k^{h,s}+H_\ell^{h,s}\ge0.
\tag{10}
$$

The two terms strongly commute. Define the mass wavelength

$$
\mathfrak l_N=\frac h{\sqrt{m_N}}=\sqrt h\,N^{2/3}\asymp N^{-1/3}\asymp h^{1/6}.
\tag{11}
$$

After center Fourier transformation and internal spectral decomposition, the smooth filter in (8) has scalar symbol

$$
a_{A,\beta}(p)=\varphi\left(\frac{\beta+|p|^2/2}{A}\right),
\qquad \beta\in\sigma(B_{k,\ell;N}/m_N)\subset[0,\infty),
\tag{12}
$$

in the momentum dual to $c/\mathfrak l_N$. It vanishes unless $\beta\le2A$ and $|p|\le2\sqrt A$. All its momentum derivatives are bounded uniformly in $\beta\ge0$, independently of rank and internal multiplicity. Repeated Fourier integration by parts therefore gives its inverse Fourier kernel $k_{A,\beta}$ the uniform bound

$$
|k_{A,\beta}(z)|\le C_{A,L}(1+|z|)^{-9-L},
\qquad L>0.
\tag{13}
$$

Taking the spectral calculus of $B_{k,\ell;N}/m_N$ gives an operator-valued convolution kernel whose operator norm obeys

$$
\|K_{A,N}(c)\|\le C_{A,L}\mathfrak l_N^{-9}
\left(1+|c|/\mathfrak l_N\right)^{-9-L}.
\tag{14}
$$

Only the center dimension nine appears here. The estimate involves an operator norm on the complete internal physical space, not a trace or a sum over child spectral states.

If two measurable center sets $E,F$ are separated by distance at least $d>0$, the scalar Schur test and the tail integral of (14) imply

$$
\boxed{\quad
\|1_E\varphi(H^{\rm can}_{k,\ell;N}/(A m_N))1_F\|
\le C_{A,L}\left(1+d/\mathfrak l_N\right)^{-L}.
\quad}
\tag{15}
$$

This bound is uniform in $k,\ell,N$, in the internal spectrum, and in a rotation of the center coordinate. Nonnegativity of the internal Hamiltonian is essential: it keeps the momentum support in (12) bounded uniformly in the internal spectral parameter.

Apply (15) with $F=\{\sigma c_e\ge d_{\nu,k,N}\}$ and $E=\{\sigma c_e<d_{\nu,k,N}/2\}$. Integrating the squared bounds against the actual prewindow norms yields

$$
\boxed{\quad
\int\left\|
1_{\{\sigma c_e<d_{\nu,k,N}/2\}}
(\mathcal Y_{\nu,A,N}\psi)_\zeta\right\|^2d\zeta
\le C_{A,L}
\left(1+g_\nu/\mathfrak l_N\right)^{-2L}\|\psi\|^2.
\quad}
\tag{16}
$$

There is no label-count factor. Similarly, the support $|c|\le B_1$ in (7) gives

$$
\int\left\|
1_{\{|c|>2B_1\}}(\mathcal Y_{\nu,A,N}\psi)_\zeta
\right\|^2d\zeta
\le C_{A,L}(\mathfrak l_N/B_1)^{2L}\|\psi\|^2.
\tag{17}
$$

For fixed $\nu$, $g_\nu/\mathfrak l_N\to\infty$. Along the accepted diagonal, the same ratio is $h^{-1/6+o(1)}\to\infty$. Therefore a nonvanishing high-column norm in (9) stays away from relative-center coincidence with relative error tending to zero, while retaining an exact total canonical mass window. This sharpens the preceding distinction between compact prewindow support and nonlocal strict spectral support: exact matrix gap support is still not claimed, but relative-center localization survives quantitatively.

In particular, in the rescaled center variable $z=c/\mathfrak l_N$, the probability of every fixed ball $|z|\le R$ tends to zero for a normalized nonvanishing high output. Its free center kinetic energy in units of $m_N$ is at most $2A$, by positivity in (10). Thus this is escape of an actual physical mass-window output at bounded rescaled center momentum, not a statement merely about the support of the original scalar frame.

Under the exact canonical dilation $b=r_NX$, $r_N=(h/s)^{1/3}$ from the preceding theorem, one has $\mathfrak l_N/r_N=\sqrt N$ exactly. The same output therefore has total unrescaled child-plus-center energy at most $2A/N$, while its relative center escapes every fixed multiple of the length $\sqrt N$. This identifies the center scale with the original canonical mass window without a normalization error.

## Complementary source

Fix one of the sixteen actual physical charges $Q_\alpha$; all constants below may be chosen uniformly in that finite label. Use the accepted polar notation and radial density convention:

$$
V=s^2v(\omega),\qquad f=F(\omega)/\sqrt{N(N^2-1)},
\qquad \mathcal C=f+2x^3V,\qquad W=(s\mu)^{-1/2},
\qquad D=h\partial_x,\qquad
m=\chi Du,\quad z_\alpha=x\chi t_\alpha u,\quad t_\alpha^2=2V.
\tag{18}
$$

The following are accepted actual-packet inputs, including their compact global versions:

$$
\begin{aligned}
\|W^{1/2}\chi\mathcal C u\|^2&\le Ch\|\psi\|^2,
&\|m\|^2&\le Ch\|\psi\|^2,\\
Q_\alpha m&=-3hz_\alpha+e_\alpha,
&\|e_\alpha\|&\le Ch^{4/3}\|\psi\|,\\
\|\chi V^{1/2}Q_\alpha u\|^2
&\le C(\Lambda m_N+h^{7/4})\|\psi\|^2,\\
Q_\alpha z_\alpha
&=2\chi\mathcal C u-x\chi t_\alpha Q_\alpha u
 +h(x\chi'-\chi)b_\alpha u.
\end{aligned}
\tag{19}
$$

The first estimate is the [weighted constraint](core-frequency-tail.md). The transport equation and potential identity are the [actual mean-charge source](core-mean-charge-hierarchy.md). The weighted charge estimate is the compact form of equations (6)--(7) in [the interior transport theorem](core-centered-transport.md), with $r_\eta=\eta+h^{7/4}$; the half power of $V$ follows from the bounds with $1+V$. Fixed compact potential moments also bound $z_\alpha$, $x^{-1}z_\alpha$ and the last multiplier in (19) in the input norm. In particular the third line of (19) is $O(h^{5/3})$, smaller than $h$.

Choose the accepted fixed-overlap squared dyadic partition on $t\ge\sqrt2$ and set

$$
\Theta_j=\theta_j(s\mu),\qquad a_j=2^j/s,
\qquad w_j=(sa_j)^{-1/2}=2^{-j/2},\qquad j\ge0,
\qquad \sum_j\Theta_j^2=1,
\tag{20}
$$

with $\operatorname{supp}\Theta_j\subset\{c a_j\le\mu\le C a_j\}$ and $|\theta_j'(t)|\le C/t$. Only finitely many terms are nonzero at each rank. The fixed overlap, $|\nabla_y\mu|\le C/x$, and (2) give

$$
\begin{aligned}
\sum_jw_j\Theta_j^2&\asymp W,\\
\sum_j|\nabla_y(\Theta_jG_\nu)|^2&\le Cs^2x^{-2},\\
\sum_jw_j|\nabla_y(\Theta_jG_\nu)|^2
&\le Cx^{-2}\left(W\mu^{-2}
 +W\nu^{-2}1_{\{\nu\le\mu\le2\nu\}}\right)
\le Cs^2x^{-2}.
\end{aligned}
\tag{21}
$$

These constants are uniform for $\nu\ge2/s$. The number of bands, of order $\log s$, is absent from (21).

Define the full actual source rows

$$
m_j=\Theta_jG_\nu m,\qquad
z_j=\Theta_jG_\nu z_\alpha.
\tag{22}
$$

They are physical vectors for the original realization. Applying the scalar charge product rule, then (19)--(21), proves

$$
\boxed{\qquad
\sum_j w_j q_{L_N}[z_j]\le Ch\|\psi\|^2.
\qquad}
\tag{23}
$$

Indeed the main source term is bounded by $C\|W^{1/2}\chi\mathcal C u\|^2$. The physical charge term costs $C(\Lambda m_N+h^{7/4})\|\psi\|^2$, and the radial cutoff term costs $Ch^2\|\psi\|^2$. The new angular derivatives cost at most $Ch^2s^2\|x^{-1}z_\alpha\|^2=O(h^{3/2})\|\psi\|^2$. Each is bounded by the right side of (23). Thus (23) is a weighted sum of actual source energies; it is not a sum of unrelated operator-norm estimates for the bands.

The mean equation remains sufficiently accurate under the same complete row. Put $e_j=Q_\alpha m_j+3hz_j$. Then

$$
\boxed{
\sum_j\|m_j\|^2\le Ch\|\psi\|^2,
\qquad
\sum_j\|e_j\|^2
\le C(h^{8/3}+h^3s^2)\|\psi\|^2
\le Ch^{5/2}\|\psi\|^2.
}
\tag{24}
$$

Here $e_j=\Theta_jG_\nu e_\alpha+[Q_\alpha,\Theta_jG_\nu]m$. The second line of (21) bounds the second term, while the fixed annulus bounds $x^{-1}m$ by its known $O(\sqrt h)$ norm. No derivative of the norm-small remainder $e_\alpha$ is taken.

For $0<\kappa<1$, physical charge-form duality gives
$\|1_{[0,\kappa h]}(L_N)Q_\alpha m_j\|\le\sqrt{\kappa h}\|m_j\|$.
For the Dirichlet realization this follows by moving the symmetric charge from the compact interior vector $m_j$ to an actual low spectral test vector; it requires no charge invariance of a Dirichlet spectral range. Therefore (24) implies

$$
\sum_j\|1_{[0,\kappa h]}(L_N)z_j\|^2
\le C(\kappa+h^{1/2})\|\psi\|^2.
\tag{25}
$$

For $B\ge1$, set $E_j=B h/w_j=B h\sqrt{sa_j}$. The spectral theorem and (23) give

$$
\sum_j\|1_{(E_j,\infty)}(L_N)z_j\|^2
\le\frac1{Bh}\sum_jw_jq_{L_N}[z_j]
\le C B^{-1}\|\psi\|^2.
\tag{26}
$$

The exact source norm is

$$
\sum_j\|z_j\|^2
=2\|x\sqrt V G_\nu\chi u\|^2
\ge c_\chi\|G_\nu\chi u\|^2-e_N\|\psi\|^2,
\qquad c_\chi>0,
\tag{27}
$$

where $e_N$ is exponentially small. For the last inequality use the accepted actual lower-potential observation $x^6V\ge c_*>0$ up to exponentially small norm, and $x\le x_+$ on the fixed annulus. The scalar multiplier $G_\nu$ commutes with that observation. This is a lower bound for an actual packet source, not a pointwise assumption that all configurations have positive potential.

Define the complementary linear map into a direct sum of copies of the original physical Hilbert space by

$$
\boxed{
\begin{aligned}
(\mathcal P_{\nu,\kappa,B,N}\psi)_j
&=1_{[\kappa h,Bh\sqrt{sa_j}]}(L_N)
 \Theta_jG_\nu x\chi t_\alpha\Pi_N\psi,\\
\|\mathcal P_{\nu,\kappa,B,N}\psi\|^2
&\ge c_\chi\|G_\nu\chi u\|^2
 -C_\chi(\kappa+B^{-1}+h^{1/2})\|\psi\|^2-e_N\|\psi\|^2.
\end{aligned}}
\tag{28}
$$

Its norm is bounded uniformly by the compact potential moment. Every output component has the stated exact spectral support. Since $G_\nu$ is supported in $\mu\le2\nu$, an active band has $a_j\le C\nu$, so all these components also lie in the common interval

$$
[\kappa h,\ C B h\sqrt{s\nu}].
\tag{29}
$$

At the natural scale $a_j\asymp M/s$ with fixed $M$, the component upper endpoint is $O_M(h)$. The larger bands interpolate through the middle region with their actual frequency-dependent endpoint. There is no probability lower bound for one selected band in this statement. In general (29) is much wider than the original mass window; the complementary map has not been promoted to a canonical mass descendant.

The frequency label records the source multiplier. Spectral projection by $L_N$ need not preserve its configuration-frequency support or compact spatial support. No commutation of $L_N$ with $\mu$ is claimed. The projected row still satisfies the weighted energy bound (23), since each spectral projection decreases the form energy of its own component.

## Complete annular observation

Combine the high map (8) and low map (28) into
$\mathcal R\psi=(\mathcal Y_{\nu,A,N}\psi,c_\chi^{-1/2}\mathcal P_{\nu,\kappa,B,N}\psi)$.
It is a bounded linear map to the direct sum of the two stated output spaces. Equations (2), (9) and (28) give

$$
\boxed{\quad
\|\mathcal R\psi\|^2
\ge\|\chi\Pi_N\psi\|^2
-\left[\frac{2\Lambda}{A}R_{\nu,N}^2
 +C_\chi(\kappa+B^{-1})+o(1)\right]\|\psi\|^2.
\quad}
\tag{30}
$$

The estimate holds for every packet vector, at fixed $\nu$ and along the accepted slowly decreasing $\nu_N$. The complementary $o(1)$ includes the explicit $O(h^{1/2})$ error; the high $o(1)$ is the accepted mass-frame remainder. There is no threshold-count factor in either.

For example, if $\|\chi\Pi_N\psi\|^2\ge b\|\psi\|^2$ for fixed $b>0$, choose fixed $A,B$ large and $\kappa$ small so that $2\Lambda/A+C_\chi(\kappa+B^{-1})\le b/2$. For sufficiently large $N$, equation (30) then gives $\|\mathcal R\psi\|^2\ge b\|\psi\|^2/4$. Thus at least one of the two output columns has nonvanishing norm. No prior choice between a natural-core, intermediate or high-frequency probability assumption is needed.

If the high column is nonvanishing, it has the strict canonical mass support and relative-center escape of (16). If the complementary column is nonvanishing, its components have the actual original-Hamiltonian intervals in (28), covering all bands below $2\nu$. These two conclusions are intentionally kept at their different energy scales. In particular (30) does not establish that the high column itself is nonzero. An input sequence may have all of its retained observation in the complementary source.

## Frequency scale and remaining obstruction

The low natural scale $s^{-1}$ and the accepted extraction threshold $\nu_N=h^{o(1)}$ are widely separated. Neither threshold is identified with the frequency of a many-fermion eigenvalue. The complementary source covers the entire intervening region without assuming its mass is small.

For an explicit three-region partition fix $M\ge2$ and suppose $\nu\ge2M/s$. Define

$$
L_M=\cos\vartheta(s\mu/M),\qquad
I_{M,\nu}=\sin\vartheta(s\mu/M)\cos\vartheta(\mu/\nu).
\tag{31}
$$

The transition regions do not overlap, so
$L_M^2+I_{M,\nu}^2+H_\nu^2=1$ exactly. Here $L_M$ is supported in $\mu\le2M/s$, while $I_{M,\nu}$ is supported in $M/s\le\mu\le2\nu$. Put
$S_0=\{M/s<\mu<2M/s\}$ and $S_1=\{\nu<\mu<2\nu\}$.
The chain rule and this squared partition give

$$
\sum_{F\in\{L_M,I_{M,\nu},H_\nu\}}|\nabla_yF|^2
\le Cx^{-2}\left(\frac{s^2}{M^2}1_{S_0}
+\nu^{-2}1_{S_1}\right).
\tag{32}
$$

Consequently actual scalar IMS on the entire packet yields

$$
\begin{aligned}
\sum_F q_{L_N}[F\chi u]
\le{}&\Lambda m_N\|\chi\Pi_N\|^2\|\psi\|^2+Ch^2\|\psi\|^2\\
&+Ch^2\left(
\frac{s^2}{M^2}\|1_{S_0}\chi u\|^2
+\nu^{-2}\|1_{S_1}\chi u\|^2\right).
\end{aligned}
\tag{33}
$$

The spectral term is the single whole-packet pairing with $\chi^2$; no sum of independent observation operator norms appears. At the low natural boundary the available cutoff budget has ratio

$$
\frac{h^2s^2/M^2}{m_N}=\frac{N^{1/3}}{M^2}.
\tag{34}
$$

For fixed $M$ this does not tend to zero. A growing $M\gg N^{1/6}$ would make this bound small, but its frequency boundary is then $M/s\gg N^{-1/3}$, far above the natural $s^{-1}$ scale. Alternatively one needs the actual shell norm in (33) to be $o(M^2N^{-1/3})$. None of the accepted natural-core bounds supplies that shell estimate. Equation (34) is a limitation of this available upper bound, not a lower bound on the true localization energy.

The width of the middle region is not removed by the known scalar potential bounds. To see this precisely, use the accepted outlier-plus-balanced-bulk configuration with odd $N=2r+1$, $n=N-1$:

$$
\begin{gathered}
\omega_1=\operatorname{diag}(t,-tI_n/n),\qquad
\omega_{a+1}=0\oplus c(\sigma_a\otimes I_r),\quad a=1,2,3,\\
t^2=\alpha_N n/N,\qquad c^2=(1-\alpha_N)/(3n),
\qquad \omega_5=\cdots=\omega_9=0.
\end{gathered}
\tag{35}
$$

It is traceless and Hilbert--Schmidt normalized. The accepted elementary calculation gives

$$
V=\frac{2(1-\alpha_N)^2(N+1)}{3N},\qquad
\frac{\alpha_NN}{N-1}\le\mu^2
\le\frac{\alpha_NN+36(1-\alpha_N)}{N-1}.
\tag{36}
$$

Take $a_N=\sqrt{\nu_N/s}$ and $\alpha_N=a_N^2$. Then $V\to2/3$, $\mu/a_N\to1$, $s\mu\to\infty$ and $\mu/\nu_N\to0$. Hence this configuration lies in the middle region for every fixed $M$, while preserving bounded positive scalar potential. It even has an exact rank-one split. Its component gap is of order $a_N$, below the uniform force theorem's lower gap threshold $Cs^{-1/2}$, because $a_Ns^{1/2}=\sqrt{\nu_N}\to0$.

This example concerns configurations only. It is not a physical low-energy vector and does not refute any actual packet estimate. It shows why bounded positive scalar potential and configuration geometry alone do not close the gap between the two frequency thresholds.

The intermediate case also has a precise actual-packet conclusion. Suppose a unit input sequence has $\|\chi u_N\|^2\ge b>0$, while

$$
\|H_{\nu_N}\chi u_N\|\longrightarrow0,
\qquad
\|1_{\{\mu\le M/s\}}\chi u_N\|\longrightarrow0
\quad\text{for every fixed }M.
\tag{37}
$$

Choose $M_N\uparrow\infty$ slowly enough that $M_N=o(s\nu_N)$ and the second norm in (37), with the fixed dyadic overlap constant times $M_N$, still tends to zero. Such a diagonal choice is possible because $s\nu_N\to\infty$. Fixed potential moments give the actual source estimate

$$
\|1_E z_\alpha\|^2
=2\|1_E x\chi\sqrt V u_N\|^2
\le C\|1_E\chi u_N\|\,\|V\chi u_N\|
\le C\|1_E\chi u_N\|,
\tag{38}
$$

for any scalar configuration event $E$. Thus deleting source labels with $sa_j\lesssim M_N$ loses $o(1)$ squared norm. Labels with $sa_j\gtrsim s\nu_N$ were already absent. Equations (25)--(28), which remain valid on a subset of labels, consequently retain positive actual output norm from labels $M_N\lesssim sa_j\lesssim s\nu_N$ in their stated spectral intervals. This is an actual intermediate-source observation, not just the configuration example (35). The restriction refers to source labels, not spatial support after spectral projection. The auxiliary sequence $M_N$ is chosen for the given input sequence and then fixed; no input-dependent linear-map selection is asserted.

The new complementary column therefore closes observation across the middle region. To turn it into another canonical mass descendant would require a further estimate: stronger uniform component control at smaller gaps, a quantitative bound removing the middle-region observation, or a mechanism lowering the complementary source's output energy to mass order. A positive annular observed norm remains a premise of the nonzero-output corollary; the construction does not rule out escape from all fixed natural annuli. These are the remaining global interfaces for the original spectral question.

## Source record

The current own-unit ENTRY was read in full. The accepted mass frame, configuration-frequency, weighted-frequency, balanced-force and balanced-kinetic results were used at their stated scope, without an independent audit of their unchanged proofs. The compact moments, mean-charge source and interior weighted physical charge input are identified at (19) and (27). The new center result uses the exact physical tensor decomposition and a uniform Fourier-kernel calculation in nine center dimensions. The three-region scalar IMS estimate retains its actual transition-shell norms.

One existing helper supplied the new complementary source derivation in `/tmp/bfss-batch56-frequency-scale.md`. It was read in full before final synthesis and supplies the uniform supplementary-cutoff estimates, complete squared sums, physical Dirichlet form argument and actual intermediate-label consequence. The helper completed and stopped. No new helper tree was created.

No external literature, numerical research computation, forum action, other research unit, partner-local or partner-linked derivation, or excluded batch-30 material was used. Only this new note was edited; no old note, STATUS, output, or git state was changed. The new results have complete derivations at the stated accepted-input scope and remain subject to subsequent independent review. The original existence question remains unresolved.

## Fifty-seventh-batch continuation

The [normalized full-frequency source](core-frequency-source-return.md) has a contractive all-charge column and actual adjoint return without an output original-packet projection. Through the separated source window $[h^{4/3},Ch^{13/24}]$, the return approximates the whole annular observation and is almost contained in every fixed enlarged global mass window, with error $O(h^{1/6})$. Unprojected mass-order form energy and original annular probability remain unproved.
