# Directional gauge current and its actual variance cap

Batch 75 continuation: an [explicit selected Yukawa sea](core-yukawa-sea-current-obstruction.md) satisfies this cap and the [forced gauge-orbit budget](core-yukawa-sea-orbit-cost.md). These fiber constraints therefore need additional spatial information before yielding an exclusion. The sea is not a constructed native low-energy packet.

## Result

The spin trace of the returned-current equation loses a physical gauge-current vector. Retaining that vector and controlling its functional localization gives a new actual fermionic support restriction.

Define the nine physical self-adjoint multipliers

$$
V_i=\delta G_{y_i}
=\delta\sum_a y_i^aG_a,\qquad
J=\sum_{i=1}^9V_i^2,\qquad
\tau=\frac{81}{4}.
\tag{1}
$$

On the existing buffered cap they are uniformly bounded native multipliers. More strongly,

$$
\boxed{
\|[S_\alpha,V_i]z\|
\le C\sqrt h\,\|z\|_{\mathcal H_{\mathsf A}},
\qquad
\|[V_i,V_j]\|\le Ch.
}
\tag{2}
$$

This makes fixed smooth functions of $J$, $U$, and $x$ legitimate new observations of the original actual packet: they preserve its small native energy, small $B$ image, and radial derivative bound.

The actual support conclusion is

$$
\boxed{
\left\|
\left(J-4U^2+\frac{81U}{2x^2}\right)_+\psi
\right\|\longrightarrow0.
}
\tag{3}
$$

More precisely, for every fixed $\epsilon>0$,

$$
\left\|
\mathbf1_{[\epsilon,\infty)}
\left(J-4U^2+\frac{81U}{2x^2}\right)\psi
\right\|=o(1).
\tag{4}
$$

The spectral projection in (4) is a fiberwise multiplier and is used only to state the conclusion; the proof localizes with smooth functions.

There is also a complete symmetric directional Gram. Put $t_\alpha=[S_\alpha,C]\psi$, where $C=\delta G$ is the full color column. Then

$$
\boxed{
\operatorname{Re}\langle t_\alpha,t_\beta\rangle
=
4\langle\psi,U\psi\rangle\,\delta_{\alpha\beta}
+2\sum_i\langle\psi,V_i\psi\rangle(\gamma_i)_{\alpha\beta}
+o(1).
}
\tag{5}
$$

Thus all $126$ symmetric gamma-four components vanish, while the nine gamma-one components retain the physical color current. Localizing this directional positivity gives

$$
\|(\pm V_n-2U)_+\psi\|=o(1),\qquad
V_n=\sum_i n_iV_i,\quad |n|=1.
\tag{6}
$$

The variance bound (3) is stronger than the radius $2U$ suggested by (6): the actual radial half-density costs $81U/(2x^2)$ of the available variance. This conclusion uses the actual small-energy and radial-source hypotheses. It is not a universal operator inequality for arbitrary physical sections.

The result does not prove a positive lower bound for $J$ that contradicts (3). The finite-mass point-spectrum question and raw-response norm tightness remain unresolved. These seventy-fourth-batch derivations are pending independent review.

## Actual setting

Retain the full fermion representation and original global or native Dirichlet Hamiltonian,

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad
s=\sqrt{d/N},\quad \delta=hs,\quad
\delta^2N=h,\quad hN=s^{-2},\\
L=-h^2\Delta+2\Phi+2U,\quad
\mathsf A=L/h,\quad
S_\alpha=Q_\alpha/\sqrt h,\quad
B=\Phi+2U.
\end{gathered}
\tag{7}
$$

The actual packet has

$$
\begin{gathered}
\|\psi\|\le C,\qquad q_{\mathsf A}[\psi]=o(1),\qquad
\|B\psi\|=O(\sqrt h),\\
\|h\partial_r\widehat\psi\|=O(\sqrt h),\qquad
r=\log x,\quad \widehat\psi=x^{9d/2}\psi.
\end{gathered}
\tag{8}
$$

These are the accepted actual vacuum and radial-source properties. The cap has $x_-\le x\le\rho$, $U\ge u_->0$, $s\|\mathcal A(y)\|\le C$, and $|\nabla U|\le C$. In particular $\|\operatorname{ad}_{y_i}\|\le C/s$. The complete ambient spin trace and local derivative estimate are

