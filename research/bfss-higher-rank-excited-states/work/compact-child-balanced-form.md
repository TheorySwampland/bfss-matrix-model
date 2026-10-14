# Compact child balanced form

Date: 2026-10-14. Batch: 037. Status: a full supersymmetric form estimate on a binary exterior tube with a fixed compact child and fixed fast-coordinate cutoff. This is a local complex deformation result, not a global distorted BFSS realization. The new deduction awaits independent review. The [entry](../ENTRY.md) was read in full.

## Result

The [uniform balanced geometry](uniform-balanced-geometry.md) supplies a global bosonic form but leaves cancellation over a noncommuting child uncontrolled. That particular cancellation can be controlled on a fixed compact child set by using an explicit binary prescription. Work at the original coupling and energy normalization, without a semiclassical rescaling. In a physical SU(3) binary slice write

\[
X=C(y)+B+Y,\qquad r=|y|,
\tag{1}
\]

where $C$ is scalar on its $2+1$ blocks, $B$ is the complete traceless SU(2) child tuple, and $Y$ is cross-block and transverse to the center separation. Normalize $y$ so that the cross-block oscillator frequency is $r$; a constant change from the mass-normalized outer coordinate only changes the fixed positive center kinetic metric. The child is not diagonalized or expanded about its own commuting set.

Fix $K<\infty$. Use the open tube

\[
\mathcal U_{K,R_0}=\{r>R_0,\ |B|<K,\ |Y|<K\}
\tag{2}
\]

with the inherited physical gauge action and Dirichlet closure of the smooth compact physical core. On a slightly larger tube define

\[
\Psi_s:(C,B,Y)\longmapsto
(e^sC,e^sB,e^{-s/2}Y),
\tag{3}
\]

and reconstruct by gauge equivariance. The [compact child chart](compact-child-balanced-chart.md) specifies the actual metric and density construction. The prescription is holomorphic in $s$ as a map to complex ambient tuples. For small real $s$ it is a local real diffeomorphism between the tube and its image. No analytic continuation of a test function in $B$ is used.

For $R_0$ sufficiently large depending on $K$, the pulled-back full BFSS differential form has a holomorphic common closed sectorial extension for sufficiently small complex $s$. Its common form domain is the closure of the physical compact core in the norm

\[
\|u\|_{\mathcal Q_*}^2
=\|u\|^2+t_{\rm slow}[u]+q_f[u].
\tag{4}
\]

Here $t_{\rm slow}=t_C^{\rm hor}+t_B$ uses the canonical normal-bundle horizontal center derivative and retains the exact child derivatives, and

\[
H_f(r,n)=T_Y+\frac12r^2|Y|^2+rM(n)\ge0,
\qquad q_f[u]=\langle u,H_fu\rangle
\tag{5}
\]

is the scalar-block cross-block supersymmetric oscillator. The finite-dimensional fermion multiplier satisfies $\|M(n)\|\le c_f$ and has the cancelling ground eigenvalue. Bundle derivatives in (4) are taken in the physical transverse bundle; the connection convention is the one used in the companion chart lemma. The form norm includes the finite Clifford fiber and all its occupations.

In particular, with $q_0$ the actual undeformed local form, there is a constant $C_K$ such that

\[
|q_s[u]-q_0[u]|
\le C_K|s|\bigl(q_0[u]+C_K\|u\|^2\bigr).
\tag{6}
\]

For a small fixed real angle $\theta$, and with $R_0$ further enlarged if needed,

\[
\operatorname{Re}(e^{-i\theta}q_{i\theta}[u])
\ge c_{K,\theta}\bigl(t_{\rm slow}[u]+q_f[u]\bigr)
-C_{K,\theta}\|u\|^2,
\qquad c_{K,\theta}>0.
\tag{7}
\]

The angle must lie inside the chart's complex neighborhood and satisfy $|\theta|<\pi/6$. These estimates control the full cancelling physical form, rather than the larger sum of separate bosonic kinetic and potential expectations. Constants are not claimed uniform as $K\to\infty$.

## Exact binary polynomial identity

Put $\mathcal F(Z)_{IJ}=-i[Z_I,Z_J]$ for $I<J$, so $V_4(Z)=\frac12\|\mathcal F(Z)\|^2$. The bilinear expansion in (1) is

