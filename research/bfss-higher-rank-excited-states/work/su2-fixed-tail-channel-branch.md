# SU(2) fixed-tail channel branch

Date: 2026-10-12. Status: finite representation proof for the ordinary physical channel, including its color-normalizer projection; the conjugation refinement below is proved for integral tails with $m>4$. The unit [ENTRY.md](../ENTRY.md) was read in full. This note supplies the finite oscillator input to [SU(2) fixed-tail oscillator asymptotic](su2-fixed-tail-oscillator-asymptotic.md) and the [SU(3) fixed-tail threshold](su3-fixed-tail-threshold.md).

## Neutral oscillator

Let $y=re\in\mathbb R^9$ be the internal SU(2) Cartan vector. At $e=e_9$, the fast oscillator has sixteen real bosons and thirty-two real fermions, frequency $\sqrt2r$, and vacuum energy zero. Write $V=8_v$, $S=8_s$, and $C=8_c$ for the three eight-dimensional Spin(8) representations. The charge $+1$ creators consist of $V$ bosons and $S$ fermions; the charge $-1$ creators consist of $V$ bosons and $C$ fermions. Interchanging the names $S,C$ changes none of the conclusions.

Every creator increases the energy by $\sqrt2r$. Color neutrality therefore implies

$$
N=2p,\qquad p\in\mathbb Z_{\ge0}.
\tag{1}
$$

The exact neutral level fiber is

$$
\begin{aligned}
A_p^S&=\bigoplus_{j=0}^{\min(8,p)}\operatorname{Sym}^{p-j}V\otimes\Lambda^jS,\\
A_p^C&=\bigoplus_{j=0}^{\min(8,p)}\operatorname{Sym}^{p-j}V\otimes\Lambda^jC,\\
K_p&=A_p^S\otimes A_p^C.
\end{aligned}
\tag{2}
$$

In particular, the occupied fermion ground contributes no extra highest weight: the fast vacuum is an even Spin(8) singlet, with the canonical positive normalizer lift. The slow Clifford module is

$$
F=44\oplus84\oplus128,
\tag{3}
$$

and its restriction is

$$
F\downarrow\operatorname{Spin}(8)
=1\oplus8_v\oplus35_v\oplus28\oplus56_v
\oplus8_s\oplus8_c\oplus56_s\oplus56_c.
\tag{4}
$$

As a useful finite check, this is exactly $(V+S)\otimes(V+C)=K_1$. Equation (2), rather than the purely bosonic oscillator or a fixed fermion polarization, is the representation used below.

## Internal branch

Put $B_p=F\downarrow\operatorname{Spin}(8)\otimes K_p$. A dominant Spin(8) constituent has orthogonal highest weight

$$
\beta_1\ge\beta_2\ge\beta_3\ge|\beta_4|.
$$

For the connected sphere bundle, the Spin(9) type $\mu=(a,u,v,d)$ occurs at level $2p$ exactly when some constituent $\beta\subset B_p$ satisfies

$$
a\ge\beta_1\ge u\ge\beta_2\ge v\ge\beta_3\ge d\ge|\beta_4|.
\tag{5}
$$

The usual common integral or half-integral weight lattice is understood. This is a finite character calculation for each $p$.

The physical normalizer must also be imposed. It exchanges $\beta_4$ with $-\beta_4$. When $\beta_4\ne0$, the exchanged pair admits the corresponding physical branch. When $\beta_4=0$, the representation is integral and has two extensions to the disconnected stabilizer. Relative to the canonical orthogonal extension, the extension selected by the restriction of $\mu$ has sign

$$
(-1)^{|\mu|-|\beta|},\qquad |\mu|=\sum_i\mu_i,\quad |\beta|=\sum_i\beta_i.
\tag{6}
$$

Thus a connected occurrence at large $a$ need not be physical for both parities of $a$. However, replacing $a$ by $a+1$ exchanges the two extensions, while preserving (5). Every connected constituent can consequently be made physical with a change of at most one in the first row. At a prescribed fixed $a$, an exact algorithm must retain the two extension multiplicities in $B_p$; connected Spin(8) characters alone do not determine the physical minimum.

## Two-vector minimum

In the SU(3) $2+1$ channel, let $z$ be the outer relative vector. The stabilizer of a generic ordered pair $(y,z)$ is the geometric Spin(7), with

$$
8_v\downarrow=1\oplus7,\qquad8_s\downarrow=8_c\downarrow=8.
$$

Define

$$
U_p=\bigoplus_{j=0}^{\min(8,p)}\operatorname{Sym}^{p-j}(1\oplus7)\otimes\Lambda^j8.
\tag{7}
$$

Then $K_p\downarrow=U_p\otimes U_p$, and

