# Supersymmetric Schur identity

Date: 2026-10-12. Status: a new abstract form identity and sufficient graph criterion for the target in [high-spin exterior barrier](high-spin-exterior-barrier.md), equation (13). The actual SU(3) block graph estimates and diagonal-square comparison are not proved here. This is a forward derivation, not an independent review.

Application: the [actual complementary gap](actual-threshold-complement-gap.md) and [covariant retained estimates](covariant-channel-diagonal-form.md), combined through the restricted-input extension below, yield the [global ordinary rectangular exclusion](rectangular-global-gluing.md). The abstract sufficient hypotheses in this note remain stated separately from that application.

## Block assumption

Let $\mathcal X\oplus\mathcal Y$ be the retained/complementary Hilbert-space decomposition, and let a densely defined closed symmetric physical charge have the block representation

\[
D=\begin{pmatrix}A&B^*\\ B&C\end{pmatrix},
\qquad H=D^*D.
\tag{1}
\]

Assume that the retained orthogonal projection preserves $D(D)$, so that its domain splits as

\[
D(D)=\mathcal D_P\oplus\mathcal D_Q,
\qquad
\mathcal D_P=D(D)\cap\mathcal X,
\qquad
\mathcal D_Q=D(D)\cap\mathcal Y,
\tag{2}
\]

with the blocks defined by the indicated compressions. Symmetry identifies the upper-right block with the restriction of the Hilbert-space adjoint of $B$ to $\mathcal D_Q$; $B^*$ in the block display denotes that restriction. The diagonal compressions $A,C$ are symmetric and need not be self-adjoint. It suffices to establish domain preservation first on a common form core with graph bounds that allow passage to the closed domain. In particular, the physical projection and any reconstruction cutoff must actually preserve the relevant domains; a formal fiber projection is not a substitute for (2).

The self-adjoint charge case is included and then $H=D^2$. The more general formulation also permits a closed minimal Dirichlet charge $D_{\min}$, with the physical annular Hamiltonian defined by the form $H=D_{\min}^*D_{\min}$. No self-adjoint realization of $D_{\min}$ itself is required. The derivation uses the exact charge form

\[
q_H[x,y]=\|Ax+B^*y\|^2+\|Bx+Cy\|^2.
\tag{3}
\]

The closed complementary form is

\[
\ell_0[y]=\|B^*y\|^2+\|Cy\|^2,
\qquad y\in\mathcal D_Q.
\]

Let $L_0$ be its associated self-adjoint operator and assume

\[
L_0\ge\gamma I,
\qquad 0\le E\le\theta\gamma,
\qquad 0\le\theta<1.
\tag{4}
\]

Thus $L_0$ is the actual form compression $QHQ$, defined by $\ell_0$ rather than by a choice of domain for a formal block product. When the blocks admit the self-adjoint product realization, it is represented by $BB^*+C^2$. A bound $\|Cy\|^2\ge\gamma\|y\|^2$ would be sufficient, but is not necessary. In particular, no replacement of the full $C$ by its fast part is made.

Set

\[
R_E=(L_0-E)^{-1},
\qquad
\kappa_E=\left(\frac\gamma{\gamma-E}\right)^{1/2}
\le(1-\theta)^{-1/2}.
\tag{5}
\]

The operators $B^*R_E^{1/2}$ and $CR_E^{1/2}$ are bounded, because $R_E^{1/2}$ maps into $\mathcal D_Q$ and

\[
\|B^*R_E^{1/2}v\|^2+\|CR_E^{1/2}v\|^2
=\langle v,(I+ER_E)v\rangle
\le\kappa_E^2\|v\|^2.
\tag{6}
\]

Define their bounded adjoints

\[
T_E=(B^*R_E^{1/2})^*,
\qquad U_E=(CR_E^{1/2})^*.
\tag{7}
\]

On an operator core these are $R_E^{1/2}B$ and $R_E^{1/2}C$. Formula (7) supplies their form interpretation without imposing $Ax\in D(B)$ or $Bx\in D(C)$.

## Exact minimization

For $x\in\mathcal D_P$, define the energy Schur form by

