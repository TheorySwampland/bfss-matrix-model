# Constraint at small configuration frequency

## Result

The actual low packet has a sharper constraint after observation of configurations whose one-particle Yukawa frequency is of order $N^{-1/2}$. On that region the constraint norm is $O(\sqrt h)$ and its image form energy is $O(h^2)$. If the observed norm stays nonzero, the potential-charge image is captured in an energy interval of order $h$, for the same global or native Dirichlet realization. No probability lower bound for this region is assumed or proved.

Use the established notation

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},
\qquad \delta=(Nd)^{-1/2}=hs,\\
x=|y|,\quad \omega=y/x,\qquad
V=s^2v(\omega),\qquad f=F(\omega)/\sqrt{Nd},\\
\mathcal C=f+2x^3V,\qquad
\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L),
\qquad 0\le\varepsilon\le C_0h^{5/3}.
\end{gathered}
\tag{1}
$$

Here $L$ is the actual global physical Hamiltonian or its true full Dirichlet realization. Fix a real smooth cutoff $\chi$ supported in a fixed annulus, strictly inside the domain in the Dirichlet case. Define the real skew one-particle coefficient and its operator norm by

$$
A(\omega)=\sum_{i=1}^9\operatorname{ad}_{\omega_i}\otimes\gamma^i,
\qquad \mu(\omega)=\|A(\omega)\|.
\tag{2}
$$

Choose once a real smooth $0\le\beta\le1$, equal to one on $[0,1]$ and zero on $[2,\infty)$, and set

$$
G_a=\beta(\mu/a),\qquad 2/s\le a\le6.
\tag{3}
$$

For every fixed polynomial $p(V,f)$ with fixed smooth bounded radial coefficients, the new estimates are

$$
\boxed{
\begin{aligned}
\|L^{1/2}G_a\chi p\mathcal C\Pi_\varepsilon\|^2
&\le C_p h^2(1+sa),\\
\|G_a\chi p\mathcal C\Pi_\varepsilon\|
&\le C_p\sqrt h\,(1+sa)^{1/4}.
\end{aligned}
}
\tag{4}
$$

The constants are independent of $N$ and $a$ in (3). For $a=M/s$ with any fixed $M\ge2$, this becomes the announced $O(h^2)$ image energy and $O(\sqrt h)$ norm. Taking a fixed large $a$ recovers the previous $h^{7/4}$ and $h^{7/16}$ orders. These are direct forty-fifth-batch derivations from the [configuration-dependent force bound](core-balanced-force.md), the [correlated Yukawa row](core-yukawa-mass-image.md), and the [actual constraint-image theorem](core-constraint-image.md), pending independent review.

## Geometry and first derivative

The exact coefficient Hilbert–Schmidt norm and the full one-particle dimension give

$$
\|A(\omega)\|_{\mathrm{HS}}^2=32N,
\qquad \dim A=16d,
\qquad \frac{\sqrt2}{s}\le\mu\le6.
\tag{5}
$$

Thus $s^{-1}$ is the smallest possible order of this configuration frequency. Its smallness is a condition on a bosonic configuration, not the eigenvalue of the many-fermion operator $f$.

To connect (2) with the force theorem, write

$$
m(\omega)=\left(\sum_i\|\omega_i\|_{\mathrm{op}}^2\right)^{1/2}.
$$

The upper adjoint bound gives $\mu\le6m$. Conversely, normalized spin trace extracts

$$
\operatorname{ad}_{\omega_i}
=\frac1{16}\operatorname{Tr}_{\mathrm{spin}}(\gamma^iA).
\tag{6}
$$

The normalized partial trace is contractive in operator norm. A traceless Hermitian matrix $X$ has $\|X\|_{\mathrm{op}}\le\|\operatorname{ad}_X\|$, since its eigenvalue span is at least its largest absolute eigenvalue. Therefore

$$
m\le3\mu,\qquad
G_a\ne0\ \Longrightarrow\ m(y)\le6ax.
\tag{7}
$$

The linear map $y\mapsto A(y)$ has operator norm at most six from the Hilbert–Schmidt coordinate norm. The operator norm is Lipschitz, so almost everywhere on the annulus

$$
|\nabla_yG_a|\le\frac{C_\beta}{ax},
\qquad \partial_xG_a=0.
\tag{8}
$$

No second derivative of $\mu$ is required. Both gauge conjugation and a Spin(9) rotation act on $A$ by one-particle unitary conjugation. Hence $G_a$ is invariant under both, and it also preserves fermion parity. The observation retains every physical rotation type separately.

## Local force and Yukawa commutator