\[
\mathcal F(C+B+Y)
=J_CY+J_BY+\mathcal F(B)+\mathcal F(Y).
\tag{8}
\]

The first two terms are cross-block. The last two are block diagonal: the product of two cross-block matrices in a binary decomposition is block diagonal. The two classes are orthogonal in the trace metric. Consequently

\[
\begin{aligned}
V_4(C+B+Y)&=V_B+V_2(C,B;Y)+V_Y,\\
V_2(C,B;Y)&=\frac12\|J_CY+J_BY\|^2
 +\langle\mathcal F(B),\mathcal F(Y)\rangle,\\
V_B&=\frac12\|\mathcal F(B)\|^2,
\qquad V_Y=\frac12\|\mathcal F(Y)\|^2.
\end{aligned}
\tag{9}
\]

All squares and pairings on a complex argument mean polynomial bilinear continuation, not absolute squares. Formula (9) includes every term of the actual quartic potential. In particular there is no term cubic in $Y$ and proportional to $C$.

Each factor in $V_2$ has total degree two in $(C,B)$ and degree two in $Y$. Hence the exact complexified potential under (3) is

\[
V_4(\Psi_sX)=e^{4s}V_B+e^sV_2(C,B;Y)+e^{-2s}V_Y.
\tag{10}
\]

The Yukawa multiplier is linear in the tuple and obeys the equally exact identity

\[
V_F(\Psi_sX)=e^s\bigl(V_F(C)+V_F(B)\bigr)
+e^{-s/2}V_F(Y).
\tag{11}
\]

Thus every child-dependent quadratic fast term has the same factor $e^s$ as the leading fast kinetic term. For the local estimate even the weaker bounded-remainder consequence below suffices; (10) records the stronger exact algebra.

## Uniform cancellation estimate

Transversality gives $\frac12\|J_CY\|^2=\frac12r^2|Y|^2=:V_f$. On $|B|,|Y|\le K$ and $r\ge1$, finite-dimensional commutator bounds imply

\[
|V_2-V_f|\le C_Kr|Y|^2,
\quad |V_B|+|V_Y|\le C_K,
\quad \|V_F(B)\|+\|V_F(Y)\|\le C_K.
\tag{12}
\]

The finite Clifford module is fixed before taking $r\to\infty$. Although $V_F(C)=rM(n)$ is unbounded, it is retained inside $H_f$. On each fast fiber,

\[
T_Y+V_f=H_f-rM(n)\le H_f+c_fr.
\tag{13}
\]

The variable $r$ commutes with the fast operator, so multiplying (13) by $r^{-1}$ or $r^{-2}$ and integrating over the base is legitimate. In particular,

\[
\int r^{-1}(t_Y+v_f)
\le R_0^{-1}q_f+c_f\|u\|^2.
\tag{14}
\]

Equations (12)–(14) show that all nonleading potential and fermion terms are infinitesimally small in the leading form as $R_0\to\infty$, modulo a bounded shift depending on $K$. This argument does not require the separate expectations $t_Y$ and $v_f$ to stay bounded on normalized low-energy valley vectors.

The companion metric lemma has two uses. First, at $s=0$ the actual kinetic form differs from $t_{\rm slow}+t_Y$ by coefficients that are $O_K(r^{-2})$ in every intrinsic horizontal block, including the controlled density and gauge-spin terms. Raw angular coordinates instead have an $O_K(r^{-1})$ slow-fast block, which is also sufficient. Cauchy–Schwarz and (14) therefore give

\[
|q_0[u]-(t_{\rm slow}[u]+q_f[u])|
\le \epsilon_{K,R_0}\bigl(t_{\rm slow}[u]+q_f[u]\bigr)
+C_K\|u\|^2,
\qquad \epsilon_{K,R_0}\longrightarrow0.
\tag{15}
\]

The bounded child potential and Yukawa terms have been included in the last term. Since the original BFSS physical form is nonnegative, its local Dirichlet restriction is nonnegative as well. Taking $\epsilon_{K,R_0}<1/2$ proves equivalence of the shifted actual form norm and (4).

Second, the parameter-dependent kinetic identity must be anchored at the actual metric:

\[
t_s=t_0+(e^{-2s}-1)t_{\rm slow}+(e^s-1)t_Y+\mathcal E_s,
\qquad \mathcal E_0=0.
\tag{16}
\]