\[
\mathfrak f_E[x]
=\inf_{y\in\mathcal D_Q}
\left(q_H[x,y]-E\|x\|^2-E\|y\|^2\right).
\tag{8}
\]

Put

\[
a_E(x)=T_EAx,
\qquad c_E(x)=U_EBx.
\]

Completing the square in $R_E^{-1/2}y$ gives the exact identity

\[
\boxed{
\mathfrak f_E[x]
=\|Ax\|^2-E\|x\|^2+\|Bx\|^2
-\|a_E(x)+c_E(x)\|^2.
}
\tag{9}
\]

The minimizer is

\[
y_*=-R_E^{1/2}\bigl(a_E(x)+c_E(x)\bigr)\in\mathcal D_Q.
\tag{10}
\]

Indeed, the cross term in (3) is

\[
2\operatorname{Re}\left(
\langle Ax,B^*y\rangle+\langle Bx,Cy\rangle
\right)
=2\operatorname{Re}\langle a_E(x)+c_E(x),R_E^{-1/2}y\rangle,
\]

while the complementary diagonal is $\|R_E^{-1/2}y\|^2$. This proves (9) directly on the form domain. In the self-adjoint block realization, where the displayed products exist, it is precisely

\[
A^2+B^*B-E
-(AB^*+B^*C)(C^2+BB^*-E)^{-1}(BA+CB).
\tag{11}
\]

No term is discarded before completing the square.

## Cancellation estimate

Equation (6) gives $\|c_E(x)\|\le\kappa_E\|Bx\|$. Hence (9) implies the refined lower bound

\[
\begin{aligned}
\mathfrak f_E[x]
\ge{}&\|Ax\|^2-E\|x\|^2
-\|a_E(x)\|^2
-2\kappa_E\|a_E(x)\|\,\|Bx\|\\
&-\frac E{\gamma-E}\|Bx\|^2.
\end{aligned}
\tag{12}
\]

The last coefficient is $\kappa_E^2-1$. Thus the positive $\|Bx\|^2$ has canceled the leading contribution from $CB$ through the complementary resolvent. In formal notation the canceled piece is

\[
B^*(I-CR_EC)B
\ge-\frac E{\gamma-E}B^*B.
\tag{13}
\]

All remaining terms in (12) contain two off-diagonal factors. There is no term linear in $B$ paired directly with $A$.

There is also the elementary upper bound

\[
\mathfrak f_E[x]\le\|Ax\|^2-E\|x\|^2+\|Bx\|^2,
\tag{14}
\]

obtained either from (9) or by using $y=0$ in (8).

## Exact slow coefficient

Let $W\ge I$ be a specified retained internal graph operator; for the intended application take $W=H_2+1$. For an exterior scale $r\ge1$, put

\[
\varepsilon_r(x)^2
=r^{-3}\|W^{1/2}x\|^2+r^{-2}\|x\|^2.
\tag{15}
\]

Assume, uniformly in the chosen energy range and on the common retained form domain,

\[
\|Bx\|\le M\varepsilon_r(x),
\qquad
\boxed{\|T_EAx\|\le M\varepsilon_r(x).}
\tag{16}
\]

Then (12) and (14) give

\[
\boxed{
\left|\mathfrak f_E[x]-\bigl(\|Ax\|^2-E\|x\|^2\bigr)\right|
\le C_{M,\theta}\left(
r^{-3}\|W^{1/2}x\|^2+r^{-2}\|x\|^2
\right).
}
\tag{17}
\]

For example, one may take $C_{M,\theta}=M^2(\kappa^2+2\kappa)$ with $\kappa=(1-\theta)^{-1/2}$. The coefficient of $\|Ax\|^2$ in this comparison remains exactly one. No center kinetic energy has been inserted into $W$.

If the retained charge separately satisfies the diagonal-square comparison

\[
\|Ax\|^2
\ge\|Sx\|^2-C\varepsilon_r(x)^2,
\qquad S^2=H_2+T_r,
\tag{18}
\]

then (17) yields the desired combined Schur lower bound

\[
\mathfrak f_E[x]
\ge\langle x,(H_2+T_r-E)x\rangle
-C' r^{-3}\langle x,(H_2+1)x\rangle
-C'r^{-2}\|x\|^2.
\tag{19}
\]

