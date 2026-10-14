# Force observation across a matrix spectral gap

## Result

An actual matrix spectral gap turns the scalar force estimate into a narrow transverse observation for the entire low physical spectral packet. This uses the canonical BFSS force and scalar spectral IMS, retaining all fermion occupations and both parities. No fast vacuum projection is imposed.

Use the normalized Cartesian convention

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
L=-h^2\Delta_y+2\Phi(y)+2s^2v(y),
\qquad
v(y)=\frac12\sum_{i<j}\|[y_i,y_j]_{\mathfrak g}\|_{\rm HS}^2.
\tag{1}
$$

Let $\Pi_\varepsilon$ be the actual global physical spectral projection, or that of a native full Dirichlet ball or radial annulus. Fix a spatial component, written $y_1$, and a real threshold $t$. Define

$$
\begin{aligned}
g_t(y)&=\operatorname{dist}(t,\operatorname{spec}y_1),\\
P_t(y)&=\mathbf1_{(t,\infty)}(y_1),\qquad Q_t=I-P_t,\\
Z_{t,i}(y)&=P_ty_iQ_t+Q_ty_iP_t,\qquad
z_t(y)=\left(\sum_i\|Z_{t,i}\|_{\rm HS}^2\right)^{1/2}.
\end{aligned}
\tag{2}
$$

The projection is smooth on every component of $g_t>0$, and $Z_{t,1}=0$ exactly. On a fixed smaller ball $|y|\le\rho_0$, choose any fixed upper bound $g_{\max}>0$. There are constants $K,C,c,c_0>0$ such that, for the actual mass window $\varepsilon\le b/(dN^{4/3})$ and

$$
C s^{-1/2}\le g\le g_{\max},
\tag{3}
$$

one has uniformly in $t$

$$
\boxed{
\left\|
\mathbf1_{\{|y|\le\rho_0\}}
\mathbf1_{\{g_t\ge2g\}}
\mathbf1_{\{z_t\ge K g^{-2}s^{-3/2}\}}
\Pi_\varepsilon
\right\|
\le C e^{-cN/g}.
}
\tag{4}
$$

For a fixed positive gap, the transverse width is $O(s^{-3/2})=O(N^{-3/4})$ in normalized coordinates. Its squared size has the same rank order as the total vacuum width of a fixed-rank off-block sector. Equation (4) is a spatial statement about the actual full packet; it does not select that vacuum or bound a fast excitation number.

The potential-restricted version of (4) holds on the larger spectral window $\varepsilon\le c_0/s$ without invoking the earlier potential-tail theorem. The mass-window version follows by adding its accepted exponential upper-potential observation. The estimate includes zero and continuous spectrum.

These are forty-seventh-batch direct derivations, pending independent review. The new inputs are an exact off-block Euler identity and its force coercivity. The preceding physical force estimate and scalar spectral IMS are used at their established scope.

## Exact off-block identity

At a fixed configuration choose any orthogonal projection $P$ commuting with $y_1$, and put $Q=I-P$. Write

$$
D_i=Py_iP+Qy_iQ,\qquad
Z_i=Py_iQ+Qy_iP,
\qquad y_i=D_i+Z_i.
\tag{5}
$$

Suppose the spectra of $D_1$ on $P$ and $Q$ are separated by at least $\gamma>0$. Then $Z_1=0$. For each $i<j$ set

$$
C_{ij}=[D_i,D_j]_{\mathfrak g},\qquad
B_{ij}=[Z_i,Z_j]_{\mathfrak g},\qquad
M_{ij}=[D_i,Z_j]_{\mathfrak g}+[Z_i,D_j]_{\mathfrak g}.
\tag{6}
$$

The first two matrices are block diagonal and the third is off block. Orthogonality in Hilbert--Schmidt norm gives

$$
v(D+Z)
=\frac12\sum_{i<j}\|C_{ij}+B_{ij}\|^2
+\frac12\sum_{i<j}\|M_{ij}\|^2.
\tag{7}
$$

Differentiate $v(D+\tau Z)$ at $\tau=1$, with $D$ and $P$ fixed. This gives the exact identity

