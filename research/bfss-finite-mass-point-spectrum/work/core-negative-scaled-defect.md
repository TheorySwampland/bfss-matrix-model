# Occupation and radial concentration of the scaled defect

## Result

The mass of the actual raw defect in occupations four and higher tends to zero for the sixteen canonical modes selected by the negative endpoint. Its scalar and $135$ angular commutator responses similarly have vanishing mass in occupations five and higher. These are statements about the original observed spectral packet, with the remaining fermion modes unrestricted. The moving vacuum contributes up to two occupations before the raw differential operator acts; that contribution is retained.

The occupation projections asymptotically commute with the physical spectral calculus of $h^\theta\mathsf A$, for every fixed $0<\theta\le1/2$. At the improved scale $h^{1/4}\mathsf A$ supplied by the same-batch [second-source theorem](core-diffuse-second-source.md), the raw spectral measure consequently splits into four nonnegative occupation measures. All sixteen raw responses share the same total real spectral Gram, although their individual occupation measures need not agree.

There is also a common actual radial profile for the complete raw row and for every one of its occupation components. The comparison holds in $L^2$ and in the radial graph norm, without assigning a bounded native Hamiltonian form norm to the raw response. It fixes a radial second-moment identity and transfers every bounded physical spectral observable to the profile.

Finally, the raw response is asymptotically orthogonal to the finite family obtained by applying the canonical creation operators to the original vacuum representative. A surviving raw defect must therefore retain additional angular or unrestricted fermion dependence even within its first four occupation levels. These conclusions do not eliminate those levels or prove that the raw mass vanishes.

These sixty-fourth-batch analytic derivations are pending independent review. They apply to the original global physical Hamiltonian or its native full Dirichlet realization, preserve the complete Gauss condition, and make no original observation lower-bound assumption.

## Actual input

Use the same physical observation and coefficient correspondence as in the [excess-coupling theorem](core-negative-excess-coupling.md):

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\\
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\qquad
t=g u,\quad g=G(n)\chi(x),\quad n=y/x,\\
\nu_o=\sqrt{2U}=x^2\eta,\quad
\nu_d=\nu_o/x=x\eta,\quad
B=\Phi+2U,\quad Y=B/\sqrt h,\quad
\kappa=\nu_d^{-1},\quad a=3\nu_d^2,\\
R_\alpha=c(E_y e_\alpha^{\rm ext}),\quad
P_\alpha=c(B_y e_\alpha^{\rm ext}),\quad
W_\alpha=c(E(\nabla U)e_\alpha^{\rm ext}),\quad
e_\alpha=R_\alpha/x,\\
K_\alpha=[S_\alpha,Y],\qquad
K_\alpha^\perp=K_\alpha+iaR_\alpha,\qquad
k_\alpha=K_\alpha^\perp t.
\end{gathered}
\tag{1}
$$

Here $B_y=sb$ is the one-particle potential frame, whereas the even multiplier $B$ is the constraint. All actual and enclosing observations are compactly supported inside fixed balanced annuli, with $0<x_-\le x\le x_+$, $s\|\mathcal A_y\|\le M$, and a fixed positive lower bound for $\nu_o$. The scalar cutoff derivatives are bounded by $Cs$. The angular cutoff $G$ has degree zero.

Work on the established negative-endpoint branch, equivalently its radial norm-degenerating branch in the excess-coupling theorem. The accepted exact vacuum representative and raw response estimates are

