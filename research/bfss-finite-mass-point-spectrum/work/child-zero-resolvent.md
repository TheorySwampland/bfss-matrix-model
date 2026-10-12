# Child zero resolvent

## Result

The actual physical $SU(2)$ continuous resolvent remains bounded down to zero child energy after removing its stipulated ground state. No Schwartz assumption on that state is required.

Let $H=H_2=Q^2$, let $P_0=|\Omega_2\rangle\langle\Omega_2|$ be its stipulated full zero projection, and let $P_c=1-P_{\mathrm{pp}}$. Fix $0<E<E_*$. The [rank-two point theorem](forest-channel-propagation.md) makes the sum of all positive eigenspaces in $(0,E_*]$ finite dimensional. Define

$$
P_*=P_0+\mathbf1_{(0,E_*]}(H)P_{\mathrm{pp}},
\qquad \Pi=1-P_*.
\tag{1}
$$

For every $3/2<\sigma<2$, both

$$
(H-\lambda\mp i0)^{-1}\Pi,
\qquad R_c(\lambda\pm i0):=(H-\lambda\mp i0)^{-1}P_c
\tag{2}
$$

are uniformly bounded operators $L^2_\sigma\to L^2_{-\sigma}$ on $0<\lambda\le E$. They have a common operator-norm limit at $\lambda=0$, also equal to the limit from negative Hamiltonian energies. In particular, for each fixed bounded compact physical cutoff $\chi$,

$$
\boxed{
\sup_{0\le\lambda\le E}
\|\chi R_c(\lambda\pm i0)\chi\|<\infty.
}
\tag{3}
$$

Here the expression at zero denotes this weighted threshold limit, not a bounded inverse on the unweighted physical Hilbert space. The proof also gives the critical zero-energy estimate

$$
\boxed{
R_c(0):L^2_1\longrightarrow L^2_{-1}
\quad\text{bounded},\qquad
\|\chi_LR_c(0)\chi_L\|\le CL^2,
}
\tag{4}
$$

when $0\le\chi_L\le1$ is supported in $r\le cL$ and $L\ge1$. The uniform estimate over the entire interval supplied by this proof is the weaker $C_\delta L^{3+2\delta}$, for any $0<\delta<1/2$. It does not establish an $O(L^2)$ bound uniformly for all positive energies.

The actual ground input used below is only

$$
\Omega_2\in L^2_a\quad(a<5/2),
\qquad\text{in particular }\Omega_2\in L^2_2,
\tag{5}
$$

from the [accepted ground moment](ground-measure.md). The proof uses exponents below two, and the critical argument uses only the first weighted $L^2$ moment. All constants are at fixed rank and fixed finite energy. This is an extension of [Child resolvent regularity](child-resolvent-regularity.md), not a claim of a continuous spectral gap. Written 2026-10-12, seventeenth batch.

## Free threshold estimate

Use the free center charge $D$ on the constant-Weyl reducing subspace, with $D^2=-\Delta_b/2$ in dimension nine. Put $R_0(z)=(D-z)^{-1}$. The following estimates hold uniformly for complex $z\to0$ and for both real boundary values:

$$
\boxed{
\|R_0(z)-D^{-1}\|_{L^2_s\to L^2_{-s}}
\le C_s|z|^{2s-1},\qquad \tfrac12<s<1,
}
\tag{6}
$$

and

$$
\boxed{
\|R_0'(z)-D^{-2}-2zD^{-3}\|_{L^2_t\to L^2_{-t}}
\le C_t|z|^{2t-2},\qquad \tfrac32<t<2.
}
\tag{7}
$$

In particular, $R_0'(z)$ has the same norm limit $D^{-2}$ from every direction at zero. These are free Fourier multiplier statements; $D^{-j}$ here denotes the indicated homogeneous multiplier between weighted spaces.

Here is a proof that keeps the shrinking energy shell under control. We use the fractional Hardy inequality in Fourier space,

$$
\int|p|^{-2a}|\widehat f(p)|^2\,dp
\le C_a\||b|^af\|^2,
\qquad 0<a<9/2.
\tag{8}
$$

