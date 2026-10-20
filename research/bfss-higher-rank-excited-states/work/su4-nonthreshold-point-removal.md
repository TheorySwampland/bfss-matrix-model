# SU(4) nonthreshold point removal

Date: 2026-10-20. Batch: 055. Status: every nonthreshold SU(4) parent eigenvector belongs to the actual geometric-generator domain. This permits finite parent point removal in the corrected current and gives the physical reduced LAP across nonthreshold parent atoms. The argument smooths an auxiliary conjugate operator; it does not perturb the Hamiltonian or require a stronger spatial moment. Cluster thresholds remain excluded. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full on this continuation. The forum is closed and there is no partner unit.

## Result

Write $H=H_4$, $\rho=\langle X\rangle$, and let $G=G_4$ be the self-adjoint generator of the actual complete balanced geometric flow. Fix the finite cluster threshold list $\Theta_4$ on a finite energy range, as in [nonthreshold product current](su4-nonthreshold-product-current.md). Let

$$
I\Subset J\Subset U\Subset(0,\infty),
\qquad \overline U\cap\Theta_4=\varnothing,
\tag{1}
$$

where the inner set $I$ is compact and $J,U$ are open neighborhoods. Choose the energy plateaux in the current construction to contain $\overline U$ with a fixed margin.

Let $\Pi$ be the sum of the complete parent eigenspace projections with energies in $J$, and put $\bar\Pi=1-\Pi$. This projection has finite rank by the [SU(4) first-moment theorem](su4-global-current-first-moment.md). No angular component of those eigenspaces is removed from their definition.

The conclusions are

$$
\boxed{
H\psi=e\psi,\quad e\in U
\quad\Longrightarrow\quad
\psi\in D(G)\subset D(A_{4,U}),
}
\tag{2}
$$

and, for every $s>1/2$,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\left\|
\rho^{-s}\bar\Pi(H-\lambda-i\mu)^{-1}\bar\Pi\rho^{-s}
\right\|<\infty.
}
\tag{3}
$$

The two reduced boundary values exist and are norm continuous throughout $I$, including its actual parent eigenvalues. The constants concern this fixed neighborhood and its complete finite point projection. No estimate uniform in an increasing energy ceiling is obtained.

Equivalently, writing $\Pi_e=\mathbf1_{\{e\}}(H)$, the pole-subtracted operator

$$
\rho^{-s}\left[
(H-z)^{-1}
-\sum_{e\in\sigma_{\rm p}(H)\cap J}\frac{\Pi_e}{e-z}
\right]\rho^{-s}
\tag{4}
$$

has the same bounded continuous extension for $\operatorname{Re}z\in I$. The removed poles are true parent atoms. Every child spectral continuum and every cluster channel remains in the Hamiltonian.

## Available current

Use the current established in [double-spectator regularity](su4-double-spectator-regularity.md):

$$
A=A_{4,U}=A_F+D,\qquad
A_F=\overline{F(H)GF(H)},\qquad
D=D^*\in\mathcal B.
\tag{5}
$$

Here $F$ is the original broad smooth compact energy factor. The following are proved inputs:

$$
\begin{gathered}
H\in C^2(G),\qquad H\in C^1(A),\qquad
B=i[H,A]\in\mathcal B,\\
f(H)Bf(H)\ge c_Uf(H)^2+K_U,
\qquad c_U>0,\quad K_U=K_U^*\text{ compact},\\
\int_0^1
\|e^{itA}M_\eta e^{-itA}-M_\eta\|\,\frac{dt}{t}<\infty,
\qquad M_\eta=\eta(H)B\eta(H),
\end{gathered}
\tag{6}
$$

for the supported real functions $f,\eta$ on the chosen nonthreshold plateau. The geometric assertion is resolvent $C^2$ regularity of $G$. The last line is only the established doubly localized Dini assertion for the corrected filtered current $A$.

The same double-spectator proof also supplies a norm-Hölder orbit of the bounded correction under the unfiltered geometric generator:

$$
\|e^{itG}De^{-itG}-D\|\le C|t|^\alpha,
\qquad 0<|t|\le1,
\qquad \alpha>0.
\tag{7}
$$