This is a bound on the combined Schur form. It does not assert the separate smallness of the nonnegative Schur correction in (11). A norm estimate on $A-S$ alone does not establish (18): its cross term with the unbounded $S$ must also be controlled.

For a fixed label and bounded threshold-energy range $0\le E\le E_*$, an actual gap $L_0\ge c r$ supplies (4) with any fixed $\theta\in(0,1)$ once $r\ge E_*/(c\theta)$. This explains why the abstract argument can be used in a sufficiently far exterior without an occupation-uniform threshold-relative gap. It does not itself construct the projection or prove the graph bounds (16).

## Sufficient graph mechanism

The second estimate in (16) has a useful sufficient condition that accommodates an unbounded slow charge in the complement. Let $S_Q$ be self-adjoint on $\mathcal Y$, and assume

\[
\|S_Qy\|^2\le c_s\ell_0[y],
\qquad y\in\mathcal D_Q.
\tag{20}
\]

Then $S_QR_E^{1/2}$ and its adjoint extension $R_E^{1/2}S_Q$ are bounded by $\sqrt{c_s}\kappa_E$. Suppose, initially on a common core, that a signed intertwining relation holds:

\[
BA=\sigma S_QB+J,
\qquad \sigma\in\{-1,1\},
\tag{21}
\]

and that

\[
\|Bx\|\le M\varepsilon_r(x),
\qquad
\|R_E^{1/2}Jx\|\le M_J\varepsilon_r(x).
\tag{22}
\]

The second expression may be interpreted as a complementary form-dual norm. Combining (20)–(22), with closure from the common core, gives

\[
\|T_EAx\|
\le\left(\sqrt{c_s}\kappa_E M+M_J\right)\varepsilon_r(x).
\tag{23}
\]

A simpler, stronger sufficient bound for the defect is

\[
\|Jx\|\le M_J\sqrt\gamma\,\varepsilon_r(x),
\]

since $\|R_E^{1/2}\|\le(\gamma-E)^{-1/2}$. Thus the additional analytic input can be organized as control of a lifted slow charge by the actual complementary form and control of the signed intertwining defect. The sign in (21) allows the relevant graded relation.

## Gap alone is insufficient

The charge structure and a complementary gap do not imply (17) from the first bound in (16) alone. Take the direct-integral scalar model

\[
A=t,\qquad C=\sqrt r,\qquad B=b=r^{-1},
\qquad t\in\mathbb R,
\]

acting by multiplication on $L^2(\mathbb R_t)\oplus L^2(\mathbb R_t)$. This defines a self-adjoint block charge, and $L_0=r+b^2\ge r$. At $E=0$, its exact Schur multiplier is

\[
\mathfrak f_0(t)
=\frac{(t\sqrt r-b^2)^2}{r+b^2}.
\tag{24}
\]

Therefore

\[
\mathfrak f_0(t)-t^2
=-\frac{b^2t^2+2b^2\sqrt r\,t-b^4}{r+b^2},
\]

which is unbounded below as $|t|\to\infty$. With $W=I$, the first bound in (16) holds, but a lower error bounded by $Cr^{-2}\|x\|^2$ is impossible. Here $T_0Ax=bt(r+b^2)^{-1/2}x$, so the missing second graph bound fails explicitly.

This example does not obstruct the intended physical estimate: its complementary block has no growing slow graph. It shows exactly why that graph information cannot be silently inferred from a fast gap.

For comparison, if $B$ is actually bounded with $\|B\|\le c_b r^{-1}$ and $L_0\ge c_g r$, (12) alone does yield the weaker useful estimate

\[
\mathfrak f_E[x]
\ge(1-Cr^{-3})\|Ax\|^2-E\|x\|^2-Cr^{-2}\|x\|^2,
\tag{25}
\]

uniformly for $0\le E\le\theta c_g r$. Indeed $\|T_EAx\|\le C r^{-3/2}\|Ax\|$, and the remaining mixed term is $O(r^{-5/2}\|Ax\|\|x\|)$, bounded by $O(r^{-3}\|Ax\|^2+r^{-2}\|x\|^2)$. The unbounded internal-derivative component of the actual $B$ prevents invoking this bounded-block special case without additional work.