$$
F\downarrow\operatorname{Spin}(7)
=27\oplus35\oplus2\cdot21\oplus3\cdot7\oplus3\cdot1
\oplus2\cdot48\oplus4\cdot8.
\tag{8}
$$

Let the total Spin(9) type be $\lambda=(n,b,m,r)$, $n\ge b\ge m\ge r\ge0$. The exact minimum occupation in the connected two-vector channel is

$$
\boxed{
p_*(m,r)=\max\left\{0,\left\lceil\frac{m+r-4}{2}\right\rceil\right\},
\qquad N_*=2p_*.
}
\tag{9}
$$

This connected assertion does not require large $n,b$.

For necessity, every weight of $U_p$ satisfies $x_1+x_2\le p$: each vector or spinor creator contributes at most one to that linear functional. Every weight of $F$ satisfies $x_1+x_2\le2$. Every constituent $\sigma$ of the complete fiber $F^{\otimes2}\otimes K_p$ therefore satisfies

$$
\sigma_1+\sigma_2\le2p+4.
\tag{10}
$$

Successive Spin(9), Spin(8), Spin(7) interlacing gives $\sigma_1\ge m$ and $\sigma_2\ge r$ for any constituent of $\lambda\downarrow\operatorname{Spin}(7)$. Thus an occurrence requires $m+r\le2p+4$.

For sufficiency, write $H_a=(a,0,0)$ for the Spin(7) harmonic representation and $S_7=(\tfrac12,\tfrac12,\tfrac12)$. The product $FU_p$ contains every $H_a$ with $0\le a\le p+2$: the scalar in $1\oplus7$ allows any bosonic degree up to $p$, and $F$ contains $H_0,H_1,H_2$.

If $m,r$ are integral, choose

$$
a+c=m+r,\qquad r\le a,c\le p+2.
\tag{11}
$$

These integers exist precisely under the required inequality. The product $H_a\otimes H_c$ contains $(m,r,0)$. For example, using orthogonal isotropic vectors $q_1,q_2$, a highest-weight polynomial is

$$
(u\cdot q_1)^{a-r}(v\cdot q_1)^{c-r}
\bigl[(u\cdot q_1)(v\cdot q_2)-(u\cdot q_2)(v\cdot q_1)\bigr]^r.
\tag{12}
$$

It is separately harmonic in $u,v$ and has the required highest weight.

If $m,r$ are half-integral, put $M=m-\tfrac12$ and $R=r-\tfrac12$. The slow module contains $H_1\otimes S_7=48\oplus8$, so $FU_p$ contains $H_l\otimes S_7$ for $0\le l\le p+1$. Choose

$$
a+l=M+R,\qquad R\le a\le p+2,\qquad R\le l\le p+1.
\tag{13}
$$

These choices again exist exactly when $m+r\le2p+4$. The product contains $(M,R,0)\otimes S_7$, hence its Cartan component $(m,r,\tfrac12)$. In either case, the constructed Spin(7) type $(m,r,\delta)$ occurs in $\lambda\downarrow$: the intermediate Spin(8) weight $(b,m,r,\delta)$ satisfies both interlacings, where $\delta=0$ or $\tfrac12$.

## Stable physical lift

The minimum (9) is attained by an actual internal SU(2) type with

$$
\mu_1=b+O(1),\qquad (\mu_2,\mu_3,\mu_4)=O_{m,r}(1),
\tag{14}
$$

as $b\to\infty$, uniformly in $n\ge b$. This includes the wall $n=b$.

Indeed, an occurrence in $F_{\rm out}\downarrow\otimes B_p\downarrow$ gives, by tensor reciprocity, a constituent $\eta\subset\lambda\otimes F_{\rm out}$ and a constituent $\beta\subset B_p$ whose restrictions to Spin(7) share a type. Tensoring with $F$ gives $|\eta_i-\lambda_i|\le2$. One direct justification is the shifted Weyl character rule: each candidate $\eta+\rho$ is obtained by taking and sorting absolute coordinates of $\lambda+\rho+\nu$, where $\nu$ is a weight of $F$; every coordinate of $\nu$ has absolute value at most two, and sorted absolute coordinates preserve that bound.

The common Spin(7) type implies

$$
\eta_3\le\beta_1,\qquad\eta_4\le\beta_2,
\qquad|\beta_4|\le\eta_3.
\tag{15}
$$

Since $\beta$ belongs to a fixed finite fiber, $\eta_2\ge\beta_1$ for all sufficiently large $b$. Set

$$
\mu=\left(\eta_2,\max\{\eta_3,\beta_2\},
\max\{\eta_4,\beta_3\},|\beta_4|\right).
\tag{16}
$$

Equations (15) show directly that $\mu$ interlaces $\beta$. They also give

$$
\min\{\mu_i,\eta_i\}\ge\max\{\mu_{i+1},\eta_{i+1}\},
\qquad i=1,2,3.
\tag{17}
$$

