# Positive observation of the original mass packet

The actual quadratic-radius observation has a scalar complement on the original mass spectral window. A sharper eigenvalue derivative reduces its form cost to $h^2a^{-6}$. That complement still contains an intermediate region between a fixed balanced frequency and a fixed positive quadratic radius. A new color-Casimir multiplier positively observes this intermediate region, with a uniform Gram lower bound, a controlled color-active kinetic form, and a quantitative full-form budget. The latter budget is larger than the original mass order. These statements identify an actual remaining dynamical branch; they do not prove that the balanced or high-radius branch has positive probability.

Use the actual global physical Hamiltonian, or its native full Dirichlet realization, with

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\Pi=\mathbf1_{[0,\varepsilon]}(L),\qquad
0\le\varepsilon\le C_0h^{5/3}.
\tag{1}
$$

Fix a real scalar cutoff $0\le\chi\le1$ in a compact annulus $0<x_-\le x=|y|\le x_+$, with support strictly inside the domain in the Dirichlet case. Write

$$
\omega=y/x,\qquad R=\sum_{i=1}^9\omega_i^2,\qquad
\rho=\|R\|^{1/2},\qquad r=x\rho,
$$

$$
m^2=\sum_i\|\omega_i\|_{\rm op}^2,\qquad
A(\omega)=\sum_i\operatorname{ad}_{\omega_i}\otimes\gamma^i,
\qquad\mu=\|A(\omega)\|.
\tag{2}
$$

The matrices are traceless Hermitian and $\operatorname{Tr}R=1$. The self-adjoint complex Hilbert--Schmidt convention for $A$ is used below; it has the same frequency as the real compact Lie algebra convention. All statements retain the Gauss condition, all Spin(9) types, both parities, and the original spectral projection. No scalar or matrix observation is assumed to remain in that spectral window.