## Physical input still required

The algebra supplies the cancellation in (9)–(13). The exact-coefficient result (19) additionally requires a consistent block domain, a genuine complementary form gap, both bounds in (16) or a mechanism such as (20)–(22), and the diagonal-square bound (18). The raw-defect route below provides an alternative with an explicit small relative loss in the full slow form. Neither route claims that the actual Berry, longitudinal, and internal-commutator remainders already satisfy all the required retained-side and diagonal estimates.

## Raw complementary defect

There is a further sufficient route that uses the full physical complementary form directly and does not require a lifted slow charge or the intertwining relation (21). It yields a small relative loss in the full slow square, including the center kinetic form.

Assume that an exact orthogonal projection $P$ and its extraction $L$ have been constructed consistently on the localized physical space: they preserve the charge form domain and the support in the annular tube on which the following estimates hold. In particular, every complementary form vector and every $R_E^{1/2}v$ considered below satisfies those support conditions. Identify $P\mathcal H$ isometrically with the extracted slow space, and suppose

\[
S L-LD=F.
\tag{26}
\]

For $w\in\mathcal D_Q$ one has $Lw=0$, hence $B^*w$ is identified with $-F(w)$. An inequality $\|B^*w\|\le\|F(w)\|$ is enough for everything below.

Assume the complementary extraction defect has the form

\[
\|F(w)\|
\le C\left(
r^{-3/2}\|\mathcal C_{\mathrm{int}}w\|
+r^{-1}\|w\|
+r^{-3/2}\ell_0[w]^{1/2}
\right),
\tag{27}
\]

where $\mathcal C_{\mathrm{int}}$ denotes the internal commutator multiplication operator, and that the raw physical potential estimate gives

\[
\|\mathcal C_{\mathrm{int}}w\|^2
\le C\bigl(\ell_0[w]+r\|w\|^2\bigr).
\tag{28}
\]

For the intended tube, (28) is the consequence of the pointwise internal-quartic comparison, nonnegative ambient kinetic form, and the Yukawa bound $\|V_F\|\le Cr$. No separate internal coercivity or internal spatial moment enters this implication. Equations (27) and (28) have the same structure as the estimates used in [high-spin exterior barrier](high-spin-exterior-barrier.md), equations (4)–(7), but their use here is conditional on the exact projection and support assumptions above.

Combining them gives

\[
\|B^*w\|
\le C\left(r^{-3/2}\ell_0[w]^{1/2}+r^{-1}\|w\|\right).
\tag{29}
\]

Suppose also that

\[
L_0-E\ge c_g r,
\qquad 0\le E\le c_Er,
\tag{30}
\]

with fixed constants $c_g>0$ and $c_E<\infty$. The fixed-label far-exterior regime $r\gg E$ is included. For $w=R_E^{1/2}v$, spectral calculus gives

\[
\|w\|^2\le(c_g r)^{-1}\|v\|^2,
\qquad
\ell_0[w]=\|v\|^2+E\|w\|^2
\le\left(1+\frac{c_E}{c_g}\right)\|v\|^2.
\tag{31}
\]

Inserting (31) in (29), and taking adjoints, proves

\[
\boxed{
\|B^*R_E^{1/2}\|
=\|T_E\|
\le C r^{-3/2}.
}
\tag{32}
\]

This is an operator bound on the entire retained $L^2$ space. It closes the resolvent-regularized off-diagonal estimate without commutation with a slow spectral operator.

For the Schur form, still assume the retained-side estimate

\[
\|Bx\|\le M\varepsilon_r(x),
\qquad W=H_2+1.
\tag{33}
\]

Equation (32) gives $\|a_E(x)\|\le Cr^{-3/2}\|Ax\|$. Substitution into (12), followed by $2uv\le u^2+v^2$, yields

\[
\boxed{
\mathfrak f_E[x]
\ge(1-Cr^{-3})\|Ax\|^2-E\|x\|^2
-Cr^{-3}\|W^{1/2}x\|^2-Cr^{-2}\|x\|^2.
}
\tag{34}
\]

The constants are uniform under (27)–(30) and (33). Indeed, one can use (4) with $\gamma=E+c_g r$, so $\kappa_E^2\le1+c_E/c_g$; all coefficients in (12) are uniformly bounded.

