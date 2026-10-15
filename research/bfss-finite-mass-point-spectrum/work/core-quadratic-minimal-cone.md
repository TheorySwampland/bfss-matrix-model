# A gap near the minimum quadratic radius

## Result

The low-quadratic-radius target has a forbidden part of its own. For every fixed compact bulk radius, a sufficiently narrow cone around the geometric minimum $\rho=N^{-1/2}$ has an order-one native physical gap. The proof adds an angular uncertainty estimate to the accepted full charge barrier. It applies to every Clifford state, every Spin(9) type and both parities, without a commuting-matrix approximation or a Casimir restriction.

The same gap gives exponentially small observation of this cone on the whole original low spectral window, including continuous spectrum. A genuine scalar multiplier can remove it with exponentially small norm and form error. Thus a compact low-energy packet cannot remain arbitrarily close to the minimum quadratic operator radius. This excludes only a fixed narrow part of the balanced region; it does not bound the remaining low-domain count or solve the exact point-spectrum question.

The same matrix differential identity gives a second actual conclusion on a fixed balanced cap $\rho\le M/\sqrt N$: every compact physical vector with bounded full form has a positive mean of $N\operatorname{Tr}(Q-I/N)^2$. On an annulus, a smooth positive observation of this variance costs only $Ch^2$, below the mass scale. This statement uses the full form bound, and is not inferred from an operator-norm deviation alone.

These are sixty-fourth-batch direct derivations, pending independent review. The accepted [balanced charge barrier](core-balanced-barrier.md) supplies its physical charge identity and full Yukawa norm bound. Its unchanged proof is not audited again. The new input is the actual angular estimate below and its use in the native and original spectral domains.

## Normalization and domain

Write

$$
d=N^2-1,\qquad D=9d,\qquad h=d^{-1},\qquad
a_N=\sqrt d\,N^{-1/6},\qquad c_N=(dN^{1/3})^{-1},
\qquad m_N=c_N/N.
\tag{1}
$$

Use $y=X/a_N$ and the ordinary physical Hamiltonian $L_N=c_NH_N$ after this unitary dilation. Its kinetic form is $h^2\|\nabla_yu\|^2/2$. This is half the doubled normalization in the balanced-barrier note. There is no additional rescaling of the original model; the change of variables is recorded for estimates only.

For $x=|y|>0$, let $\omega_i=y_i/x$ and put

$$
Q(\omega)=\sum_{i=1}^9\omega_i^2,\qquad
\rho^2=\|Q\|_{\rm op},\qquad
\beta_N=N\rho^2-1,\qquad
\Omega_N(R,\eta)=\{0<x<R,\ \beta_N<\eta\}.
\tag{2}
$$

Since $Q\ge0$ and $\operatorname{Tr}Q=1$, one has $\beta_N\ge0$. Every matrix is traceless Hermitian, with the prescribed Hilbert–Schmidt normalization. The native realization $L_N^D(\Omega_N(R,\eta))$ is the closure of the full physical compact form core in this invariant open set. It retains the ordinary Gauss condition and the entire Clifford module. Its possibly nonsmooth angular boundary causes no choice of an additional realization: the form closure specifies the domain.

Define, for $N\ge3$ and $0<\eta<(N^2-4)/(9N^2-7)$,

$$
\begin{aligned}
C_N(\eta)&=N^2-4-(9N^2-7)\eta,\\
B_N(\eta)&=\frac{(9d-2)^2}{8d^2}
+\frac{C_N(\eta)^2}{8\eta d^2},\\
g_N(R,\eta)&=
\left(\frac{\sqrt{B_N(\eta)}}R
-\frac{2\sqrt2R^2}{\sqrt{B_N(\eta)}}\right)_+^2.
\end{aligned}
\tag{3}
$$

The new native bound is

$$
\boxed{L_N^D(\Omega_N(R,\eta))\ge g_N(R,\eta)I.}
\tag{4}
$$

It is a full form inequality, rather than an estimate for one selected spectral image. The bound remains valid when the domain is intersected with another invariant native open set, by zero extension of its compact form core.

## A harmonic matrix-valued quadratic constraint

Let $t^a$, $1\le a\le d$, be the traceless Hermitian basis with $\operatorname{Tr}(t^at^b)=\delta_{ab}$. The completeness identities are

$$
\sum_a t^aMt^a=\operatorname{Tr}(M)I-N^{-1}M,
\qquad \sum_a(t^a)^2=(d/N)I.
\tag{5}
$$

On the entire Cartesian space set

