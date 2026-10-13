# An angular band for the actual natural core

## Result

Every low physical spectral vector has exponentially small norm in the low ordinary angular degrees inside a fixed natural-radius ball. Together with the preceding upper-tail theorem, this puts the observed core in an angular band whose lower and upper endpoints are fixed positive multiples of $N^2$. The statement concerns ordinary spherical harmonics, not the total Spin(9) label; gauge and spatial singlets remain included.

Write

$$
d=N^2-1,\qquad D=9d,\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
\Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N).
\tag{1}
$$

For every fixed $b,\rho>0$, there are constants $0<c_\rho<C_\rho<\infty$ and $a_{b,\rho}>0$, independent of rank, such that at sufficiently large rank

$$
\boxed{
\left\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
\mathbf1_{\{\ell\le c_\rho d\}\,\cup\,\{\ell\ge C_\rho d\}}
\Pi_{N,b}\right\|
\le C_{b,\rho}e^{-a_{b,\rho}\sqrt{Nd}}.
}
\tag{2}
$$

This includes every fermion parity, every rotation type, and the continuous spectral subspace. It gives no lower bound on the radial mass observed in the ball.

A separate theorem holds for the actual physical Dirichlet low subspace on the ball: it has the same exponentially small tails. Consequently restricting its exact Hamiltonian form to an ordinary angular interval

$$
c'_\rho d\le\ell\le C'_\rho d
\tag{3}
$$

preserves every low Dirichlet level and multiplicity with mass-scaled error at most $C_{b,\rho}e^{-a_{b,\rho}N^{3/2}}$. The remaining finite angular system still has its full radial variable and outgoing charge energy. No low-level count is proved here.