$$
\boxed{
\langle Z,\nabla v(y)\rangle
=\sum_{i<j}\|M_{ij}\|^2
+2\sum_{i<j}\langle C_{ij}+B_{ij},B_{ij}\rangle.
}
\tag{8}
$$

The total diagonal commutator $C+B$ is retained. Bounding $C$ separately would introduce an unnecessary small-transverse-coordinate premise.

The elementary commutator bound $\|[A,B]_{\mathfrak g}\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}$ yields

$$
\sum_{i<j}\|B_{ij}\|^2\le2|Z|^4,
\qquad
\sum_{i<j}\|C_{ij}+B_{ij}\|^2\le2v(y).
\tag{9}
$$

Also $M_{1j}=[D_1,Z_j]_{\mathfrak g}$, so the actual spectral gap gives

$$
\sum_{i<j}\|M_{ij}\|^2
\ge\sum_{j>1}\|[D_1,Z_j]_{\mathfrak g}\|^2
\ge\gamma^2|Z|^2.
\tag{10}
$$

Thus at every such configuration,

$$
\boxed{
\langle Z,\nabla v(y)\rangle
\ge\left(\gamma^2-4\sqrt{v(y)}\right)|Z|^2.
}
\tag{11}
$$

There is no assumption that $D_i$ commute, that their operator norms are small relative to $\gamma$, or that $Z$ is already narrow. The projection may depend on the configuration: (8) differentiates along the off-block vector at that one point and does not differentiate $P$.

On $s^2v(y)\le T$ and $\gamma^2\ge8\sqrt T/s$, (11) and Cauchy--Schwarz imply

$$
\boxed{
|Z|^2
\le\frac4{s^4\gamma^4}
|\nabla(s^2v)(y)|^2.
}
\tag{12}
$$

This is force coercivity at the actual configuration. It has no fermionic or spectral premise.

## Physical form barrier