Equation (34) differs from (17) in one precise respect. The argument of $T_E$ is $Ax$, and $A$ contains center derivatives. Thus (32) proves a bound by $r^{-3/2}\|Ax\|$, not by $r^{-3/2}\|(H_2+1)^{1/2}x\|$. It does not establish the internal-only second hypothesis in (16). Instead it supplies the explicit small relative loss in (34).

If the separate diagonal comparison (18) holds, then for sufficiently large $r$ this loss gives

\[
\mathfrak f_E[x]
\ge(1-C_1r^{-3})\langle H_2\rangle_x
+(1-C_2r^{-3})\langle T_r\rangle_x
-E\|x\|^2-C_3r^{-2}\|x\|^2.
\tag{35}
\]

Here $\langle H_2\rangle_x$ and $\langle T_r\rangle_x$ denote their quadratic forms. The exact internal threshold is therefore retained up to a relative $O(r^{-3})$ error, and the center angular barrier receives only the same small relative loss. For example, if $H_2\ge\tau$ and $T_r\ge\beta/(4r^2)$ on the annular retained space, then at $E=\tau$ the lower numerator in (35) is

\[
\frac1{r^2}\left[
\frac\beta4(1-C_2r^{-3})-C_3-\frac{C_1\tau}{r}
\right]\|x\|^2.
\tag{36}
\]

This has the needed far-exterior scale; no $\sqrt\tau/r$ loss appears. Positivity still depends on the stated angular coefficient and constants. The raw-defect route proves (32) under its exact projection assumptions; it does not supply that projection, the retained-side estimate (33), or the diagonal-square estimate (18).

## Arbitrary energy ratio

The restriction $E\le c_Er$ can be removed if the threshold-relative gap itself is known. Assume only

\[
L_0-E\ge c_g r,
\qquad E\ge0,
\qquad
h_{E,r}=1+\frac{E}{c_g r}.
\tag{37}
\]

Equations (29) and (31), with the ratio now retained explicitly, give

\[
\boxed{
\|T_E\|\le C r^{-3/2}h_{E,r}^{1/2},
\qquad
\|U_E\|\le h_{E,r}^{1/2}.
}
\tag{38}
\]

For the second bound, apply (6) directly with $\gamma=E+c_g r$. Thus the cancellation estimate (12) is valid with $\kappa_E\le h_{E,r}^{1/2}$ and $E/(\gamma-E)\le h_{E,r}-1$.

Under the retained-side bound (33), it follows that

\[
\boxed{
\begin{aligned}
\mathfrak f_E[x]\ge{}&
\bigl(1-Cr^{-3}h_{E,r}\bigr)\|Ax\|^2-E\|x\|^2\\
&-C h_{E,r}\left(
r^{-3}\|W^{1/2}x\|^2+r^{-2}\|x\|^2
\right).
\end{aligned}
}
\tag{39}
\]

For completeness, the only potentially larger cross term in (12) is bounded as

\[
2\kappa_E\|a_E(x)\|\,\|Bx\|
\le C r^{-3/2}h_{E,r}\|Ax\|\,\varepsilon_r(x)
\le C r^{-3}h_{E,r}\|Ax\|^2
+C h_{E,r}\varepsilon_r(x)^2.
\tag{40}
\]

Hence no extra factor $h_{E,r}$ is lost: the error is linear in $1+E/r$, not quadratic in that ratio.

If (18) holds and $Cr^{-3}h_{E,r}<1$, then (39) implies

\[
\begin{aligned}
\mathfrak f_E[x]\ge{}&
\bigl(1-C_1r^{-3}h_{E,r}\bigr)\langle H_2\rangle_x
+\bigl(1-C_2r^{-3}h_{E,r}\bigr)\langle T_r\rangle_x\\
&-E\|x\|^2-C_3 h_{E,r}r^{-2}\|x\|^2.
\end{aligned}
\tag{41}
\]

Taking $E=\tau$, $H_2\ge\tau$, and $T_r\ge\beta/(4r^2)$ gives the conditional lower numerator

