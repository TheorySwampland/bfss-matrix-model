# Unmodified frame real response

Date: 2026-10-16. Batch: 051. Status: the original compact frame has a uniform gap from every individual physical eigenspace, obtained from new comparison vectors without changing its seed or assuming convergence of its fourth centered moment. The exact parity relation excludes a common conservative zero at every regular physical source value. The actual source limiting absorption principle identifies a zero of the compressed physical resolvent with a source-visible artificial background pole and evaluates its residue. At the original odd mean, the remaining two-step complement source atom is bounded by the second normal variance. These statements do not determine whether that atom vanishes or evaluate the original radial bump's outgoing pairing.

The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the [original compact Clifford frame](compact-clifford-core-frame.md), its [parity relation](compact-core-parity-width.md), the new comparison vectors in [compact source window lower bound](compact-source-window-lower-bound.md), the exact [two-step physical compression](real-filter-background-pole.md), and the [actual physical source derivative](positive-threshold-full-response-c1.md). The original radial-bump polynomial and its physical preparation remain fixed throughout.

## Original column

Use original physical energy units. Put

$$
E=h^{-4/3},\qquad \epsilon=h^{1/3},\qquad H=EP_h,
\qquad m=Ea_h^2.
\tag{1}
$$

The scaling identifies $H$ with the actual BFSS Hamiltonian. Let $J_h$ be the complete balanced frame, $Q_h=I-J_hJ_h^*$, and let $f_h$ be one normalized odd occupation and carrier column. Its old source is exactly

$$
F_h=Q_hHJ_hv=(H-m)f_h,\qquad
s_h^2=\|F_h\|^2=\sigma^2+O(\epsilon)>0.
\tag{2}
$$

This removes every parity and carrier column. On the positive-energy factorization, all odd slots have the same multiplicity profile. The arguments below therefore apply to the whole odd block, even though one slot is used to write scalar formulas.

Retain the normal data of the original selected profile:

$$
\begin{gathered}
n=\|A_0\phi\|>0,\qquad
D=K-\mu,\qquad
m_j=\frac{\langle A_0\phi,A_0D^j\phi\rangle}{n^2},\\
m_0=1,\quad m_1=0,\quad m_2=\sigma^2>0,\qquad
\beta=\frac{m_3}{\sigma^2},\qquad
\tau^2=\frac{m_4}{\sigma^2}-\sigma^2-\beta^2>0.
\end{gathered}
\tag{3}
$$

Here $K$ is the full 45-mode normal expression and $A_0$ is the actual leading selection. The strict positivity of both variances was established using compact normal uniqueness. In particular, it holds for each selection that can occur in the original frame. These are finite compact normal integrals, not moments of a chosen normal self-adjoint extension.

The separately prepared compact comparison vectors are

$$
s_{j,h}=\frac{A_hU_hD^j\phi}{n_h}\quad(j=1,2),
\qquad s_{0,h}=f_h.
\tag{4}
$$

The accepted one-step estimates, applied to each fixed input separately, give

$$
\begin{gathered}
\langle s_{i,h},s_{j,h}\rangle=m_{i+j}+O(\epsilon),
\qquad 0\le i,j\le2,\\
r_{0,h}:=s_{1,h}-(H-m)f_h=O(\epsilon),\\
r_{1,h}:=s_{2,h}-(H-m)s_{1,h}=O(\epsilon)
\end{gathered}
\tag{5}
$$

in $L^2$. No application of $H-m$ to $r_{0,h}$ occurs. In particular, (5) does not claim that $(H-m)^2f_h$ has a norm limit.

## Uniform physical atom deficit

For any real $e$, set

$$
P_e=\mathbf1_{\{e\}}(H),\qquad
d=e-m,\qquad \alpha_h(e)=\|P_ef_h\|^2.
\tag{6}
$$

Commuting the bounded projection $P_e$ with $H$ on its domain gives directly from (5)