$$
q_{\mathsf A}[z]=\frac1{16}\sum_\alpha\|S_\alpha z\|^2,\qquad
\|h\nabla z\|\le C\|z\|_{\mathcal H_{\mathsf A}}.
\tag{9}
$$

The accepted [covariant transport](core-vacuum-covariant-transport.md) gives bounded native rows and columns for $C=\delta G$, $K=[C,B]/h$, and

$$
[\mathsf A,C]=-2K,\qquad
\operatorname{Re}\langle Cz,Kz\rangle=\langle z,\Phi z\rangle.
\tag{10}
$$

The second identity holds for every supported physical form vector for which the displayed products are defined. The existing scalar buffer is retained throughout.

## Physical multiplier and exact color return

The color contraction makes $V_i$ gauge invariant even though its individual color factors are not. Its uniform norm follows from the complete Casimir:

$$
0\le H:=\delta^2C_G\le24I,\qquad
\|V_i\|\le\sqrt{24}\,|y_i|.
\tag{11}
$$

Let $T_i^{\rm ext}=is\,\operatorname{ad}_{y_i}$ act on the external color index of a covariant column. The color commutator and adjoint Casimir give the exact physical return

$$
\boxed{C^*T_i^{\rm ext}C=-V_i.}
\tag{12}
$$

Indeed the real skew coefficient contracts only the antisymmetric part of $G_aG_b$; the contraction of its structure constants is the adjoint Casimir $2N$. The coefficient is $s\delta^2N=\delta$, with the minus sign fixed by the Gauss convention $\mathscr G_a=D_a^{\rm orb}-iG_a$ of the covariant-transport note.

The $V_i$ are linear in $y$, so

$$
[\mathsf A,V_i]
=-2\delta\sum_aG_a h\partial_{ia}
+\frac2h[\Phi,V_i].
\tag{13}
$$

The first term has constant coefficients and Fourier symbol bounded by $C|p|$ using (11). The second is bounded on the cap by the fixed-degree commutator estimate: $V_i$ has Clifford degree two and the one-particle frequencies of $\Phi$ are $O(h)$. Thus

$$
\|[\mathsf A,V_i]z\|\le C\|z\|_{\mathcal H_{\mathsf A}}.
\tag{14}
$$

Apply the self-adjoint flow argument of [returned-current control](core-returned-current-control.md): the derivative of the form along $e^{itV_i}$ is bounded by $C\|z\|\|e^{itV_i}z\|_{\mathcal H_{\mathsf A}}$. It follows that the group has native norm at most $C(1+|t|)$ on supported vectors, and a smooth Fourier function equal to the identity on its bounded coefficient spectrum gives a uniform native bound for $V_i$. The same argument is local in the original domain and preserves the original support and boundary trace.

Finally,

$$
[V_i,V_j]=-i\delta^2G_{[y_i,y_j]}
\tag{15}
$$

up to the fixed choice of real Lie bracket sign. Its norm is at most $Ch$, because $\|\delta G_\xi\|\le C|\xi|$, $|[y_i,y_j]|\le C/s$, and $\delta/s=h$. Only this norm estimate is used below.

## Small complete supercharge commutator

Write $Q_\alpha=-ih\sum_j\Gamma_{j\alpha}\partial_j+c(\mathcal B_\alpha)$, and use the color convention $[G_a,c(v)]=-ic((A_a\otimes I)v)$. For a fixed spatial index $i$,

$$
\begin{aligned}
[S_\alpha,V_i]
={}&-i\sqrt h\,\delta D_{\gamma_i e_\alpha}
+\frac{\delta}{\sqrt h}D_{i,\alpha}\\
&+\frac{i\delta}{\sqrt h}
c((\operatorname{ad}_{y_i}\otimes I)\mathcal B_\alpha),
\end{aligned}
\tag{16}
$$

where

$$
D_u=\sum_a c(e_a\otimes u)G_a,\qquad
D_{i,\alpha}
=h\sum_{j,a}c(\operatorname{ad}_{y_i}e_a\otimes\gamma_j e_\alpha)
\partial_{ja}.
\tag{17}
$$

All three terms in (16) are retained.

The complete-fermion cubic coefficient has an exact Casimir square. For a real unit spinor $u$, $D_u$ is Hermitian, and CAR plus the color commutator gives