\[
\frac1{r^2}\left[
\frac\beta4\bigl(1-C_2r^{-3}h_{\tau,r}\bigr)
-C_3h_{\tau,r}-\frac{C_1\tau h_{\tau,r}}r
\right]\|x\|^2.
\tag{42}
\]

The nonangular error in the form is therefore bounded by a constant times

\[
r^{-2}+\frac\tau{r^3}+\frac{\tau^2}{r^4}.
\tag{43}
\]

If all constants in the projection, raw defect, retained-side, gap, and diagonal hypotheses are uniform in the label, $\tau_k\asymp k^{4/3}$, and $\beta_k\asymp k^2$, these errors are smaller than $\beta_k/r^2$ in the joint regime $k\to\infty$ and $r/k^{1/3}\to\infty$. The relative angular loss $r^{-3}h_{\tau_k,r}$ also tends to zero there. This scaling conclusion is conditional on the threshold-relative gap (37) in that regime; the elementary complement estimate requiring $r\gg\tau_k$ does not establish it.

All of (26)–(43) uses only the closed charge form. It therefore remains valid for the annular Dirichlet realization $H=D_{\min}^*D_{\min}$ when the chosen exact retained projection preserves the minimal charge domain and the tube support. The adjoint in $U_E=(CR_E^{1/2})^*$ is the bounded adjoint of that composition; self-adjointness of the compressed minimal operator $C$ is never needed.

## Restricted input and unrestricted output

A physical charge $Q_\alpha$ need not preserve an ordinary Spin(9) isotypic sector even when its square, the Hamiltonian, does. The ordinary-rectangle application must therefore use a rectangular charge map. The form argument above has the following extension, with the complementary resolvent entirely inside the original input sector.

Let $\mathscr H_\lambda$ be an input Hilbert space and $\mathscr K$ an output Hilbert space. Let

\[
D_\lambda:D(D_\lambda)\subset\mathscr H_\lambda\longrightarrow\mathscr K
\tag{44}
\]

be a densely defined closed operator. No symmetry or identification of its input and output spaces is assumed. Its closed quadratic form is

\[
q_\lambda[\psi]=\|D_\lambda\psi\|_{\mathscr K}^2,
\qquad H_\lambda=D_\lambda^*D_\lambda.
\tag{45}
\]

Choose orthogonal decompositions

\[
\mathscr H_\lambda=\mathcal X_\lambda\oplus\mathcal Y_\lambda,
\qquad
\mathscr K=\mathcal X_{\mathrm{out}}\oplus\mathcal Y_{\mathrm{out}}.
\tag{46}
\]

Assume the input projection onto $\mathcal X_\lambda$ preserves $D(D_\lambda)$. Put

\[
\mathcal D_P=D(D_\lambda)\cap\mathcal X_\lambda,
\qquad
\mathcal D_Q=D(D_\lambda)\cap\mathcal Y_\lambda.
\]

Then $D(D_\lambda)=\mathcal D_P\oplus\mathcal D_Q$, and each summand is dense in its input Hilbert space. The output projections are bounded orthogonal projections; they need not preserve any charge domain. Define the four blocks by compression on these input domains:

\[
D_\lambda=\begin{pmatrix}A&U\\ B&C\end{pmatrix},
\quad
\begin{array}{ll}
A:\mathcal D_P\to\mathcal X_{\mathrm{out}},&
U:\mathcal D_Q\to\mathcal X_{\mathrm{out}},\\
B:\mathcal D_P\to\mathcal Y_{\mathrm{out}},&
C:\mathcal D_Q\to\mathcal Y_{\mathrm{out}}.
\end{array}
\tag{47}
\]

In general $U$ is not the adjoint of $B$. Neither $A$ nor $C$ is an endomorphism of a specified ordinary input sector, and no square of either block is used.

The complementary form

\[
\ell_0[y]=\|Uy\|^2+\|Cy\|^2,
\qquad y\in\mathcal D_Q,
\tag{48}
\]

is closed. Indeed, its form norm is the graph norm of the restriction of the closed $D_\lambda$ to the closed input subspace $\mathcal Y_\lambda$. Let $L_0$ be its associated nonnegative self-adjoint operator on $\mathcal Y_\lambda$. It is the form compression of $H_\lambda$ to that same space; the notation $U^*U+C^*C$ here means this form sum and does not presume separate operator-product domains.