Consequently $\mu$ and $\eta$ share a Spin(8) constituent. Frobenius reciprocity for $S^8$ implies that $\eta\subset\mu\otimes\mathcal H_L$ for at least one scalar Spin(9) harmonic $\mathcal H_L$. A second tensor reciprocity gives

$$
\lambda\subset F_{\rm out}\otimes\mu\otimes\mathcal H_L.
\tag{18}
$$

If necessary, replace $\mu_1=\eta_2$ by $\eta_2+1$ to impose the physical internal normalizer. Both the interlacing with $\beta$ and (17) remain valid, even if $\eta_1=\eta_2$. Hence the minimum is physically attained with $b-2\le\mu_1\le b+3$, and a bounded lower tail. The occupation lower bound (10) applies to every admitted internal label, without any bounded-tail assumption. Together these facts give the exact unsigned channel input needed for the leading threshold coefficient.

## Integral conjugation refinement

Here assume $m,r$ are integral and $m>4$. Let $\chi\in\{+1,-1\}$ denote the canonical total SU(3) conjugation sign. Then the exact minimum at large $b$ is

$$
\boxed{
p_{*,\chi}=
\begin{cases}
p_*+1,&r=0,\ m\text{ even},\ \chi\ne(-1)^{n+b},\\
p_*,&\text{otherwise}.
\end{cases}
}
\tag{19}
$$

To track signs, choose a generic ordered pair of slow vectors and let $s$ be the spatial rotation by $\pi$ in their plane. Combining the conjugation action with $s^{-1}$ gives an action $T$ on the Spin(7) fiber. On the slow bosonic modules, its relevant eigenspaces are

$$
44\downarrow:\quad H_2^{+}\oplus2\cdot H_1^{-}\oplus3\cdot H_0^{+},
\qquad
84\downarrow:\quad35^{+}\oplus2\cdot21^{-}\oplus H_1^{+}.
\tag{20}
$$

In the transverse, purely bosonic part of $K_p$, $T$ swaps the two $\operatorname{Sym}^p7$ factors. Its two-row component $(2p-q,q,0)$ has sign $(-1)^q$, $0\le q\le p$. For the two-row transverse types $\sigma=(m,r,0)$ used here, the standard tensor realization on the two distinguished axes converts fiber sign $\epsilon$ into total sign

$$
\chi=(-1)^{|\lambda|-|\sigma|}\epsilon.
\tag{21}
$$

On the saturated boundary $m+r=2p+4$, $r=0$, the maximum first weight forces both slow factors to be the $H_2^+$ highest-weight line and every fast creator to be a highest-weight boson. Thus there is only the positive fiber sign; since $m$ is even, (21) gives $\chi=(-1)^{n+b}$. At level $p+1$, choose one $H_1^-$ from $44$, one $H_1^+$ from $84$, and the symmetric highest-weight fast component. Their total first weight is $2(p+1)+2=m$, with opposite sign. This proves both necessity and sufficiency of the exceptional extra pair of quanta.

For the remaining saturated case, $r\ge1$ and $p\ge1$, use both slow $H_2^+$ factors. Their polynomial tensor product has shapes $(4-j,j)$, $j=0,1,2$. The ordinary two-row tensor rule says that $(2p-q,q)\otimes(4-j,j)$ contains $(2p+4-r,r)$ whenever

$$
r=q+j+t,\qquad0\le t\le\min\{2p-2q,4-2j\}.
\tag{22}
$$

There are choices with both parities of $q$:

* For $1\le r\le p$, use $(q,j,t)=(r,0,0)$ and $(r-1,1,0)$.
* For $r=p+1$, use $(p,1,0)$ and $(p-1,2,0)$.
* For $r=p+2$, use $(p,2,0)$ and $(p-1,1,2)$.

Thus both total signs occur at the same minimum. If $m+r=2p+3$, use $H_2\otimes H_1$; the $H_1$ can be chosen with either sign in (20). Its shapes are $(3-j,j)$, $j=0,1$. Choose $q=r,j=0$ when $r\le p$, or $q=p,j=1$ when $r=p+1$. This supplies both signs, including $r=0$.

The physical inner normalizer does not remove either constructed total sign. On the generic two-vector configuration, it sends $y\mapsto-y$ while keeping $z$ fixed. Multiplication by $y\cdot z$ exchanges its two eigenspaces, preserves the fast occupation and total Spin(9) type, and is even under simultaneous reversal of both slow vectors, hence preserves the total conjugation sign. It changes the separate inner and outer harmonic degrees by at most one. Therefore an admitted sign can be projected to the physical normalizer sector while retaining (14).

Formula (19) is not asserted here for half-integral tails or for the small range $m\le4$. Their unsigned minimum is still given by (9), and their sign refinement is a finite extension-character problem.