Its intrinsic remainder has the stronger bound $C_K|s|[R_0^{-2}(t_{\rm slow}+q_f)+R_0^{-1}\|u\|^2]$. In particular it is bounded by $C_K|s|(t_{\rm slow}+q_f+\|u\|^2)$. An unanchored claim with a remainder proportional to $|s|$ would be false at $s=0$, since the undeformed physical metric is not a product metric.

Combining (10), (11), and (16), the only unbounded fast pieces with coefficients independent of $r^{-1}$ sum to

\[
(e^s-1)(T_Y+V_f+V_F(C))=(e^s-1)H_f.
\tag{17}
\]

The remaining terms are controlled by (12)–(14) and the metric lemma. This proves (6), initially on the smooth compact physical core and then by polarization and closure. It is exactly the grouping in (17) that permits extension to (4).

## Closed complex form

On the compact core the pulled-back differential expression, Jacobian half-density and polynomial multipliers are holomorphic for a uniform small parameter neighborhood. The estimates above are locally uniform there. Equivalence (15) and (6), with $s$ small, extend the forms to a common domain and give coercivity after a fixed additive shift. Completeness in (4) then proves closedness directly. Polarization gives the corresponding bounded sesquilinear forms, and the locally uniform bounds extend holomorphy from the core to the whole form domain.

One can also retain the more informative leading expression

\[
q_s=e^{-2s}t_{\rm slow}+e^sq_f+\mathfrak r_s,
\quad
|\mathfrak r_s[u]|
\le\epsilon_{K,R_0,s}(t_{\rm slow}[u]+q_f[u])
+C_{K,s}\|u\|^2,
\tag{18}
\]

where $\epsilon_{K,R_0,s}\to0$ as $R_0\to\infty$, locally uniformly in the allowed complex parameter. This follows by applying the metric coefficient bounds directly at $s$, rather than retaining only the coarse anchored estimate. Rotating by $e^{-i\theta}$ at $s=i\theta$ gives coefficients $\cos(3\theta)$ on $t_{\rm slow}$ and $1$ on $q_f$. Absorbing $\mathfrak r_s$ proves (7). The same estimates bound the imaginary part by a constant times the shifted real part.

For real $s$, the compact-core expression is the ordinary unitary coordinate pullback of the physical operator restricted to the image tube. The closed form just constructed agrees with that pullback closure. For complex $s$, it defines the associated local sectorial operator. Neither statement chooses a boundary condition at a child collision: the unreduced child coordinates and their inherited physical equivariance remain present throughout.

## Scope and continuation

The tube has an artificial Dirichlet boundary at fixed $|B|$ and $|Y|$. The result includes arbitrarily large outer separation and a fully noncommuting compact child, which is the specific region missing from the preceding global bosonic argument. It also retains all fast occupations on that tube, not only a projected vacuum.

It does not yet glue to the global softened deformation. Ordinary scaling of the child in (3), if extended to unbounded child valleys, reintroduces the familiar unbalanced child cancellation. The constants in (6), (7), and (15) depend on the fixed compact cutoff, so an exhaustion $K\to\infty$ cannot be taken as a global theorem. A further construction must deform child escape recursively and match its external fast differential across the intermediate region. The earlier [frozen-child essential-spectrum obstruction](frozen-child-distortion.md) also rules out leaving an exhausting child undeformed.

Even a successful global analytic realization would only make a spectral deformation available. It would still require a proof about real eigenvalues in the resulting operator. No positive point eigenvalue, absence theorem, resonance or resolution of the all-rank assertion follows here.

A new exact symbolic check used a three-coordinate SU(3) tuple with a noncommuting $2\times2$ child and complex cross-block entries. For independent slow and fast scale factors $b,a$, it returned $V_4(b(C+B)+aY)=4b^4+(153R^2+23)a^2b^2+116a^4$, verifying (10)'s degree pattern and the transverse leading coefficient. A raw symbolic equality assertion for the latter initially failed because one side was unexpanded; expanding the difference gave exactly zero. This was an algebra check, not a numerical form estimate, and no unchanged certificate was rerun.

## Batch 038 continuation

Batch 038 supplies the first global recursive input: the [SU(2) balanced chart](su2-balanced-chart.md) and [global physical form](su2-global-balanced-form.md) cover the entire child without artificial tube boundaries. Their explicit unbounded-child external metric limitation explains why this does not automatically extend the present SU(3) theorem.