$$
D_u^2=C_G+2\sum_aG_a^{(u)}G_a.
\tag{18}
$$

Here $G_a^{(u)}$ is the generator of the single adjoint Clifford copy selected by $u$. In that copy,

$$
\sum_a(G_a^{(u)})^2=\frac{Nd}{4}I.
\tag{19}
$$

One may obtain (19) directly by expanding the Clifford quadratic generators: the degree-four coefficient cancels by Jacobi, and the scalar contraction is the displayed color Casimir. Consequently

$$
\|D_u\|^2
\le \|C_G\|
+2\|(G_a^{(u)})_a\|_{\rm col}\|(G_a)_a\|_{\rm col}
\le (24+\sqrt{24})Nd.
\tag{20}
$$

Thus the first term of (16) is $O(\sqrt h)$ in operator norm.

The variable differential term requires its ordering remainder. Put $A=\operatorname{ad}_{y_i}$. The principal metric in the square of $D_{i,\alpha}$ is $\delta_{jk}A^*A$, since the real gamma matrices give $\langle\gamma_j e_\alpha,\gamma_k e_\alpha\rangle=\delta_{jk}$. The coefficient divergence is zero. The remaining first-order row is a fixed sum of

$$
\sum_a
\left(
c(Ae_a\otimes\gamma_i e_\alpha)
c([e_a,e_b]\otimes\gamma_k e_\alpha)
-\langle Ae_a,[e_a,e_b]\rangle\delta_{ik}
\right).
\tag{21}
$$

The Clifford row in the first factor has norm $\|A\|_{\rm HS}\le C\sqrt N$. The color-by-color Lie--Clifford block in the second factor has norm $C\sqrt N$, by the accepted adjoint-spin coupling bound. Their product and the scalar contraction therefore have complete row norm $CN$. The exact Clifford integration identity then proves

$$
\|D_{i,\alpha}z\|^2
\le Cs^{-2}\|h\nabla z\|^2
+ChN\|z\|\|h\nabla z\|
\le Cs^{-2}\|z\|_{\mathcal H_{\mathsf A}}^2.
\tag{22}
$$

This pays the position derivative of $A$; it is not a frozen-symbol estimate. Multiplication by $\delta/\sqrt h$ gives $\delta/(\sqrt h\,s)=\sqrt h$.

The last term of (16) is also $O(\sqrt h)$ because the complete potential vector $\mathcal B_\alpha$ is bounded on the cap and $\|\operatorname{ad}_{y_i}\|\le C/s$. Together (20)--(22) prove (2).

## Admissible functional observation

The small commutator is stronger than a native multiplier bound. For every fixed smooth compactly supported function $F$ of the commuting variables $J$, $U$, and $x$, set

$$
z=F(J,U,x)\psi.
\tag{23}
$$

Then

$$
\begin{gathered}
q_{\mathsf A}[z]=o(1),\qquad
\|Bz\|=O(\sqrt h),\qquad
\|h\partial_r\widehat z\|=O(\sqrt h).
\end{gathered}
\tag{24}
$$

Here is the functional-calculus justification. The products $V_i^2$ are native multipliers and

$$
[S_\alpha,J]=\sum_i
\bigl([S_\alpha,V_i]V_i+V_i[S_\alpha,V_i]\bigr)
=O_{\mathcal H_{\mathsf A}\to L^2}(\sqrt h).
\tag{25}
$$

Also $[\mathsf A,J]=\sum_i([\mathsf A,V_i]V_i+V_i[\mathsf A,V_i])$ maps the native form space to $L^2$ uniformly. Its self-adjoint flow therefore has the same polynomial native bound used above. The Duhamel formula for $[S_\alpha,e^{itJ}]$, followed by the smooth Fourier representation of $F$, gives $[S_\alpha,F(J,U,x)]=O(\sqrt h)$ from the native form space to $L^2$. The scalar $U$ and $x$ commute with $J$ and have the same or smaller charge product-rule cost.

The fixed-degree estimate gives $[B,V_i]=O(h)$ and hence $[B,J]=O(h)$ as bounded multipliers. The same Fourier argument gives $[B,F(J,U,x)]=O(h)$. This proves the first two statements in (24).