The new input is the [actual coefficient-row estimate](core-low-degree-yukawa.md), derived from the fermionic color Casimir. The upper tails were proved in [Exponential angular observation](core-angular-observation.md) and [Chiral core coercivity](core-chiral-coercivity.md#finite-angular-dirichlet-spectrum). The present note derives the lower tails and the two-sided consequence. These thirty-first-batch derivations are pending independent review.

The thirty-second-batch [common-space reduction](core-joint-radial-transport.md) further combines this angular band with the actual low-potential observation. It preserves all low Dirichlet levels in a single finite angular space and gives a bounded-coefficient radial system retaining all sixteen charges and their outgoing columns. The radial count remains unresolved.

## Low angular form gap

Write the actual Yukawa multiplier as

$$
F(X)=\sum_{\mu=1}^{D}x_\mu F_\mu,\qquad
F(\omega)=\sum_\mu\omega_\mu F_\mu.
\tag{4}
$$

The coefficient-row theorem gives, on the full fermion module,

$$
\sum_\mu F_\mu^2\le240Nd\,I.
\tag{5}
$$

Its harmonic creation estimate implies, for the ordinary angular projection $P_{\le L}$ and integer $L\ge1$,

$$
\boxed{
\|P_{\le L}F(\omega)P_{\le L}\|
\le2\sqrt{240Nd}\sqrt{\frac{L}{D+2L-2}}
\le A\sqrt{N(L+1)},
\qquad A=\frac{2\sqrt{240}}3.
}
\tag{6}
$$

At $L=0$ the compression is zero. The final bound uses $D+2L-2\ge D$ for $L\ge1$. No fermionic trace or Spin(9) singlet premise is used.

For a physical form vector $v$ supported in $B_R$ with ordinary degree at most $L$, positivity of the scalar quartic potential, radial Hardy and (6) give

$$
\begin{aligned}
q_H[v]
&\ge\frac12\|\nabla v\|^2+\langle v,Fv\rangle\\
&\ge\left[
\frac{(D-2)^2}{8R^2}
-A R\sqrt{N(L+1)}
\right]\|v\|^2.
\end{aligned}
\tag{7}
$$

The Yukawa bound is applied on each radial fiber before integration. Let $R=\rho_1\mathfrak s_N$ with $\rho_1>0$ fixed. Since

$$
\frac{R^3\sqrt{N(L+1)}}{d^2}
=\rho_1^3\sqrt{\frac{L+1}{d}},
\tag{8}
$$

choose a fixed $0<\delta_{\rho_1}\le1/16$ such that

$$
A\rho_1^3\sqrt{\delta_{\rho_1}}\le\frac{81}{32}.
\tag{9}
$$

For large rank, $(D-2)^2/(8d^2)\ge81/16$. Therefore whenever $L+1\le\delta_{\rho_1}d$,

$$
\boxed{
q_H[v]\ge
\frac{81}{32}\frac{d^2}{R^2}\|v\|^2
=:\nu_N^2\|v\|^2,
\qquad \nu_N\asymp_{\rho_1}N^{7/6}.
}
\tag{10}
$$

This is a gap for the low-angular compact form restriction. It is not a low gap for the unrestricted core or the global operator. All products used below lie in the actual gauge-invariant $H^1_0(B_R)$ form domain. Radial Lipschitz multipliers and angular contractions preserve it; the identities extend from annular smooth cores by closure.

## Global lower-tail observation

Fix $0<\rho_0<\rho_1$, put $r_{\rm in}=\rho_0\mathfrak s_N$, and take one actual physical charge in radial half-density coordinates:

$$
\widetilde Q=-\frac{i}{\sqrt2}C
\left(\partial_r-\frac{A_0+r^3B}{r}\right).
\tag{11}
$$

Here $A_0$ denotes the angular Dirac operator in this note, to distinguish it from the numerical constant in (6). The paired degree

$$
\mathsf K=|A_0|-(D-1)/2
\tag{12}
$$

commutes with $A_0$ and $C$ and equals $\ell$ or $\ell-1$. The matrix $B$ changes $\mathsf K$ by at most two and has a rank-independent norm. These are the angular identities used in the preceding upper-tail proof.

Let $g$ be a smooth nonincreasing function, equal to one on $(-\infty,0]$ and zero on $[1,\infty)$. Finite bandwidth gives the low-input commutator estimate

$$
\left\|[B,g((\mathsf K-t)/w)]v\right\|
\le\frac{C_g}{w}
\left\|\mathbf1_{\{\mathsf K\le t+w+2\}}v\right\|,
\qquad w\ge1.
\tag{13}
$$

Choose $L_*=\lfloor\delta_{\rho_1}d/2\rfloor$; then $L_*+2\le\delta_{\rho_1}d$ at large rank. For an integer $1\le J\le L_*/8$, set

$$
w=\frac{L_*}{2J},\qquad
h=\frac{R-r_{\rm in}}J,\qquad
t_j=L_*-jw-2(j-1),\qquad 1\le j\le J.
\tag{14}
$$

Take $\chi_j=1$ for $r\le R-jh$, $\chi_j=0$ for $r\ge R-(j-1)h$, and $|\chi_j'|\le C/h$. Define

$$
G_j=g((\mathsf K-t_j)/w),\qquad
X_j=\chi_jG_j,\qquad X_0=I.
\tag{15}
$$

Each $X_j$ has paired degree at most $L_*$ and hence ordinary degree at most $L_*+1$, so (10) applies. For $j\ge2$, $\chi_{j-1}=1$ on the support of $\chi_j$ and its derivative. Also

$$
t_{j-1}=t_j+w+2,
\tag{16}
$$

so $G_{j-1}=1$ on every angular input in (13). Commuting the actual charge gives

$$
\boxed{
\|[Q,X_j]u\|
\le C(h^{-1}+R^2w^{-1})\|X_{j-1}u\|.
}
\tag{17}
$$

There is no derivative of $u$ in this estimate: $G_j$ commutes with both $C$ and $A_0$. At the first step the same bound uses the full norm.

Put $E=b/(2N)$ and $m_j=\|X_j\Pi_{N,b}\|$. The original physical charge preserves this spectral subspace and has norm at most $\sqrt E$ on it. Therefore the form gap and the supremum over all unit spectral vectors give

$$
(\nu_N-\sqrt E)m_j
\le C(h^{-1}+R^2w^{-1})m_{j-1}.
\tag{18}
$$

This is an operator-norm absorption, not a pointwise local bound on $Hu$. Its ratio is at most

$$
C_{\rho_0,\rho_1}J
\left(\frac1d+\frac{R^3}{dL_*}\right)
\le C_{\rho_0,\rho_1}J
\left(\frac1d+\frac1{\sqrt{Nd}}\right).
\tag{19}
$$

The constant includes the fixed $\delta_{\rho_1}^{-1}$. Choose $J=\lfloor c_{\rho_0,\rho_1}\sqrt{Nd}\rfloor$ with a sufficiently small positive coefficient. At large rank this obeys $J\le L_*/8$ and makes the ratio at most one half. Thus

$$
m_J\le2^{-J}\le C e^{-c\sqrt{Nd}}.
\tag{20}
$$

At the last step,

$$
t_J=L_*/2-2(J-1)\ge L_*/4.
\tag{21}
$$

The cutoff equals one on $r\le r_{\rm in}$ and ordinary degree $\ell\le L_*/4$, because $\mathsf K\le\ell$. This proves the low-angular part of (2), with $\rho_0=\rho$ and, for example, $\rho_1=2\rho$. The previously proved upper part and the triangle inequality give (2).

## Dirichlet lower tail

Now fix $R=\rho\mathfrak s_N$ and the actual physical Dirichlet realization $H_R$. The global spectral absorption above is not invoked for this realization. Take $L_*=\lfloor\delta_\rho d/2\rfloor$ and set

$$
P=P_{\le L_*},\qquad
H_{\rm low}=PH_RP,\qquad
H_{\rm low}\ge G I,\qquad
G=\frac{81}{32}\frac{d^2}{R^2}.
\tag{22}
$$

The compression means the closed restricted form. It is a finite angular matrix operator with the full radial Dirichlet condition. The scalar kinetic operator commutes with ordinary degree. The interaction $U=V+F$ has degree bandwidth at most four and

$$
\|U\|_{B_R}\le S:=C R^4+\kappa_NR,
\qquad \kappa_N=4\sqrt{2Nd}.
\tag{23}
$$

On the retained low-angular space use the bounded invertible weight

$$
W=e^{\tau(L_*-\ell)},\qquad 0<\tau\le1.
\tag{24}
$$

Since $W$ commutes with the kinetic part, the Hermitian part of its conjugation error consists of interaction blocks multiplied by $\cosh(\tau(\ell-\ell'))-1$. There are only nine possible degree shifts, each of magnitude at most four. Orthogonality bounds each shift operator by $\|U\|$. Hence

$$
\operatorname{Re}(W H_{\rm low}W^{-1})
\ge H_{\rm low}-C\tau^2S.
\tag{25}
$$

Choose $\tau=c\min(1,\sqrt{G/S})$, making the right side at least $G/2$. The weighted evolution norm follows by differentiation on the operator domain and closure:

$$
\|W e^{-sH_{\rm low}}W^{-1}\|\le e^{-sG/2}.
\tag{26}
$$

Let $\Pi_E^D=\mathbf1_{[0,E]}(H_R)$, $E=b/(2N)$, and let $H_E$ be its bounded spectral restriction. For $Y=P\Pi_E^D$ the exact Sylvester equation is

$$
H_{\rm low}Y-YH_E=-J_0,\qquad
J_0=PU(I-P)\Pi_E^D.
\tag{27}
$$

Its source has norm at most $S$ and output ordinary degrees only in $[L_*-3,L_*]$. Consequently $\|WJ_0\|\le e^{3\tau}S$. Since $G>E$,

$$
Y=-\int_0^\infty e^{-sH_{\rm low}}J_0e^{sH_E}\,ds,
\qquad
\|WY\|\le\frac{e^{3\tau}S}{G/2-E}.
\tag{28}
$$

The unweighted integral first proves the Sylvester solution; (26) justifies the weighted bound. On degree $\ell\le L_*/2$, $W\ge e^{\tau L_*/2}$. At natural radius, $G\asymp_\rho N^{7/3}$, $S=O_\rho(N^{10/3})$ and $\tau\asymp_\rho N^{-1/2}$. Absorbing the polynomial prefactor proves

$$
\boxed{
\|\mathbf1_{\{\ell\le L_*/2\}}\Pi_E^D\|
\le C_{b,\rho}e^{-c_\rho N^{3/2}}.
}
\tag{29}
$$

This proof acts on the entire low eigenspace and retains multiplicities. It uses no assertion that a selected charge preserves the Dirichlet spectral range.

## Exact form in an angular interval

Combine (29) with the preceding upper-tail theorem for the same Dirichlet realization. Choose a real ordinary-degree cutoff $P_{\rm band}=p(\ell)$ between zero and one, equal to one on the central angular interval and supported in the slightly wider interval (3). Both transition widths are fixed multiples of $d$. For suitable constants,

$$
\begin{aligned}
\|(I-P_{\rm band})u\|&\le\eta_N\|u\|,\\
\|P_{\rm band}u\|^2&\ge(1-\eta_N^2)\|u\|^2,\qquad
\eta_N=C_{b,\rho}e^{-c_\rho N^{3/2}},
\end{aligned}
\tag{30}
$$

on the whole actual low Dirichlet range. The norm loss is controlled by the squared norm in the union of the two tails.

For each physical charge the exact ordinary-angular identity is

$$
\widetilde Q_\alpha P_{\rm band}
=C_\alpha P_{\rm band}C_\alpha\widetilde Q_\alpha
-\frac{i}{\sqrt2}C_\alpha r^2[P_{\rm band},B_\alpha].
\tag{31}
$$

The commutator has degree bandwidth three, norm at most $C/d$, and input only in the slightly enlarged tail transitions. Therefore

$$
\sqrt{q_{H_R}[P_{\rm band}u]}
\le\sqrt{q_{H_R}[u]}+\epsilon_N\|u\|,
\qquad
\epsilon_N\le C\frac{R^2}{d}\eta_N.
\tag{32}
$$

Let $\lambda_j^{\rm band}(R)$ be the eigenvalues of the exact Dirichlet Hamiltonian form restricted to (3). Min--max, injectivity in (30), and (32) give for every $\lambda_j(R)\le b/(2N)$,

$$
\lambda_j(R)\le\lambda_j^{\rm band}(R)
\le\frac{(\sqrt{\lambda_j(R)}+\epsilon_N)^2}{1-\eta_N^2},
\qquad
\boxed{
0\le2N(\lambda_j^{\rm band}(R)-\lambda_j(R))
\le C_{b,\rho}e^{-c_\rho N^{3/2}}.
}
\tag{33}
$$

The restricted form includes all outgoing charge components and preserves the original physical symmetries. No supersymmetric boundary realization is substituted for Dirichlet.

The same smooth cutoff has the local norm and charge errors in (30)--(32) on the original global spectral range inside $B_R$, using (2) and a radial cutoff. This local map need not be injective, because radial mass capture is not available.

## Remaining issue

The actual natural core is now angularly constrained between two positive multiples of rank squared, with exponentially small error. This is stronger than tightness below a rank-squared cutoff and rules out a low ordinary-degree realization of a low core state. It does not restrict the total Spin(9) representation, count the retained low radial levels, control the outer radial mass, or distinguish exact atoms from continuous packets. Those missing steps remain part of the original point-spectrum problem.