Assume

\[
L_0-E\ge c_g r,
\qquad E\ge0,
\qquad R_E=(L_0-E)^{-1},
\qquad h=1+\frac E{c_g r}.
\tag{49}
\]

Thus $R_E$ acts on $\mathcal Y_\lambda$, not on either output space. The bounded compositions and their bounded adjoints are

\[
\begin{aligned}
UR_E^{1/2}&:\mathcal Y_\lambda\to\mathcal X_{\mathrm{out}},
&T_E&=(UR_E^{1/2})^*:\mathcal X_{\mathrm{out}}\to\mathcal Y_\lambda,\\
CR_E^{1/2}&:\mathcal Y_\lambda\to\mathcal Y_{\mathrm{out}},
&V_E&=(CR_E^{1/2})^*:\mathcal Y_{\mathrm{out}}\to\mathcal Y_\lambda.
\end{aligned}
\tag{50}
\]

Their boundedness follows directly from

\[
\|UR_E^{1/2}v\|^2+\|CR_E^{1/2}v\|^2
=\|v\|^2+E\|R_E^{1/2}v\|^2
\le h\|v\|^2.
\tag{51}
\]

For $x\in\mathcal D_P$, completing the square on $\mathcal Y_\lambda$ gives

\[
\begin{aligned}
\mathfrak f_{\lambda,E}[x]
&:=\inf_{y\in\mathcal D_Q}
\left(q_\lambda[x+y]-E\|x\|^2-E\|y\|^2\right)\\
&=\boxed{\|Ax\|^2-E\|x\|^2+\|Bx\|^2
-\|T_EAx+V_EBx\|^2}.
\end{aligned}
\tag{52}
\]

All norms are in the spaces specified by (47) and (50). The minimizer is

\[
y_*=-R_E^{1/2}(T_EAx+V_EBx)\in\mathcal D_Q.
\tag{53}
\]

To see this without formal products, expand $q_\lambda[x+y]=\|Ax+Uy\|^2+\|Bx+Cy\|^2$ and use

\[
\langle Ax,Uy\rangle+\langle Bx,Cy\rangle
=\langle T_EAx+V_EBx,R_E^{-1/2}y\rangle.
\]

Consequently the refined cancellation estimate is

\[
\begin{aligned}
\mathfrak f_{\lambda,E}[x]\ge{}&
\|Ax\|^2-E\|x\|^2-\|T_EAx\|^2\\
&-2\sqrt h\,\|T_EAx\|\,\|Bx\|
-(h-1)\|Bx\|^2.
\end{aligned}
\tag{54}
\]

Only $\|V_E\|\le\sqrt h$ was used to cancel the leading $\|Bx\|^2$ term. No adjoint relation between $U$ and $B$, and no gap in an output sector, enters this step.

Assume the complementary raw defect bound

\[
\|Uy\|\le C\left(r^{-3/2}\ell_0[y]^{1/2}+r^{-1}\|y\|\right),
\qquad y\in\mathcal D_Q.
\tag{55}
\]

Exactly as in (31), substitution of $y=R_E^{1/2}v$ gives

\[
\|T_E\|=\|UR_E^{1/2}\|\le Cr^{-3/2}\sqrt h.
\tag{56}
\]

If, on the retained input domain,

\[
\|Bx\|\le M\left(r^{-3}\|W^{1/2}x\|^2+r^{-2}\|x\|^2\right)^{1/2},
\tag{57}
\]

then (54) yields the rectangular version of (39):

\[
\boxed{
\begin{aligned}
\mathfrak f_{\lambda,E}[x]\ge{}&
\bigl(1-Cr^{-3}h\bigr)\|Ax\|^2-E\|x\|^2\\
&-Ch\left(r^{-3}\|W^{1/2}x\|^2+r^{-2}\|x\|^2\right).
\end{aligned}
}
\tag{58}
\]

The comparison with a slow form uses $\|Ax\|^2\ge q_{\mathrm{slow},\lambda}[x]-C\varepsilon_r(x)^2$. It does not require that the slow charge producing $q_{\mathrm{slow},\lambda}$ preserve $\lambda$. With $W=H_2+1$ and that separate comparison, the conclusions (41)–(43) follow unchanged.

