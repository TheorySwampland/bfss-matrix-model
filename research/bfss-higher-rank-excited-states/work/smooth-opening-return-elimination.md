# Smooth opening return elimination

Date: 2026-10-16. Batch: 052. Status: the exact massive normalization makes the opening return a free kinetic operator plus a bounded operator. This closes its high kinetic elimination, compact Fredholm construction, and positive-weight opening bootstrap, with the regular reference and its constants fixed throughout. The reconstructed regular source has more than three spatial weights. The separate radiation-free regular $L^2$ implication is not proved here, so no full physical threshold limiting absorption principle is asserted. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The inputs are the fixed actual reference and exact identities in [mixed positive threshold reference](mixed-positive-threshold-reference.md), and both source estimates in [opening threshold fast dressing](opening-threshold-fast-dressing.md). The companion [smooth opening return](smooth-opening-return.md) gives an equivalent distributional smooth-cutoff converse without assuming a projection. The present note supplies its weighted order-zero hypothesis, compact Fredholm realization, and stronger reconstructed-source conclusion. No further source jet is calculated. Every child multiplicity, center momentum component, and finite reference coordinate is retained.

## Fixed reference and normalization

Keep the previously chosen operators fixed:

$$
H_{\mathrm r}=H+\gamma II^*+BB^*,\qquad
B=\Phi C^{1/2},\qquad
G_{\mathrm r}(z)=(H_{\mathrm r}-z)^{-1}.
\tag{1}
$$

Here $I=\chi_0 I_\tau$, $I^*I=G_0=\chi_0^2$, and $\chi_0$ is the original inner cutoff. The finite columns of $B$ have every prescribed finite spatial moment. The physical reference has a continuous weighted boundary inverse on a fixed neighborhood of $\tau$:

$$
G_{\mathrm r}(z):\mathcal Y_t\longrightarrow\mathcal D_{-t},
\qquad t>\tfrac12.
\tag{2}
$$

The notation includes upper and lower boundary values. Fix their constants before choosing any additional momentum cutoff or tail radius. In particular, increasing a tail radius below does not change $I$, $H_{\mathrm r}$, $B$, or (2).

Put $\zeta=z-\tau$, $T=-\Delta_y/2$, and

$$
D(z)=T+\gamma-\zeta,\qquad
P(z)=J_d(z)D(z)^{-1/2},\qquad
F(z)=E(z)D(z)^{-1/2}.
\tag{3}
$$

Shrink the fixed neighborhood so that $\operatorname{Re}(\gamma-\zeta)>\gamma/2$. The massive powers in (3) use their holomorphic branch. The exact physical form identity is

$$
(H_{\mathrm r}-z)J_d=ID+E,
\qquad I^*J_d=J_d(\bar z)^*I=G_0.
\tag{4}
$$

All transverse recuts, inner collar commutators, the term $\gamma I(G_0-1)$, and $BB^*J_d$ remain in $E$.

For every prescribed finite interval of weights, the established dressing estimate and massive functional calculus give

$$
\boxed{\begin{aligned}
P(z)&:L^2_a\longrightarrow\mathcal D_a,\\
F(z)&:L^2_a\longrightarrow\mathcal Y_{a+5/2}.
\end{aligned}}
\tag{5}
$$

Indeed $D^{-1/2}:L^2_a\to H^1_a$ is bounded, and $J_d:H^1_a\to\mathcal D_a$ is the actual physical form-domain map. The fast inverse part has the stronger graph decay established in the dressing note. Its output cutoff makes physical and center weights comparable. Thus (5) is not a formal assignment of a domain to $HJ_d$.

The inner collar causes no failure of (5). Its input and output are at bounded radius, apart from the rapidly decreasing separated-support tails of the fast or massive inverse. The same statement applies to the finite-rank term because the columns of $B$ have all required moments. Constants for these fixed core terms need not be small.

For a fixed smooth compact kinetic multiplier $\chi(T)$, the stronger source estimate also gives

$$
F(z)\chi(T):L^2_a\longrightarrow\mathcal Y_{a+3}.
\tag{6}
$$

The massive factor commutes with $\chi(T)$ and preserves the required weights. Neither (5) nor (6) turns a physical form-dual source into an unrestricted physical $L^2$ source.

## Bounded return perturbation

Let $S=I^*G_{\mathrm r}I$. The exact return identity becomes