For a fixed compact radial enlargement $\chi_0=1$ near the support of $\chi$, equation (7) lets us majorize $G_a$ by a Cartesian matrix-norm cutoff of the [refined force theorem](core-balanced-force.md#fixed-weight-on-an-actual-packet), with threshold a fixed multiple of $a$. Its packet consequence gives, for every fixed polynomial $P$,

$$
\|x^{-1}G_a\chi_0P|\nabla_SV|\Pi_\varepsilon\|^2
\le C_P(s^2a^2\varepsilon+sa+1).
\tag{9}
$$

The proof of that force estimate includes the scalar cutoff charge cost $h^2/a^2$, multiplied by $s^2a^2$. It therefore contributes only $h^2s^2$, already harmless in (9). In particular (9) does not require the localized vector $G_a\chi_0u$ to remain in the original low spectral packet.

The bounded-frequency proof for a quadratic fermion row keeps its frequency parameter. At a point with $\mu\le2a$, it gives

$$
\left\|([f,\nabla_{S,j}f])_j\right\|
\le Ca\delta.
\tag{10}
$$

Indeed the one-particle conjugation frequencies lie in $[-2\mu,2\mu]$, while the full coefficient column of $F_j$ has norm at most $C\sqrt{Nd}$. The same derivative-reproducing Fourier kernel used in the earlier proof supplies the factor $\mu$ rather than a fixed upper bound. Equation (10) is pointwise on the full fermion module; it contains no angular compression or multiplicity factor.

The fixed scalar-potential moments, bounded $f$, and the ordinary compact kinetic bound imply that every fixed polynomial version of the matrix commutator pairing, after multiplication by $G_a^2$, has size at most

$$
Ch\,a\delta=Ch^2sa.
\tag{11}
$$

All ordinary derivatives are localized by $\chi_0$. No global ordinary kinetic estimate for an uncut global packet is used.

## Constraint image energy

First take a fixed real polynomial $R$ and the Hermitian multiplier

$$
B_a=G_a\chi R\mathcal C.
$$

It commutes with the actual Hamiltonian potential. The exact matrix multiplier identity gives, for a unit packet vector $u$,

$$
\begin{aligned}
q_L[B_au]
={}&\operatorname{Re}\langle B_au,B_aLu\rangle
+h^2\sum_j\|(\partial_jB_a)u\|^2\\
&+h^2\operatorname{Re}\sum_j
\langle\partial_ju,[B_a,\partial_jB_a]u\rangle.
\end{aligned}
\tag{12}
$$

The whole-packet bound from the preceding constraint theorem makes its spectral term at most

$$
\varepsilon\|B_a\Pi_\varepsilon\|^2
\le Ch^{5/3+7/8}=Ch^{61/24}.
\tag{13}
$$

Radial and ordinary Yukawa derivative squares cost $Ch^2$. Scalar-potential derivatives cost the right side of (9) times $Ch^2$. Since $a\le6$ and $s^2\varepsilon=O(h^{7/6})$, their combined contribution is bounded by $Ch^2(1+sa)$.

When the derivative lands on $G_a$, the small norm of the remaining constraint factor is retained. Equation (8) and the fixed annular support give

$$
h^2\|\nabla G_a\,\chi R\mathcal C u\|^2
\le Ch^2a^{-2}h^{7/8}
\le Ch^{19/8}.
\tag{14}
$$

The last bound uses $a\ge2/s$ and $s^2=O(h^{-1/2})$. This is why the localization does not lose the improved image scale, even though the same cutoff applied to an arbitrary unit packet may have form cost $h^2a^{-2}$.

The derivative of the scalar $G_a$ contributes no matrix commutator:

$$
[B_a,\partial_jB_a]
=G_a^2[\chi R\mathcal C,\partial_j(\chi R\mathcal C)].
\tag{15}
$$

Only Yukawa derivatives remain in the right side; scalar-potential and radial derivatives commute with the multiplier. Fixed polynomial factors, (10), and the compact kinetic estimate give (11). Equations (12)–(15) prove the first line of (4). Splitting real and imaginary parts gives the result for complex $p$. This argument also applies to the real multiplier $xG_a\chi p^*p\mathcal C$ needed next.

## Exact constraint pairing

Let $w=G_a\chi u$, $P=p^*p$, $\psi=xP\mathcal Cw$, and $Y=\|p\mathcal Cw\|$. The exact radial anticommutator and integrated charge identity from the [constraint theorem](core-constraint-image.md#exact-weighted-charge-pairing) give

$$
\begin{aligned}
2Y^2-2h\operatorname{Re}\langle p\mathcal Cw,pb_\alpha w\rangle
={}&-\operatorname{Re}\langle q_\alpha\psi,b_\alpha w\rangle\\
&-\operatorname{Re}\langle b_\alpha\psi,q_\alpha w\rangle.
\end{aligned}
\tag{16}
$$

Here $G_a$ is scalar and independent of $x$, and all multipliers preserve the physical form domain. The new image energy gives

$$
\|q_\alpha\psi\|\le Ch(1+sa)^{1/2}.
\tag{17}
$$

The fixed moments give $\|b_\alpha w\|+\|pb_\alpha w\|\le C_p$. The old weighted constraint norm, with interpolation for the half potential power, gives $\|b_\alpha\psi\|\le C_ph^{7/16}$. The full scalar charge product rule, including angular derivatives of $G_a$, gives

$$
\|q_\alpha w\|
\le C(\sqrt\varepsilon+h+h/a).
\tag{18}
$$

Thus the second pairing in (16) is at most $C_ph^{19/16}$, using $a^{-1}\le s/2$. It is smaller than $Ch$. Absorbing the $ChY$ term yields

$$
Y^2\le C_ph(1+sa)^{1/2},
\tag{19}
$$

which is the second line of (4).

## Radial mean on the observed region

Take $a=M/s$ with fixed $M\ge2$, and abbreviate $G=G_{M/s}$. Define

$$
w=G\chi u,\qquad
m_G=G\chi h\partial_xu,\qquad
z_{G,\alpha}=xG\chi t_\alpha u,
\qquad A_G=\|x\sqrt Vw\|^2.
\tag{20}
$$

The previously proved mean-image equation and scalar charge product rule give

$$
Q_\alpha m_G=-3hz_{G,\alpha}+e_{G,\alpha},
\qquad
\|e_{G,\alpha}\|
\le C_M(h^{4/3}+h^{3/2}s)=O_M(h^{5/4}).
\tag{21}
$$

The extra term is $[Q_\alpha,G](\chi h\partial_xu)$. Its norm is bounded by $Chs\|\chi h\partial_xu\|$, and the established interior radial bound is $C\sqrt h$. This uses only the first derivative in (8). Squaring (21), and using $t_\alpha^2=2V$, gives

$$
q_L[m_G]=18h^2A_G+O_M(h^{9/4}),
\qquad \|m_G\|\le C\sqrt h.
\tag{22}
$$

Since $G$ is independent of $x$, radial integration gives the unchanged uncertainty identity

$$
2\operatorname{Re}\langle h\partial_xw,\mathcal Cw\rangle
=-6hA_G.
\tag{23}
$$

The lower potential observation and $0\le G\le1$ give $A_G\ge c\|w\|^2-Ce^{-c\sqrt{Nd}}$. The $O_M(\sqrt h)$ constraint bound in (4), together with $h\partial_xw=m_G+hG\chi'u$, therefore yields

$$
\boxed{
\|m_G\|\ge c_M\sqrt h\,\|w\|^2-Ch-Ce^{-c\sqrt{Nd}}.
}
\tag{24}
$$

If $\|w\|\ge b_0>0$ uniformly in rank, (22) and (24) show that $\|m_G\|^2$ is of order $h$, and the Rayleigh quotient of its normalized image is bounded above and below by positive constants times $h$. This is a conditional statement about this observed image, not a lower bound for the original mass-packet energy.

## Actual output energy interval

The same-charge potential identity for $z_\alpha=x\chi t_\alpha u$ is

$$
Q_\alpha z_\alpha
=2\chi\mathcal C u-x\chi t_\alpha Q_\alpha u
+h(x\chi'-\chi)b_\alpha u.
\tag{25}
$$

Multiplying by $G$ and retaining $[Q_\alpha,G]z_\alpha$, the new constraint bound, the established weighted physical charge estimate, and (8) give

$$
q_L[z_{G,\alpha}]^{1/2}
\le C_M(\sqrt h+h^{5/6}+hs)
\le C_M\sqrt h.
\tag{26}
$$

Its exact norm remains $\|z_{G,\alpha}\|^2=2A_G$. Charge-form duality with (21), valid for the same global or native Dirichlet realization, gives

$$
\|\Pi_\lambda z_{G,\alpha}\|
\le C\sqrt{\lambda/h}+C_Mh^{1/4}.
\tag{27}
$$

For the native Dirichlet case, one pairs $Q_\alpha m_G$ against a vector in the actual Dirichlet low spectral range and moves the symmetric charge onto that vector. This uses its charge-form norm, not invariance of that spectral range under $Q_\alpha$.

Together (26)–(27) prove the absolute two-sided capture estimate

$$
\boxed{
\|\mathbf1_{[0,\ell h]}(L)z_{G,\alpha}\|^2
+\|\mathbf1_{(Ah,\infty)}(L)z_{G,\alpha}\|^2
\le C_M\left(\ell+A^{-1}+h^{1/2}\right),
\qquad \ell>0,\ A>0.
}
\tag{28}
$$

Under the fixed positive observation premise in (24), the same estimate divided by $2A_G$ gives relative capture in $[\ell h,Ah]$: choose $\ell$ small and $A$ large for any prescribed fixed loss, then take rank large. The output scale is $h$, wider than the original mass scale $h^{5/3}$. No output Hamiltonian, boundary realization or angular truncation is changed.

## Constant radial polarization under observation

The simultaneous [strong polar-source theorem](core-polar-variance.md#radial-polarization-of-the-mean-potential) gives an exact identity for any compact physical form vector. Apply it to $w=G\chi u$ from (20):

$$
\begin{aligned}
\langle w,xb_\alpha w\rangle
={}&-\frac2{3h}\|Dw\|^2
+\frac2{3h}\operatorname{Re}\langle Dw,q_\alpha w\rangle\\
&+\frac h6\|x^{-1}w\|^2
-\frac13\operatorname{Re}\langle w,x^{-1}q_\alpha w\rangle,
\qquad D=h\partial_x.
\end{aligned}
\tag{29}
$$

Here $\|q_\alpha w\|\le C_Mh^{3/4}$ by the complete angular cutoff product rule, whereas $\|Dw\|\le C\sqrt h$. Hence

$$
\boxed{
\langle w,xb_\alpha w\rangle
=-\frac2{3h}\|Dw\|^2+O_M(h^{1/4}).
}
\tag{30}
$$

The identity is valid by form approximation for the Lipschitz angular multiplier; it differentiates no second derivative of $G$.

For either realization define its actual charge polar isometries and common vector

$$
\mathsf S_\alpha=\overline{Q_\alpha L^{-1/2}}P_+,
\qquad
v_G=\frac1{3h}L^{1/2}m_G,
\qquad
\mathsf W_\alpha=iC_\alpha\mathsf S_\alpha,
\qquad
\mathsf D=P_+-\overline{\mathsf W}^{\,*}\overline{\mathsf W}.
\tag{31}
$$

The bar is the average over the sixteen charge labels. The bounded polar identity and (21) give

$$
\|xG\chi\overline b u-\overline{\mathsf W}v_G\|\le C_Mh^{1/4},
\qquad \|v_G\|^2=2A_G+O_M(h^{1/4}).
\tag{32}
$$

Average (30), apply Cauchy–Schwarz against $w$, and use (32). If $\|w\|\ge b_0>0$, then (23)–(24) give $\|Dw\|\ge c_{M,b_0}\sqrt h$ for large rank. Consequently

$$
\boxed{
\|\overline{\mathsf W}v_G\|\ge c_{M,b_0}>0,
\qquad
\langle v_G,\mathsf Dv_G\rangle
\le\|v_G\|^2-c_{M,b_0}^2.
}
\tag{33}
$$

This is a fixed gap from maximal centered variance on the nonnegligibly observed small-frequency sector. It is not an upper bound tending to zero for the variance. The actual centered potential variance equals the displayed defect up to $O_M(h^{1/4})$, by the same averaged-isometry identity as in the preceding hierarchy. The sector probability premise remains essential.

## Domain and remaining input

At fixed rank all non-scalar multipliers are smooth and bounded on the fixed annulus. The scalar $G_a$ is Lipschitz and has the weak first derivative (8). The physical form product rule and matrix multiplier identity extend to this case by first-derivative approximation; alternatively (12) follows directly from weak derivatives and integration by parts. In (16) and (23) the radial cutoff gives zero endpoint trace. Neither a second derivative of $\mu$ nor a self-adjoint Dirichlet charge is used.

The gain in (4) is obtained on actual packet vectors, before normalizing any small observation. It does not prove that a mass packet has positive probability where $\mu=O(s^{-1})$. Configurations with a separated color eigenvalue can have much larger one-particle frequency while retaining the existing scalar-potential bounds. The complement therefore requires separate control. Even inside this region, the centered potential variance and the coupled state count are not determined by (4) or (28). The original positive point-spectrum question remains unresolved.

## Frequency continuation

The forty-sixth-batch [weighted frequency theorem](core-frequency-tail.md) gives a global frequency-weighted constraint and a scalar high-frequency observation near a rank-bounded block split. The [kinetic continuation](core-balanced-kinetic.md) sharpens the actual active derivative and mean-image joint frame on the small-frequency region. Its actual-packet corollary forces ordinary orbital energy when that observation is nonzero. None of these conclusions supplies the observation probability.