The choice $W=H_2+T_{\mathrm{center}}+1$ is also allowed. This is the choice supported by the actual off-diagonal bound in [covariant-channel-diagonal-form.md](covariant-channel-diagonal-form.md), which includes center derivatives. Combining its retained comparison with (58) gives $(1-Cr^{-3}h)q_{\mathrm{slow},\lambda}-E\|x\|^2-Chr^{-2}\|x\|^2$. At $E=\tau$, its scalar losses are still bounded by $C(r^{-2}+\tau r^{-3}+\tau^2r^{-4})$; the full slow kinetic form incurs the displayed small relative loss. No internal-only estimate is silently substituted for this full graph bound.

For clarity about closure, (48)–(54) are identities and inequalities on the full split domain of the closed rectangular charge. If a defect or retained-side bound is initially proved on a core, it extends whenever that core is dense for the relevant charge graph norm, and, where present, the $W^{1/2}$ graph norm. In particular (55) extends by the complementary form norm. No separately constructed self-adjoint effective Schur operator is required: the full lower bound follows directly from

\[
q_\lambda[x+y]-E\|x+y\|^2\ge\mathfrak f_{\lambda,E}[x].
\]

## Ordinary-sector realization

Let $H$ be the full physical Hamiltonian, with $q_H[\psi]=\|D\psi\|^2$ for a fixed physical charge realization $D$, and let $\Pi_\lambda$ be the ordinary Spin(9) isotypic projection. Assume $\Pi_\lambda$ reduces $H$. Since $D(D)=D(H^{1/2})$, this implies that $\Pi_\lambda$ preserves the charge form domain. The restriction

\[
D_\lambda=D|_{D(D)\cap\mathscr H_\lambda}:
\mathscr H_\lambda\longrightarrow\mathscr H_{\mathrm{full}}
\tag{59}
\]

is closed and has associated form operator $H|_{\mathscr H_\lambda}$. It is a restricted-input map, with no output projection onto $\lambda$.

Suppose the exact global retained projection $P_{\mathrm{full}}$ commutes with $\Pi_\lambda$ and preserves the charge form domain and the tube support. Use

\[
\begin{aligned}
\mathcal X_\lambda&=P_{\mathrm{full}}\mathscr H_\lambda,
&\mathcal Y_\lambda&=(1-P_{\mathrm{full}})\mathscr H_\lambda,\\
\mathcal X_{\mathrm{out}}&=P_{\mathrm{full}}\mathscr H_{\mathrm{full}},
&\mathcal Y_{\mathrm{out}}&=(1-P_{\mathrm{full}})\mathscr H_{\mathrm{full}}.
\end{aligned}
\tag{60}
\]

Then (47) is the actual rectangular block map for one fixed $Q_\alpha$ or its closed minimal realization. In particular, $A$ and $U$ are allowed to take their values in all ordinary labels present in the full retained output.

For the exact global extraction $L$ with $P_{\mathrm{full}}=L^*L$ and isometric identification of its retained range, the defect identity $SL-LD=F$ gives, for $y\in\mathcal D_Q$,

\[
Ly=0,
\qquad Uy=P_{\mathrm{full}}Dy=-L^*F(y).
\tag{61}
\]

Thus the raw defect and physical quartic bounds (27)–(29) imply (55) for input vectors in $\mathcal Y_\lambda$ alone. The output $F(y)$ is measured in the full slow output space; it need not have ordinary label $\lambda$.

Finally, $L_0$ in (48) is precisely the complementary form compression inside the original ordinary sector:

\[
\ell_0[y]=q_H[y],
\qquad y\in\mathcal Y_\lambda\cap D(H^{1/2}).
\tag{62}
\]

The only spectral gap needed in (49), (56), and (58) is the gap of this form above $E$. There is no inverse Hamiltonian on a neighboring ordinary label anywhere in the construction. In particular, the rectangle-sector application neither assumes $Q_\alpha\mathscr H_\lambda\subset\mathscr H_\lambda$ nor requires a complementary gap for the ordinary labels that occur in its output.