$$
D^{1/2}(1-\gamma S)D^{1/2}
=T-\zeta+V(z),
\tag{7}
$$

where

$$
\begin{aligned}
V(z)&=\gamma\left[C_0(z)+P(\bar z)^*F(z)
-F(\bar z)^*G_{\mathrm r}(z)F(z)\right],\\
C_0(z)&=D^{1/2}(1-G_0)D^{-1/2}.
\end{aligned}
\tag{8}
$$

The reflected exact form identity supplies the equally important expression

$$
\begin{aligned}
V(z)&=\gamma\left[C_0^{\rm r}(z)+F(\bar z)^*P(z)
-F(\bar z)^*G_{\mathrm r}(z)F(z)\right],\\
C_0^{\rm r}(z)&=D^{-1/2}(1-G_0)D^{1/2}.
\end{aligned}
\tag{9}
$$

The distinction between $C_0$ and $C_0^{\rm r}$ retains the actual inner commutator. No commutation of $D$ with $G_0$ has been made.

Both core operators in (8)--(9) have differential order zero and map $L^2_a$ to $L^2_b$ for any fixed finite $a,b$. For example,

$$
C_0=(1-G_0)+[D^{1/2},1-G_0]D^{-1/2}.
\tag{10}
$$

The first term has compact center support. The second has order minus one, with the massive kernel's decreasing tails away from that support. Weighted bounds follow either from this kernel or from the resolvent integral for the massive power. This is a boundedness statement; the first term in (10) need not be compact on $L^2$.

Fix $t>1/2$. From (5), duality, and (2), for $a+5/2\ge t$,

$$
\boxed{
V(z):L^2_a\longrightarrow L^2_{\min\{a+5/2,\,5/2-t\}}.
}
\tag{11}
$$

The first interaction in (8) uses $P(\bar z)^*:\mathcal Y_b\to L^2_b$. The regular feedback first maps to $\mathcal Y_t$, then to $\mathcal D_{-t}$, and finally to $L^2_{5/2-t}$. These are genuine bounded compositions of the established weighted form maps.

In particular $V$ is bounded on unweighted $L^2$. The full opening operator in (7), initially identified as a form on $H^1$, therefore has the closed realization

$$
L(z)=T-\zeta+V(z),\qquad D(L(z))=H^2_y.
\tag{12}
$$

The massive factors have removed the second-order form perturbation before Fredholm compactness is considered. No assertion that an arbitrary compactly supported $H^1\to H^{-1}$ form is compact is needed.

Choose, for the rest of the note,

$$
1<s<\tfrac54,\qquad \tfrac12<t<1,
\qquad X=L^2_{-s},\quad Y=L^2_s.
\tag{13}
$$

Then $s>t$, $2s<5/2$, and $s+t<5/2$. Equation (11) gives the stronger bound

$$
V:X\longrightarrow L^2_{q_{\rm h}},\qquad
q_{\rm h}=\tfrac52-s>s>1,
\tag{14}
$$

and in particular $V:X\to Y$. It is also bounded on each of $X$ and $Y$. All these norms are uniform on the fixed reference neighborhood, including its boundary.

## Finite coordinate

Return the finite reference perturbation exactly. The original return matrix is

$$
\mathcal M=1-(\sqrt\gamma I,B)^*G_{\mathrm r}(\sqrt\gamma I,B).
\tag{15}
$$

Conjugating its opening coordinate by $D^{1/2}$ gives

$$
\mathcal L(z)=
\begin{pmatrix}
T-\zeta+V(z)&b(z)\\
\ell(z)&a(z)
\end{pmatrix},
\tag{16}
$$

with the exact bounded expressions

$$
\begin{aligned}
b&=-\sqrt\gamma\,[P(\bar z)^*B-F(\bar z)^*G_{\mathrm r}B],\\
\ell&=-\sqrt\gamma\,[B^*P-B^*G_{\mathrm r}F],\\
a&=1-B^*G_{\mathrm r}B.
\end{aligned}
\tag{17}
$$

These follow from $G_{\mathrm r}ID^{1/2}=P-G_{\mathrm r}F$ and its reflected identity. In particular,

$$
b:\mathbb C^m\longrightarrow L^2_{5/2-t},
\qquad \ell:X\longrightarrow\mathbb C^m,
\qquad \ell(z)=b(\bar z)^*.
\tag{18}
$$