This follows from its polynomial $C^1(G)$ approximants and internal power tails. Its two spectators remain unrestricted. Equation (7), rather than any supposed global $C^2(A)$ inheritance, is the input used to improve the auxiliary conjugate operator.

The physical domain comparison is

$$
D(\rho)\subset D(A),\qquad
\langle A\rangle^r\rho^{-r}\in\mathcal B,
\qquad 0\le r\le1.
\tag{8}
$$

The known $\rho^{1/2}\psi\in L^2$ estimate does not imply (2) through (8). The argument below obtains (2) by regularity in the conjugate-operator direction.

## Smooth auxiliary correction

Choose a real nonnegative even $\varphi\in C_c^\infty((-1,1))$ with integral one. Set

$$
S_\varepsilon(D)=
\int_{\mathbb R}\varphi(t)e^{i\varepsilon tG}De^{-i\varepsilon tG}\,dt,
\qquad
D_\varepsilon=F(H)S_\varepsilon(D)F(H).
\tag{9}
$$

This is a norm Bochner integral. Equation (7) gives

$$
\delta_\varepsilon:=\|S_\varepsilon(D)-D\|
\le C_\varphi\varepsilon^\alpha\longrightarrow0.
\tag{10}
$$

Differentiating the translated convolution kernel puts $S_\varepsilon(D)$ in $C^\infty(G)$ for each fixed $\varepsilon>0$. The commutator constants may grow as $\varepsilon\downarrow0$. Since $F(H)\in C^2(G)$,

$$
D_\varepsilon=D_\varepsilon^*\in\mathcal B\cap C^2(G).
\tag{11}
$$

The reinserted factor $F$ restores fixed compact Hamiltonian-energy support. It is not claimed that $D_\varepsilon\to D$ in norm: $FDF$ need not equal $D$ for the original smooth filter. The required comparison is inside its plateau.

Let $f$ be supported where $F=1$, and let $M$ bound the Hamiltonian energy on $\operatorname{supp}f$. On that spectral range,

$$
\begin{aligned}
f(H)i[H,D_\varepsilon-D]f(H)
&=f(H)i[H,S_\varepsilon(D)-D]f(H),\\
\left|
\left\langle v,
f(H)i[H,D_\varepsilon-D]f(H)v
\right\rangle
\right|
&\le 2M\delta_\varepsilon\,\|f(H)v\|^2.
\end{aligned}
\tag{12}
$$

The second line is simply the two terms of the commutator, with
$\|Hf(H)v\|\le M\|f(H)v\|$. It needs neither an unfiltered Hamiltonian bound nor regularity of the unsmoothed additional current.

Define the auxiliary self-adjoint generator

$$
\widetilde A_\varepsilon=G+D_\varepsilon,
\qquad D(\widetilde A_\varepsilon)=D(G).
\tag{13}
$$

On the same plateau,
$f(H)i[H,A_F]f(H)=f(H)i[H,G]f(H)$ as forms. Hence (6) and (12) give

$$
f(H)i[H,\widetilde A_\varepsilon]f(H)
\ge(c_U-2M\delta_\varepsilon)f(H)^2+K_U.
\tag{14}
$$

Fix $\varepsilon>0$ sufficiently small that $2M\delta_\varepsilon\le c_U/2$. The compact remainder is unchanged. The exact Hamiltonian has not changed at any step.

## Genuine second regularity

The unfiltered choice in (13) permits a simple resolvent calculation. For a bounded operator $T$ and a bounded self-adjoint $K$,

$$
C^1(G+K)=C^1(G),
\tag{15}
$$

because the two generator domains coincide and their weak commutators differ by the bounded operator $[T,K]$.

Let $R_z=(H-z)^{-1}$. By (6), $R_z\in C^2(G)$. On $D(G)$,

$$
[R_z,\widetilde A_\varepsilon]
=[R_z,G]+[R_z,D_\varepsilon].
\tag{16}
$$

The first term is $C^1(G)$, and the second is $C^1(G)$ by the product rule and (11). Equation (15) therefore puts their sum in $C^1(\widetilde A_\varepsilon)$. Consequently

