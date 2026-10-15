# Growing energy smooth elimination

Date: 2026-10-16. Batch: 047. Status: a quantitative extension of the accepted smooth energy elimination. The complete child window, its angular multiplicity, the actual complementary inverse, and the compact normalization collar remain present. The constants below are polynomial in the stated window parameters after a polynomial choice of exterior radius. The exponents are deliberately not optimized. The unit [entry](../ENTRY.md) was read in full.

## Result

Let the complex energy set satisfy $|z|\le E$, with $E\ge1$. Retain the complete child spectral window $\Pi_\Lambda=\mathbf1_{[0,\Lambda]}(A)$ on the actual internal sum $\mu_2>2$, and take a fixed finite parent ordinary sum with third row greater than four. A designed buffer

$$
\Lambda\ge E+4\delta,\qquad \delta>0,
\tag{1}
$$

provides the high-child separation. Every eigenspace at or below the cutoff is retained in full. The number $\delta$ is chosen by the construction; it is not the minimum spacing between retained eigenvalues.

In the radial half-density identification put

$$
K_0=A_\Lambda-\frac12\partial_r^2+\frac{D}{2r^2},
\qquad d=\|D\|=(\ell_{\max}+3)(\ell_{\max}+4),
\qquad F_z=K_0-z+W_z.
\tag{2}
$$

The full retained angular and child space is used in (2). Let $\alpha=5/2$, $X_q=\{u:r^qu\in H^1_0\}$, and $Y_q=(X_{-q})^*$. Fix a finite weight range large enough for all compositions below; call its maximum absolute weight $Q$. All constants can depend on this fixed range and on a fixed finite source-word order $N$.

The quantitative conclusion is the following. There are polynomial upper budgets in $E,1+\Lambda,1+\ell_{\max},\delta,\delta^{-1}$ for the original gain norm $w_Q$, the annular four-power constant $a_N$, and their separated-support constants. After the exterior onset and smallness conditions specified below, the exact interaction

$$
V_{{\rm eff},z}=PW_z(I+E_zW_z)^{-1}P,
\qquad P=\phi(K_0),\qquad
E_z=\frac{1-\phi(K_0)^2}{K_0-z}
\tag{3}
$$

has the usable bounds (19)–(21) below. In particular its global four-weight constant is polynomial in those parameters and in $R_0$. Its four-weight constant includes the compact collar; it is not used to claim uniform $R_0^{-4}$ smallness. The actual inverse instead follows from the original $5/2$ gain and the explicit condition (24).

For fixed parent ordinary size $J$, the [child-window word bound](growing-child-window-word-bound.md) gives

$$
\ell_{\max}\le C\bigl(1+J+(1+\Lambda)^{3/2}\bigr).
\tag{4}
$$

Thus the bounds are polynomial in $E,\Lambda,J,\delta,\delta^{-1},R_0$ as well. With a fixed buffer, $\Lambda=E+O(1)$, and fixed $J$, one can choose $R_0$ polynomially in $E$ and obtain polynomial actual effective-interaction constants. No uniformity in an unrestricted growing parent label is silently imposed.

## Child and complementary budget

For a fixed list of child polynomial differential words define

$$
M_N(\Lambda)=1+\max_{|a|+|b|\le N}\|B^a\partial_B^b\Pi_\Lambda\|.
\tag{5}
$$

Increasing $N$ by a fixed amount includes every intermediate child word before final compression, every cutoff derivative, and any required local supremum norm. The cited child-window note gives $M_N(\Lambda)\le C_N(1+\Lambda)^{2N}$ for the displayed list; other fixed word lists have their corresponding fixed polynomial. These are operator-norm bounds and introduce no rank factor. The child Gram error is at most $C_N[(1+\Lambda)/R]^{2N}$. Its inverse square root and any fixed derivative family have polynomial bounds once $R\ge C_N(1+\Lambda)$.

The actual complementary-gap onset can also be made quantitative. In [local Schur comparison](threshold-local-schur-comparison.md), equations (19)–(24),

$$
\|Z_R\|\le C\bigl(R^{-3}+E_1/R\bigr).
\tag{6}
$$