This standard inequality is recorded, with its full range $0<2a<d$, in Frank--Lieb--Seiringer, [Hardy-Lieb-Thirring inequalities for fractional Schrödinger operators](https://arxiv.org/pdf/math/0610593), equation (2.1). Only this free Hardy inequality is used from that paper.

Set $\rho=|z|$ and split Fourier space into $|p|\lesssim\rho$ and $|p|\gtrsim\rho$, with the latter beginning at a fixed sufficiently large multiple of $\rho$. On the low part dilate $p=\rho\xi$. The rescaled spectral parameter $z/\rho$ lies on the closed unit semicircles. The fixed-shell resolvent form is bounded on $H^s\times H^s$ for $s>1/2$; its derivative form is bounded on $H^t\times H^t$ for $t>3/2$. These are precisely the normal-shell trace and differentiated Cauchy-transform estimates proved in the previous note. Away from the real points of the unit semicircles the ordinary resolvent bound suffices.

Multiplication by a fixed compact Fourier cutoff maps $\dot H^a$ to $H^a$ for $0<a<9/2$; the local zeroth-order term follows from (8), and the derivative terms follow by the product rule and its fractional version. Scaling the two inputs therefore gives a low-frequency bound $C\rho^{2s-1}$ for an order-minus-one multiplier, and $C\rho^{2t-2}$ for an order-minus-two multiplier. The low-frequency subtracted terms $D^{-1}$, $D^{-2}$, and $2zD^{-3}$ satisfy the same bounds by (8).

On the high part, the symbol $d(p)$ satisfies $d(p)^2=|p|^2/2$, so matrix resolvent algebra gives

$$
\begin{aligned}
\|(d(p)-z)^{-1}-d(p)^{-1}\|
&\le C\rho |p|^{-2}
\le C\rho^{2s-1}|p|^{-2s},\\
\|(d(p)-z)^{-2}-d(p)^{-2}-2zd(p)^{-3}\|
&\le C\rho^2|p|^{-4}
\le C\rho^{2t-2}|p|^{-2t}.
\end{aligned}
\tag{9}
$$

Cauchy--Schwarz and (8) prove the high-frequency bounds. The subtracted $D^{-2}$ and $D^{-3}$ forms are bounded using (8) at orders one and three halves, respectively. This proves (6)--(7), uniformly in the argument of $z$.

As a primary-source check on the undifferentiated conclusion, Erdoğan--Goldberg--Green give the free massless bound uniformly for all nonzero energies in equation (3.6), and establish its zero-energy norm limit in Section 4 after equation (4.9) of [Limiting absorption principle and Strichartz estimates for Dirac operators in two and higher dimensions](https://arxiv.org/html/1706.05257). The argument above additionally supplies the complex-parameter and derivative estimates used here.

## Zero kernel

Use the actual comparison maps

$$
T=I^*F_f,\quad J=T^*,\quad E=DT-TQ,\quad W=1-JT.
\tag{10}
$$

Their exact definitions retain the core, fixed fast gates, symmetric connection, and actual Gram operator. The forced solution estimate from the preceding note is

$$
\|Eu\|_{5/2-s}+\|Wu\|_{3/2-s}
+\|Tu\|_{H^1_{-s}}
\le C_s\bigl(\|u\|_{-s}+\|g\|_{1-s}\bigr),
\quad (Q-z)u=g.
\tag{11}
$$

Its proof uses a bounded spectral parameter, not a positive lower bound for $|z|$. Its weak equation remains

$$
q_H(\phi,u)-z^2\langle\phi,u\rangle
=\langle Q\phi,g\rangle+z\langle\phi,g\rangle,
\tag{12}
$$

so it imposes no derivative of $g$.

Suppose $Qu=0$ distributionally and $u\in L^2_{-s}$, with $1/2<s<3/4$. A physical radial cutoff $\theta_L$ gives a charge-domain vector $\theta_Lu$ and source $[Q,\theta_L]u$. Its required norm obeys

$$
\|\langle r\rangle^{1-s}[Q,\theta_L]u\|
\le C\|\mathbf1_{A_L}\langle r\rangle^{-s}u\|
\longrightarrow0.
\tag{13}
$$

Apply (11), then use radial locality and Fatou. It follows that $h=Eu\in L^2_{5/2-s}\subset L^2_1$ and $w=Wu\in L^2_{3/2-s}\subset L^2$. The free equation is $D(Tu)=h$.

Ordinary Fourier-space Hardy in dimension nine gives

$$
\|D^{-1}h\|_2
\le\frac{2\sqrt2}{7}\||b|h\|_2.
\tag{14}
$$

The distribution $Tu-D^{-1}h$ solves the homogeneous free equation and belongs to $L^2_{-s}$. Its Fourier transform is supported at $p=0$, because $d(p)$ is invertible elsewhere. It is therefore a polynomial in $b$. No nonzero polynomial belongs to $L^2_{-s}(\mathbb R^9)$ for $s<9/2$, so this difference vanishes. Thus $Tu\in L^2$. Exact reconstruction $u=JTu+Wu$ gives $u\in L^2$, and the canonical maximal charge-domain characterization gives

$$
\boxed{
Qu=0,\ u\in L^2_{-s},\quad\tfrac12<s<\tfrac34
\quad\Longrightarrow\quad u\in\ker H=\operatorname{ran}P_0.
}
\tag{15}
$$

At zero no flux calculation, outgoing condition, or energy-shell trace condition is needed.

## Reduced charge absorption

Fix $1/2<s<3/4$. The original all-form annular estimates, before the forced improvement, are enough to retain a compact core uniformly near zero. For an actual resolvent solution $(Q-z)u=g$ they give

$$
\begin{aligned}
\|\mathbf1_{b>L}Eu\|_s
&\le CL^{2s-3/2}\|u\|_{-s}+C\|g\|_s,\\
\|\mathbf1_{r>L}Wu\|_{-s}
&\le CL^{-1/2}\bigl(\|u\|_{-s}+\|g\|_s\bigr).
\end{aligned}
\tag{16}
$$

For the first estimate, the annular $E$ bound is $L^{-3/2}$ times the local charge graph norm; changing the input weight $-s$ to output weight $s$ produces the factor $L^{2s-3/2}$. The second comes from the all-form half-power reconstruction gain. Inside a fixed ball, radial locality and $Qu=zu+g$ bound all terms by $C_L(\|\chi_*u\|+\|g\|_s)$.

The actual free equation is $Tu=R_0(z)(Tg+Eu)$. Use the uniform free bound (6), weighted boundedness of $T,J$, and reconstruction. Since $2s-3/2<0$, enlarge $L$ to absorb both exterior factors in (16). This proves the uniform a priori estimate

$$
\boxed{
\|u\|_{-s}\le C\bigl(\|g\|_s+\|\chi_*u\|\bigr)
}
\tag{17}
$$

with one fixed compact physical cutoff. It does not discard the core or assert compactness of an unrestricted error-resolvent product.

Now take $u=(Q-z)^{-1}\Pi f$. Since $P_*$ has the ground vector (5) and finitely many Schwartz positive eigenvectors, $\Pi$ is bounded on $L^2_s$. If the uniform reduced estimate failed as $z\to0$, normalize a sequence so that $\|u_n\|_{-s}=1$ and $\|f_n\|_s\to0$. Equation (17) forces a nonzero amount of mass in a fixed ball. Local physical charge regularity and Rellich compactness give a nonzero strong local limit $u$, with $Qu=0$ and $u\in L^2_{-s}$.

Ground-state orthogonality passes to this limit: on a fixed ball use strong local convergence, and outside it use

$$
|\langle\mathbf1_{r>L}\Omega_2,u_n\rangle|
\le\|\mathbf1_{r>L}\Omega_2\|_s\|u_n\|_{-s}
\longrightarrow0
\quad(L\to\infty),
\tag{18}
$$

uniformly in $n$. Thus $u\perp\Omega_2$. Equation (15) contradicts its nonzero value. All other point eigenspaces in the chosen energy window are already removed by $P_*$; away from zero use the previous positive-energy reduced estimate. We conclude

$$
\boxed{
\sup_{\substack{|\operatorname{Re}z|\le\sqrt E\\0<|\operatorname{Im}z|\le\epsilon_0}}
\|(Q-z)^{-1}\Pi\|_{L^2_s\to L^2_{-s}}<\infty,
\qquad\tfrac12<s<\tfrac34.
}
\tag{19}
$$

For norm continuity, choose a smaller auxiliary exponent $s_0\in(1/2,s)$. The bound into $L^2_{-s_0}$ makes output tails in $L^2_{-s}$ uniformly small. Local charge regularity makes the doubly weighted resolvents collectively compact. Limits for fixed sources solve $Qu=\Pi f$ and remain orthogonal to $\Omega_2$; their difference is zero by (15). Applying the same argument to the adjoints gives operator-norm convergence. Therefore the two charge boundary values have a common value at zero. The argument gives norm continuity between any heavier source and output weights used below as well.

## Common charge derivative

Fix $3/2<\sigma<2$ and $1/2<s<3/4$. For $u_z^f=(Q-z)^{-1}\Pi f$ define

$$
v_z^f=Tu_z^f,\qquad
h_z^f=T\Pi f+Eu_z^f,\qquad
w_z^f=Wu_z^f.
\tag{20}
$$

All source estimates respect the actual ground subtraction. For example

$$
\|P_0 f\|_a
\le\|\Omega_2\|_a\|\Omega_2\|_{-\sigma}\|f\|_\sigma,
\qquad a\le\sigma<2.
\tag{21}
$$

Thus (19) and the forced gain (11) give uniformly, with $t_0=\min(\sigma,5/2-s)>3/2$ and $a=3/2-s>s$,

$$
\|u_z^f\|_{-s}+\|v_z^f\|_{H^1_{-s}}
+\|h_z^f\|_{t_0}+\|w_z^f\|_a
\le C\|f\|_\sigma.
\tag{22}
$$

The exact derivative pairing from the positive-energy note remains valid:

$$
\begin{aligned}
\langle f,\partial_z[(Q-z)^{-1}\Pi]g\rangle
={}&\langle h_{\bar z}^f,R_0'(z)h_z^g\rangle
+\langle v_{\bar z}^f,(J^*J-1)v_z^g\rangle\\
&+\langle u_{\bar z}^f,w_z^g\rangle
+\langle w_{\bar z}^f,Jv_z^g\rangle.
\end{aligned}
\tag{23}
$$

The actual Gram correction maps $H^1_{-s}$ to $L^2_s$ because its amplitude has order $b^{-3/2}$ and its translation term has order $b^{-2}\nabla$. The reconstruction terms are integrable since $a>s$. For the free term choose $3/2<t<t_0$ and use (7). Every term is uniformly bounded.

Moreover, all terms have the same continuous limit as $z\to0$ from either half-plane. Indeed the actual charge resolvent has a common norm limit by (19). The local equation gives local graph continuity. Radial locality and the uniform extra weights in (22) give $h_z$ continuous into $L^2_t$ and $w_z$ into $L^2_{a'}$ for any $s<a'<a$. The free derivative tends to the same $D^{-2}$ by (7). This proves a common norm-$C^1$ zero extension

$$
A(z)=(Q-z)^{-1}\Pi:
L^2_\sigma\longrightarrow L^2_{-\sigma}.
\tag{24}
$$

It means that each boundary side is $C^1$, and both its value and first derivative agree at zero. It does not assert a holomorphic continuation through a nonzero continuous spectral interval. No source derivative or arbitrary ground-state moment has been used.

## Hamiltonian threshold limit

Let $k=\sqrt z$ near zero, with the usual branch off the positive Hamiltonian spectrum. Exact factorization gives

$$
(H-z)^{-1}\Pi=\frac{A(k)-A(-k)}{2k}.
\tag{25}
$$

The two arguments generally lie in opposite charge half-planes. The common value and common derivative in (24) are therefore essential. Integrate the bounded derivative separately from zero to $k$ and from zero to $-k$. The constant values cancel, and (25) is uniformly bounded and converges in norm to

$$
\boxed{\quad R_\Pi(0)=A'(0):L^2_\sigma\to L^2_{-\sigma}.\quad}
\tag{26}
$$

This works for complex approaches, positive boundary approaches, and negative Hamiltonian energies. It proves no first Hamiltonian-energy derivative at zero.

Finally, $P_{\mathrm{out}}=P_{\mathrm{pp}}-P_*$ is supported in Hamiltonian energies above $E_*$. Hence

$$
R_c(z)=(H-z)^{-1}\Pi-(H-z)^{-1}P_{\mathrm{out}}
\tag{27}
$$

differs by an $L^2$-bounded analytic operator on a neighborhood of $[0,E]$. The weighted embeddings preserve its bounds and continuity. This proves (2)--(3) without assuming that the global continuous projection preserves weighted spaces.

## Critical zero bound

There is a sharper bound at zero itself. First, the forced comparison proof also works at $s=1$: its complement multiplier $B^{1-s}$ is simply one, and its tail multiplier is $r^{-1}r_T^{1/2}$. The restriction $s<3/4$ was needed only later for the Gram and derivative pairings. Repeating (13)--(15) at $s=1$ therefore proves

$$
Qu=0,\quad u\in L^2_{-1}
\quad\Longrightarrow\quad u\in\operatorname{ran}P_0,
\tag{28}
$$

because now $Eu\in L^2_{3/2}$ and $Wu\in L^2_{1/2}$, still sufficient for Fourier Hardy and exact reconstruction.

For $u\in D(Q)$, configuration-space Hardy for the free center charge and the original all-form comparison give

$$
\begin{aligned}
\|\langle r\rangle^{-1}u\|
&\le C\bigl(\|\langle b\rangle^{-1}Tu\|
+\|\langle r\rangle^{-1}Wu\|\bigr),\\
\|\langle b\rangle^{-1}Tu\|
&\le C\|DTu\|
\le C\bigl(\|Qu\|+\|Eu\|\bigr).
\end{aligned}
\tag{29}
$$

The exterior contribution of $Eu$ is at most $CL^{-1/2}\|\langle r\rangle^{-1}u\|+C\|Qu\|$, by its $L^{-3/2}$ annular graph coefficient. The exterior weighted $W$ contribution has the same small factor. The core is bounded by $C_L(\|\chi_*u\|+\|Qu\|)$. Absorption gives

$$
\|u\|_{-1}\le C\bigl(\|Qu\|+\|\chi_*u\|\bigr).
\tag{30}
$$

Restrict to $u\perp\Omega_2$. If the compact term could not be removed, a sequence with $\|u_n\|_{-1}=1$ and $\|Qu_n\|\to0$ would have a nonzero strong local limit in $L^2_{-1}$. Equation (28) makes it a ground vector. Orthogonality passes using $\Omega_2\in L^2_1$, exactly as in (18), which is a contradiction. Thus the actual physical Hardy estimate is

$$
\boxed{
\|\langle r\rangle^{-1}u\|\le C\|Qu\|,
\qquad u\in D(Q),\quad u\perp\Omega_2.
}
\tag{31}
$$

For $\eta>0$ and $f\in L^2_1$, let $u_\eta=(H+\eta)^{-1}(1-P_0)f$. Positivity and (31) imply

$$
\begin{aligned}
\|u_\eta\|_{-1}^2
&\le C^2q_H[u_\eta]\\
&\le C^2|\langle u_\eta,(1-P_0)f\rangle|
\le C'\|u_\eta\|_{-1}\|f\|_1.
\end{aligned}
\tag{32}
$$

The corresponding energy norm is bounded as well. Riesz representation in the completion of $D(Q)\cap\Omega_2^\perp$ with norm $\|Qu\|$ defines the unique zero-energy variational inverse $L^2_1\to L^2_{-1}$. It agrees with the weighted limit (26) on their common dense source class, after any additional finite positive-point subtraction. Equivalently, take the weak limit in (32) and use the same uniqueness and the already established stronger-weight norm limit. Removing the remaining positive point projection in (27) is bounded on these spaces by its buffered spectral gap and the weighted embeddings. This proves (4).

For clarity, only the exact zero inverse has received this critical-weight estimate. Norm continuity into the stronger spaces in (2) does not by itself upgrade the entire positive interval to the critical weights of (4).

## Local observation without a low-energy cutoff

From (2), multiplication by a cutoff supported in $r\le cL$ gives, for every $0<\delta<1/2$,

$$
\sup_{0\le\lambda\le E}
\|\chi_LR_c(\lambda\pm i0)\chi_L\|
\le C_{E,\delta}L^{3+2\delta}.
\tag{33}
$$

Let $g$ be a bounded spectral cutoff supported in $[0,E]$; it may be nonzero at zero. The continuous spectral density, obtained from the two boundary values, is uniformly bounded after this localization. Spectral Plancherel therefore gives

$$
\boxed{
\int_{\mathbb R}
\|\chi_Le^{-itH}g(H)P_cu\|^2\,dt
\le C_{E,\delta}L^{3+2\delta}\|g\|_\infty^2\|u\|^2.
}
\tag{34}
$$

Thus a fixed-child-radius continuous observation or bounded escape observable no longer needs to exclude a neighborhood of child energy zero. The ground component is removed by $P_c$, and the finite positive point components are treated exactly as before. The constant in (34) is finite for each fixed child radius; it does not resolve a neck in which that radius grows proportionally to the ancestor radius.