$$
\mathcal Q(y)=\sum_i y_i^2-\frac{x^2}{N}I,
\qquad f(y)=\operatorname{Tr}\mathcal Q(y)^2.
\tag{6}
$$

The matrix-valued quadratic polynomial $\mathcal Q$ is harmonic. Indeed its Laplacian is $2\sum_{i,a}[(t^a)^2-I/N]=0$. For one traceless Hermitian matrix $Y$, (5) gives

$$
\begin{aligned}
\sum_a\|\{Y,t^a\}^{\circ}\|_{\rm HS}^2
&=\sum_a\operatorname{Tr}\{Y,t^a\}^2
-\frac4N\sum_a(\operatorname{Tr}Yt^a)^2\\
&=\frac{2(N^2-4)}N\operatorname{Tr}Y^2.
\end{aligned}
\tag{7}
$$

Here the circle is the traceless projection. The first sum before subtracting its trace part is $2(N^2-2)\operatorname{Tr}Y^2/N$. Summing (7) over the nine matrices, and using $\Delta\mathcal Q=0$, yields the exact identity

$$
\Delta_y f=\frac{4(N^2-4)}N x^2.
\tag{8}
$$

Let $F=f|_{S^{D-1}}=\operatorname{Tr}(Q-I/N)^2$. Since $f$ is homogeneous of degree four, its spherical Laplacian is

$$
\boxed{
\Delta_S F=\frac{4(N^2-4)}N-4(9d+2)F.
}
\tag{9}
$$

No diagonalization or eigenvector derivative occurs here.

## Angular uncertainty on the actual cone

On $\Gamma_N(\eta)=\{\omega\in S^{D-1}:\beta_N<\eta\}$,

$$
0\le F=\operatorname{Tr}Q^2-\frac1N
\le\rho^2-\frac1N<\frac\eta N.
\tag{10}
$$

The Cartesian gradient of $f$ in the $i$th matrix is $4\operatorname{sym}(\mathcal Qy_i)^\circ$. The traceless projection and symmetrization are contractions in Hilbert–Schmidt norm. Consequently, on the sphere,

$$
|\nabla_y f|^2
\le16\sum_i\|\mathcal Q\omega_i\|_{
\rm HS}^2
=16\operatorname{Tr}(\mathcal Q^2Q)
\le16\rho^2F.
\tag{11}
$$

Euler's identity subtracts the exact squared radial derivative $16F^2$. Thus, when $0<\eta\le1$,

$$
\boxed{
|\nabla_SF|^2\le16F(\rho^2-F)
\le\frac{16\eta}{N^2},\qquad
\Delta_SF\ge\frac{4C_N(\eta)}N.
}
\tag{12}
$$

For the last gradient bound, the function $z((1+\eta)/N-z)$ is increasing for $0\le z\le\eta/N$ when $\eta\le1$, and its endpoint value is $\eta/N^2$. Keeping the radial subtraction is useful: replacing it by zero would insert the unnecessary factor $1+\eta$.

Take a compactly supported smooth Clifford-valued function $v$ on $\Gamma_N(\eta)$. Integration by parts on the ordinary sphere, followed by Cauchy–Schwarz, gives

$$
\frac{4C_N(\eta)}N\|v\|^2
\le\int (\Delta_SF)|v|^2
=-2\operatorname{Re}\int\langle v,\nabla_SF\cdot\nabla_Sv\rangle
\le\frac{8\sqrt\eta}N\|v\|\|\nabla_Sv\|.
\tag{13}
$$

Therefore the full angular Dirichlet form obeys

$$
\boxed{
\|\nabla_Sv\|^2\ge
\frac{C_N(\eta)^2}{4\eta}\|v\|^2.
}
\tag{14}
$$

This holds componentwise on the complete fermion module and then by closure. Restricting to physical equivariant functions preserves it. No quotient-coordinate measure or omitted gauge connection is used. At $N=2$ the traceless quadratic map in (6) is identically zero; the stated positive-$C_N$ range correctly excludes that case.

## Full physical native gap

For a physical compact-core vector in $\Omega_N(R,\eta)$, use polar coordinates before imposing Gauss. The ordinary radial Hardy inequality and (14) give

$$
\begin{aligned}
\frac{h^2}{2}\|\nabla_yu\|^2
&\ge\frac{h^2}{2}
\left[\frac{(D-2)^2}{4}
+\frac{C_N(\eta)^2}{4\eta}\right]
\|x^{-1}u\|^2\\
&\ge\frac{B_N(\eta)}{R^2}\|u\|^2.
\end{aligned}
\tag{15}
$$

