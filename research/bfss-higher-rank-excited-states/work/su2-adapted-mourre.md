# SU(2) adapted Mourre estimate

Date: 2026-10-12. Status: a new deduction from the scalar fast-line and charge-block estimates in [SU(2) positive eigenfunction decay](su2-positive-eigenfunction-decay.md). The argument below constructs a self-adjoint conjugate operator, proves its resolvent commutator regularity, and obtains a positive-energy limiting absorption estimate after removing the finite point spectrum in the energy window. It has not been independently reviewed. It does not exclude the accepted positive eigenvalues.

## Result

Write $H=H_2$, $\rho=\langle X\rangle$, and let $P_{\mathrm{pp}}$ be the point-spectral projection of $H$. For every compact interval $\mathcal I\Subset(0,\infty)$ and every $s>1/2$,

$$
\boxed{
\sup_{\lambda\in\mathcal I,\ 0<|\varepsilon|\le1}
\left\|\rho^{-s}(H-\lambda-i\varepsilon)^{-1}
(1-P_{\mathrm{pp}})\rho^{-s}\right\|<\infty.
}
\tag{1}
$$

The boundary values exist, at least in the weak operator sense, locally uniformly in $\lambda$. The singular continuous spectrum in $(0,\infty)$ is empty. For a compact interval disjoint from the point spectrum, the point projection can be omitted. Equivalently, on any fixed compact positive window one may remove only the finitely many eigenprojections in a slightly larger positive window; the remaining point spectrum is separated from that window and contributes a uniformly bounded resolvent.

The actual conjugate operator $A$ below satisfies $H\in C^{1+0}(A)$. For every $\mathcal I\Subset(0,\infty)$ there are $c_{\mathcal I}>0$ and a compact self-adjoint $K_{\mathcal I}$ with

$$
E_{\mathcal I}(H)i[H,A]E_{\mathcal I}(H)
\ge c_{\mathcal I}E_{\mathcal I}(H)+K_{\mathcal I}.
\tag{2}
$$

This does not use the ordinary dilation of all matrix coordinates. The generator dilates the retained scalar channel and acts as zero on its orthogonal complement. Its regularity is proved at the resolvent level; no third-order form commutator is assumed to be bounded.

## Input and convention

Use the physical charge $Q=Q^*$, $Q^2=H\ge0$, the scalar slow charge $S=S^*$, $S^2=K=-\Delta_y/2$, and the Weyl-equivariant slow Hilbert space from the decay note. Set

$$
\mathcal Q=D(Q),\qquad
\|u\|_{\mathcal Q}^2=q_H[u]+\|u\|^2.
\tag{3}
$$

The annular block notation is

$$
Q=\begin{pmatrix}\mathsf A_R&U_R\\B_R&C_R\end{pmatrix}.
\tag{4}
$$

The estimates used are exactly (10) of the decay note: the complementary gap $q_H[g]\ge cR\|g\|^2$, the upper bound on $U_R$, the diagonal estimate $\mathsf A_R-S=O(R^{-3})\nabla_y+O(R^{-5/2})$, and $\|B_Rf\|\le C(R^{-3/2}\|f\|_{H^1}+R^{-1}\|f\|)$. The physical smooth core and the fixed-radius projection-domain statement are the same as there.

Choose the compact fast cutoff inside a conic cutoff that is identically one on a neighborhood of its support. Let $J$ denote the resulting exactly isometric Gaussian embedding over $r>r_0$, where $r=\langle y\rangle$. Choose a real radial $\chi$, zero near $r=r_0$, equal to one for sufficiently large $r$. Define

$$
I=J\chi:\mathcal H_0\longrightarrow\mathcal H,
\qquad L=I^*,\qquad I^*I=\chi^2.
\tag{5}
$$

Here $\chi f$ is restricted to the exterior before applying $J$. The equivalent extraction $J^*\tau$ uses a smooth physical cutoff $\tau$ with this radial factor and the conic factor just specified. All exterior conic cutoff derivatives vanish on the support of $J$ and its derivatives. Inner radial terms have compact physical support.