For every compact physical form vector $u$ supported in $|y|\le\rho$, the [actual sixteen-charge force theorem](core-force-packet.md#result) gives

$$
\|\,|\nabla(s^2v)|u\|^2
\le C_\rho\left(s^2q_L[u]+s\|u\|^2\right).
\tag{13}
$$

This theorem uses the physical BFSS square and includes its Yukawa interference. It is not a positivity claim for an ungauged scalar Hamiltonian.

For a physical vector supported also in $s^2v\le T$ and in a gap chart with separation at least $g$, combine (12) and (13):

$$
\boxed{
q_L[u]
\ge\frac{s^2g^4}{4C_\rho}\|z_tu\|^2
-\frac1s\|u\|^2.
}
\tag{14}
$$

Choose a fixed $A>0$, depending on $\rho$, so that $A^2/(4C_\rho)-1\ge2$. On the additional support

$$
z_t\ge R_g:=A g^{-2}s^{-3/2},
\tag{15}
$$

the actual form therefore has the uniform local barrier

$$
\boxed{\qquad q_L[u]\ge\frac2s\|u\|^2.\qquad}
\tag{16}
$$

The width in (15) follows from the $s\|u\|^2$ term in the genuine force estimate. Replacing that term by a small-energy assumption would give a false width.

For comparison, before iterating localization, (12) already gives an actual transverse second-moment estimate of order $1/(s^3g^4)$ on a compact mass packet. The spectral barrier in (16) gives the stronger operator-norm tail below.

## Spectral projection derivative

The gap function $g_t$ is one-Lipschitz in the Hilbert--Schmidt configuration metric. At a point with $g_t\ge g$, the derivative of $P_t$ in a perturbation $H$ of $y_1$ has only opposite-block entries, with matrix elements

$$
(DP_t[H])_{ab}=\frac{H_{ab}}{\lambda_a-\lambda_b}
\quad(a\in P_t,\ b\in Q_t)
\tag{17}
$$

and the matching adjoint entry. Since the two spectral sets have separation at least $2g$,

$$
\|DP_t[H]\|_{\rm HS}\le\frac1{2g}\|H\|_{\rm HS}.
\tag{18}
$$

Writing $Z_i=[P_t,[P_t,y_i]]$ and differentiating now gives

$$
\|DZ_t[H]\|_{\rm HS,row}
\le C\left(1+\frac{m(y)}g\right)|H|,
\qquad
m(y)=\left(\sum_i\|y_i\|_{\rm op}^2\right)^{1/2}
\le|y|.
\tag{19}
$$

Consequently $z_t$ is locally Lipschitz with the same bound. No color-dimension factor enters. Cutoffs supported in $g_t\ge g$ vanish in a neighborhood of every rank-changing spectral crossing, so their products with functions of $z_t$ extend as global Lipschitz multipliers. All these scalar functions are gauge invariant.

## Whole-packet propagation

Fix $0<\rho_0<\rho_1$ and $0<T_0<T_1$. We first prove the potential-restricted statement

$$
\left\|
\mathbf1_{\{|y|\le\rho_0\}}
\mathbf1_{\{s^2v\le T_0\}}
\mathbf1_{\{g_t\ge2g\}}
\mathbf1_{\{z_t\ge2R_g\}}
\Pi_\varepsilon
\right\|
\le C e^{-cN/g},
\qquad \varepsilon\le1/s.
\tag{20}
$$

Take $g\le g_{\max}$ and $g^2\ge C_{T_1}/s$, with the constant large enough for (12). Construct nested scalar contractions $X_0=I,X_1,\ldots,X_J$ such that

* $X_j$ is supported in $|y|<\rho_1$, $s^2v<T_1$, $g_t>g$, and $z_t>R_g$.
* $X_{j-1}=1$ on the support of $X_j$ and its first derivative when $j\ge2$.
* $X_J=1$ on the region displayed in (20).

Use equally spaced collars in the four scalar variables. The first multiplier is supported strictly inside the outer conditions; an immaterial fixed fraction of each collar supplies this convention. The ordinary pointwise force bound $|\nabla v|^2\le8|y|^2v$ gives $|\nabla(s^2v)|\le C_{\rho_1,T_1}s$ on the potential collar. Equations (18)–(19) control the gap and transverse collars. Hence

$$
|\nabla X_j|
\le CJ\left[1+s+g^{-1}
+R_g^{-1}(1+\rho_1/g)\right]X_{j-1}
\le CJg s^{3/2}X_{j-1}.
\tag{21}
$$

The last inequality uses $g\ge C s^{-1/2}$ and the fixed upper bound on $g$. Constants depend on the fixed collars, not on $t,N,g,J$.

Set $m_j=\|X_j\Pi_\varepsilon\|$. The actual scalar IMS identity and the operator norm of the whole spectral packet give

$$
\begin{aligned}
q_L[X_ju]
&=\operatorname{Re}\langle X_j^2u,Lu\rangle
+h^2\|\,|\nabla X_j|u\|^2,\\
\left|\langle X_j^2u,Lu\rangle\right|
&\le\varepsilon m_j^2
\qquad(u\in\operatorname{Ran}\Pi_\varepsilon,\ \|u\|=1).
\end{aligned}
\tag{22}
$$

The second line uses $L\Pi_\varepsilon$ and $\Pi_\varepsilon X_j^2\Pi_\varepsilon$; it does not replace the term by $\varepsilon\|X_ju\|^2$ for each vector.

Every $X_ju$ has the barrier (16). Taking the supremum in (22), then using (21), gives

$$
\left(\frac2s-\varepsilon\right)m_j^2
\le C h^2J^2g^2s^3m_{j-1}^2.
\tag{23}
$$

Since $hs^2=1/N$ exactly, for $\varepsilon\le1/s$ this becomes

$$
m_j^2\le C\left(\frac{Jg}{N}\right)^2m_{j-1}^2.
\tag{24}
$$

Choose $J=\lfloor cN/g\rfloor$ with fixed sufficiently small $c$. Then $m_j\le m_{j-1}/2$, and $m_0=1$ proves (20). The gap chart can have any rank and can be disconnected; no count of its components occurs in this scalar argument.

For a native Dirichlet realization, every multiplier preserves its zero form trace. The same calculation uses that realization's own spectral projection. On a ball whose outer radius is below $\rho_0$, the radial cutoff can be omitted. No charge image is assigned a Dirichlet operator boundary condition.

## Removing the potential condition

For the actual mass packet on $|y|\le\rho_0$, the established [upper-potential observation](core-potential-observation.md) supplies a fixed $T_0$ with

$$
\left\|\mathbf1_{\{|y|\le\rho_0\}}
\mathbf1_{\{s^2v>T_0\}}\Pi_\varepsilon\right\|
\le C e^{-c\sqrt{Nd}}.
\tag{25}
$$

Choose $T_1>T_0$ in (20). The observed event in (4) splits into the region of (20) and the region of (25). For the allowed gaps,

$$
\frac{\sqrt{Nd}}{N/g}=gs\ge C\sqrt s.
\tag{26}
$$

Thus the second exponential is absorbed into the first at sufficiently large rank. Increasing the fixed constant from $2A$ to $K$ proves (4).

The same argument retains the entire actual low Dirichlet space. Fixed energy constants and the fixed radial collar affect $C,c,K$, but neither a favorable occupation nor an angular sector is added.

## Relation to high configuration frequency

The preceding [frequency geometry](core-frequency-tail.md) and the new genuine-gap decomposition concern high one-particle frequency. When a resulting channel has matrix gap $g\asymp a^3$, (3) is satisfied if

$$
a\gg s^{-1/6}\asymp h^{1/24}.
\tag{27}
$$

On such a channel, (4) replaces the potential-only transverse scale $1/(sa^3)$ by

$$
z_t\le C s^{-3/2}a^{-6}
\tag{28}
$$

up to an exponentially small observation. The ratio of this width to the actual gap is

$$
\frac{s^{-3/2}a^{-6}}{a^3}
=(sa^6)^{-3/2}=o(1).
\tag{29}
$$

For fixed $a>0$, a positive threshold of order $a$ also bounds the peeled block rank by $C a^{-2}$. In physical coordinates, multiplication by the natural radius $\sqrt d\,N^{-1/6}$ converts the fixed-gap width $N^{-3/4}$ into $N^{1/12}$, the rank order of the total transverse vacuum radius for a fixed-rank block separated at order $N^{5/6}$.

Passing (4) through a continuous scalar frame requires its actual squared norm and derivative bookkeeping. Uniformity in the threshold permits integration over a finite measure parameter interval when the scalar frame has an integrable uniform amplitude bound. It does not identify projections from distinct thresholds, furnish a canonical fast line, or remove their moving gauge and fermion connections.

The same estimate applies to angular thresholds on a fixed annulus. Replace the constant threshold by $t|y|$, with $t$ in a fixed bounded interval, and set

$$
\widetilde P_t(y)=\mathbf1_{(t|y|,\infty)}(y_1),
\qquad
\widetilde g_t(y)=\operatorname{dist}(t|y|,\operatorname{spec}y_1).
\tag{30}
$$

The new gap function is $(1+|t|)$-Lipschitz. The derivative of the scalar threshold contributes $-t\,d|y|\,I$ to the matrix perturbation, whose opposite-block entries vanish. Thus (18)–(19) retain exactly the same off-diagonal derivative bound. Add a fixed inner radial collar to the scalar propagation if needed; its derivative is uniformly bounded and is absorbed in (21). Equations (4) and (20) hold with these new objects, uniformly in bounded $t$. On the annulus, a gap of order $a^3$ for $\omega_1$ is comparable to its Cartesian gap, so (27)–(29) apply directly to an angular frequency frame.

## Limitation

The result sharpens a spatial observation using the complete physical force. It does not assert that small transverse width forces low fast occupation, that an arbitrary narrow coefficient has a small slow derivative, or that the block-diagonal backgrounds commute. Those further properties require the actual charge equation and its moving normal frame. The unresolved small-frequency probability and the full coupled low-level count remain separate from (4).

## Quadratic-radius continuation

The [forty-eighth-batch quadratic frame](core-quadratic-block.md) derives a rotation-invariant counterpart by thresholding $\sum_i\omega_i^2$. Its exact normal constraint replaces $Z_e=0$, and a rectangular curl identity supplies the force coercivity needed for the same whole-packet IMS mechanism. The frame simultaneously bounds every large-block matrix frequency. The [actual quadratic slice](core-quadratic-slice.md) has its own density and moving connection; the component-gap fast normal form is not transferred without those terms.