The first line also records the stronger inverse-radius form. For a unit physical vector, decompose one canonical charge into its free and potential parts exactly as in the balanced-barrier calculation. Denote their squared norms by $T$ and $V$, and their interference by $Y$. In normalization (1),

$$
q_{L_N}[u]=T+V+Y,\qquad
T=\frac{h^2}{2}\|\nabla_yu\|^2,\qquad V\ge0,
\qquad Y\ge-2\sqrt{TV},\quad Y\ge-4\sqrt2R.
\tag{16}
$$

The last bound is the full Yukawa norm bound after the exact natural dilation. Minimizing over $V\ge0$ while retaining both bounds on this same interference gives

$$
T+V-\min\{2\sqrt{TV},A\}
\ge\left(\sqrt T-\frac{A}{2\sqrt T}\right)_+^2,
\qquad A=4\sqrt2R.
\tag{17}
$$

Its right side is nondecreasing in $T$. Combining (15) and (17) proves (4) on the physical core and hence on its closed native form. In particular a positive gap follows whenever $R^3<B_N(\eta)/(2\sqrt2)$.

At fixed $0<\eta<1/9$,

$$
\boxed{
B_N(\eta)\longrightarrow B_\infty(\eta)
=\frac{81}{8}+\frac{(1-9\eta)^2}{8\eta},\qquad
R^3<\frac{81+(1-9\eta)^2/\eta}{16\sqrt2}
\ \Longrightarrow\ \inf_{N\ge N_0}g_N(R,\eta)>0.
}
\tag{18}
$$

Every fixed $R$ admits such a positive $\eta$. At $\eta\uparrow1/9$ the added angular bound tends to zero, recovering the accepted balanced radial threshold. As $\eta\downarrow0$ the new excluded radius increases. The statement concerns increasingly narrow quadratic cones, not an enlarged unconditional radial core. It does not justify choosing $R$ or $\eta^{-1}$ to grow with rank in any of the later estimates.

## Observation of the original spectral window

Let $L_N^{\mathcal D}$ be the actual global Hamiltonian or any full physical native Dirichlet realization, and write $P_N=\mathbf1_{[0,E_0]}(L_N^{\mathcal D})$. Zero extension of form vectors from a native domain is permitted; zero extension of $P_N$ is not asserted to be globally spectral.

Fix $R_0<R_1$, $0<\eta_0<\eta_1<1/9$, and suppose (18) holds strictly with $R_1,\eta_1$. Choose $E_0>0$ below half the resulting uniform cone gap and below a fixed smaller radial-core gap. Then

$$
\boxed{
\left\|\mathbf1_{\{x\le R_0,\ \beta_N\le\eta_0\}}P_N\right\|
\le C\exp\left(-c\frac d{\sqrt N}\right).
}
\tag{19}
$$

The constants depend on the fixed margins and $E_0$, not on rank. Since $d/\sqrt N\asymp N^{3/2}$, the angular part has a different exponent from the purely radial core estimate. Every fixed original mass window is contained in this fixed low window for large $N$.

Here is the complete scalar localization argument. Choose a fixed small $r_0>0$ in the accepted radial forbidden core. The observation in $x\le r_0$ is $Ce^{-cd}$ by the radial version of the same argument. For $r_0\le x\le R_0$, choose $J$ nested real invariant Lipschitz cutoffs $f_j$, $1\le j\le J$, supported in $r_0/2<x<R_1$, $\beta_N<\eta_1$, with $f_J=1$ on the desired inner region and

$$
|\nabla f_j|\le CJ\sqrt N\,f_{j-1},\qquad f_0=1.
\tag{20}
$$

These are products of radial profiles and profiles of $\beta_N$. The singular-value Lipschitz bound $|\nabla\rho|\le x^{-1}$ gives $|\nabla\beta_N|\le2N\rho/x\le C\sqrt N$ on their transition region. All radial transitions stay away from zero. Each cutoff has strict support margin in the larger cone, so its output belongs to that actual Dirichlet form by compact-core approximation. The argument needs no smoothness of the largest eigenvalue or of the entire cone boundary.

Scalar IMS for the original realization gives, with $M_j=\|f_jP_N\|$ and the uniform cone gap $g$,

$$
gM_j^2\le E_0M_j^2+Ch^2NJ^2M_{j-1}^2.
\tag{21}
$$

In detail, $P_N$ commutes with its own Hamiltonian, and the spectral term is bounded by $E_0\|P_Nf_j^2P_N\|\|u\|^2=E_0M_j^2\|u\|^2$. This is a whole-map operator-norm bound; it does not claim an individual energy term $E_0\|f_ju\|^2$ for arbitrary superpositions. Taking the supremum in the gap estimate gives (21).