Summing the annular estimates, first on the physical core and then by closedness, gives

$$
L:\mathcal Q\to H^1_y,\qquad
J L:\mathcal Q\to\mathcal Q,\qquad
F:=SL-LQ:\mathcal Q\to\mathcal H_0
\tag{6}
$$

boundedly. The last map has the tail estimate

$$
\|1_{r>R}Fu\|\le CR^{-1}\|u\|_{\mathcal Q}.
\tag{7}
$$

For (6), apply the extraction estimate to $u_R$, use $Qg_R=Qu_R-QJf_R$, and absorb the $R^{-3/2}\|Qg_R\|$ and $R^{-3}\|Sf_R\|$ terms for large $R$. The bounded interior follows from its smooth compact fast kernel. This is a form estimate for arbitrary vectors, not an eigenfunction estimate.

## Complement of a resolvent vector

An extra gain is available for arbitrary resolvent data. Let

$$
u=(H+1)^{-1}\xi,\qquad f=Lu,\qquad
g=(1-P)\tau u,\qquad P=JJ^*.
\tag{8}
$$

For the same dyadic annuli as in the decay note, the actual complementary equation is (18) there with $E=-1$ and the additional source $\langle\chi_R\xi,z\rangle$. Testing against $(L_{0,R}+1)^{-1/2}v$ bounds that additional source by $CR^{-1/2}\|\chi_R\xi\|\|v\|$. Thus (19) there becomes

$$
\|b_R\|\le C\left(R^{-1/2}\|\chi_R\xi\|
+R^{-1}n_R^++R^{-3/2}d_R^+\right).
\tag{9}
$$

The same Schur minimizer and charge-block estimates give

$$
\begin{split}
R^2\|g_R\|^2+R q_H[g_R]
\le C\bigl(&R^{-2}q_K[f_R]+R^{-1}\|f_R\|^2
+\|\chi_R\xi\|^2\\
&+R^{-1}(n_R^+)^2+R^{-2}(d_R^+)^2\bigr).
\end{split}
\tag{10}
$$

Bounded overlap, (6), and the resolvent form bound prove

$$
\boxed{\sum_R\left(R^2\|g_R\|^2+R q_H[g_R]\right)
\le C\|\xi\|^2.}
\tag{11}
$$

In particular, $rg\in L^2$ and $r^{1/2}g\in\mathcal Q$, with these norms controlled by $\|\xi\|$. The weighted form statement follows by bounded weight truncation and the charge product rule. The same estimate holds for $u=(H-z)^{-1}\xi$ at any fixed $z\notin[0,\infty)$, with a $z$-dependent constant, by applying (11) to $(H+1)u$.

## Compact comparison

The first compactness statement is

$$
(1-II^*)(H+1)^{-1/2}\in\mathcal K(\mathcal H).
\tag{12}
$$

Indeed, $1-II^*=(1-\tau^2)+\tau(1-P)\tau$. The complementary concentration estimate bounds its exterior tube tail on the unit ball of $\mathcal Q$ by $CR^{-1/2}$. Outside the smaller tube, $V_4\ge c\rho^4$ and $V_F\ge-C\rho$, so IMS gives the stronger $CR^{-2}$ norm tail. The part inside a fixed ball is compact by local physical $H^1$ control and Rellich compactness. The fast cutoff makes the local output of the projection compactly supported as well.

For charge resolvents at $z=\pm i$ one has

$$
L(Q-z)^{-1}-(S-z)^{-1}L
=(S-z)^{-1}F(Q-z)^{-1}.
\tag{13}
$$

The tail tends to zero in norm by (7). The part with bounded slow support is compact because $(S-z)^{-1}\vartheta_R$ is compact. Taking the difference of (13) for $z=i$ and $z=-i$ proves

$$
L(H+1)^{-1}-(K+1)^{-1}L\in\mathcal K(\mathcal H,\mathcal H_0).
\tag{14}
$$