$$
\begin{aligned}
P_es_{1,h}&=dP_ef_h+P_er_{0,h},\\
P_es_{2,h}&=d^2P_ef_h+dP_er_{0,h}+P_er_{1,h}.
\end{aligned}
\tag{7}
$$

Define three actual comparison vectors and their scalar polynomials by

$$
\begin{gathered}
u_{0,h}=f_h,\qquad u_{1,h}=s_{1,h}/\sigma,\qquad
u_{2,h}=\frac{s_{2,h}-\beta s_{1,h}-\sigma^2f_h}{\sigma\tau},\\
p_0(d)=1,\qquad p_1(d)=d/\sigma,\qquad
p_2(d)=\frac{d^2-\beta d-\sigma^2}{\sigma\tau},\\
\mathcal K(d)=\sum_{j=0}^2|p_j(d)|^2.
\end{gathered}
\tag{8}
$$

Their Gram matrix is $I_3+O(\epsilon)$ by (3) and (5). If $\alpha_h(e)>0$, test them against the unit vector $w=P_ef_h/\sqrt{\alpha_h(e)}$. Approximate Bessel orthogonality and (7) give

$$
\sqrt{\alpha_h(e)}\sqrt{\mathcal K(d)}
\le\sqrt{1+C\epsilon}+C\epsilon(1+|d|).
\tag{9}
$$

The same desired upper bound is immediate when $\alpha_h(e)=0$. Since $\mathcal K$ is a positive coercive quartic, both $(1+|d|)/\mathcal K(d)$ and $(1+d^2)/\mathcal K(d)$ are bounded. Dividing and squaring (9) therefore proves the **uniform**, all-energy estimate

$$
\boxed{
\alpha_h(e)\le
\left[1+\frac{(e-m)^2}{\sigma^2}
+\frac{((e-m)^2-\beta(e-m)-\sigma^2)^2}{\sigma^2\tau^2}\right]^{-1}
+C\epsilon .
}
\tag{10}
$$

The two nonconstant polynomials in (8) cannot vanish together. Consequently $\min_{d\in\mathbb R}\mathcal K(d)>1$. An explicit positive gap is

$$
\mathcal K(d)\ge1+c_0,\qquad
c_0=\frac{\sigma^2}{4\max\{\tau^2,(\sigma+|\beta|)^2\}}>0.
\tag{11}
$$

Indeed, for $|d|\le\sigma^2/[2(\sigma+|\beta|)]$ one has $|d^2-\beta d-\sigma^2|\ge\sigma^2/2$; outside that interval $d^2/\sigma^2$ gives the other lower bound in (11). Thus

$$
\boxed{
\sup_{e\in\mathbb R}\|P_ef_h\|^2
\le(1+c_0)^{-1}+C\epsilon<1
}
\tag{12}
$$

for all sufficiently small $h$. The finite selection set makes the positive gap uniform over whichever actual selection occurs. This is a bound for the original column. The new vectors in (4) are only tests; neither the frame nor its source has been replaced.

For the even column the exact parity identity gives $\alpha_{\mathrm E}(e)=(e/m)\alpha_h(e)$ at $e>0$. On $|e-m|\le\sqrt m$ this factor is $1+O(m^{-1/2})$. Outside that window, the original variance in (2) gives

$$
\alpha_h(e)\le\frac{s_h^2}{(e-m)^2},\qquad
\frac e m\alpha_h(e)=O(m^{-1}).
\tag{13}
$$

All occupation and carrier copies have the same atom weight in their respective parity. Hence the complete original frame satisfies

$$
\boxed{
\sup_{e>0}\|J_h^*P_eJ_h\|
\le(1+c_0)^{-1}+O(\epsilon).
}
\tag{14}
$$

This excludes convergence of the whole compact frame, or any unit column in it, to a single physical eigenspace with overlap tending to one. It does not exclude a nonzero smaller overlap or a genuine physical eigenvalue.

## Regular conservative value