The complete unweighted operator has domain $H^2_y\oplus\mathbb C^m$. A finite matrix $a$ is not assumed invertible and no finite coordinate is dropped. The detailed domain and core interpretation is also recorded in [positive threshold bordered return](positive-threshold-bordered-return.md).

## Compact return at fixed reference

Let $R_0(z)=(T-\zeta)^{-1}$ with the desired free boundary value. In nine dimensions it is continuous and bounded near $\zeta=0$ as

$$
R_0(z):L^2_\sigma\longrightarrow H^2_{-\sigma},
\qquad \sigma>1.
\tag{19}
$$

At zero this is the Newton inverse; there is no nonzero global free harmonic vector in the present weighted outgoing class. The standard asymmetric zero-energy weight improvement is used explicitly below.

For $1<s_0<s$, (19) and the compact weighted Rellich embedding give

$$
R_0(z):Y\longrightarrow H^2_{-s_0}
\ \lhook\joinrel\longrightarrow X,
\tag{20}
$$

where the second arrow is compact. Locally this is ordinary Rellich compactness. Outside radius $R$, the norm of the embedding is at most $C R^{-(s-s_0)}$. Thus the free weighted inverse itself is compact from $Y$ to $X$, and $R_0V$ is compact on $X$.

This compactness has explicit tail approximants while the reference stays fixed. Let $\xi_R$ be a center cutoff equal to one below $R$ and zero above $2R$. From (14) and (20),

$$
\left\|R_0V-\xi_RR_0\xi_RV\right\|_{X\to X}
\le C\left(R^{-(s-s_0)}+R^{-(q_{\rm h}-s)}\right).
\tag{21}
$$

The middle locally elliptic operator in the approximant is compact. Both exponents in (21) are positive. Constants may depend on the already fixed reference inverse; $R$ is chosen afterward and does not alter those constants. Compactness of the raw source $F$, or of a principal form supported in the core, is never invoked.

The outgoing equation $\mathcal L(f,c)=(g,d)$ is equivalently

$$
\begin{pmatrix}
1+R_0V&R_0b\\
\ell&a
\end{pmatrix}
\binom f c
=\binom{R_0g}d.
\tag{22}
$$

On $X\oplus\mathbb C^m$, this is the identity plus a compact operator. The upper-left perturbation is compact by (20); the off-diagonal terms and the difference $a-1$ have finite rank. Consequently the exact outgoing return is Fredholm of index zero and has finite-dimensional kernel. Its boundary family is continuous. This statement does not identify its kernel with physical $L^2$ eigenvectors.

## Exact smooth high kinetic elimination

Choose a real $\chi\in C_c^\infty([0,\infty))$ equal to one near zero. For a large number $\Lambda$, put

$$
\chi_\Lambda=\chi(T/\Lambda),\qquad
\psi_\Lambda=1-\chi_\Lambda,
\qquad
e_\Lambda(z)=\frac{1-\chi(T/\Lambda)}{T-\zeta},
\qquad
R_{\rm l}(z)=\chi_\Lambda R_0(z).
\tag{23}
$$

Then $R_0=R_{\rm l}+e_\Lambda$ exactly. There is no claim that $\chi_\Lambda^2=\chi_\Lambda$.

For every fixed finite weight interval,

$$
\|e_\Lambda(z)\|_{L^2_a\to L^2_a}\le C_a\Lambda^{-1},
\qquad
\|e_\Lambda(z)\|_{L^2_a\to H^2_a}\le C_a.
\tag{24}
$$

One direct proof uses its symbol

$$
e_\Lambda(p)=\Lambda^{-1}m_{\zeta/\Lambda}(p/\sqrt\Lambda).
\tag{25}
$$

The functions $m$ form a bounded family of symbols of order minus two with a smooth hole at zero momentum. Their kernels are locally bounded by $C|x|^{-7}$ and decrease to every order at infinity. After the scaling in (25), each fixed polynomially weighted kernel $L^1$ norm is $O(\Lambda^{-1})$. Peetre's inequality and Young's inequality give the first bound in (24). Applying $1+T$ gives the second. The bounds are uniform for $z$ in the fixed neighborhood once $\Lambda$ exceeds a fixed multiple of $|\zeta|$.

At this stage $V$ and its constants are already fixed. Choose $\Lambda$ so large that

$$
\mathsf A=1+e_\Lambda V,
\qquad
\mathsf B=1+Ve_\Lambda
\tag{26}
$$