Functional calculus consequently gives compact intertwining defects for every continuous function vanishing at infinity. One must not replace (13) by a claim that $F(H+1)^{-1/2}$ itself is compact: the local first-order pieces of $F$ need not have that property.

The additional weighted comparison needed for the conjugate operator is

$$
\boxed{
\mathcal B(z)a\in\mathcal K(\mathcal H_0,\mathcal H),\qquad
\mathcal B(z)=(H-z)^{-1}I-I(K-z)^{-1},\qquad
a=\tfrac12(y\cdot p+p\cdot y).
}
\tag{15}
$$

To prove it, take $u=(H-\bar z)^{-1}\xi$ and $v$ in the smooth slow core, and put $k=(K-z)^{-1}av$. The free resolvent commutation identity gives

$$
\|r^{-1}k\|_{H^1}\le C_z\|v\|.
\tag{16}
$$

The matrix element of $\mathcal B(z)av$ is, up to sign, the form defect

$$
q_H(u,Ik)-q_K(Lu,k).
\tag{17}
$$

There is no spectral-parameter mass error, since $\langle u,Ik\rangle=\langle Lu,k\rangle$ exactly. On an exterior annulus split $\tau u=Jh+g$. The diagonal part of (17) is controlled by $\mathsf A_R-S$ and $B_R^*B_R$. The complementary part is

$$
\langle U_Rg_R,\mathsf A_Rk_R\rangle
+\langle C_Rg_R,B_Rk_R\rangle.
\tag{18}
$$

Set

$$
G_R^2=R^2\|g_R\|^2+R q_H[g_R],\qquad
Z_R^2=R^{-2}\bigl(q_K[k_R]+\|k_R\|^2\bigr).
\tag{19}
$$

The dominant term obeys

$$
|\langle C_Rg_R,B_Rk_R\rangle|
\le CR^{-1/2}G_RZ_R.
\tag{20}
$$

The $U_R$ term and the diagonal defects have at least $R^{-1}$ decay after the same normalization. Annular partition commutators also have that bound. Equations (11), (16), and Cauchy--Schwarz therefore make the total tail $O(R^{-1/2})\|\xi\|\|v\|$. All remaining cutoff terms are physically compactly supported. On a fixed compact set, $(H-z)^{-1}$ is bounded into physical $H^2$ and compact into $H^1$. This gives compactness of the bounded-region part of (17), against the bounded local $H^1$ norm in (16), and proves (15). Compactness of $(K-z)^{-1}a$ into local $H^1$ is neither true in general nor used.

## Generator and positivity

On the exterior slow space define

$$
a_\chi=\chi a\chi
=\tfrac12(v\cdot p+p\cdot v),\qquad v(y)=\chi(y)^2y.
\tag{21}
$$

The smooth vector field $v$ vanishes near the inner boundary, has at most linear growth, and has a complete flow in both time directions. Pullback by that flow, with the square root Jacobian, is a strongly continuous unitary group. Its self-adjoint generator is the closure of (21) on the smooth compactly supported exterior core. It preserves the Weyl condition. Thus

$$
A=J a_\chi J^*\oplus0
\quad\text{on }\operatorname{Ran}J\oplus(\operatorname{Ran}J)^\perp
\tag{22}
$$

is self-adjoint, and agrees with $IaI^*$ on its natural core. The adjoint $I^*$ carries that core into $D(a)$.