Consequently $R\ge C(1+E_1)$ makes its inverse norm at most two. The same proof gives the one-sided lower comparison

$$
\mathfrak f_{E_1,R}[f]
\ge(1-\varepsilon_R)q_K[f]-E_1\|f\|^2-\varepsilon_R\|f\|^2,
\qquad \varepsilon_R=C(1+E_1)R^{-5/2}.
\tag{7}
$$

Only the lower comparison is needed here, so the boundary cokernel's nonnegative contribution causes no interior-support restriction. The upper bound on the relevant charge inverse in that proof suffices. Its constants use the fixed geometry and the uniform retained estimates on $\mu_2>2$.

For a vector in the actual global complementary space, the exact extraction identity in [global exterior Feshbach reduction](global-exterior-feshbach.md), equation (12), says $\Pi_\Lambda f=0$. Hence $q_K[f]\ge\Lambda\|f\|^2$. Set $E_1=E+2\delta$. Conditions

$$
R\ge C(1+E_1),\qquad
R\ge\left[\frac{C(1+E_1)(1+\Lambda)}{\delta}\right]^{2/5}
\tag{8}
$$

make the error in (7) smaller than the designed margin. The fixed regular region has the uniform growing gap $cR$ on ordinary third row greater than four; the noncommuting region has $V_4\ge cR^4$ and Yukawa size at most $CR$. Both are covered by the first condition in (8), with a larger fixed constant. The conic IMS cost is absorbed by $R\ge C\delta^{-1/2}$. The cutoff Gram condition above is additional. When comparing to the cut high-child annular block, impose the corresponding fixed-order cutoff graph error $\le c\delta$ as well; it is a polynomial condition because (5) bounds its coefficient and the error has an arbitrary prescribed inverse power of $R$.

These conditions prove the actual physical complementary gap at least $\delta$ above the energy set, after harmless enlargement of the constants. They do not use a hypothetical SU(2) gap immediately above one selected eigenvalue. If an open complex neighborhood is desired, reserve another fixed fraction of the same buffer.

Let $\mathcal D$ have the fixed physical form norm $(q_H+\|\cdot\|^2)^{1/2}$, and put

$$
\Gamma=1+\frac{E+1}{\delta}.
\tag{9}
$$

The complementary inverse has $\mathcal D^*\to\mathcal D$ norm at most $C\Gamma$. Indeed $q_H+\|u\|^2\le\Gamma\,[q_H-E\|u\|^2]$ on that complement. Conjugating by $r^q$ costs only $Cq^2/R_0^2$ in the real part, so the same bound holds for $|q|\le Q$ once $R_0\ge C_Q\delta^{-1/2}$. The separated-support exponent can be chosen

$$
\kappa=c\min(1,\sqrt\delta).
\tag{10}
$$

All weighted inverse factors thus cost a fixed power of $\Gamma$ and $1+\kappa^{-1}$. Energy derivatives, if requested to a fixed order, add only further powers of $\delta^{-1}$ and $\Gamma$.

The source proof of the annular four-power estimate uses a fixed finite number of words, the fast inverse bound $C/R$, and the high-child inverse just estimated. A center-angular derivative of order $j$ costs at most $C_j(1+\ell_{\max})^jR^{-j}$. Conversion from the full retained graph to the radial graph costs at most a fixed power of $1+\Lambda+d/R_0^2$. The normal-form child exponential is unitary; its parameter derivatives have polynomial bounds by the Duhamel formula for derivatives of a skew-adjoint exponential. Its radial flow has fixed, window-independent coefficients. Consequently, for one fixed sufficiently large $N$,

$$
\begin{aligned}
\|W_z\|_{X_q\to Y_{q+\alpha}}&\le w_Q,\\
|W_z[g,f]|&\le a_N R^{-4}\|g\|_{H^N}\|f\|_{H^N}
\quad\text{on a far compatible annulus},
\end{aligned}
\tag{11}
$$

where $w_Q,a_N$, and a common separated-annulus prefactor $s_Q$ are bounded by fixed polynomials in