Choose

$$
J=\left\lfloor\frac{c_0}{h\sqrt N}\right\rfloor,
\qquad \frac{Ch\sqrt N J}{\sqrt{g-E_0}}\le\frac12.
\tag{22}
$$

Then $M_J\le2^{-J}$. Combining with the smaller radial core proves (19). For a native ambient domain, multiplication preserves its zero trace, and zero extension places the output in the comparison cone form. All spectral steps still use $L_N^{\mathcal D}$ itself. No boundary extension of a global spectral theorem is being made.

## A scalar removal in norm and form

For a native domain contained in $B_R$, select fixed $\eta_0<\eta_1<\eta_2<1/9$ and $R_+>R$ satisfying (18) at $R_+,\eta_2$. Let $\theta$ be a smooth nondecreasing profile, zero below $\eta_0$ and one above $\eta_1$. Let $\chi_{\rm in}$ be a smooth radial profile, zero for $x\le r_0$ and one for $x\ge2r_0$, where the latter radius lies strictly inside a radial forbidden core. Set

$$
G_N(y)=\chi_{\rm in}(x)\theta(\beta_N(y)),\qquad 0\le G_N\le1.
\tag{23}
$$

The multiplier is zero near the origin, so its angular definition causes no singularity there. It is real, gauge invariant, Spin(9) invariant and commutes with every constant color-Casimir filter. Its nonzero support has $x>r_0$ and $N\rho^2>1+\eta_0$, while multiplication preserves any pre-existing scalar support.

For $P_N$ in a sufficiently small fixed window as above, (19) and the inner radial estimate give

$$
\boxed{
\|(1-G_N)P_N\|
+\|(L_N^{\mathcal D})^{1/2}(1-G_N)P_N\|
\le Ce^{-cd/\sqrt N}.
}
\tag{24}
$$

To verify the form statement, use scalar IMS on $b_N=1-G_N$. Its derivative is supported either in the fixed inner radial core, or in $x\ge r_0$, $\beta_N\le\eta_1$, with $|\nabla b_N|\le C\sqrt N$. Both regions have exponentially small original observation by larger-margin versions of (19). Thus

$$
\sup_{\|u\|=1}\ q_{L_N^{\mathcal D}}[b_NP_Nu]
\le E_0\|b_NP_N\|^2
+Ch^2N e^{-cd/\sqrt N}.
\tag{25}
$$

After changing the fixed constants in the exponent, this proves (24). The calculation uses the complete physical form, including the Yukawa term. In particular $G_NP_N$ is exponentially close in the actual form graph, even though a generic scalar localization estimate for this angular profile would cost $h^2N$, larger than the original mass scale.

The same construction may be applied fiberwise with genuine finite kernel and free-center spectators. If $P$ is a product spectral projection below a fixed total energy, positivity of the other factors puts its bulk energy below that cutoff, so (24) is uniform on the entire product range. For fixed bounded rank loss, first make the exact natural-rank dilation recorded in the [bulk-radius theorem](core-bulk-radius-descent.md); the result then applies with the bulk rank in place of $N$. This does not require a pushed-forward density to commute with the bulk Hamiltonian.

## Actual variance observation

There is a useful form version of the same angular identity. Suppose $M>1$, $R>0$ and $E\ge0$ are fixed, and a nonzero physical form vector $u$ satisfies

$$
\operatorname{supp}u\subset\{x<R,\ \rho^2\le M^2/N\},\qquad
q_{L_N}[u]\le E\|u\|^2,\qquad
Z_N(\omega)=NF(\omega),\quad
z=\frac{\langle u,Z_Nu\rangle}{\|u\|^2}.
\tag{26}
$$

Here $0\le Z_N\le M^2-1$ on the actual support. The complete physical form and the same Yukawa bound give $h^2\|\nabla u\|^2/2\le(E+4\sqrt2R)\|u\|^2$. Therefore $\|\nabla_Su\|\le R\sqrt{2(E+4\sqrt2R)}\|u\|/h$. Integrating (9) against $|u|^2$ over radius and angle, and using $|\nabla_SF|^2\le16\rho^2F$, gives

$$
\boxed{
\alpha_N-b_Nz\le C_{M,R,E}\sqrt z,\qquad
\alpha_N=\frac{N^2-4}{d},\quad b_N=9+2h,\quad
C_{M,R,E}=2\sqrt2MR\sqrt{E+4\sqrt2R}.
}
\tag{27}
$$