Accepted inputs are the [quadratic spectral frame and transverse cutoff](core-quadratic-block.md), the [frequency-weighted constraint](core-frequency-tail.md), the unnormalized [active kinetic estimate](core-balanced-kinetic.md), and the [color-Casimir fiber inequality](core-endpoint-kinetic.md#yukawa-expectation-forces-orbital-energy). The actual lower-potential observation is used in the form already recorded in [the balanced kinetic calculation](core-balanced-kinetic.md#orbital-cost-of-the-actual-observed-packet). The following are direct sixty-second-batch deductions from those inputs, pending independent review.

## Positive cover

Choose a fixed smooth angle $\theta$, equal to zero on $(-\infty,1]$ and to $\pi/2$ on $[2,\infty)$, and set

$$
H_a=\sin\theta(\rho/a),\qquad G_a=\cos\theta(\rho/a).
\tag{3}
$$

Let $\mathcal Z_a u=(B_tf_tH_a\chi u)_t$ be the actual quadratic spectral-frame observation defined below. For $0<a\le a_0\le1$ and $Na^2>1296$, the original scalar column

$$
\mathcal T_a u=(G_a\chi u,\mathcal Z_a u)
\tag{4}
$$

satisfies, for every $u\in\operatorname{Ran}\Pi$,

$$
\boxed{
\begin{aligned}
0\le\|\chi u\|^2-\|\mathcal T_a u\|^2
&\le C e^{-c\sqrt{Nd}}\|u\|^2,\\
q_L[G_a\chi u]+\int q_L[B_tf_tH_a\chi u]\,dt
&\le\left[\varepsilon\|\mathcal T_a\Pi\|^2
+Ch^2(1+a^{-6})+Ce^{-c\sqrt{Nd}}\right]\|u\|^2.
\end{aligned}}
\tag{5}
$$

In particular $a\gg h^{1/18}$ makes the additional scalar cost $o(h^{5/3})$. This is a genuine complementary observation of the original annular packet, with the original whole-packet spectral term.

There is also a matrix observation of the entire low-radius complement. Let $\rho_b^{\rm F}$ denote the fermion color generators and

$$
C_F=\sum_b(\rho_b^{\rm F})^2.
$$

Choose a smooth $0\le\zeta\le1$ with $\zeta=0$ on $(-\infty,1/2]$ and $\zeta=1$ on $[1,\infty)$. For a sufficiently small fixed $\kappa>0$, depending only on the annulus, define the actual matrix multiplier

$$
\boxed{\qquad E_\kappa(y)=\zeta\!\left(\frac{r(y)^2C_F}{\kappa N^2}\right).\qquad}
\tag{6}
$$

For any scalar $|g|\le1$ supported in $\rho\le2a$, with $c_0/s\le a\le a_0$, it obeys

$$
\boxed{
\|E_\kappa g\chi u\|^2
\ge c_\chi\|g\chi u\|^2
-C_\chi\left[h\sqrt{sa}+e^{-c\sqrt{Nd}}\right]\|u\|^2.
}
\tag{7}
$$

The constants are independent of $a,N,g$. No derivative bound on $g$ is needed for this Hilbert-space statement. The observed fiber has

$$
C_F>\frac{\kappa N^2}{2r^2}
\quad\text{on the support of }E_\kappa.
\tag{8}
$$

To display the remaining geometric branch, fix $M\ge1$, put $b=M/s$, and suppose $2b\le a$. Then

$$
\mathsf B_M=G_b,\qquad
\mathsf J_{M,a}=H_bG_a,\qquad H_a
\tag{9}
$$

have squared sum one. Their respective supports are

$$
\rho\le2M/s,\qquad M/s\le\rho\le2a,\qquad\rho\ge a.
\tag{10}
$$

Equations (5) and (7) give the new positive original-packet cover

$$
\boxed{
\begin{aligned}
\|\mathcal Z_a u\|^2+\|\mathsf B_M\chi u\|^2
+\|E_\kappa\mathsf J_{M,a}\chi u\|^2
\ge c_\chi\|\chi u\|^2
-C_\chi\left[h\sqrt{sa}+e^{-c\sqrt{Nd}}\right]\|u\|^2.
\end{aligned}}
\tag{11}
$$

This is an inequality between positive Grams on $\operatorname{Ran}\Pi$. It requires neither separate low-energy fibers nor an exact eigenstate. The first branch is the true quadratic-radius observation, the second has bounded $s\mu$, and the third is an actual, quantitatively high-Casimir intermediate observation. The latter is not yet excluded by the balanced negative-frequency or diffuse arguments.

## Exact radius relation

Extend $A$ from traceless color matrices to $\operatorname{End}(\mathbb C^N)$ by zero on the scalar color line. If $P_0$ projects onto traceless matrices, normalized spin partial trace gives

$$
0\le B:=\sum_i\operatorname{ad}_{\omega_i}^2
=\operatorname{tr}_{16}(A^2)\le\mu^2P_0.
\tag{12}
$$

Under Hilbert--Schmidt vectorization,

$$
B=R\otimes I+I\otimes R^{\mathsf T}
-2\sum_i\omega_i\otimes\omega_i^{\mathsf T}.
$$

Normalized partial trace over the second color factor is $R+I/N$, whereas the corresponding trace of $P_0=I-|\Omega\rangle\langle\Omega|$, with $\Omega=N^{-1/2}\sum_j e_j\otimes\overline e_j$, is $(1-N^{-2})I$. Thus

$$
\boxed{\qquad R+I/N\le(1-N^{-2})\mu^2I.\qquad}
\tag{13}
$$

For the reverse bound, the row of left multiplications by the nine $\omega_i$ has norm $\rho$, and the column of the nine gamma matrices has norm three. The same holds for right multiplication. Therefore

$$
\boxed{
\frac{\rho^2+1/N}{1-N^{-2}}\le\mu^2\le36\rho^2,
\qquad\rho\le m\le3\rho.
}
\tag{14}
$$

The last two inequalities use positivity of each $\omega_i^2$. They make a fixed bounded $s\rho$ exactly the same scale as bounded $s\mu$ or bounded $sm$, up to fixed constants. In particular the balanced branch of (10) has $s\mu\le12M$.

The same matrix inequality retains the minimal frequency and a small rigidity consequence. For $\eta=s^2\mu^2-2$,

$$
\mu^2\ge2/s^2,\qquad\eta\ge0,\qquad
R\le\frac{1+\eta}{N}I,
\qquad\operatorname{Tr}(R-I/N)^2\le\frac\eta N.
\tag{15}
$$

The last estimate follows from $\operatorname{Tr}R^2\le\|R\|\operatorname{Tr}R$. None of these pointwise geometric inequalities is an observation-probability estimate.

## Scalar frame cost

Define $T_\omega v=(\omega_iv)_i$, so $T_\omega^*T_\omega=R$. For a tuple variation $z$, $\|T_z\|\le|z|$. Each ordered $\sqrt{\lambda_j(R)}$ is therefore 1-Lipschitz by the singular-value variational principle. Normalizing $y$ to $\omega$ gives, almost everywhere on the annulus,

$$
|\nabla_y\rho|\le x^{-1},\qquad
|\nabla_y\lambda_j(R)|\le2\sqrt{\lambda_j(R)}/x.
\tag{16}
$$

This uses ordered eigenvalues and weak first derivatives, without selecting eigenvectors at crossings.

Keep the accepted threshold interval and gap size

$$
I_a=[a^2/1296,a^2/648],\qquad\delta_a=c_*a^4,
$$

$$
F_t=\xi_a(t)\eta_0\!\left(\frac{\operatorname{dist}(t,\operatorname{spec}R)}{\delta_a}\right),
\qquad S_a=\int F_t^2\,dt,\qquad f_t=F_tS_a^{-1/2},
\tag{17}
$$

where $\eta_0$ vanishes below one and equals one above two. The accepted trace-based gap count gives $ca^2\le S_a\le Ca^2$ and $\int f_t^2dt=1$ on the whole angular sphere.

Where the derivative of $\eta_0$ is nonzero, every minimizing eigenvalue for the spectral distance lies within $2\delta_a$ of $t$, hence is comparable to $a^2$. Equation (16) bounds the gradient of that distance by $Ca/x$ there. This holds also where several eigenvalues minimize, by the weak derivative rule for a finite minimum. Consequently

$$
D_F:=\int|\nabla_yF_t|^2dt\le\frac{Ca^4}{x^2\delta_a^2},
$$

$$
\int|\nabla_y f_t|^2dt
=\frac{D_F}{S_a}-\frac{|\nabla_yS_a|^2}{4S_a^2}
\le\frac{C}{x^2a^6}.
\tag{18}
$$

There is no sum of individual eigenvalue gradient bounds and no factor depending on $N$. This improves the scalar spectral-distance gate. It does not estimate derivatives of a selected color eigenspace frame.

On an active high channel $H_a\ne0$, the actual spectral projection

$$
P_t=\mathbf1_{(t,\infty)}(R),\qquad Q_t=1-P_t
$$

has $1\le\operatorname{rank}P_t\le1296a^{-2}<N$. Moreover

$$
\sum_i(Q_t\omega_iQ_t)^2\le Q_tRQ_t\le tQ_t,
$$

$$
\left\|\sum_i\operatorname{ad}_{Q_t\omega_iQ_t}\otimes\gamma^i\right\|
\le6\sqrt t\le\frac a{3\sqrt2}.
\tag{19}
$$

Scalar-center subtraction has no effect on this adjoint operator. The accepted potential-only transverse cutoff $B_t$ gives the actual output support

$$
\sum_i\|\omega_i-P_t\omega_iP_t-Q_t\omega_iQ_t\|_{\rm HS}^2
\le\frac C{s^2a^8},
\tag{20}
$$

and removes only exponentially small norm from $H_a\chi\Pi$. Its transition lies in the accepted exponentially small upper-potential event. The transition derivative is bounded by $Cs/x$ and therefore contributes only a polynomial times that exponential to the original scalar form budget.

Before inserting $B_t$, the column $(G_a\chi,(f_tH_a\chi)_t)$ has exact total squared derivative

$$
|\nabla\chi|^2+
\chi^2\bigl(|\nabla G_a|^2+|\nabla H_a|^2\bigr)
+\chi^2H_a^2\int|\nabla f_t|^2dt.
\tag{21}
$$

Equations (16) and (18) bound this by $C(1+a^{-6})$. Scalar IMS and the exponentially supported $B_t$ derivative prove (5).

For clarity, if $T$ denotes the full scalar output column, its exact spectral pairing is $\operatorname{Re}\langle Lu,T^*Tu\rangle$. Since $u\in\operatorname{Ran}\Pi$,

$$
\left|\operatorname{Re}\langle Lu,T^*Tu\rangle\right|
\le\varepsilon\|\Pi T^*T\Pi\|\|u\|^2
=\varepsilon\|T\Pi\|^2\|u\|^2.
\tag{22}
$$

One cannot replace this operator norm by a separate observed image norm without an additional argument. Equation (22) applies to the full continuous column and uses the original spectral window exactly.

When $\varepsilon\asymp h^{5/3}$ and $a\gg h^{1/18}$, nonnegativity of the same actual output Hamiltonian gives, for fixed $A>0$,

$$
\|\mathbf1_{(A\varepsilon,\infty)}(L)\mathcal T_a\Pi\|^2
\le A^{-1}\left(\|\mathcal T_a\Pi\|^2+o(1)\right).
\tag{23}
$$

Here the spectral projection acts separately on each actual output. Thus positive original annular observation yields positive capture by the complementary column at an enlarged original mass window. The accepted force-sharpened tube still requires $a\gg h^{1/32}$; neither its force hypothesis nor the hypotheses of a moving canonical normal form improve automatically from (18).

## Casimir Gram bound

Write the normalized Yukawa and scalar potential as

$$
\Phi=xf,\qquad U=x^4V,\qquad
\mathcal C=f+2x^3V,\qquad\Phi=x\mathcal C-2U.
\tag{24}
$$

On the fixed annulus, $\|\Phi\|\le M_\chi:=4\sqrt2x_+$. The accepted frequency-weighted constraint is

$$
\|(s\mu)^{-1/4}\chi\mathcal C\Pi\|\le C_\chi\sqrt h.
\tag{25}
$$

For $w=g\chi u$ as in (7), put $n=\|w\|$ and $I=\|u\|$. The scalar multipliers commute with $\mathcal C$, and $\mu\le12a$ on their support. Hence

$$
\|\mathcal Cw\|\le C_\chi\sqrt h\,(sa)^{1/4}I.
\tag{26}
$$

Fix a positive threshold $c_*$ below the accepted lower-potential endpoint for $x^6V$. Its bad observation on $\chi\Pi$ is exponentially small. On its complement $U\ge u_*:=c_*/x_+^2>0$. Equation (24), without normalizing $w$, therefore gives

$$
-\langle w,\Phi w\rangle
\ge2u_*n^2-C_\chi\sqrt h\,(sa)^{1/4}nI
-C_\chi e^{-c\sqrt{Nd}}I^2.
\tag{27}
$$

The exact color double commutator and coefficient-column bound used in the accepted fiber inequality are

$$
\sum_b[\rho_b^{\rm F},[\rho_b^{\rm F},\Phi]]=2N\Phi,
\qquad
\sum_b\|[\rho_b^{\rm F},\Phi]v\|^2
\le240\lambda_*\|v\|^2,
\tag{28}
$$

where $\lambda_*=\|\Lambda_y\|$ and $\Lambda_y=\sum_i\operatorname{ad}_{y_i}^*\operatorname{ad}_{y_i}$. Pairing the first identity and applying the second gives, for every fiber vector,

$$
|\langle v,\Phi v\rangle|
\le\frac{\sqrt{240\lambda_*}}N\|v\|\sqrt{\langle v,C_Fv\rangle}.
\tag{29}
$$

The fiber estimate itself does not need a stabilizer condition; that condition enters its orbital-energy interpretation. The row estimates for left and right multiplication also give the sharper inertia bound

$$
\begin{aligned}
\sum_i\|[y_i,X]\|_{\rm HS}^2
&\le\left(\sqrt{\sum_i\|y_iX\|_{\rm HS}^2}
+\sqrt{\sum_i\|Xy_i\|_{\rm HS}^2}\right)^2\\
&\le4r^2\|X\|_{\rm HS}^2,
\qquad\lambda_*\le4r^2.
\end{aligned}
\tag{30}
$$

Set $v=(1-E_\kappa)w$, $z=E_\kappa w$. At each configuration, $v$ lies in the spectral subspace $C_F\le\kappa N^2/r^2$. Equations (29) and (30) imply

$$
|\langle v,\Phi v\rangle|\le\sqrt{960\kappa}\,\|v\|^2.
\tag{31}
$$

This is an integrated inequality as well, since its coefficient is constant. Both $\|v\|$ and $\|z\|$ are at most $n$, even though the smooth pieces need not be orthogonal. Expanding $w=v+z$ and using $\|\Phi\|\le M_\chi$ gives

$$
-\langle w,\Phi w\rangle
\le\sqrt{960\kappa}\,n^2+3M_\chi n\|z\|.
\tag{32}
$$

Choose $\sqrt{960\kappa}\le u_*$. Combining (27) with (32), then applying Young's inequality to $n\|z\|$ and $\sqrt h(sa)^{1/4}nI$, proves (7). There is no division by $n$, so the result remains uniform for arbitrarily small observed images.

Equivalently, the following is a positive-operator inequality on the original spectral space:

$$
\Pi\chi^2g^2E_\kappa^2\Pi
\ge c_\chi\Pi\chi^2g^2\Pi
-C_\chi\left[h\sqrt{sa}+e^{-c\sqrt{Nd}}\right]\Pi.
\tag{33}
$$

For complex $g$, replace $g^2$ by $|g|^2$. The fermion Casimir is central for color, Spin(9) invariant, and even. Since $r$ is gauge and spatial-rotation invariant, $E_\kappa$ preserves the physical Hilbert space and every original Spin(9) type and parity. At each fixed $N$, its first weak derivatives are bounded on the annulus, so it also preserves the physical form domain and the native Dirichlet trace.

The same proof with a fixed $a\ge1/2$ applies to the entire annular packet because $\rho\le1$. It gives a uniform positive Casimir observation with error $O(h\sqrt s)=O(h^{7/8})$. The more local error in (7) is retained for use on the intermediate branch.

## Actual derivative bound

The low-radius scalar complement has an absolute color-active kinetic estimate on the original input norm. Set

$$
\mathcal K[z]=h^2\sum_{b,k,i}
\|[y_k,\partial_i]_{\mathfrak g}^{\,b}z\|^2.
\tag{34}
$$

For a compact physical form vector $z$ supported where $\|A(y)\|\le C_\chi a$, the accepted unnormalized active estimate is, with $n=\|z\|$ and $e=q_L[z]$,

$$
\begin{aligned}
\mathcal K[z]+\sum_\alpha\|\mathscr P_{A,\alpha}z\|^2
\le C_\chi\bigl[&(s^{-2}+a/s)n(n+\sqrt e)\\
&+a\sqrt N\sqrt e(n+\sqrt e)+a^2(e+n^2)\bigr].
\end{aligned}
\tag{35}
$$

No premise $e\le Cn^2$ is required in this version. For $z=G_a\chi u$, scalar IMS gives $\sqrt e\le C(\sqrt\varepsilon+h/a)I$ and $n\le I$. The terms $a\sqrt{N\varepsilon}$ and $h\sqrt N$ are absorbed by $a/s+s^{-2}$ for $\varepsilon\le C_0h^{5/3}$. Hence

$$
\boxed{
\mathcal K[G_a\chi u]+\sum_\alpha\|\mathscr P_{A,\alpha}G_a\chi u\|^2
\le C_\chi(a+s^{-1})^2I^2.
}
\tag{36}
$$

For $z=\mathsf J_{M,a}\chi u$, the additional scalar cutoff has derivative $O(s/M)$, so $\sqrt e\le C(\sqrt\varepsilon+hs/M+h/a)I$. Its added contribution in (35) is bounded by $Ca\sqrt Nhs/M=Ca\sqrt h/M$, which is also absorbed by $a/s+s^{-2}$. Thus (36) holds with $G_a$ replaced by $\mathsf J_{M,a}$, uniformly for fixed $M\ge1$.

The new matrix observation retains the scalar active kinetic bound. Indeed $r$ is the largest singular value of $T_yv=(y_iv)_i$, so $|\nabla_y r|\le1$. In the fixed spectral decomposition of $C_F$, differentiating (6) gives

$$
\sum_j(\partial_jE_\kappa)^*(\partial_jE_\kappa)
\le Cr^{-2}I.
\tag{37}
$$

On the transition of $\zeta$, its spectral parameter $r^2c/(\kappa N^2)$ is bounded above and below, which proves this bound independently of the Casimir eigenvalue $c$. Equations (30) and (37) show

$$
\sum_{b,k,i}
\bigl([y_k,\partial_i]_{\mathfrak g}^{\,b}E_\kappa\bigr)^*
\bigl([y_k,\partial_i]_{\mathfrak g}^{\,b}E_\kappa\bigr)
\le CI.
\tag{38}
$$

The product rule for the scalar active derivative therefore gives

$$
\mathcal K[E_\kappa z]\le2\mathcal K[z]+Ch^2\|z\|^2,
$$

$$
\boxed{\qquad
\mathcal K[E_\kappa\mathsf J_{M,a}\chi u]
\le C_\chi(a+s^{-1})^2\|u\|^2.
\qquad}
\tag{39}
$$

This estimate is on the positively observed matrix image itself. It does not assert the analogous bound for its Clifford-valued $\mathscr P_A$ row, whose coefficients need not commute with $E_\kappa$.

There is a complementary ordinary orbit-energy statement. Physical equivariance gives the accepted orbit form

$$
\mathcal E_{\rm orb}[w]
=h^2\int\langle\rho^{\rm F}w,\Lambda_y^+\rho^{\rm F}w\rangle\,dy.
$$

The multiplier $E_\kappa$ commutes with every color generator and is constant on each gauge orbit. Thus it contracts this form. Equations (8) and (30) imply

$$
\boxed{
\mathcal E_{\rm orb}[w]\ge\mathcal E_{\rm orb}[E_\kappa w]
\ge\frac{\kappa h^2N^2}{8}
\int r^{-4}|E_\kappa w(y)|^2\,dy.
}
\tag{40}
$$

This applies to $w=\mathsf J_{M,a}\chi u$ and to the other scalar physical observations. The formula is interpreted almost everywhere on principal orbits and extended by physical form approximation. It does not assign a separate pointwise orbital derivative on a singular stratum. On the support of $G_a$, (7) and (40) give the further consequence

$$
\mathcal E_{\rm orb}[g\chi u]
\ge c_\chi h^2N^2a^{-4}\|g\chi u\|^2
-C_\chi h^2N^2a^{-4}
\left[h\sqrt{sa}+e^{-c\sqrt{Nd}}\right]\|u\|^2
\tag{41}
$$

whenever the scalar observation is a physical form vector. At $a=M/s$, this has ordinary kinetic scale one, with constants depending on $M$; when $sa\to\infty$, its coefficient can vanish. Active kinetic smallness and ordinary orbit energy therefore remain distinct properties of the actual image.

## Intermediate domain and remaining energy

Define the scalar column $T_{M,a}u=(\mathsf B_M\chi u,\mathsf J_{M,a}\chi u,\mathcal Z_a u)$. The three scalar branches in (9), with the high branch replaced by $\mathcal Z_a$, have total form cost bounded by

$$
\varepsilon\|T_{M,a}\Pi\|^2
+Ch^2\bigl(1+a^{-6}+s^2/M^2\bigr)
+Ce^{-c\sqrt{Nd}},
\tag{42}
$$

times the squared original input norm. For fixed $M$, the last polynomial contribution is of order $h^{3/2}/M^2$, which exceeds the original mass order $h^{5/3}$ while remaining $o(h)$. Consequently the balanced/intermediate split itself is not an original-mass-order form partition. A lower transition-mass estimate could improve this cost, but no such estimate follows from the radius relation (14).

The intermediate domain is geometrically genuine even on bounded positive potential. To see this, take $N=2k+1$, $n_0=N-1$, $\beta=1-\alpha$, $t^2=\alpha n_0/N$, and $c^2=\beta/(3n_0)$. On $\mathbb C\oplus(\mathbb C^2\otimes\mathbb C^k)$ set

$$
\omega_1=\operatorname{diag}(t,-tI_{n_0}/n_0),\qquad
\omega_{j+1}=0\oplus c(\sigma_j\otimes I_k),\quad j=1,2,3,
\tag{43}
$$

and let the remaining matrices vanish. These are traceless, have total squared Hilbert--Schmidt norm one, and satisfy

$$
R=\operatorname{diag}\left(
\frac{\alpha n_0}{N},
\left[\frac\beta{n_0}+\frac\alpha{n_0N}\right]I_{n_0}\right),
\qquad m^2=\frac{\alpha n_0}{N}+\frac\beta{n_0},
$$

$$
\frac{\alpha N}{n_0}\le\mu^2
\le\frac{\alpha N}{n_0}+\frac{36\beta}{n_0},
\qquad V=\frac{2\beta^2(N+1)}{3N}.
\tag{44}
$$

The diagonal outlier commutes with all three Pauli bulk matrices; the corresponding spatial gamma matrices anticommute, so their cross term in $A^2$ vanishes. This proves the frequency bounds in (44), and direct multiplication gives the other identities.

For any $a_N\le a_0$ with $sa_N\to\infty$, take $\alpha_N=a_N/s$. Then

$$
\rho\sim m\sim\mu\sim\sqrt{a_N/s},\qquad
V\longrightarrow2/3,\qquad
s\rho\longrightarrow\infty,\qquad\rho/a_N\longrightarrow0.
\tag{45}
$$

These actual configurations belong to the low-radius complement but to no fixed balanced region. They are not a construction of mass-window packet vectors. Equation (45) only rules out deleting the intermediate domain by the stated geometric and potential bounds alone.

The positive matrix observation in (11) gives that domain an actual necessary fiber content and the dynamical estimates (39)--(41). Its full form also has a matrix energy term, evaluated in the next section. First record the precise normalization used throughout this route:

$$
L=-h^2\Delta_y+2\Phi+2U
=\frac{2\mathfrak s_N^2}{d^2}H,
\qquad \mathfrak s_N=\sqrt d\,N^{-1/6},
\qquad m_N=hN^{-4/3}.
$$

The equality to $H$ includes the natural coordinate dilation. The canonical convention with kinetic part $-h^2\Delta_y/2$ is $\widetilde L=L/2$. A physical window $H\le B/N$ is therefore $L\le2Bm_N$, or $\widetilde L\le Bm_N$. This fixed factor does not change any mass-order exponent above. In particular, the kinetic coefficient in the following exact IMS formula is $h^2$, and the matrix potential is $2\Phi$.

Since $E_\kappa$ and every $\partial_jE_\kappa$ are functions of the same fixed $C_F$, they commute. For a real scalar physical cutoff $g$, put $D=g\chi E_\kappa$. The second-order matrix multiplier identity is

$$
q_L[Du]
=\operatorname{Re}\langle Lu,D^2u\rangle
+h^2\sum_j\|(\partial_jD)u\|^2
-\langle u,[D,[D,\Phi]]u\rangle.
\tag{46}
$$

The scalar potential commutes with $D$, and the first-derivative matrix commutator vanishes because $[D,\partial_jD]=0$. The remaining double commutator is

$$
[D,[D,\Phi]]=g^2\chi^2[E_\kappa,[E_\kappa,\Phi]].
\tag{47}
$$

The coordinate derivative bound (37) alone does not control (47). The full supercharge commutator also retains both $-ih\sum_j[c_j,E_\kappa]\partial_j$ and the commutator with its potential Clifford coefficient. The following argument estimates the actual second-order matrix term without discarding either part of that first-order system.

## Matrix form budget

At each actual fermion fiber, the two identities (28) imply

$$
\boxed{
\|[E_\kappa,\Phi]\|\le C_\zeta\frac{r^2}{\sqrt\kappa N},
\qquad
\|[E_\kappa,[E_\kappa,\Phi]]\|
\le C_\zeta\frac{r^3}{\kappa N^{3/2}}.
}
\tag{48}
$$

The constants have no dependence on the fermion-module dimension. This is a fiber operator estimate, without an energy premise for $E_\kappa w$.

First put $K=C_F^{1/2}$. The color conjugation representation generated by $\Phi$ in the operator space has Casimir $2N$, by the first identity in (28). Its evaluation on an input fermion irreducible representation with Casimir $c$ is an intertwiner from a tensor product into the fermion module. The total tensor-product Casimir is

$$
c+2N+2\sum_b t_b\otimes\rho_b^{\rm F},
\qquad
\left\|\sum_b t_b\otimes\rho_b^{\rm F}\right\|\le\sqrt{2Nc}.
$$

The row-column bound uses $\sum_bt_b^2=2NI$ and $\sum_b(\rho_b^{\rm F})^2=cI$. Thus every output Casimir $c'$ coupled by $\Phi$ satisfies
$(\sqrt c-\sqrt{2N})^2\le c'\le(\sqrt c+\sqrt{2N})^2$. In particular, $\Phi$ has the exact $K$ bandwidth

$$
\mathbf1_I(K)\Phi\mathbf1_J(K)=0
\quad\text{if }\operatorname{dist}(I,J)>\sqrt{2N}.
\tag{49}
$$

This argument includes multiplicities and requires no identification of individual irreducible summands in the cyclic operator representation.

For the first commutator, introduce only the finite fiber matrices

$$
\mathsf Dv=(\rho_b^{\rm F}v)_b,\qquad
\mathbb D=\begin{pmatrix}0&\mathsf D^*\\\mathsf D&0\end{pmatrix},
\qquad
\mathbb\Phi=\begin{pmatrix}\Phi&0\\0&I_d\otimes\Phi\end{pmatrix}.
$$

Then $\mathsf D^*\mathsf D=C_F$. The off-diagonal block of $[\mathbb D,\mathbb\Phi]$ is the column of $[\rho_b^{\rm F},\Phi]$, so (28) and (30) give

$$
\|[\mathbb D,\mathbb\Phi]\|\le\sqrt{960}\,r.
\tag{50}
$$

Put $T=\kappa N^2/r^2$ and $F(t)=\zeta(t^2)$. Since $F-1$ is smooth with compact support, its Fourier transform has an integrable first moment. Fourier inversion and the Duhamel formula yield

$$
\|[F(S/\sqrt T),B]\|
\le C_\zeta T^{-1/2}\|[S,B]\|
\tag{51}
$$

for any self-adjoint finite matrix $S$ and any $B$. The upper-left block of $F(\mathbb D/\sqrt T)$ is exactly $E_\kappa$, so (50)--(51) give the first bound in (48).

If $B$ has bandwidth $W$ relative to $K$, the function $e^{itK}Be^{-itK}$ has frequencies in $[-W,W]$. Convolution with a rescaled fixed Schwartz kernel whose Fourier transform equals one on that interval reproduces it. Differentiating the kernel, whose derivative has $L^1$ norm $CW$, proves

$$
\|[K,B]\|\le CW\|B\|,
\qquad
\|[F(K/\sqrt T),B]\|
\le C_\zeta\min(1,W/\sqrt T)\|B\|.
\tag{52}
$$

These bounds have no multiplicity factor. The matrix $[E_\kappa,\Phi]$ retains the bandwidth (49), because $E_\kappa$ is a function of $K$. Apply (52) with $W=\sqrt{2N}$ and use the first bound in (48). This proves the second bound in (48). In fact it also gives the minimum of that bound with $Cr^2/(\sqrt\kappa N)$.

Return to the actual spectral map, with $u\in\operatorname{Ran}\Pi$. Equations (37), (46), and (48), together with the whole-map spectral estimate (22), give

$$
\boxed{
\begin{aligned}
q_L[E_\kappa g\chi u]\le{}&
\varepsilon\|E_\kappa g\chi\Pi\|^2\|u\|^2\\
&+Ch^2\int\left(|\nabla(g\chi)|^2
+\frac{|g\chi|^2}{r^2}\right)|u|^2\,dy\\
&+\frac{C_\zeta}{\kappa N^{3/2}}
\int r^3|g\chi u|^2\,dy.
\end{aligned}}
\tag{53}
$$

For $g=\mathsf J_{M,a}$, its support has $r\ge x_-M/s$ and $r\le2x_+a$, and its scalar derivative is $O_\chi(s/M+a^{-1})$. Thus the new positive intermediate observation has the explicit full-form budget

$$
\boxed{
\begin{aligned}
q_L[E_\kappa\mathsf J_{M,a}\chi u]
\le\left[
\varepsilon\|E_\kappa\mathsf J_{M,a}\chi\Pi\|^2
+C_\chi h^2(1+s^2/M^2)
+C_{\kappa,\chi}a^3N^{-3/2}
\right]\|u\|^2.
\end{aligned}}
\tag{54}
$$

This is an original-input estimate and does not divide by the observed norm. At a balanced upper radius $a=O_M(s^{-1})$, both new polynomial errors have order $h^{3/2}$, larger than the original mass order $h^{5/3}$. At an intermediate upper radius the displayed $a^3$ factor is essential. A uniform original-mass-order full-form bound for the Casimir image has therefore not been obtained.

The established outcome is the original scalar cover (5), its improved mass-compatible range, and the positive three-branch Gram (11) with a concrete high-Casimir intermediate image, active and orbital derivative control, and the full-form budget (54). A lower bound on the original annular observation itself, a useful spectral exclusion or count for this intermediate image at its actual budget, and the eventual global spectral conclusion remain separate open requirements.

## Casimir continuation

The [Casimir spectral transfer](core-casimir-spectral-transfer.md) strengthens the original positive-fraction observation to near-complete norm capture. Actual fermion weights improve the Casimir bandwidth to 34N, giving mass-order full-form and native spatial transfer at quadratic radius of order N to the power minus one third. The initial observation probability and useful native count remain open.