$$
1+E+\Lambda+\ell_{\max}+\delta+\delta^{-1}+M_N(\Lambda).
\tag{12}
$$

One may enlarge these budgets using $R_0^{-1}\le1$, so they are independent of subsequent increases of $R_0$. The degrees in (12) are determined by the fixed finite word list, not by the dimension of the window. This assertion follows by tracking finite sums and products in the cited proofs: Gram inverses are uniformly bounded after their onset, the fast inverse contributes $R^{-1}$, the high-child inverse contributes (9), and exponential Schur sums contribute powers of (10). It is not an assertion of a Neumann expansion of the full fast inverse on arbitrary child vectors.

## Quantitative smooth filter

Set

$$
c=2+2Q^2/R_0^2,\qquad B_0=K_0+c,\qquad H=1+c+E+\Lambda.
\tag{13}
$$

Choose one fixed smooth cutoff profile equal to one on $[-c,S]$, where $S\ge\max(\Lambda,E+g)$, and zero above $S+g$, with $g\asymp H$ and $S=O(H)$. Its lower compact cutoff lies below $-c$ and is irrelevant to the spectrum. This is one energy-independent filter for the entire chosen window. On the nonzero numerator in (3), $|\lambda-z|\ge g$.

For an even scalar function define $\mathcal W_Q(f)=\int\langle t\rangle^{Q+1}|\widehat f(t)|\,dt$. If the integer $m>Q+2$, then

$$
\mathcal W_Q(f)\le C_Q\bigl(\|f\|_{L^1}+\|f^{(m)}\|_{L^1}\bigr).
$$

Apply this to

$$
f_n(s)=s^{2n}\phi(s^2-c),\qquad
k_z(s)=\frac{s^2[1-\phi(s^2-c)^2]}{s^2-c-z}-1.
$$

The wave propagator of $B_0$ has finite radial propagation speed and dimension-independent bounds on its energy space and dual. Radial weights on a propagation neighborhood grow by at most $C_Q\langle t\rangle^{Q+1}$. Positivity of $A_\Lambda,D$ makes these constants independent of $\Lambda,d$. Hence Fourier integration, followed by the coercive weighted inverse of $B_0$, gives

$$
\|E_z\|_{Y_q\to X_q}\le C_Q[1+\mathcal W_Q(k_z)].
$$

Under the relative padding $g\asymp H$, the rescaling $s=\sqrt H\,\sigma$ gives $f_n(s)=H^n F_n(\sigma)$ and $k_z(s)=K_z(\sigma)$ with uniformly bounded required scalar seminorms. Thus

$$
\boxed{
e_Q:=\sup_{z,|q|\le Q}\|E_z\|_{Y_q\to X_q}\le C_Q,
\qquad
p_Q:=\max\bigl(\|P\|_{X_q\to X_q},\|P\|_{Y_q\to Y_q}\bigr)\le C_QH.
}
\tag{14}
$$

The second bound follows from the smoothing estimate with $n=1$, inclusion, and duality. For a fixed $N\ge1$ and $n=\lceil(N+1)/2\rceil$,

$$
\boxed{
p_{N,Q}:=\sup_{|q|\le Q}\|P\|_{Y_q\to H^N_q}
\le C_{N,Q}(1+c+\Lambda+d/R_0^2)^{n-1}H^n.
}
\tag{15}
$$

The same bound holds with $L^2_q$ as input. To obtain (15), write $P=B_0^{-n}f_n(\sqrt {B_0})$ and apply ordinary weighted elliptic estimates successively. The centrifugal coefficient jets obey $\|\partial_r^j[D/(2r^2)]\|\le(j+1)!d/(2R_0^{j+2})$. Each extra elliptic step therefore costs at most $C_N(1+c+\Lambda+d/R_0^2)$. No weight is commuted through a higher Dirichlet operator-power domain, and $H^N_q$ imposes only the actual Dirichlet trace. This preserves the boundary convention of the accepted filtered-tail proof.

For a narrower prescribed transition of width $g$, the same argument is still usable: replace the right sides of (14)–(15) by the scalar Fourier budgets. For example with $M=1+c+\Lambda+E+g$,