Write $k_{\mathrm O}(z)=\langle f_h,(H-z)^{-1}f_h\rangle$ and let $k_{\mathrm E}$ be the corresponding even response. The actual balanced frame gives

$$
k_{\mathrm E}(z)=\frac{1+zk_{\mathrm O}(z)}m,
\qquad
\mathcal F_{\mathrm O}=k_{\mathrm O}^{-1},\qquad
\mathcal F_{\mathrm E}=k_{\mathrm E}^{-1}.
\tag{15}
$$

At a positive real energy where both source values and both reciprocals are finite, put $A_\bullet=\operatorname{Re}\mathcal F_\bullet(e+i0)$. Since $\operatorname{Re}(1/k)=\operatorname{Re}k/|k|^2$, (15) yields

$$
\boxed{
m|k_{\mathrm E}|^2A_{\mathrm E}
-e|k_{\mathrm O}|^2A_{\mathrm O}=1.
}
\tag{16}
$$

Thus the full conservative matrix has no common zero on its even and odd blocks at any such energy. More specifically, an odd conservative zero has $A_{\mathrm E}>0$, while an even conservative zero has $A_{\mathrm O}<0$. The sign combination $A_{\mathrm O}>0>A_{\mathrm E}$ is impossible. This conclusion uses the evaluated nonzero right side of the actual parity identity and needs no bound on a complementary inverse.

The present frame is the one selected from ordinary type $(10,10,10,0)$, whose complete ordinary envelope has third row at least six. It therefore has the actual local pole-subtracted source limiting absorption principle, including inherited positive thresholds. Thus its only possible singular physical source values are source-visible genuine eigenprojections. At such an energy, with $\alpha_h(e)>0$,

$$
\begin{aligned}
k_{\mathrm O}(z)&=-\frac{\alpha_h(e)}{z-e}+k_{\mathrm O,\mathrm{reg}}(z),\\
\mathcal F_{\mathrm O}(z)&=-\frac{z-e}{\alpha_h(e)}+O(|z-e|^2),\\
\mathcal F_{\mathrm E}(z)&=-\frac{m(z-e)}{e\alpha_h(e)}+O(|z-e|^2).
\end{aligned}
\tag{17}
$$

The regular remainders are taken on the specified physical side; no continuation across a threshold cut is needed. A common zero is therefore a true source-visible physical pole, not a regular zero-width conservative center. Its two slopes are negative reciprocals of the actual atom weights. Bound (14) gives a uniform gap of their magnitudes above one, for sufficiently small $h$. Neither a pole nor a zero of an artificial constrained background substitutes for the physical projection in (17).

## Artificial background pole

There is an exact source-level identification of the other singularity. Suppose at a positive energy $e$ the actual odd source has

$$
k_{\mathrm O}(e+i0)=0,
\tag{18}
$$

and use its $C^1$ source family on the closed upper physical half-neighborhood. Finiteness in (18) excludes a source-visible physical atom, although an eigenvector invisible to the entire core may still exist. The nonnegative boundary function $\operatorname{Im}k_{\mathrm O}$ has a zero there, so its real derivative vanishes. The complex derivative $\kappa_e=k_{\mathrm O}'(e+i0)$ is therefore real. The spectral theorem gives

$$
\kappa_e
=\lim_{\eta\downarrow0}\frac{\operatorname{Im}k_{\mathrm O}(e+i\eta)}\eta
=\int\frac{d\langle f_h,\mathbf1_\lambda(H)f_h\rangle}{(\lambda-e)^2}
=\|L_e\|^2,
\quad L_e=(H-e)^{-1}f_h\in D(H).
\tag{19}
$$

The integral identity uses monotone convergence, and also proves the stated strong $L^2$ inverse. Moreover

$$
\langle f_h,L_e\rangle=0,\qquad
(H-e)L_e=f_h,\qquad
\langle F_h,L_e\rangle=1.
\tag{20}
$$