$$
\boxed{H\in C^2(\widetilde A_\varepsilon).}
\tag{17}
$$

This is global resolvent $C^2$ regularity for the auxiliary unfiltered generator. No $C^2$ assertion for $F(H)GF(H)$ or for the original corrected current is used. The local Mourre form in (14) is bounded on its spectral band; the full unfiltered Hamiltonian commutator need not be a bounded Hilbert-space operator.

## Eigenvector domain

The external result used here is Møller–Westrich, [*Regularity of Eigenstates in Regular Mourre Theory*, arXiv:1006.0410v2, Theorem 1.6 and §6](https://arxiv.org/pdf/1006.0410v2), dated 2 July 2010. Its $k=1$ case puts an eigenvector in the conjugate-operator domain when the Hamiltonian has resolvent $C^2$ regularity and a compact-error Mourre estimate near its eigenvalue. Section 6 passes from the ordinary local estimate to the bounded-function version used by the theorem. This application does not require a strict estimate or absence of the eigenvalue.

All of those hypotheses are now present for $(H,\widetilde A_\varepsilon)$: self-adjointness follows from (13), regularity is (17), and (14) gives the local compact-error estimate on a neighborhood of every $e\in U$. The bounded rational regularizations of $H-e$ used in that theorem are $C^2(\widetilde A_\varepsilon)$ by resolvent calculus. Therefore

$$
H\psi=e\psi,\quad e\in U
\quad\Longrightarrow\quad
\psi\in D(\widetilde A_\varepsilon)=D(G).
\tag{18}
$$

To connect this with the original current, $F(H)\in C^1(G)$ preserves $D(G)$ and

$$
F(H)GF(H)u
=F(H)^2Gu+F(H)[G,F(H)]u,\qquad u\in D(G).
\tag{19}
$$

Approximate $u$ in the $G$ graph by the physical compact smooth core. The smooth spectral images of that core have the finite moments and local derivatives needed for the already realized product. Its right side converges by (19), so closedness of $A_F$ gives

$$
D(G)\subset D(A_F)=D(A).
\tag{20}
$$

For an eigenvector in the plateau, $A_F\psi=F(H)G\psi$. Combining (18) and (20) proves (2). This is an actual derivative-domain conclusion; it does not assert $\rho\psi\in L^2$.

Since $\Pi$ has finite rank and its full range satisfies (2),

$$
A\Pi\in\mathcal B,\qquad
\Pi A=(A\Pi)^*\in\mathcal B,\qquad
\Pi\in C^1(A).
\tag{21}
$$

Thus the domain obligation that prevented parent point compression has been supplied for the actual parent projection.

## Reduced current

Define on the full Hilbert space

$$
A_{\rm red}
=\bar\Pi A\bar\Pi
=A-\Pi A-A\Pi+\Pi A\Pi,
\qquad D(A_{\rm red})=D(A).
\tag{22}
$$

The difference from $A$ is a bounded self-adjoint finite-rank operator by (21). Hence $A_{\rm red}$ is self-adjoint. It annihilates $\Pi\mathcal H$ and strongly reduces $\bar\Pi\mathcal H$. Its restriction there is a self-adjoint conjugate operator for $H_{\rm red}=H|_{\bar\Pi\mathcal H}$.

For every nonreal $z$, $\Pi$ commutes with $R_z$. On the common generator domain the exact identity is

$$
[R_z,A_{\rm red}]
=\bar\Pi[R_z,A]\bar\Pi.
\tag{23}
$$

The bounded extension from the original resolvent commutator proves

$$
H\in C^1(A_{\rm red}),\qquad
B_{\rm red}=i[H,A_{\rm red}]=\bar\Pi B\bar\Pi\in\mathcal B.
\tag{24}
$$

The identities are understood first through the resolvent, so no unproved domain for $HA\Pi$ is inserted.

Choose the smooth local factor $\eta$ in (6), equal to one on a neighborhood of $I$ and supported in the fixed Dini plateau. Since $\Pi$ commutes with $\eta(H)$,

$$
M_{\rm red}
=\eta(H)B_{\rm red}\eta(H)
=\bar\Pi M_\eta\bar\Pi.
\tag{25}
$$

Equation (21) gives
$\|e^{itA}\bar\Pi e^{-itA}-\bar\Pi\|\le |t|\|[A,\Pi]\|$.
The product rule for the orbit of (25) therefore yields

$$
\|e^{itA}M_{\rm red}e^{-itA}-M_{\rm red}\|
\le
\|e^{itA}M_\eta e^{-itA}-M_\eta\|+C|t|.
\tag{26}
$$

Let $\Delta A=A_{\rm red}-A$. Bounded perturbation of the unitary group gives

$$
\|e^{itA_{\rm red}}-e^{itA}\|\le |t|\|\Delta A\|.
\tag{27}
$$

Equations (6), (26), and (27) prove the localized Dini condition for $(H_{\rm red},A_{\rm red}|_{\bar\Pi\mathcal H})$. No $D(A^2)$ hypothesis for the removed eigenvectors is needed: the proof uses the first domain in (21), the original localized Dini current, and the bounded difference of the two generators.

Compressing the original Mourre estimate gives

$$
\bar\Pi f(H)B_{\rm red}f(H)\bar\Pi
\ge c_U\bar\Pi f(H)^2\bar\Pi+\bar\Pi K_U\bar\Pi.
\tag{28}
$$

The last term is compact. For each $\lambda\in I$, the spectral projections of $H_{\rm red}$ onto shrinking intervals around $\lambda$ converge strongly to zero, since every parent atom in $J$ was removed. Their two-sided compression of the compact error tends to zero in norm. Thus (28) becomes strict on a sufficiently small neighborhood of each $\lambda$. A finite covering of $I$ gives the local strict estimates required by the [Dini-current Mourre criterion](local-mourre-dini-criterion.md).

It follows that for every $r>1/2$,

$$
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\left\|
\langle A_{\rm red}\rangle^{-r}
\bar\Pi(H-\lambda-i\mu)^{-1}\bar\Pi
\langle A_{\rm red}\rangle^{-r}
\right\|<\infty,
\tag{29}
$$

with norm-continuous reduced boundary values. Functional powers of $A_{\rm red}$ commute with $\bar\Pi$, as required for identifying this expression with the theorem on the reduced Hilbert space.

## Physical weight and scope

The bounded difference in (22) preserves the physical comparison:

$$
A_{\rm red}\rho^{-1}\in\mathcal B,\qquad
\langle A_{\rm red}\rangle^r\rho^{-r}\in\mathcal B,
\qquad 0\le r\le1.
\tag{30}
$$

The endpoint follows from (8) and boundedness of $\Delta A$; interpolation gives the remaining exponents. This step does not require $\Pi$ to preserve $D(\rho)$.

For $s>1/2$, choose $1/2<r\le\min\{s,1\}$ and put
$C_{r,s}=\langle A_{\rm red}\rangle^r\rho^{-s}$.
It is bounded by (30), and the exact factorization is

$$
\begin{aligned}
\rho^{-s}\bar\Pi(H-z)^{-1}\bar\Pi\rho^{-s}
={}&C_{r,s}^*
\left[
\langle A_{\rm red}\rangle^{-r}
\bar\Pi(H-z)^{-1}\bar\Pi
\langle A_{\rm red}\rangle^{-r}
\right]C_{r,s}.
\end{aligned}
\tag{31}
$$

Equations (29)–(31) prove (3) and its boundary continuity. Since $\Pi$ is an exact reducing point projection, spectral calculus identifies (31) with the pole subtraction in (4).

The auxiliary smoothing is used only to prove the true eigenspace domain (18). The reduced LAP itself uses the original corrected current and its already established Dini modulus. No reference Hamiltonian, displaced eigenvalue, penalty potential, additional channel truncation, or new high-energy tail is introduced.

At an actual cluster threshold the positive-speed estimate needed in (14) can fail. The present smoothing cannot change that zero-speed mechanism. Accordingly, neither (18) at threshold eigenvalues nor a reduced threshold LAP follows. The result also gives no information on whether the finite parent point projection is nonzero, and no bound on the entire positive point spectrum. It closes the parent-atom obstruction on each fixed nonthreshold neighborhood.