are invertible on both $X$ and $Y$, with inverse norms at most two. This follows from (24) and the boundedness on these spaces established after (14). It is an exact Neumann inversion of the high kinetic part; neither the reference inverse nor its opening penalty is changed.

For the inhomogeneous equation (22), define

$$
v=f+e_\Lambda(Vf+bc-g).
\tag{27}
$$

Then the full equation is exactly equivalent to

$$
\boxed{\begin{aligned}
(1+R_{\rm l}\mathsf B^{-1}V)v
+R_{\rm l}\mathsf B^{-1}bc
&=R_{\rm l}\mathsf B^{-1}g,\\
\ell\mathsf A^{-1}v
+(a-\ell\mathsf A^{-1}e_\Lambda b)c
&=d-\ell\mathsf A^{-1}e_\Lambda g,
\end{aligned}}
\tag{28}
$$

with reconstruction

$$
f=\mathsf A^{-1}[v+e_\Lambda(g-bc)].
\tag{29}
$$

For verification, put $w=Vf+bc-g$. Then $w=\mathsf B^{-1}(Vv+bc-g)$, and the full free equation $f+R_0w=0$ becomes precisely the first line of (28). The finite equation gives its second line. The distributional converse, including consistency of the smooth cutoff, is also proved in the [smooth return companion](smooth-opening-return.md).

Every solution of (28) has Fourier support for $v$ inside $\operatorname{supp}\chi_\Lambda$, because all other terms in its first line contain $R_{\rm l}$. For reconstructed solutions, (27) also gives $v=\chi_\Lambda f$. A slightly wider smooth cutoff equal to one on this support can therefore be inserted into $Fv$ when using (6). This is a consequence of the equation, not an assumption that a smooth cutoff is a projection.

The reduced perturbation remains compact: $\mathsf B^{-1}V:X\to Y$ is bounded and $R_{\rm l}:Y\to X$ is compact. The finite coordinate remains explicit in (28). Thus the high elimination and the Fredholm construction use the same closed domain and the same fixed physical reference.

## Opening weight improvement

Consider a homogeneous outgoing kernel vector $(f,c)$ at $z=\tau$, with $f\in X$. First, (14), (18), and the exact high equation give

$$
f_{\rm h}:=\psi_\Lambda f
=-e_\Lambda(Vf+bc)
\in H^2_{q_{\rm h}},
\qquad q_{\rm h}=\tfrac52-s>\tfrac54.
\tag{30}
$$

The high component already has a positive spatial weight. Only the low component $f_{\rm l}=\chi_\Lambda f$ needs the improved source estimate.

Dualizing (6) gives the output estimate

$$
\chi_\Lambda F(\bar z)^*:
\mathcal D_a\longrightarrow L^2_{a+3}.
\tag{31}
$$

Use (9), not an unjustified improvement of the unfiltered input in (8). It gives, whenever the original regular source is in $\mathcal Y_t$,

$$
\begin{aligned}
\chi_\Lambda V &:L^2_q
\longrightarrow L^2_{\min\{q+3,\,3-t\}},\\
\chi_\Lambda b &:\mathbb C^m\longrightarrow L^2_{3-t}.
\end{aligned}
\tag{32}
$$

The first map uses the exact decomposition
$\chi_\Lambda V=\gamma\chi_\Lambda C_0^{\rm r}
+\gamma\chi_\Lambda F(\bar z)^*(P-G_{\mathrm r}F)$.
All remaining slots are unrestricted. In the reduced equation (28), the same placement is retained by
$\mathsf B^{-1}V=V-V\mathsf A^{-1}e_\Lambda V$ and
$\mathsf B^{-1}b=b-V\mathsf A^{-1}e_\Lambda b$;
one need not commute a cutoff through an inverse in (26).

The zero-energy Newton inverse in dimension nine obeys the asymmetric weighted implication