Exact slot orthogonality puts $L_e$ in the complement of the entire frame. For the actual odd constrained background $B_h=Q_hHQ_h$, (20) shows $B_hL_e=eL_e$. To identify the entire source projection without assuming a simple background eigenspace, use the exact identity $(B_h-z)^{-1}F_h=f_h-(H-z)^{-1}f_h/k_{\mathrm O}(z)$. Multiply it by $i\eta$ at $z=e+i\eta$. The strong source limit in (19), $k_{\mathrm O}(e+i\eta)/(i\eta)\to\kappa_e$, and $i\eta(B_h-e-i\eta)^{-1}\to-\mathbf1_{\{e\}}(B_h)$ give

$$
\boxed{
\mathbf1_{\{e\}}(B_h)F_h=\frac{L_e}{\kappa_e},\qquad
\mu_{F_h}^{B_h}(\{e\})=\frac1{\kappa_e},\qquad
\kappa_e\ge\frac1{s_h^2}>0.
}
\tag{21}
$$

The last inequality is Cauchy--Schwarz applied to the last identity in (20). These are actual residue formulas for the unmodified frame. Subtracting the displayed eigenprojection removes precisely this source-visible background pole. The statement does not assert a uniformly bounded remainder after subtraction from a merely $C^1$ scalar inverse.

At (18), the opposite parity is regular with $\mathcal F_{\mathrm E}(e+i0)=m$. Conversely an even artificial pole requires $k_{\mathrm O}(e+i0)=-1/e$, where $\mathcal F_{\mathrm O}(e+i0)=-e$. The two artificial pole conditions are disjoint and neither produces a common conservative zero. Equations (19)--(21) require the actual source derivative; they do not follow from a nonreal brightness lower bound.

## Original two-step complement

At the original odd mean $m$, let $\alpha_{*,h}=\|\mathbf1_{\{m\}}(H)f_h\|^2$. Setting $d=0$ in (10) gives the sharper bound

$$
\alpha_{*,h}\le\frac{\tau^2}{\sigma^2+\tau^2}+O(\epsilon).
\tag{22}
$$

To identify the remaining physical source, define the exact old first residual direction $w_h=F_h/s_h$ and remove both $f_h,w_h$ in their multiplicity slot. With $R_2=I-|f_h\rangle\langle f_h|-|w_h\rangle\langle w_h|$, set

$$
C_h=R_2HR_2,\qquad b_h=\langle w_h,Hw_h\rangle,
\qquad v_h=R_2Hw_h.
\tag{23}
$$

Every quantity exists for each $h$ because the old vectors are compact smooth. No uniform norm estimate for $Hw_h$ is asserted. The actual block matrix is

$$
H=\begin{pmatrix}
m&s_h&0\\ s_h&b_h&v_h^*\\0&v_h&C_h
\end{pmatrix}.
\tag{24}
$$

The exact two-step calculation gives, with all complement channels retained,

$$
\mu_{v_h}^{C_h}(\{m\})=\frac{s_h^2\alpha_{*,h}}{1-\alpha_{*,h}}.
\tag{25}
$$

Combining (2), (22), and (25) now proves for the **unmodified** original frame

$$
\boxed{
0\le\mu_{v_h}^{C_h}(\{m\})\le\tau^2+O(\epsilon).
}
\tag{26}
$$

The earlier prepared-family bound used a new higher-order seed. Here the same conclusion follows for the old seed from separately transferred tests; its old fourth centered moment remains unused. A physical common zero at $m$ still requires this additional complement atom to be nonzero. Formula (26) bounds its weight but does not decide its existence.

The original radial bump's fourth transverse jet proves nonzero selected escape flux for a separately constructed packet. It has not supplied the old source's pairing with a boundary dual solution. None of (10), (16), or (26) replaces that missing pairing, a real on-shell density evaluation, or a proof that the remaining physical atom is absent. The new conclusions concern the actual unmodified frame: a uniform eigenspace-overlap deficit, exclusion of a regular common conservative zero, identification of its artificial background poles, and a finite bound on its remaining mean-energy complement atom.
