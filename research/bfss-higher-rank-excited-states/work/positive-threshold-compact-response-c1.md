# Positive threshold compact response derivative

Date: 2026-10-16. Batch: 046. Status: a continuously differentiable actual compact-source exterior response through a positive child threshold, separately on each physical side, and a uniform linear bound in the spectral height. The proof uses the global four-weight effective interaction and an exact finite-difference identity. No additional radial interaction coefficient or continuation is assumed. The deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full.

## Result

Use the exact effective equation and compact-source representation of [smooth energy elimination](positive-threshold-smooth-energy-elimination.md):

$$
F_z=K_0-z+V_z,\qquad G_z=F_z^{-1},\qquad R_z=(K_0-z)^{-1},
\tag{1}
$$

where $V_z=V_{{\rm eff},z}$, and

$$
\mathcal B(z)=\mathcal E(z)+S(\bar z)^*G_zS(z).
\tag{2}
$$

Here $\mathcal E(z)$ is the exact holomorphic elliptic source response, including any already reconstructed complementary source term. The column $S(z)$ is the actual transformed source. It is holomorphic and belongs to every prescribed finite weighted source space; it need not have compact support. For a fixed retained collar column $S_c$, the energy-elimination contribution is explicitly

$$
\mathcal E(z)=S_c^*H_zS_c,\qquad
S(z)=P D_{L,z}S_c.
\tag{3}
$$

For a compact source $s=(s_P,s_Q)$ in the full physical exterior, first use its actual complementary reconstruction and normal-form congruence:

$$
\begin{aligned}
S_c(z)&=B_{\rm nf}^*\bigl[s_P-b^*R_Q(z)s_Q\bigr],\\
\mathcal E(z)&=s_Q^*R_Q(z)s_Q
+S_c(\bar z)^*H_zS_c(z),\\
S(z)&=P D_{L,z}S_c(z).
\end{aligned}
\tag{3a}
$$

The column $S_c(z)$ generally has a tail. Its established rapid weighted bounds and holomorphy are retained in (3a); neither its tail nor the complementary response is dropped. Here $B_{\rm nf}$ denotes the collar-preserving normal-form isomorphism, while $H_z,D_{L,z},P$ are the exact smooth-energy factors of the preceding batch.

Fix the sufficiently distant exterior, finite ordinary sector, complete finite child window, and a closed real interval $J$ about a positive threshold $\tau$ within the established exterior inverse neighborhood. All admitted lower open channels remain present. On each physical half-neighborhood, the function (2) is holomorphic in its interior and has a continuously extending complex derivative on its closure. In particular its two real boundary functions are $C^1$ through $\tau$ and

$$
\boxed{
\sup_{E\in J}\|\mathcal B(E\pm i\eta)-\mathcal B^\pm(E)\|
\le C_J\eta,\qquad 0\le\eta\le\eta_J.
}
\tag{4}
$$

Shrink $J$ and the height if necessary so their vertical segments remain in the chosen neighborhood. The constant depends on the fixed threshold neighborhood, complete finite child and angular window, source column, complementary gap, and chosen inner exterior collar. No bound uniform in a growing parent energy or growing channel window is asserted. The two boundary values and their derivatives can differ because lower channels are open.

The crucial gain is in the corrected source $S-VG S$. Differentiating the inverse on its original symmetric weight is unnecessary for (4).

## Actual input

Use the form spaces

$$
X_a=H^1_a,\qquad Y_a=(X_{-a})^*.
$$

Choose once

$$
1<s_0<\frac54,\qquad q=4-s_0>\frac{11}{4}>2.
\tag{5}
$$

The actual energy elimination gives

$$
\begin{aligned}
G_z&:Y_{s_0}\longrightarrow X_{-s_0},
&&\text{bounded and norm-continuous on each closed physical half-neighborhood},\\
V_z&:X_{-s_0}\longrightarrow Y_q,
&&\text{uniformly bounded and holomorphic across the real interval}.
\end{aligned}
\tag{6}
$$

The second line is the proved four-weight gain, not an unrestricted four-weight claim for the original unfiltered interaction. Its derivative has the same gain. To make the topology explicit, the uniform four-weight bound on a slightly larger complex neighborhood, together with the existing holomorphy in the weaker form topology, gives the stronger-space Cauchy integral and hence holomorphy and locally uniform derivative bounds in $\mathcal B(X_{-s_0},Y_q)$. This uses the complementary spectral gap and does not differentiate a physical resolvent boundary value.

The interaction and inverse obey the physical reflection relations

$$
V_z^*=V_{\bar z},\qquad G_z^*=G_{\bar z}.
\tag{7}
$$

## Free derivative

The finite free radial channels have centrifugal indices $\nu=\ell+7/2\ge7/2$ and a fixed inner Dirichlet boundary. The companion [free radial energy regularity](free-radial-energy-regularity.md) gives the more general asymmetric estimate; the symmetric first-derivative instance needed here is derived below. Their free inverse satisfies

$$
\boxed{
R_z'\in\mathcal B(Y_q,X_{-q}),\qquad q>2,
}
\tag{8}
$$