$$
\mathcal W_Q(f_n)\le C M^{n+m+1}(1+g^{-1})^m,
\qquad
1+\mathcal W_Q(k_z)\le C M^{m+3}(1+g^{-1})^{m+1}.
\tag{16}
$$

Thus smooth energy elimination does not introduce a hidden retained-level denominator even without relative padding.

## Actual four-weight constant

Let the normal-form transition end at $R_c\le C R_0$. A usable global finite-derivative constant is

$$
A_{N,Q}=C_{N,Q}\left[a_N+R_c^{3/2}w_Q+s_Q\Psi_Q(\kappa)\right],
\qquad
\Psi_Q(\kappa)=\sum_{j\ge0}(1+j)^{2\lceil Q\rceil+8}e^{-\kappa j}.
\tag{17}
$$

Here $\Psi_Q(\kappa)\le C_Q(1+\kappa^{-1})^{2\lceil Q\rceil+9}$. The first term is the neighboring far-annulus estimate. The second converts the original $5/2$ estimate on the compact collar to four weights. On separated dyadic annuli, their largest radius is controlled by their distance; the polynomial reweighting is absorbed by the displayed exponential sum. This proves the finite-derivative form bound with constant $A_{N,Q}$ and hence

$$
\|PW_zP\|_{X_q\to Y_{q+4}}
\le A_{N,Q}\,p_{N,Q}^2.
\tag{18}
$$

Choose the weight range in these formulas to include every intermediate weight through $q+5$. The same convention applies to its reflected range needed for (18). The constants absorb the fixed inclusions between the $X,Y,L^2$ scales.

Put

$$
\vartheta=C_Q e_Qw_QR_0^{-5/2}<1,
\qquad \mathfrak d=(1-\vartheta)^{-1}.
$$

The exact elliptic factors $D_z=(I+E_zW_z)^{-1}$ and $D_{L,z}=(I+W_zE_z)^{-1}$ have norm at most $\mathfrak d$ on their respective weighted scales. The gain norms are therefore

$$
\boxed{
\|V_{{\rm eff},z}\|_{X_q\to Y_{q+5/2}}
\le p_Q^2w_Q\mathfrak d,
}
\tag{19}
$$

$$
\boxed{
C_5:=\|V_{{\rm eff},z}-PW_zP\|_{X_q\to Y_{q+5}}
\le p_Q^2w_Q^2e_Q\mathfrak d,
}
\tag{20}
$$

$$
\boxed{
C_4:=\|V_{{\rm eff},z}\|_{X_q\to Y_{q+4}}
\le A_{N,Q}p_{N,Q}^2+C_QR_0^{-1}p_Q^2w_Q^2e_Q\mathfrak d.
}
\tag{21}
$$

For (20), use the exact correction $-PW_zE_zD_{L,z}W_zP$. Its two $W_z$ factors each gain $5/2$ weights. The final inclusion from five to four weights has norm $O(R_0^{-1})$, giving (21). These are actual operator bounds, including mixed radial momenta and the complete high-child response. Under (14)–(15) and $\vartheta\le1/2$, every displayed factor is polynomial in the parameters already listed.

## Square-integrable output

The same constants give a stronger output space needed in a free-kernel pairing. Let $p_{1,Q}$ be (15) with $N=1$. Since the filtered first term in (18) actually maps $L^2_q$ to $L^2_{q+4}$, and the correction has a smooth $P$ at its output,

$$
\boxed{\begin{aligned}
\|V_{{\rm eff},z}\|_{X_q\to L^2_{q+5/2}}
&\le p_{1,Q}p_Qw_Q\mathfrak d,\\
\|V_{{\rm eff},z}-PW_zP\|_{X_q\to L^2_{q+5}}
&\le p_{1,Q}p_Qw_Q^2e_Q\mathfrak d,\\
C_4^{(2)}:=\|V_{{\rm eff},z}\|_{X_q\to L^2_{q+4}}
&\le A_{N,Q}p_{N,Q}^2+C_QR_0^{-1}p_{1,Q}p_Qw_Q^2e_Q\mathfrak d.
\end{aligned}}
\tag{21a}
$$