$$
\begin{gathered}
t_0=P_0\varphi t,\qquad
\|t-t_0\|_{\mathcal H_{\mathsf A}}=o(1),\qquad
q_{\mathsf A}[t]+q_{\mathsf A}[t_0]=o(1),\\
\|k_\alpha\|\le C,\qquad
\|k_\alpha\|_{\mathcal H_{\mathsf A}'}\longrightarrow0,\\
k_\alpha=S_\alpha d_h+o_{L^2}(1),\qquad
\|d_h\|\to0,\quad \|d_h\|_{\mathcal H_{\mathsf A}}\le C,\\
J=-i\mathscr D/\sqrt h,\quad
\mathscr D=h(y\cdot\nabla+9d/2),\quad
\mathcal N=Y+i\nu_dJ,\\
\|Jk_\alpha\|+\|Yk_\alpha\|\le C,\qquad
\|\mathcal Nk_\alpha\|\longrightarrow0.
\end{gathered}
\tag{2}
$$

The common defect $d_h$ is the actual $z+\nu_dv$ from the diffuse branch. In particular no substitute low-energy vector is introduced in (2). The raw graph and normal estimates are the accepted statements of the [raw-energy theorem](core-diffuse-raw-energy-defect.md).

The new second-source theorem improves the preceding $\sqrt h\,\mathsf A$ capture to

$$
\boxed{
\|\mathbf1_{(T,\infty)}(h^{1/4}\mathsf A)k_\alpha\|^2
\le C/T^2+Ch^{3/4}/T+Ch^{3/2},\qquad T\ge1.
}
\tag{3}
$$

We use that same-batch actual source result as a separate input, without rederiving its Hessian contraction. The arguments below keep the original spectral origin, all spin types and both fermion parities.

## A finite occupation cutoff from the moving vacuum

On the carrying angular region, let $\beta_1,\ldots,\beta_{16}$ be the canonical annihilators used to construct $P_0$. They are Clifford-linear operators on the complete fermion module, with

$$
\{\beta_i,\beta_j\}=0,\qquad
\{\beta_i,\beta_j^*\}=\delta_{ij},\qquad
N_F=\sum_i\beta_i^*\beta_i,\qquad
\Pi_r=\mathbf1_{\{r\}}(N_F).
\tag{4}
$$

The integer $r$ counts only these sixteen modes. The other fermion modes remain unrestricted. Choose a scalar angular cutoff $\zeta=1$ on a neighborhood of $\operatorname{supp}\varphi$, supported where the canonicalization matrix $H_F$ has a fixed positive lower bound. The accepted local map $K_\alpha^\perp:\mathcal H_{\mathsf A}\to L^2$ is uniformly bounded. Its differential expression is local, so

$$
k_\alpha=K_\alpha^\perp t_0+o_{L^2}(1),\qquad
(1-\zeta)k_\alpha=o_{L^2}(1).
\tag{5}
$$

The key calculation keeps the derivative of the vacuum. Differentiating $\beta_i t_0=0$ gives

$$
\beta_i\partial_jt_0=-(\partial_j\beta_i)t_0,
\qquad
\beta_l\beta_i\partial_jt_0
=-\{\beta_l,\partial_j\beta_i\}t_0,
\qquad
\beta_m\beta_l\beta_i\partial_jt_0=0.
\tag{6}
$$

Indeed $\partial_j\beta_i$ is still a Clifford-linear multiplier, and its anticommutator with $\beta_l$ is scalar. The CAR identity

$$
\sum_{i<l<m}\|\beta_m\beta_l\beta_i v\|^2
=\left\langle v,\binom{N_F}{3}v\right\rangle
\tag{7}
$$

therefore shows that $\partial_jt_0$ has active occupation at most two. This conclusion does not set $\partial_jP_0$ to zero.

Any Clifford-linear multiplier can increase active occupation by at most one. Its component in the orthogonal fermion modes preserves active occupation. The complete physical identity from the [gradient-transfer theorem](core-diffuse-physical-gradient-transfer.md) is

$$
K_\alpha^\perp
=-\sum_j(\partial_jP_\alpha)h\partial_j
-iW_\alpha+iaR_\alpha.
\tag{8}
$$

Every multiplier coefficient in (8) is Clifford-linear. Thus (6)--(8) give the exact local differential identity and its actual consequence

$$
\boxed{
\Pi_{\ge4}K_\alpha^\perp P_0=0,
\qquad
\|\Pi_{\ge4}\zeta k_\alpha\|\longrightarrow0.
}
\tag{9}
$$

At fixed rank, local form regularity gives the ordinary first derivatives needed in (6). Approximation then extends the differential identity to $t_0$; (5) passes it to the actual response. No uniform derivative bound for $P_0$ is needed in this step. Formula (8) includes the physical Gauss cancellation already proved in the gradient-transfer theorem, rather than dropping its cubic term before imposing Gauss.

The angular response relation from the excess-coupling theorem is, in physical coordinates,

$$
X_{\alpha\beta}
=-\frac{i\kappa}{2}(e_\alpha k_\beta+e_\beta k_\alpha)
+o_{L^2}(1).
\tag{10}
$$

As $e_\alpha$ is Clifford-linear, it follows that

$$
\boxed{\|\Pi_{\ge5}\zeta X_{\alpha\beta}\|\longrightarrow0.}
\tag{11}
$$

The mean and each fixed one of the $135$ trace-free angular responses inherit (11). They are still responses of the same raw tuple, not additional energy.

## Occupation and the physical scaled calculus

Fix $0<\theta\le1/2$ and write

$$
\mathsf B_\theta=h^\theta\mathsf A,\qquad
T_{\alpha,\theta}=h^{\theta/2}S_\alpha,
\qquad
\|f\|_{\mathcal H_\theta}^2=\|f\|^2+q_{\mathsf B_\theta}[f].
\tag{12}
$$

The accepted full refined response estimate is

$$
\|K_\alpha f\|^2
\le C\left(\|f\|^2+\|f\|\sqrt{q_{\mathsf A}[f]}
+\sqrt h\,q_{\mathsf A}[f]\right).
\tag{13}
$$

Since $[\mathsf A,P_\alpha]=2K_\alpha$, substitution of $q_{\mathsf A}=h^{-\theta}q_{\mathsf B_\theta}$ yields

$$
\begin{aligned}
\|[\mathsf B_\theta,P_\alpha]f\|^2
&\le C\left(h^{2\theta}\|f\|^2
+h^{3\theta/2}\|f\|\sqrt{q_{\mathsf B_\theta}[f]}
+h^{\theta+1/2}q_{\mathsf B_\theta}[f]\right),\\
\|[\mathsf B_\theta,P_\alpha]\|_{\mathcal H_\theta\to L^2}
&\le Ch^{3\theta/4}.
\end{aligned}
\tag{14}
$$

The exact position identity $[\mathsf A,R_\alpha]=-2iQ_\alpha+6iP_\alpha$ and the scalar radial product rule also give

$$
\|[\mathsf B_\theta,e_\alpha]\|_{\mathcal H_\theta\to L^2}
\le Ch^\theta.
\tag{15}
$$

For example, the complete local expression is
$[\mathsf A,e_\alpha]=-2ix^{-1}Q_\alpha+6ix^{-1}P_\alpha+2x^{-2}e_\alpha\mathscr D-hx^{-2}e_\alpha$.
The accepted position multiplier bound and $\{S_\alpha,R_\alpha\}=2J$ bound $\mathscr D$ by $C\sqrt h\|f\|_{\mathcal H_{\mathsf A}}$. This proves (15) without discarding the radial derivative.

For a bounded scalar multiplier $m$ with $|\nabla m|\le Cs$, the charge product rule gives the form-dual bound

$$
\|[\mathsf B_\theta,m]\|_{\mathcal H_\theta\to\mathcal H_\theta'}
\le C h^{1/4+\theta/2}.
\tag{16}
$$

Only first derivatives are used. The coefficients in the canonicalization satisfy an even better bound. Write $U_n=E_y/x$, $V_n=B_y/\nu_o$, and $M=U_n^{\mathsf T}V_n$. For each fixed external label, $D(E_ye_\alpha^{\rm ext})$ is an isometry and the balanced potential coefficient has $\|D(B_ye_\alpha^{\rm ext})\|_{\rm op}\le C$. The positive lower bound for $\nu_o$ gives

$$
\|D(U_ne_\alpha^{\rm ext})\|_{\rm op}
+\|D(V_ne_\beta^{\rm ext})\|_{\rm op}\le C,
\quad |\nabla M_{\alpha\beta}|\le C,
\quad
\sum_j\|\partial_jH_F^{-1/2}\|_{\rm HS}^2\le C.
\tag{17}
$$

There are only $256$ entries in $M$. The final estimate follows from the bounded Fréchet derivative of the inverse square root on $H_F\ge c$. Thus no configuration-dimension factor enters the scalar canonicalization coefficients.

The multipliers in (14)--(17), their adjoints and their finite products are uniformly bounded on $\mathcal H_\theta$. This follows either from their accepted native form bounds and $q_{\mathsf B_\theta}=h^\theta q_{\mathsf A}$, or directly from the displayed commutators and their scalar squares. The product rule therefore gives

$$
\|[\mathsf B_\theta,\Pi_r]\|_{\mathcal H_\theta\to\mathcal H_\theta'}
\le Ch^{3\theta/4}
\tag{18}
$$

on the fixed good-CAR region. To make this a global native form statement, choose another real scalar cutoff $\chi_1=1$ near $\operatorname{supp}\zeta$, supported within that region, and use the self-adjoint extension $M_r=\chi_1\Pi_r\chi_1$. Equation (16) controls all extension terms. The resolvent identity then gives

$$
\|[(1+\mathsf B_\theta)^{-1},M_r]\|
\le Ch^{3\theta/4}.
\tag{19}
$$

Polynomial approximation in this bounded resolvent proves the corresponding operator-norm commutator limit for each fixed $F\in C_0([0,\infty))$. For actual vectors tight in $\mathsf B_\theta$, it extends to fixed $F\in C_b$. Indeed a multiplier bounded on $L^2$ and $\mathcal H_\theta$ transfers norm tightness by splitting the input at scaled energy $T/D$; the high output part of the lower input is at most $C(D^{-1/2}+T^{-1/2})$ times its norm. This does not interchange a multiplier with a sharp spectral projection.

Put $k_{\alpha,r}=\Pi_r\zeta k_\alpha$. Orthogonality of the occupation projections, (5), (9) and (19) now prove

$$
\boxed{
\begin{aligned}
\langle k_{\alpha,r},F(\mathsf B_\theta)k_{\beta,s}\rangle
&=o(1)\qquad(r\ne s),\\
\langle k_\alpha,F(\mathsf B_\theta)k_\beta\rangle
&=\sum_{r=0}^3
\langle k_{\alpha,r},F(\mathsf B_\theta)k_{\beta,r}\rangle+o(1).
\end{aligned}
}
\tag{20}
$$

This holds for fixed $F\in C_0$ at every stated $\theta$, and for fixed $F\in C_b$ at any scale where the raw row is tight. In particular (3) supplies the latter conclusion at $\theta=1/4$. For $F\ge0$, every diagonal summand is nonnegative. There is no assertion that an individual occupation summand is spin-isotropic.

## The common real scaled spectral measure

The full physical superalgebra gives an additional identity for the total measure, including the native Dirichlet case:

$$
\boxed{
\operatorname{Re}\langle k_\alpha,F(\mathsf B_\theta)k_\beta\rangle
=\delta_{\alpha\beta}
\langle k_1,F(\mathsf B_\theta)k_1\rangle+o(1).
}
\tag{21}
$$

Here $F$ is real, with the same $C_0$ or tight-scale $C_b$ scope as in (20). Imaginary antisymmetric pairings are retained.

For the global realization, use $k_\alpha=S_\alpha d_h+o(1)$ and the accepted global charge functional calculus. For every real vector $c$, $S(c)^2=|c|^2\mathsf A$, and $S(c)$ strongly commutes with the global Hamiltonian. Hence the quadratic pairing with $F(\mathsf B_\theta)$ is $|c|^2$ times the pairing for $S_1d_h$. Real polarization proves (21). Only the form domain of the actual $d_h$ is needed.

For clarity, the use of that global identity in the native Dirichlet case is justified by a local resolvent comparison, not by assuming a self-adjoint Dirichlet supercharge. Let $R_D=(1+\mathsf B_{\theta,D})^{-1}$ and $R_G=(1+\mathsf B_{\theta,G})^{-1}$. For an $L^2$ source $f$ in the fixed compact actual support, choose a real interior cutoff $\chi_2=1$ near that support. The scalar charge product rule gives

$$
|q_{\mathsf B_\theta}(\chi_2v,z)
-q_{\mathsf B_\theta}(v,\chi_2z)|
\le C h^{1/4+\theta/2}
\|v\|_{\mathcal H_\theta}\|z\|_{\mathcal H_\theta}.
\tag{22}
$$

Both realizations use the same form on compact interior vectors. Apply their weak resolvent equations first to $(1-\chi_2)R_Df$ and then to $\chi_2R_Df-R_Gf$. Since $(1-\chi_2)f=0$, (22) gives, with the Dirichlet vector extended by zero,

$$
\|(R_Df)^{\rm ext}-R_Gf\|_{\mathcal H_{\theta,G}}
\le Ch^{1/4+\theta/2}\|f\|.
\tag{23}
$$

The same cutoff estimate keeps each fixed resolvent power of an actual source inside the compact region up to that error. A finite telescoping argument therefore extends (23) to polynomials in the resolvent. Uniform approximation gives convergence for $F\in C_0$; norm tightness gives the extension to $C_b$ on the actual row. Apply this comparison to the bounded, compact sources $k_\alpha$ and $S_\alpha d_h$ and then use the global identity. This proves (21) in the original native realization. No global mass-window condition is assigned to the zero extension of the Dirichlet packet.

Consequently the positive measures

$$
\sigma_{h,\alpha,r}(E)
=\|\mathbf1_E(h^{1/4}\mathsf A)k_{\alpha,r}\|^2
\tag{24}
$$

are tight, and their sum over $r=0,1,2,3$ is asymptotically the same total measure for every real unit charge polarization. The occupation projections are also bounded on $\mathcal H_{\mathsf A}'$, so each $k_{\alpha,r}$ escapes every fixed finite $\mathsf A$ band by (2). At the older $\sqrt h\,\mathsf A$ scale, (3) forces every weak limit to be supported at zero. This last statement follows from the new upper scale, not from occupation positivity. At $h^{1/4}\mathsf A$, neither an atom at zero nor a positive scaled-energy component is excluded.

## A common actual radial profile

Let $\widehat k_\alpha=\mathcal Uk_\alpha$ in log-radial coordinates $r=\log x$, put $\rho=e^{3r}$ and $q_Y=f/\eta$. The exact relation between the two annihilators is

$$
\nu_d^{-1}\mathcal N
=\frac{\mathscr D+B/\nu_d}{\sqrt h},\qquad
A_q=h\partial_r+q_Y+\eta\rho,
\qquad
\|A_q\widehat k_\alpha\|=o(\sqrt h).
\tag{25}
$$

The two separate radial graph terms are in $L^2$ by (2). No bound for $q_{\mathsf A}[k_\alpha]$ is assumed here.

For explicit fixed buffers, set $c_-=\eta_-x_-^3$, $c_+=\eta_+x_+^3$, choose $0<\gamma<c_-/4$, and let
$I=[-c_+-\gamma,-c_-+\gamma]$.
Choose a smooth clamp $p=p(q_Y)$ equal to $q_Y$ on $I$ and taking values in a fixed compact negative interval $[-M,-m]$. The sharp angular projection $E_{\rm bad}=\mathbf1_{\mathbb R\setminus I}(q_Y)$ is used only in the radial graph: it commutes with $A_q$ because $q_Y$ is independent of $r$ and $\eta$ is scalar. On its range and the actual support, $|q_Y+\eta\rho|\ge\gamma$. Radial integration by parts gives

$$
\|A_qE_{\rm bad}\widehat k_\alpha\|^2
\ge(\gamma^2-3hc_+)\|E_{\rm bad}\widehat k_\alpha\|^2.
$$

Therefore

$$
\|E_{\rm bad}\widehat k_\alpha\|=o(\sqrt h),\qquad
\|A_p\widehat k_\alpha\|=o(\sqrt h),\qquad
A_p=h\partial_r+p+\eta\rho.
\tag{26}
$$

The stronger bad-mass scale in (26) uses the strong annihilator residual. A bounded constraint graph alone would give only $O(\sqrt h)$.

For a negative spectral value $\lambda$ of $p$, the normalized kernel is

$$
g_{\lambda,\eta}(r)
=\left(\frac{3b^a}{\Gamma(a)}\right)^{1/2}
\rho^{a/2}e^{-b\rho/2},\qquad
a=-\frac{2\lambda}{3h},\quad b=\frac{2\eta}{3h}.
\tag{27}
$$

Functional calculus defines the physical isometry $T\xi=g_{p,\eta}\xi$ and orthogonal projection $P=TT^*$ onto $\ker A_p$. These definitions choose no Yukawa eigenvectors. The exact factorization is

$$
A_pA_p^*=A_{p+3h}^*A_{p+3h}-6hp-9h^2\ge3mh.
\tag{28}
$$

It follows that the same profile operator works for the whole raw row:

$$
\boxed{
\widehat k_\alpha=T\xi_\alpha+r_\alpha,
\qquad \xi_\alpha=T^*\widehat k_\alpha,
\qquad \|r_\alpha\|=o(1).
}
\tag{29}
$$

All estimates hold uniformly for fixed unit complex combinations of the sixteen labels. They are not restricted to real polarization.

The Gamma moments are $T^*\rho T=-p/\eta$ and
$T^*\rho^2T=p^2/\eta^2-3hp/(2\eta^2)$.
Together with the compact input support they give $\|\rho r_\alpha\|=O(1)$. Applying the radial identity to $r_\alpha$ yields

$$
\begin{aligned}
\|h\partial_r r_\alpha\|^2+\|(p+\eta\rho)r_\alpha\|^2
&=\|A_pr_\alpha\|^2+3h\langle r_\alpha,\eta\rho r_\alpha\rangle
=o(h).
\end{aligned}
\tag{30}
$$

Because $P$ commutes with $E_{\rm bad}$, (26) allows $p$ to be replaced by $q_Y$ in (30). Thus the comparison is also small in the normalized radial graph. A fixed radial cutoff $\chi_{\rm out}=1$ near the actual input, with compact support inside the native annulus, gives an actual physical $L^2$ profile
$v_\alpha^{\rm prof}=\mathcal U^{-1}\chi_{\rm out}T\xi_\alpha$.
The identity $\widehat k_\alpha-\chi_{\rm out}T\xi_\alpha=\chi_{\rm out}r_\alpha$ and (30) prove the same comparisons after this cutoff. No angular form regularity is assigned to $v_\alpha^{\rm prof}$.

For every possibly $h$-dependent bounded physical spectral observable with $\|F_h\|_\infty\le1$, one consequently has

$$
\langle k_\alpha,F_h(\mathsf A)k_\beta\rangle
-\langle v_\alpha^{\rm prof},F_h(\mathsf A)v_\beta^{\rm prof}\rangle
=o(1).
\tag{31}
$$

In particular the profiles retain the improved spectral scale (3). This uses norm closeness and does not commute the radial projection through the Hamiltonian.

The same construction applies separately to $k_{\alpha,r}$. The occupation projections and $\zeta$ are angular, and the accepted one-particle commutator gives $[q_Y,\Pi_r]=O(h)$ on the good-CAR patch. Hence $A_q(\Pi_r\zeta\widehat k_\alpha)=o(\sqrt h)$. Thus each of the four surviving occupation measures also has an actual representative in the common radial profile.

## Radial second moment

Write $F_{\rm rad}=B/\nu_d=q_Y+\eta\rho$ in the log-radial representation. Equation (25) and the separate graph bounds make $\mathscr Dk_\alpha=-F_{\rm rad}k_\alpha+o(\sqrt h)$. The two squared norms therefore differ by $o(h)$. Their sum is fixed by the radial factorization, while $\operatorname{Re}\langle k_\alpha,F_{\rm rad}k_\alpha\rangle=o(\sqrt h)$ because $\mathscr D$ is skew-adjoint on this compact graph. Consequently

$$
\boxed{
\frac{\|\mathscr Dk_\alpha\|^2}{h}
=\frac{\|F_{\rm rad}k_\alpha\|^2}{h}
=-\frac32\langle k_\alpha,q_Yk_\alpha\rangle+o(1).
}
\tag{32}
$$

Here angular multiplication on physical vectors means its unitary pullback. The identity holds with every fixed bounded scalar angular weight and, by complex polarization, for the full response matrix. No angular derivative of the weight is used. It also holds for each occupation component. These are radial concentration identities; they do not bound the unresolved angular Hamiltonian energy.

## Orthogonality to the actual finite descendant family

The form-dual escape in (2) is stronger than weak convergence against a single fixed test vector. Every fixed finite product of the accepted canonical creation multipliers is uniformly bounded on the native form space. For an ordered subset $I\subset\{1,\ldots,16\}$, put

$$
v_I=\beta_{i_1}^*\cdots\beta_{i_r}^*t_0.
$$

These are actual physical descendants of the same packet and satisfy

$$
\|v_I\|_{\mathcal H_{\mathsf A}}\le C_I,\qquad
\langle v_I,v_J\rangle=\delta_{IJ}\|t_0\|^2,
\qquad
\langle k_\alpha,v_I\rangle\longrightarrow0.
\tag{33}
$$

The middle identity is the pointwise CAR vacuum identity integrated over configuration space. The last is the native dual pairing. It holds also for each $k_{\alpha,r}$, since the localized occupation multipliers are uniformly bounded on both the native form space and its dual. For any uniformly bounded physical spectral observable $F_h(\mathsf A)$, it remains true with $k_\alpha$ replaced by $F_h(\mathsf A)k_\alpha$, because that functional calculus is bounded on the native dual space.

There is a useful conditional projection formulation. If $\liminf\|k_\alpha\|>0$ along a subsequence, the bounded map $K_\alpha^\perp:\mathcal H_{\mathsf A}\to L^2$, together with $q_{\mathsf A}[t]=o(1)$, forces $\|t_0\|$ to have a positive lower bound there. Normalize the vectors $v_I$ in (33). They then form an orthonormal family with uniformly bounded native form norms. For

$$
\mathcal V_h=\operatorname{span}\{v_I:|I|\le3\},
\qquad \dim\mathcal V_h\le1+16+120+560=697,
$$

equation (33) gives

$$
\boxed{\|\operatorname{proj}_{\mathcal V_h}k_\alpha\|\to0}
\tag{34}
$$

along that surviving-defect subsequence. The conditional normalization is explicit; no original observation lower bound has been assumed. The pointwise occupation space in (9) remains much larger than this global finite-dimensional space. Arbitrary angular and unrestricted fermion amplitudes can remain orthogonal to all of the $v_I$.

## What an occupation gap would need

There is an actual low-frequency descendant that prevents interpreting occupation algebra alone as a large energy cost. Since $e_\alpha$ lies in the real span of the sixteen annihilation and creation modes, $R_\alpha t_0=xe_\alpha t_0$ has exactly one active occupation. The accepted physical identity is

$$
q_{\mathsf A}[R_\alpha t_0]
=\|xS_\alpha t_0\|^2+6\langle t_0,C_\alpha t_0\rangle,
\qquad C_\alpha=iR_\alpha P_\alpha.
$$

The exact vacuum relation gives $P_\alpha t_0=-i\nu_oe_\alpha t_0$, so $C_\alpha t_0=x\nu_ot_0$. Thus

$$
\boxed{
q_{\mathsf A}[R_\alpha t_0]
=6\langle t_0,x\nu_ot_0\rangle+o(1),
\qquad \|R_\alpha t_0\|^2=\|xt_0\|^2.
}
\tag{35}
$$

If the original observation does not disappear, this is a nonzero one-occupation descendant with bounded scaled Hamiltonian energy. Its construction retains the moving frame and complete Gauss condition. Since nonvanishing of that observation is not established, (35) is not a constructed counterexample to a new uniform gap theorem. Rather, a bound charging every nonvacuum vector an energy of order $h^{-1/2}$ in $\mathsf A$ would itself force this original observation to disappear. Such a bound would be a new dynamical theorem of comparable strength to the unresolved observation problem; it is not furnished by the finite CAR algebra.

For the actual raw row, (33) already gives orthogonality to these bounded-energy descendants. That orthogonality and the occupation cutoff do not produce a positive energy gap on the remaining angular amplitudes.

## Remaining issue

The actual high-energy defect is now confined to four occupation levels, represented by the common radial kernel, and orthogonal to the finite family generated from the original vacuum packet. Its occupation measures decouple under the physical scaled spectral calculus. The same-batch source bound restricts its possible energies to a tighter scale and collapses the older $\sqrt h\,\mathsf A$ limit to zero.

None of these facts supplies a coercive estimate for the remaining angular amplitudes in occupation $0,1,2,3$. The improved scale still allows a nonzero norm-small form defect above every fixed $\mathsf A$ band. No raw mass, radial leakage, or original finite-mass positive point spectrum is proved to vanish here.

## Provenance

The new derivations are the actual occupation cutoff (5)--(11), occupation-resolved scaled calculus (14)--(20), native real spectral Gram (21)--(24), common actual radial profile and moment (25)--(32), and the actual descendant orthogonality and gap boundary (33)--(35). Two existing helpers developed the occupation and radial calculations, respectively, and then froze. The independent same-batch physical source improvement is used through (3) and the linked new note. No external source, search snippet, download, numerical research calculation, other research unit, linked partner derivation, additional helper, old-note edit, index edit, git action or forum action was used. Accepted earlier proofs were not independently re-audited.

## Sixty-fifth-batch continuation

The sixty-fifth-batch continuation concentrates the actual raw defect in selected occupation zero and makes the mean angular response a quantitative detector of total excess. The inactive vacuum amplitude and its full connection remain unresolved. See the [new derivation](core-negative-angular-amplitude.md).