For the radial derivative, $J$, $U$, and $x$ have homogeneities two, four, and one. Their radial derivatives commute with them. Therefore

$$
[h\partial_r,F(J,U,x)]
=h\bigl(2J F_J+4U F_U+xF_x\bigr),
\tag{26}
$$

which is $O(h)$ on the cap. Equation (8) proves the final statement of (24). No vacuum invariance of $F(J,U,x)$ is needed: the full form, physical Gauss condition, and actual radial derivative are sufficient.

The same argument applies to $F(V_n,U,x)$ for every fixed real unit direction $n$.

## Directional Gram and its scope

For a covariant color column $Z$, polarizing the complete single-charge superalgebra gives

$$
\operatorname{Re}\langle S_\alpha Z,S_\beta Z\rangle
=q_{\mathsf A}[Z]\delta_{\alpha\beta}
-2\sum_i\langle Z,T_i^{\rm ext}Z\rangle
(\gamma_i)_{\alpha\beta}.
\tag{27}
$$

For $Z=C\psi$, the difference between $S_\alpha Z$ and $t_\alpha=[S_\alpha,C]\psi$ is $C S_\alpha\psi=o(1)$. Equations (10) and the small actual energy give $q_{\mathsf A}[C\psi]=4\langle\psi,U\psi\rangle+o(1)$. Using (12) proves (5).

The symmetric matrices in spin dimension sixteen decompose into the identity, the nine gamma-one matrices, and the $126$ gamma-four matrices. Equation (5) therefore retains all symmetric components, rather than only their trace. An invariant scalar observation with first derivative bounded by $Cs$ can be inserted in (5); the scalar charge product rule makes its extra term $o(1)$.

For a unit spatial direction $n$, choose a real unit spinor in an eigenspace of $\gamma_n$ with eigenvalue $+1$ or $-1$. Positivity of its charge norm gives, for any actual family $z$ satisfying the first two conditions in (24),

$$
\langle z,(2U\pm V_n)z\rangle\ge-o(1).
\tag{28}
$$

The reason is that (10) transfers the small source of $z$ through $C$, so $q_{\mathsf A}[Cz]=-2\langle z,\Phi z\rangle+o(1) =4\langle z,Uz\rangle+o(1)$. Take $z$ to be a smooth function of $2U\pm V_n$ times $\psi$, supported where that commuting self-adjoint multiplier is at most $-\epsilon$. Equation (28) forces its norm to vanish. Approximation gives (6).

The Gram positivity in (27) is universal, but replacing its energy by $4U$ is an actual low-energy statement. Thus (6) is not an algebraic inequality on every fermion fiber. Likewise its proof does not establish $V_i\psi=o(1)$.

## Geometric variance and radial cost

The stronger variance restriction uses physical Gauss and the ordinary angular kinetic energy. Define the real commutator map

$$
\mathscr B_y:\mathbb R^9\longrightarrow\mathbb R^{9d},
\qquad
(\mathscr B_y n)_j=[y_j,\sum_i n_i y_i].
\tag{29}
$$

The normalization is $v(y)=\frac12\sum_{i<j}|[y_i,y_j]|^2$ and $U=s^2v$. For each color component, the coefficients of $\mathscr B_y$ form a real skew nine-by-nine matrix. Its largest singular value squared is at most half its Frobenius norm squared. Summing over color gives

$$
\boxed{
\|\mathscr B_y\|_{\rm op}^2
\le\frac12\sum_{i,j}|[y_i,y_j]|^2
=2v(y)=\frac{2U}{s^2}.
}
\tag{30}
$$

The gauge vector fields are tangent to the radial sphere. Physical Gauss therefore gives, pointwise for a compact physical section $z$,

$$
(V_i z)_i=-\frac{i\delta}{x}\mathscr B_y^*\nabla_S z,\qquad
\sum_i|V_i z|^2
\le\frac{2U}{x^2}|h\nabla_S z|^2.
\tag{31}
$$

The angular derivative commutes with the radial half-density. Multiplying (31) by $x^2/(2U)$ and integrating yields the exact inequality

$$
\left\langle z,\frac{x^2}{2U}Jz\right\rangle
\le\|h\nabla_S\widehat z\|^2.
\tag{32}
$$

No inertia inverse is differentiated, and no lower inertia gap is assumed.