uniformly and norm-continuously on each closed physical half-neighborhood through the channel openings. No positive lower bound on the opening channel momentum is required.

For clarity, the integrability behind (8) is elementary once the fixed-channel Green kernel is differentiated. If $a=\min(r,t)$, $b=\max(r,t)$ and the inner radius is at least one, its first energy derivative obeys the uniform envelope

$$
|\partial_zR_z(r,t)|\le C a^2b.
\tag{9}
$$

Here is a direct fixed-channel derivation. Set $k^2=2(z-\tau)$ with the physical outgoing choice, and take $r\le t$. The Dirichlet kernel is

$$
R_z(r,t)=i\pi\sqrt{rt}\left[
J_\nu(kr)-\frac{J_\nu(kR_0)}{H^{(1)}_\nu(kR_0)}H^{(1)}_\nu(kr)
\right]H^{(1)}_\nu(kt).
$$

Near zero, write $J_\nu(w)=w^\nu j(w)$ and $H^{(1)}_\nu(w)=w^{-\nu}h(w)$, with $j,h$ bounded, $j',h'=O(w)$ and $h(0)\ne0$. Also $J_\nu(kR_0)/H^{(1)}_\nu(kR_0)=k^{2\nu}A(k)$, where $A$ and its first energy derivative are bounded. The three regions $|kt|\le1$, $|kr|\le1\le|kt|$, and $1\le|kr|\le|kt|$ bound the energy derivative of the regular term respectively by

$$
\begin{aligned}
&C r^{\nu+1/2}t^{1/2-\nu}(r^2+t^2),\\
&C r^{\nu+1/2}t|k|^{\nu-3/2},\\
&C\bigl((r+t)|k|^{-2}+|k|^{-3}\bigr).
\end{aligned}
$$

Each is at most $Cr^2t$; the physical exponential factors in the latter two regions are at most one. The boundary correction has the corresponding bounds $C_{R_0}(rt)^{1/2-\nu}(1+r^2+t^2)$, $C_{R_0}r^{1/2-\nu}t|k|^{\nu-3/2}$, and $C_{R_0}((r+t)|k|^{2\nu-2}+|k|^{2\nu-3})$, again bounded by $C_{R_0}r^2t$. These normalized expansions also give pointwise continuous derivative limits at the opening. Reflection gives the incoming statement. For a lower open channel bounded away from its opening, the stronger envelope $C(1+r+t)$ is sufficient. Closed channels in the chosen neighborhood have the usual decaying kernel.

The weighted square integral of (9) on $r\le t$ is bounded by

$$
\int_{R_0}^{\infty}\!r^{4-2q}
\int_r^{\infty}\!t^{2-2q}\,dt\,dr
=\frac1{2q-3}\int_{R_0}^{\infty}r^{7-4q}\,dr<\infty
\quad(q>2).
\tag{10}
$$

The other half is identical. Thus the differentiated weighted $L^2$ kernel is Hilbert--Schmidt, and dominated convergence gives its norm continuity. The form-space lift avoids differentiated spatial kernels. Choose $c$ sufficiently large for the fixed weights and set $B=K_0+c$. Weighted massive ellipticity gives $B^{-1}:Y_a\to X_a$ for the finitely many weights needed here. The exact spectral identity

$$
R_z'=B^{-1}\bigl[I+2(z+c)R_z+(z+c)^2R_z'\bigr]B^{-1}
$$

then proves (8): inside the brackets use the just established $L^2_q\to L^2_{-q}$ derivative bound, the free kernel bound $|R_z(r,t)|\le C\min(r,t)$, and the embedding $L^2_q\hookrightarrow L^2_{-q}$. The outer inverses map $Y_q$ into $L^2_q$ and $L^2_{-q}$ into $X_{-q}$. In particular

$$
\frac{R_z-R_w}{z-w}\longrightarrow R_w'
\quad\text{in }\mathcal B(Y_q,X_{-q})
\tag{11}
$$

as $z\to w$ within one closed physical half-neighborhood. This follows first by integrating the holomorphic derivative on an interior segment and then by the continuous boundary extension. At a boundary point it describes that side's derivative, not a continuation to the other half-plane.

One can also use asymmetric weights in (9): the sufficient conditions are $s,t>3/2$ and $s+t>4$. The compact-response argument below only needs the symmetric instance (8).

## Corrected source

Initially take a fixed rapidly decreasing column $S$ and set

$$
u_z=G_zS,\qquad j_z=S-V_zu_z.
\tag{12}
$$

Then the actual equation gives $u_z=R_zj_z$, with no truncation of the interaction. Equations (5)--(6) imply

$$
\boxed{
u_z\in X_{-s_0},\qquad j_z\in Y_q,
}
\tag{13}
$$

continuously and uniformly on each closed half-neighborhood. The same statement holds for the reflected fields at $\bar z$. This is where the compact or rapidly decreasing physical source matters: it contributes no loss to the stronger space in (13).

Although $u_z$ may have nondecaying outgoing components in lower open channels, the forcing $j_z$ has the stronger weight. The derivative calculation uses that forcing on both sides of $R_z'$.