For example, before dividing by $d\|u\|^2/N$, the left side of this integration-by-parts estimate is $(N^2-4)\|u\|^2/N-(9d+2)\langle u,Fu\rangle$, and the right side is at most $2M\langle u,Fu\rangle^{1/2}\|\nabla_Su\|/\sqrt N$. This also fixes the rank factors in (27).

Solving the quadratic inequality in $\sqrt z$ proves

$$
\boxed{
z\ge
\left(\frac{2\alpha_N}
{C_{M,R,E}+\sqrt{C_{M,R,E}^2+4b_N\alpha_N}}\right)^2
\ge z_*:=
\left(C_{M,R,E}+\sqrt{C_{M,R,E}^2+20}\right)^{-2}>0
\quad(N\ge3).
}
\tag{28}
$$

The last, deliberately weaker bound uses $\alpha_N\ge1/2$ and $b_N\le10$. If $M^2-1<z_*$, the premises cannot hold for a nonzero vector. Otherwise the expectation bound and the support upper bound imply

$$
\left\|\mathbf1_{\{Z_N\ge z_*/2\}}u\right\|^2
\ge\frac{z_*}{2(M^2-1)}\|u\|^2.
\tag{29}
$$

This is an actual positive observation, not a pointwise assertion about every configuration in the support.

Now assume the support also has $x\ge r_0>0$. Choose a smooth angle $\vartheta(z)$ which is zero for $z\le z_*/4$ and $\pi/2$ for $z\ge z_*/2$, and set $g=\sin\vartheta(Z_N)$, $\widehat g=\cos\vartheta(Z_N)$. The exact complementary partition and its derivative cost are

$$
g^2+\widehat g^2=1,\qquad
|\nabla_yZ_N|^2\le\frac{16M^2(M^2-1)}{r_0^2},\qquad
\sum_{f=g,\widehat g}|\nabla_y f|^2\le C_{M,R,E,r_0}.
\tag{30}
$$

A harmless radial extension of the multipliers below the support makes them regular at the origin. The physical scalar IMS identity and nonnegativity of both actual output forms yield

$$
\boxed{
\|gu\|^2\ge\frac{z_*}{2(M^2-1)}\|u\|^2,\qquad
q_{L_N}[gu]\le q_{L_N}[u]+Ch^2\|u\|^2.
}
\tag{31}
$$

In particular a mass-order input remains mass order under this nontrivial variance observation, since $h^2/m_N\to0$. The multiplier preserves the balanced cap and any existing scalar support, and commutes with constant fermion Casimir filters.

Equations (27)–(31) also hold for a summed family, interpreting $\|u\|^2$ and the form as their total values and taking the same fixed support parameters. Cauchy–Schwarz is applied after summing the labels; no individual fiber Rayleigh quotient is assumed. If an actual row has Gram at least $\gamma I$, total form at most $E_1m_N I$ and these support bounds, choose the fixed $E$ in (26), for example $E=1$, after taking $N$ large enough that $E_1m_N/\gamma\le E$. Its observed row then has Gram at least $\gamma z_*/[2(M^2-1)]$ and the total form budget in (31). Genuine kernel and free-center spectators are retained by the same argument.

## Capacity scope

For every fixed compact radius, the low-quadratic-radius capacity can now be observed, with exponentially small norm and form error, outside $N\rho^2\le1+\eta_0$ for a sufficiently small fixed $\eta_0>0$. The scalar multiplier (23) can be combined with the same-batch native Casimir observation because the two multipliers commute. The native spectral projection between observations need not commute with either one; that order must still be kept in an actual Gram or trace argument.

The excluded interval is near the geometric minimum $N\rho^2=1$. It does not eliminate the entire scale $\rho\asymp N^{-1/2}$, the intermediate interval up to $N^{-1/3}$, or the fixed-$a$ low-domain target in the preceding finite bulk descent. Nor does a lower bound on the largest eigenvalue of $Q$ alone imply a corresponding lower bound on $\operatorname{Tr}(Q-I/N)^2$: one exceptional eigenvalue can carry that operator-norm deviation. The separate positive variance observation (31) instead uses the full physical form and a fixed balanced cap. It does not establish observation of that cap from an arbitrary original packet.

The exact increasing-rank positive eigenvalue target, useful uniform native counts and global spatial capture remain open. The proof uses only the own-unit accepted physical barrier and new matrix differential identities above. No external research source, numerical spectral experiment, partner-local derivation or excluded source was used in this derivation.

## Sixty-fifth-batch continuation

The sixty-fifth-batch continuation enlarges the forbidden region using actual quadratic moments, improves its spectral suppression and gives direct form entry with a strict purity floor, without a balanced-cap capture premise. See the [new derivation](core-quadratic-purity-barrier.md).