$$
u=R_0(\tau)k,\quad k\in L^2_b
\quad\Longrightarrow\quad
u\in L^2_{q'}
\quad\text{if}\quad
q'<b-2,\qquad q'<\tfrac52,
\tag{33}
$$

in the range of weights used here. The two restrictions are respectively the two-power near-diagonal loss and the $|y|^{-7}$ far-field cap. They follow directly by splitting the Newton kernel into comparable and separated dyadic annuli; all exponent inequalities are strict.

Apply (33) to
$f_{\rm l}=-R_0\chi_\Lambda(Vf+bc)$.
Together with the fixed better weight of $f_{\rm h}$, (32) gives the iteration

$$
q\longmapsto q'
<\min\{q+1,\,1-t,\,5/2,\,q_{\rm h}\}.
\tag{34}
$$

Starting with $q=-s$, finitely many strict improvements reach every prescribed

$$
0<q<1-t.
\tag{35}
$$

The low component has every finite Sobolev order with this weight, by its bounded momentum support. The high component has the $H^2$ estimate (30). Therefore

$$
\boxed{\ f\in H^2_q\quad\text{for every fixed }0<q<1-t.\ }
\tag{36}
$$

This conclusion concerns the complete opening component with all angular types. The finite vector $c$ has been retained throughout the iteration.

## Regular source and vertical family

The exact physical reconstruction from a kernel vector is

$$
u=\sqrt\gamma\,P(\tau)f+G_{\mathrm r}^+(\tau)\mathfrak f,
\qquad
\mathfrak f=Bc-\sqrt\gamma\,F(\tau)f.
\tag{37}
$$

The first term is in the unweighted physical charge domain by (36). The regular source is substantially better than the weight needed for the reference LAP. Decompose it using the actual smooth low and high components:

$$
Ff=Ff_{\rm l}+Ff_{\rm h}.
\tag{38}
$$

For the first term insert a wider momentum cutoff equal to one on the Fourier support of $f_{\rm l}$ and use (6). For the second use (5) and (30). The results are

$$
Ff_{\rm l}\in\mathcal Y_{3+q},\qquad
Ff_{\rm h}\in\mathcal Y_{q_{\rm h}+5/2}
=\mathcal Y_{5-s}.
\tag{39}
$$

Since $q<1-t<1/2$ and $s<5/4$, one has $5-s>3+q$. Thus

$$
\boxed{\ \mathfrak f\in\mathcal Y_{3+q},\qquad 0<q<1-t.\ }
\tag{40}
$$

This is still a physical form-dual assertion. It is not an unrestricted physical $L^2$ source estimate.

The source splitting has a uniform vertical version. Let $z=\tau+i\eta$, $0\le\eta\le\eta_0$, and consider any outgoing return family satisfying (16), with uniformly bounded initial $\|f_\eta\|_X+|c_\eta|$ and forcing $g_\eta$ uniformly bounded in $L^2_b$ for some fixed $b>3$. The finite forcing may be bounded arbitrarily; it does not enter the opening weight iteration. Then (30)--(36), and hence

$$
\|F(z)f_{\eta,\rm l}\|_{\mathcal Y_{3+q}}
+\|F(z)f_{\eta,\rm h}\|_{\mathcal Y_{5-s}}
\le C_q,
\tag{41}
$$

hold uniformly in $\eta$. The high multiplier estimates are already uniform. For the low inverse, the nine-dimensional free resolvent kernel on this vertical ray is bounded in absolute value by $C|y-y'|^{-7}$, uniformly down to zero: its finite outgoing polynomial has terms
$|y-y'|^{-7}(\sqrt\eta|y-y'|)^j$
for $0\le j\le3$, and the exponential factor absorbs each polynomial. The dyadic proof of (33) is consequently uniform on this ray. The stronger forcing weight is compatible with every strict step in (34).

Equation (41) is a uniform mapping consequence for families with the stated initial bound; it does not supply such a bound for an arbitrary singular full resolvent family. Nor is a positive-spatial-weight estimate asserted for a real open-channel energy $z>\tau$, where outgoing radiation has a different far field.

## Remaining physical implication

The high kinetic and principal-part issues left in the mixed-reference note are closed by (12), (22), and (28). The complete opening kernel is in $L^2$, and its actual regular source has more than three weights by (40). These conclusions use fixed reference constants and no further source-jet iteration.

The companion [positive threshold optical source](positive-threshold-optical-source.md) identifies the exact optical identity for the complete bordered return and the same regular source (37). To identify every return kernel vector with an actual physical $L^2$ eigenvector, one still needs the separate implication that the particular radiation-free response $G_{\mathrm r}^+(\tau)\mathfrak f$ belongs to $L^2$. The reference continuity in (2), even combined with the source weight (40), is not by itself that implication. A source-specific first vertical response estimate or a physical radiation-free division theorem would complete this remaining step. It is deliberately not replaced here by a compactness assertion or by the already established opening estimate.