## Exact finite difference

For two energies $z,w$ on the same physical side, the following identity is exact:

$$
\boxed{
G_z-G_w
=(I-G_wV_w)(R_z-R_w)(I-V_zG_z)
-G_w(V_z-V_w)G_z.
}
\tag{14}
$$

For example, $I-G_wV_w=G_w(K_0-w)$ and $I-V_zG_z=(K_0-z)G_z$. Their middle product reduces to

$$
(K_0-w)(R_z-R_w)(K_0-z)=(z-w)I,
$$

which proves (14) by the ordinary inverse identity. This derivation starts off the spectrum; all source-sandwiched expressions extend by (6), (8), and (13).

Using the reflected bra from (7), the fixed-source version of (14) is

$$
\boxed{
S^*(G_z-G_w)S
=j_{\bar w}^*(R_z-R_w)j_z
-u_{\bar w}^*(V_z-V_w)u_z.
}
\tag{15}
$$

Every displayed pairing has a continuous weighted meaning. In the first term the two source factors lie in $Y_q$. In the second, $V_z-V_w$ maps $X_{-s_0}$ to $Y_q\hookrightarrow Y_{s_0}$, because $q>s_0$.

Divide (15) by $z-w$ and use (11)--(13). The limit is

$$
\boxed{
\partial_z(S^*G_zS)
=j_{\bar z}^*R_z'j_z-u_{\bar z}^*V_z'u_z.
}
\tag{16}
$$

Its right side is continuous up to either real boundary. The finite-difference argument proves differentiability without first assuming differentiability of $u_z$ or $j_z$.

## Reflected varying source

Restore the actual holomorphic $S(z)$ from (2), and define

$$
u_z=G_zS(z),\qquad j_z=S(z)-V_zu_z.
\tag{17}
$$

The same continuity and weight gain apply. Freezing the source in (15) and using the ordinary product rule for its holomorphic variation gives the full derivative

$$
\boxed{\begin{aligned}
\mathcal B'(z)={}&\mathcal E'(z)
+S'(\bar z)^*u_z+u_{\bar z}^*S'(z)\\
&+j_{\bar z}^*R_z'j_z-u_{\bar z}^*V_z'u_z.
\end{aligned}}
\tag{18}
$$

The notation $S'(\bar z)^*$ means the derivative of the holomorphic reflected row $S(\bar z)^*$ with respect to $z$. Every factor is the actual one in the exact energy-elimination formula. In particular (18) retains the derivative of the elliptic term, both derivatives of the source dressing, and the derivative of the effective interaction.

The derivative is uniformly bounded on a smaller closed half-neighborhood. For an explicit height constant, put

$$
\begin{aligned}
M_G&=\sup_z\|G_z\|_{Y_{s_0}\to X_{-s_0}},&
M_{S,a}&=\sup_z\|S(z)\|_{Y_a},\\
C_{V,4}&=\sup_z\|V_z\|_{X_{-s_0}\to Y_q},&
M_u&=M_GM_{S,s_0},\\
M_j&=M_{S,q}+C_{V,4}M_u.
\end{aligned}
$$

The suprema include both reflected physical sides. Write $C_{R'}=\sup_z\|R_z'\|_{Y_q\to X_{-q}}$, $C_{V'}=\sup_z\|V_z'\|_{X_{-s_0}\to Y_{s_0}}$, $M_{S'}=\sup_z\|S'(z)\|_{Y_{s_0}}$ and $M_{\mathcal E'}=\sup_z\|\mathcal E'(z)\|$. Then

$$
\|\mathcal B'(z)\|
\le M_{\mathcal E'}+2M_{S'}M_u
+C_{R'}M_j^2+C_{V'}M_u^2,
\tag{19}
$$

where the $Y_q\hookrightarrow Y_{s_0}$ embedding is included in $C_{V'}$. For a fixed source the two $M_{S'}$ terms vanish. Integrating (18) on the vertical segment from $E$ to $E\pm i\eta$ proves (4), with the right side of (19) as an admissible constant. More generally, the response is locally Lipschitz between two points of the same closed half-neighborhood whenever their connecting segment remains in it.

## Scope

The formal identity $G_z'=G_z(I-V_z')G_z$ does not by itself justify an absolutely convergent integral of two full lower-open fields at the real boundary. Formula (18) resolves that issue by retaining the oscillatory free contribution as the bounded weighted derivative $R_z'$, sandwiched between the better corrected sources. It does not discard any lower open channel or replace the incoming reflected bra by an outgoing one.

The result concerns the actual regular exterior compact-source response, including its elliptic and source corrections. A subsequent core matching inverse can still have a genuine eigenvalue zero; (4) does not remove such a pole. The exterior constant $M_G$ comes from the established Neumann construction at the fixed window and inner collar; it contains no growing-parent-energy uniformity. No $C^2$ conclusion, angular-uniform estimate, continuation through the cut, or positive-eigenvalue exclusion is established here. The argument needs only the proved four-weight effective interaction, the already available physical weighted continuity, and the explicit finite-channel free derivative.