No output regularity of an unfiltered $W_z$ is used. In the second line the last map is precisely $P:Y_{q+5}\to L^2_{q+5}$, whereas the input map is $P:X_q\to X_q$.

For a physical retained source $C_z\in Y_t$, its actual transformed source obeys

$$
S_z=P D_{L,z}C_z\in L^2_t,\qquad
\|S_z\|_{L^2_t}\le p_{1,Q}\mathfrak d\|C_z\|_{Y_t}.
\tag{21b}
$$

If $u_z=F_{{\rm eff},z}^{-1}S_z\in X_{-s}$, the corrected free source $j_z=S_z-V_{{\rm eff},z}u_z$ consequently satisfies, for $t\le4-s$,

$$
\|j_z\|_{L^2_t}
\le p_{1,Q}\mathfrak d\|C_z\|_{Y_t}
+C_4^{(2)}R_0^{t+s-4}\|u_z\|_{X_{-s}}.
\tag{21c}
$$

In particular one may take $2<t<4-s$. This permits the free derivative pairing on its sharper $L^2_t\to L^2_{-t}$ scale, including any angular improvement proved on that scale, while the actual solution is constructed on the original form scale. It does not assert that the general form lift preserves that angular improvement.

## Exterior inverse smallness

Fix $1<s<5/4$. The uniform free radial bound supplied by [uniform free radial derivative](uniform-free-radial-derivative.md) has

$$
\|G_0^\pm(z)\|_{Y_s\to X_{-s}}
\le K_sR_0^{2-2s},\qquad K_s\le C_s(1+E+\Lambda).
\tag{22}
$$

Its underlying weighted $L^2$ constant is $2/\sqrt{(2s-1)(2s-2)}$, from the uniform kernel bound $2r_<$. It is uniform over centrifugal degree and every open, threshold, and closed channel; direct summation takes the supremum and introduces no multiplicity factor.

Equations (19) and (22) give

$$
\|G_0^\pm V_{{\rm eff},z}\|_{X_{-s}\to X_{-s}}
\le C_sK_s p_Q^2w_Q\mathfrak d\,R_0^{-1/2}.
\tag{23}
$$

One explicit sufficient choice, in addition to the geometric, Gram, and gap onset conditions above, is

$$
\boxed{
R_0^{5/2}\ge2C_Qe_Qw_Q,
\qquad
R_0^{1/2}\ge4C_sK_sp_Q^2w_Q.
}
\tag{24}
$$

Then $\mathfrak d\le2$, the low inverse Neumann factor has norm at most two, and

$$
\|F_{{\rm eff},z}^{-1}\|_{Y_s\to X_{-s}}
\le2K_sR_0^{2-2s}.
\tag{25}
$$

There is no circular radius choice: in (14)–(15), $c\le2+2Q^2$ and $d/R_0^2\le d$ for $R_0\ge1$, and (12) provides radius-independent upper budgets for $w_Q$. Using these upper budgets in (24) gives a polynomial radius choice. With relative padding, the second condition has the transparent coarse form $R_0^{1/2}\ge C_sH^3w_Q$.

The accepted exact reconstruction remains

$$
F_z^{-1}=D_zE_z+D_zP F_{{\rm eff},z}^{-1}P D_{L,z}.
\tag{26}
$$

In particular its $Y_s\to X_{-s}$ norm is bounded by

$$
C_s\mathfrak d e_QR_0^{-2s}
+2\mathfrak d^2p_Q^2K_sR_0^{2-2s}.
\tag{27}
$$

All physical incoming and outgoing boundary values use the same constants. The filter algebra, the source factors, and the nonlocal high-energy correction are unchanged. The polynomial estimates give no continuation through the physical cut, no removal of a core matching zero, and no positive-point-spectrum existence or absence theorem. A polynomial upper bound also does not alone show that an error evaluated at an energy-dependent resolution tends to zero; that comparison must use its actual exponent and source normalization.