The comparison result used here is [Richard--Tiedra de Aldecoa, arXiv:1104.1665v1](https://arxiv.org/pdf/1104.1665), Proposition 3.3, Proposition 3.4, and Theorem 3.1. In the present notation, (15) gives $H\in C^1(A)$ and compact comparison of the localized commutators. Equations (12) and (14) give the remaining identification and functional-calculus hypotheses. Since $i[K,a]=2K$, the theorem transfers the free positive commutator to (2).

More explicitly, for real $\eta\in C_c^\infty((0,\infty))$,

$$
\eta(H)i[H,A]\eta(H)
\equiv I\eta(K)\,2K\,\eta(K)I^*
\pmod{\mathcal K},\qquad
\eta(H)^2\equiv I\eta(K)^2I^*\pmod{\mathcal K}.
\tag{23}
$$

Choosing $\eta=1$ near $\mathcal I$ and compressing (23) proves (2). This is already a genuine compact-error Mourre estimate; the next section supplies the additional regularity needed for its spectral consequences.

## Resolvent commutator regularity

Put $R=(H+1)^{-1}$ and $R_0=(K+1)^{-1}$. On the core, and then as bounded operators by (15),

$$
[R,A]=I[R_0,a]I^*+T-T^*,\qquad
T=\mathcal B(-1)aI^*.
\tag{24}
$$

The first term belongs to $C^1(A)$. To check this without a domain shortcut, put $C_0=[R_0,a]$, a linear combination of $R_0$ and $R_0^2$. Its commutator with (22) is represented by

$$
I\bigl(a\chi^2C_0-C_0\chi^2a\bigr)I^*.
\tag{25}
$$

The multiplier $[a,C_0]$ is bounded, and $[a,\chi^2]$ is bounded with compact support. The remaining term $a[\chi^2,C_0]$ is bounded by the exact identity $[\chi^2,R_0]=R_0[K,\chi^2]R_0$: the middle first-order coefficient has fixed compact support, and $aR_0$ is bounded on such inputs. This proves the bounded commutator in (25).

For the residual, define on the slow smooth core

$$
D=HI-IK,\qquad D_R=\Theta_R D,\qquad
T_R=-R D_R R_0aI^*,
\tag{26}
$$

where $\Theta_R=\theta(r_{\mathrm{ext}}/R)$, with $\theta=1$ on $[0,1]$, $\theta=0$ on $[2,\infty)$, and a smooth physical extension $r_{\mathrm{ext}}$ equal to the slow radius $r$ on a neighborhood of the support of $J$. The operator $D_R$ is the distributional cutoff of the form intertwining defect $D$, not an operator-domain assertion about $HI$ on arbitrary slow vectors.

To retain the cutoff derivatives explicitly, a matrix element of $T-T_R$ is the original form defect (17), up to sign, evaluated on $u'=(1-\Theta_R)(H+1)^{-1}\xi$ and $k=R_0aI^*v$. Write $\theta_R(y)=\theta(r/R)$. On the embedding support, $I^*\Theta_R=\theta_R I^*$ and $P\Theta_R=\Theta_RP$, so the actual complementary part of $u'$ is $(1-\theta_R)g$. The charge product rule bounds the additional squared localization term by $CR^{-2}\|g\|^2$. Consequently the weighted complementary bound (11) and the free bound (16) remain uniform after this cutoff. Summing (20) over the remaining annuli, including these localization terms, gives

$$
\|T-T_R\|\le CR^{-1/2}.
\tag{27}
$$

Here $D_R$ is an actual differential embedding of slow order at most two, with smooth compactly supported fast kernels and compact physical output support in $|X|\le C R$. Its coefficients and every fixed finite number of their derivatives have polynomial bounds in $R$. To verify the last statement, use the exact slice on $r\ge r_0$: the inverse coordinate matrices and density have denominators bounded away from zero after factoring their fixed homogeneities; Gaussian derivatives are finite polynomials in $r$, $Y$, and $r^{-1}$ times the Gaussian; $|Y|\le\delta r$ on the cutoff; and the normalized cutoff denominator is bounded below. A finite angular cover suffices. Applying the ambient second-order Hamiltonian therefore gives the claimed finite differential order and polynomial bounds. No unproved decay estimate for a general fast vector is involved in this statement about the known embedding.

The useful quantitative assertion is that, for some finite $M$,

$$
\boxed{\|AT_R\|+\|AT_R^*\|\le CR^M.}
\tag{28}
$$

Both compositions in (28) include the assertion that the respective ranges lie in $D(A)$. The two sides have different proofs.

First let $w\asymp\rho$ be smooth with bounded gradient, equal to $r$ along each fast fiber on the support of $I$. The bounded commutator $[Q,w]$ and weighted extraction give

$$
wu\in\mathcal Q\quad\Longrightarrow\quad
u\in D(A),\qquad \|Au\|\le C\|wu\|_{\mathcal Q}.
\tag{29}
$$

If a form source $G\in\mathcal Q^*$ has support in $|X|\le CR$, the negative resolvent satisfies

$$
\|w(H+1)^{-1}G\|_{\mathcal Q}
\le C R\|G\|_{\mathcal Q^*}.
\tag{30}
$$

For (30), use bounded truncations $w_N$ with uniformly bounded gradients in the form equation. The product rule gives

$$
\|w_Nu\|_{\mathcal Q}^2
=\operatorname{Re}G(w_N^2u)+\|[Q,w_N]u\|^2,\qquad u=(H+1)^{-1}G.
\tag{31}
$$

Multiplication of the compactly supported form source by $w_N$ has norm at most $CR\|G\|_{\mathcal Q^*}$, uniformly in $N$. Equations (31), $\|u\|_{\mathcal Q}\le\|G\|_{\mathcal Q^*}$, and closedness prove (30).

The local $H^1$ norm of $R_0aI^*v$ on $r\le2R$ is $O(R)\|v\|$ by (16). Integration by parts once shows that $D_R$ takes this space to a compactly supported physical form source, with polynomial norm. Equations (29)--(30) therefore prove the first half of (28).

For the adjoint, the physical resolvent equation and polynomial coefficients give

$$
\|R v\|_{H^2(|X|\le CR)}\le C R^{m_0}\|v\|
\tag{32}
$$

for some fixed $m_0$. This follows directly from local elliptic estimates on unit balls with bounded overlap; the potential coefficients have degree at most four. Hence

$$
b_R=D_R^*Rv\in L^2_y,\qquad
\operatorname{supp}b_R\subset\{r\le CR\},\qquad
\|b_R\|\le CR^{m_1}\|v\|.
\tag{33}
$$

Equation (33) asserts compact support, not compactness of this operator. Commuting $y_j$ and $y_jy_k$ through the free resolvent gives

$$
\|r^2R_0b_R\|_{H^2}\le CR^2\|b_R\|.
\tag{34}
$$

Since $I^*I=\chi^2$, one has

$$
T_R^*v=-IaR_0b_R\in D(A),\qquad
AT_R^*v=-Ia\chi^2aR_0b_R.
\tag{35}
$$

Equation (34) proves the second half of (28). These bounds also justify the adjoint formula and the domain statements by approximation and closedness. They explain why the apparent third derivative in a direct Hamiltonian commutator is not an obstruction: the two resolvents and the two different domain estimates in (30) and (32) are retained.

From (28),

$$
\|e^{itA}T_Re^{-itA}-T_R\|\le C|t|R^M.
$$

Together with (27), choosing $R=|t|^{-1/(M+1/2)}$ gives

$$
\|e^{itA}Te^{-itA}-T\|
\le C|t|^\delta,\qquad \delta=\frac1{2M+1}>0.
\tag{36}
$$

Equations (24)--(25) and (36) prove that the first resolvent commutator has a Dini modulus. Therefore

$$
\boxed{H\in C^{1+0}(A).}
\tag{37}
$$

Compactness of $T$ alone would only give norm continuity under conjugation and would not suffice for (37). The polynomial graph bounds (28) are the substantive extra regularity estimate.

## Physical position weight

The needed weight comparison is

$$
\boxed{\langle A\rangle^s\eta(H)\rho^{-s}\in\mathcal B(\mathcal H),\qquad
0\le s\le1,\qquad \eta\in C_c^\infty(\mathbb R).}
\tag{38}
$$

There is a direct charge proof of its endpoint. Put $f(q)=\eta(q^2)$ and $g(q)=qf(q)$; both are smooth compactly supported functions on the real line. For bounded smooth truncations $\rho_N$, $[Q,\rho_N]$ is uniformly bounded. The Fourier representation and the elementary identity

$$
[e^{itQ},\rho_N]
=i\int_0^t e^{i(t-v)Q}[Q,\rho_N]e^{ivQ}\,dv
\tag{39}
$$

bound $[f(Q),\rho_N]$ and $[g(Q),\rho_N]$ uniformly in $N$. Moreover

$$
Q[f(Q),\rho_N]
=[g(Q),\rho_N]-[Q,\rho_N]f(Q).
\tag{40}
$$

Thus $[f(Q),\rho_N]$ is uniformly bounded from $L^2$ to $\mathcal Q$. Removing the truncation proves

$$
\rho\eta(H)\rho^{-1}:L^2\longrightarrow\mathcal Q
\quad\text{boundedly}.
\tag{41}
$$

The weight $w$ in (29) can replace $\rho$ in (41), since $w/\rho$ is a bounded multiplier with bounded gradient. Equations (29) and (41) prove $A\eta(H)\rho^{-1}$ bounded; including the $L^2$ term proves the $s=1$ endpoint of (38). Complex interpolation of $\langle A\rangle^z\eta(H)\rho^{-z}$ between $\operatorname{Re}z=0$ and $1$ proves (38). No scalar-channel second derivative of a general spectral vector is assumed here.

## Limiting absorption and the point projection

The primary limiting absorption input is [Sahbani, *The conjugate operator method for locally regular Hamiltonians*, Journal of Operator Theory 38 (1997), Theorem 0.1, pp. 298--299](https://jot.theta.ro/jot/archive/1997-038-002/1997-038-002-005.pdf). It gives resolvent boundary values in the $A$-Besov dual scale under local strict positivity and $C^{1+0}$ regularity; the embeddings for the $A$-Sobolev weight $s>1/2$ give the usual uniform $\langle A\rangle^{-s}$ resolvent bound. This theorem does not require invariance of $D(H)$ or $\mathcal Q$ under the conjugate group.

Away from point spectrum, a compact error in (2) can be absorbed after shrinking the interval around each energy: the shrinking spectral projections converge strongly to zero, so their compression of a compact operator tends to zero in norm. A finite cover gives the $A$-weighted limiting absorption estimate on each compact positive interval disjoint from point spectrum. With a real $\eta$ equal to one near that interval, (38) transfers the localized estimate to $\rho^{-s}$ for $1/2<s\le1$; the spectrally separated remainder $(1-\eta(H)^2)(H-z)^{-1}$ is uniformly bounded on $L^2$. Larger $s$ follow by multiplying by the additional bounded spatial weight.

To include an interval containing positive eigenvalues, use the already established finite dimensionality and Schwartz regularity of those eigenspaces. Every such eigenvector lies in $D(A^m)$ for each finite $m$: its extraction and every slow derivative have arbitrary polynomial decay, while the generator and embedding derivatives have polynomial coefficients. Shift the finitely many eigenvalues in a slightly larger window outside that window by a self-adjoint finite-rank operator supported on those eigenspaces. This perturbation is $C^\infty(A)$, preserves (37), and changes the resolvent and localized commutator comparison only by compact terms. The shifted operator has no point spectrum in the chosen window, so the preceding strict-estimate argument applies. Subtracting its explicit finite-rank resolvent gives (1). Its spatial weight comparison also follows from (38), since the smooth spectral multipliers change only by finite-rank operators with Schwartz range.

The same limiting absorption theorem excludes singular continuous spectrum on every compact positive interval, hence throughout $(0,\infty)$. No estimate here is uniform as the interval approaches zero. The result supplies a continuous-spectrum proper-cluster input at positive SU(2) energies. It does not prove a higher-rank channel theorem, control a higher-rank collision face, or establish the existence of higher-rank excited states.