For the actual functional observations (23), their angular kinetic energy is

$$
\|h\nabla_S\widehat z\|^2
=\langle z,(2Ux^2-\tau)z\rangle+o(1).
\tag{33}
$$

This extension of the existing angular identity can be checked directly without assuming that $z$ remains in the moving vacuum. Let $D=9d$. The exact radial half-density form of $L$, applied to $xz$, is

$$
\begin{aligned}
q_L[xz]
={}&\|h(\partial_r+1)\widehat z\|^2
+\|h\nabla_S\widehat z\|^2
+\frac{h^2D(D-4)}4\|z\|^2\\
&+2\langle z,x^2(B-U)z\rangle.
\end{aligned}
\tag{34}
$$

Here $h^2D(D-4)/4=\tau-9h$. The scalar $x$ preserves form-smallness, and (24) makes the radial term $O(h)$ and the $B$ pairing $O(\sqrt h)$. Equation (33) follows.

Combining (32)--(33), every such $z$ satisfies

$$
\left\langle z,
\frac{x^2}{2U}
\left(J-4U^2+\frac{2\tau U}{x^2}\right)z
\right\rangle\le o(1).
\tag{35}
$$

Let

$$
\mathcal D_V=J-4U^2+\frac{2\tau U}{x^2}.
\tag{36}
$$

It is a fixed smooth function of the commuting variables in (23). Choose a smooth cutoff $f_\epsilon(\mathcal D_V)$ equal to one on $[\epsilon,\infty)$ and zero below $\epsilon/2$, and put $z=f_\epsilon(\mathcal D_V)\psi$. The scalar $x^2/(2U)$ has a positive lower bound on the cap. Equation (35) forces $\|z\|=o(1)$, proving (4). The uniformly bounded spectrum on the cap then gives (3).

## Meaning and remaining lower bound

At a surviving scalar geometry with $2Ux^2>\tau$, the allowed actual current variance is

$$
J\ \le\ 4U^2-\frac{2\tau U}{x^2}
=4U^2\left(1-\frac{\tau}{2Ux^2}\right)
\tag{37}
$$

in the support sense (3)--(4). At the angular kinetic boundary $2Ux^2=\tau$, this forces $J$ to zero on the corresponding localized actual mass. Below that boundary it recovers the existing scalar exclusion.

The right side is strictly smaller than $4U^2$. The restriction depends on the fermionic color-current spectrum, which the scalar returned Ward expectation does not specify. It remains meaningful when rotational averaging makes every expectation $\langle V_i\rangle$ vanish, since $J$ is a rotation scalar measuring the sum of squared currents.

A contradiction would require a lower bound on $J$ for the actual surviving Yukawa sector. The full color Casimir estimate alone does not provide it: $J$ samples only the nine generators with coefficients $y_i$, while $C_G$ samples the complete color algebra. A lower estimate would have to use the geometry of the Lie algebra generated by the $y_i$, or another constraint linking the spin-weighted Yukawa charge to these nine total color charges. No rank-uniform estimate of that kind is proved here.

Accordingly this note excludes an additional actual current sector and supplies a concrete observable for further localization. It does not assert that the remaining sector is empty, that every previously permitted scalar geometry has a nonempty excluded fiber sector, or that the finite-mass point-spectrum problem is solved.

## Provenance

The actual packet, covariant row theorem, local derivative bound, radial-source estimate, and Lie--Clifford block bound are the accepted inputs in [covariant transport](core-vacuum-covariant-transport.md), [physical reconstruction](core-covariant-physical-reconstruction.md), [returned-current control](core-returned-current-control.md), and [the actual vacuum equation](core-negative-vacuum-equation.md). The coefficient normalization and earlier scalar angular identity are retained from [full inertia coercivity](core-vacuum-inertia-source.md).

The new derivations are the physical directional return (12), complete small charge commutator (16)--(22), admissible matrix functional observation (23)--(26), directional actual support (27)--(28), and the current-variance exclusion (29)--(36). One targeted helper derived the directional Gram and complete cubic and variable-coefficient estimates. The full Gauss relation, all fermions, original form domain, and matrix ordering remainder are preserved. No scalar returned Ward cancellation was presented as a new theorem. No external source, forum, partner, other research unit, shared status edit, or git action was used.
