# Fixed-tail positive-energy current

Date: 2026-10-12. Status: new quantitative deduction for the actual SU(3) operator, pending independent review. A bounded-energy eigenvalue in an ordinary sector with third coordinate greater than four must approach an admitted internal threshold at rate $O(n^{-1})$, where $n$ is its first coordinate. The argument uses the actual first-order extraction defect, including its moving-cutoff source. It does not infer a spatial commutator estimate from the nonlocal Feshbach form bound.

For a fixed lower tail, the separate [high-row resolvent theorem](fixed-tail-high-row-resolvent.md) now excludes every energy below the fixed ceiling, including the threshold neighborhoods left by this current estimate. The explicit $C/n$ threshold-distance calculation remains a distinct quantitative consequence; the stronger theorem does not evaluate its cutoff's growth as the energy ceiling increases.

## Result

Fix $E_{\max}<\infty$, an ordinary Spin(9) sector

$$
\lambda_n=(n,b,m,r),\qquad m>4,
$$

and, if desired, a fixed color-conjugation sign. Let $\mathcal T_n(E_{\max}+1)$ be the finite set of internal SU(2) energies at most $E_{\max}+1$ which occur in the actual scalar $2+1$ channel of this sector. Multiplicities are irrelevant in this set. The physical internal operator on the entire sum $\mu_2>2$ has compact resolvent, so this is a subset of one finite list independent of $n$.

There are constants $C,n_0$, independent of $n$ and of the normalized eigenvector, such that for $n\ge n_0$,

$$
\boxed{
0<E\le E_{\max},\quad
E\in\sigma_{\mathrm{pp}}(H_3|_{\lambda_n})
\quad\Longrightarrow\quad
\operatorname{dist}\bigl(E,\mathcal T_n(E_{\max}+1)\bigr)
\le \frac{C}{n}.
}
\tag{1}
$$

An empty threshold set gives absence for $n\ge n_0$. In particular, if a compact interval $I\subset(0,E_{\max}]$ has distance $d_I>0$ from the admitted internal list, it contains no eigenvalue once

$$
n> \max\{n_0,C/d_I\}.
\tag{2}
$$

For a fixed lower tail, the admitted bounded-energy list is eventually periodic with period two in the first row, with the conjugation swap described in [first-row threshold stability](first-row-threshold-stability.md). Thus (1) has a fixed finite threshold set on each stabilized parity/sign subsequence.

The constants in the proof use the fixed energy ceiling, the fixed channel geometry, and a finite internal spectral window. The first-row label enters only through the core radius. No angular derivative estimate costs an extra factor of $n$.

The earlier finite total point-spectrum count below an energy ceiling already implies qualitative eventual absence along any sequence of distinct ordinary types. Equation (1) adds a quantitative current estimate and the explicit first-row scale in (2); it is not a new qualitative consequence of that count. It does not exclude eigenvalues in the $C/n$ neighborhoods of higher admitted thresholds. The [separated nonbinding theorem](low-third-row-separated-gluing.md) separately excludes eigenvalues at or below the lowest sector threshold when the first row is sufficiently separated.

## Actual input

Write $Q=Q^*$, $Q^2=H_3$, for one physical charge. In the intrinsic $2+1$ chart, let

$$
K=H_2+T_y=S^2,\qquad T_y=-\tfrac12\Delta_y,
\qquad L=J^*\tau.
\tag{3}
$$

Here $J$ is the actual compactly cut covariant fast embedding with the physical density included. The invariant cutoff has a fixed internal conic factor. Its fast factor equals one near the complete support of the extracting kernel and its first derivatives, so that the fast cutoff contributes no extracted charge source. An inner radial factor will be chosen below at a radius depending on $n$.

The required established inputs are the following.

* The [unrestricted continuous source map](su3-continuous-source-map.md), equations (10), (14), and (22), controls the retained graph and actual fast complement for every angular label. At zero input weight its bulk defect satisfies $r^{5/2}F^{\mathrm{bulk}}\psi\in L^2$, with norm bounded by $C_{E_{\max}}\|\psi\|$. The same applies to $Q\psi$. Its one potentially larger term is the explicit internal conic transport.
* The [internal coercivity and channel selection](low-third-row-separated-gluing.md), equations (3)--(6), give

    $$
    \mu_2\ge m-2>2,\qquad \mu_1+\ell\ge n-2
    \tag{4}
    $$

    for the raw coefficient of $\psi$. Thus its internal operator is the compact-resolvent physical sum $H_2|_{\Pi_{>2}}$. The regular singleton scalar coefficient vanishes exactly for $m>4$.
* The [regular-shell reconstruction estimate](threshold-complement-reconstruction.md), equations (21)--(23), gives a growing $cr$ gap on every fixed regular subcone when the ordinary third coordinate exceeds four. The normalized conic region away from that regular neighborhood has a quartic potential gap. These constants do not depend on the angular label.
* The same [separated nonbinding note](low-third-row-separated-gluing.md), equation (10), records the ambient centrifugal core bound. Only that core bound, rather than the below-threshold conclusion, is needed here.

The full source estimate needed for the closed channel is proved next. In particular, the bulk estimate alone is not substituted for the complete extraction defect.

## Uniform conic source

The internal transition has $\delta_1\le |B|/|y|\le\delta_2$, with fixed positive $\delta_1,\delta_2$. Its commuting locus is a compact regular three-singleton region: the two internal centers are separated by $c\delta_1|y|$, and both are separated from the singleton center by $c|y|$. The remaining normalized transition is transversely noncommuting. Invariant partitions preserve the ordinary type of $\psi$.

On nested regular conic cutoffs $\eta_0\prec\eta_1$, the scalar coefficient vanishes for $\psi$, and

$$
q_3[v]\ge c\int\rho|v|^2
\tag{5}
$$

for a supported vector of its ordinary type outside a fixed ball. Bounded radial weights and the eigenfunction localization identity therefore give

$$
\|\rho^{a+3/2}\eta_0\psi\|^2
\le C_{a,E_{\max}}
\left(\|\rho^a\eta_1\psi\|^2+\|\psi\|^2\right).
\tag{6}
$$

Any prescribed finite number of nested cones fits between the transition and a larger regular neighborhood. Iterating from $a=0$, and using the stronger noncommuting gap on the remaining part, proves

$$
\|\rho^M\eta\psi\|\le C_{M,E_{\max}}\|\psi\|
\quad\text{for every prescribed finite }M.
\tag{7}
$$

This argument must not be applied by assigning the same high ordinary label to $Q\psi$. Its conic moments instead follow from the exact product rule. For a bounded real localized weight $w\eta$,

$$
\begin{aligned}
Q(w\eta\psi)&=w\eta Q\psi+[Q,w\eta]\psi,\\
\|Q(w\eta\psi)\|^2
&=E\|w\eta\psi\|^2+\tfrac12\|\nabla(w\eta)\psi\|^2.
\end{aligned}
\tag{8}
$$

Equation (7) on an enlarged cone bounds every term on the second line and the charge commutator. Truncation and closedness give

$$
\|\rho^M\eta Q\psi\|\le C_{M,E_{\max}}\|\psi\|.
\tag{9}
$$

There is no inverse-energy factor. Equations (7)--(9) control the complete internal conic transport for both charge inputs, uniformly in $n$.

## Moving core cutoff

For a vector of ordinary first row $n$, supported in $\rho\le2R$, the ambient angular Casimir and the linear Yukawa bound give

$$
q_3[u]\ge
\left[\frac{(n-D)^2}{8R^2}-2C_FR\right]\|u\|^2.
\tag{10}
$$

Choose a sufficiently small fixed $c>0$ and set

$$
R_n=c\,n^{2/3}.
\tag{11}
$$

Choose $c$ small enough that every fixed enlarged collar used below remains inside the positive core in (10). The lower bound there is $c_1n^{2/3}$, eventually exceeding $E_{\max}$. For nested invariant core cutoffs, eigenfunction IMS gives

$$
\|\mathbf1_{\rho\le C_0R_n}\psi\|^2
\le C n^{-2}
\|\mathbf1_{\rho\le C_1R_n}\psi\|^2.
\tag{12}
$$

A prescribed finite number of nested collars, all inside the same positive core, gives every polynomial power of $n^{-1}$. Formula (8), now for these core cutoffs, transfers this smallness to $Q\psi$. Consequently, for every prescribed $N$,

$$
\|\mathbf1_{\rho\le C_0R_n}\psi\|
+\|\mathbf1_{\rho\le C_0R_n}Q\psi\|
\le C_{N,E_{\max}}n^{-N}\|\psi\|.
\tag{13}
$$

The cutoffs in (12)--(13) may be smooth majorants; only their bounds and support are used.

Use an inner extraction factor $\chi(r/R_n)$, zero for $r<R_n$ and one for $r>2R_n$, and write the resulting actual extraction as $L_n$. On the chart support, the physical and center radii are comparable. Its new inner charge source is $O(R_n^{-1})$ times the quantities in (13). Multiplication by $r^{5/2}$ costs only $R_n^{3/2}=O(n)$, so this source is harmless after choosing $N>2$.

Combining the actual bulk reconstruction, (7)--(9), and (13), define

$$
f_0=L_n\psi,\qquad h_0=L_nQ\psi,
\qquad D_n=SL_n-L_nQ.
$$

The resulting uniform estimates are

$$
\boxed{
\begin{aligned}
\|f_0\|_{D(K^{1/2})}+\|h_0\|_{D(K^{1/2})}
&\le C\|\psi\|,\\
\|r^{5/2}D_n\psi\|+
\|r^{5/2}D_nQ\psi\|
&\le C\|\psi\|.
\end{aligned}}
\tag{14}
$$

The first line also has the bounded-overlap annular square-sum version. These are estimates for one actual extraction and its eigenvector source, not independent annular minimizers. Since every term is supported in $r\ge R_n$, the unweighted defect norms are at most $CR_n^{-5/2}\|\psi\|$.

The invariant conic partition, the regular scalar absence, the noncommuting gap, and the actual fast complementary estimate also give

$$
\boxed{\|f_0\|^2\ge
\bigl(1-CR_n^{-1}-C_Nn^{-N}\bigr)\|\psi\|^2.}
\tag{15}
$$

Indeed, the regular and noncommuting pieces have a growing gap, while the physical eigenfunction localization bounds their total energy by $C_{E_{\max}}\|\psi\|^2$. Their omitted mass is $O(R_n^{-1})$. The extracted tube's fast complement has squared norm $O(R_n^{-3})$, and the moving inner collar is covered by (13).

## Finite charge-invariant window

For the energy $E$ under consideration, start with every internal eigenspace of $H_2|_{\Pi_{>2}}$ below $E$, including complete ordinary multiplicities. Close this finite-dimensional space under the sixteen normalized internal charges on each positive eigenspace. The internal Clifford relations make this closure finite dimensional. It is invariant under rotations because rotations conjugate the sixteen charges among themselves. Include the complete relative Clifford factor.

Let $P_{\mathrm o}$ be its orthogonal projection. Then

$$
[P_{\mathrm o},H_2]=[P_{\mathrm o},S]=[P_{\mathrm o},a_y]=0,
\qquad a_y=\tfrac12(y\cdot p+p\cdot y).
\tag{16}
$$

Every added internal charge image is a Schwartz eigenvector at the same energy. This also follows directly by applying its polynomial differential charge to an original Schwartz eigenvector. The original high-type spectral window was complete, so any newly added ordinary types have $\mu_2\le2$; their coefficient in $f_0$ is zero by (4). Thus $P_{\mathrm o}f_0$ is exactly the open internal part of the original sector. No compactness assertion about the entire low-type internal spectrum has been made.

Only finitely many such projections occur as $E\le E_{\max}$ varies, because they are built from one finite internal list. All their constants can be chosen simultaneously. The angular multiplicity of the outer relative harmonic need not be bounded to obtain the norms in (14) and (16).

Put

$$
f=P_{\mathrm o}f_0,\quad h=P_{\mathrm o}h_0,
\quad d=P_{\mathrm o}D_n\psi,\quad
e=P_{\mathrm o}D_nQ\psi.
$$

The exact charge equations are

$$
Sf=h+d,\qquad Sh=Ef+e.
\tag{17}
$$

## Retained current

Use an inner product linear in the second argument. On a compact smooth approximation, the equations in (17) give

$$
\boxed{
\langle f,i[K,a_y]f\rangle
=-2\operatorname{Im}\left\{
\langle d,a_yh\rangle+
\langle d,[S,a_y]f\rangle+
\langle e,a_yf\rangle\right\}.}
\tag{18}
$$

To see the cancellation, write $Kf=Ef+Sd+e$, move $S$ from $d$ to $a_yf$, and substitute $Sf=h+d$. The only apparent differentiated-defect term is $\langle d,a_yd\rangle$, which is real and disappears. One can first perform this step with smooth local data and bounded outer cutoffs; the remaining right side uses only the first-order quantities in (14).

Here

$$
i[K,a_y]=2T_y,\qquad
[S,a_y]=-iS_{\mathrm{free}},\qquad
\|S_{\mathrm{free}}f\|^2=T_y[f].
\tag{19}
$$

On $L/2<r<2L$,

$$
\|a_yf\|\le2L\|\partial_rf\|+\tfrac92\|f\|.
\tag{20}
$$

Thus the first and third terms in (18) are bounded on an annulus by $CL^{-3/2}$ times the source and retained graph norms from (14). The middle term is smaller, with power $L^{-5/2}$. Cauchy--Schwarz over the bounded-overlap annuli yields

$$
\boxed{2T_y[f]\le CR_n^{-3/2}\|\psi\|^2.}
\tag{21}
$$

To remove the outer cutoff, use a vector field equal to $y$ on $r\le L$ and zero on $r\ge2L$. Its extra kinetic coefficients are bounded on that escaping annulus, and its zeroth-order coefficient is $O(L^{-2})$. Their contributions vanish by the unweighted retained graph tail. The source terms converge by (14) and (20). This proves (18)--(21) without assuming a weighted second derivative, self-adjointness of an assembled conjugate operator, or a spatial derivative bound on the eliminated resolvent.

For comparison, after radial half-density conjugation in nine center dimensions,

$$
a_y=-i(r\partial_r+\tfrac12),\qquad
T_{y,\ell}=\tfrac12\left(-\partial_r^2+
\frac{(\ell+3)(\ell+4)}{r^2}\right).
\tag{22}
$$

On the finite internal window, angular selection gives $\ell=n+O(1)$. Its coefficient $n^2+O(n)$ is positive in (22); it is not a loss in (20). This is the precise uniformity needed for the growing first row.

## Closed channel and threshold distance

Normalize $\|\psi\|=1$, and set

$$
\delta=\min\left\{1,
\operatorname{dist}\bigl(E,\mathcal T_n(E_{\max}+1)\bigr)\right\}.
\tag{23}
$$

If $\delta=0$, (1) is immediate. Otherwise every actual open internal energy is at most $E-\delta$, and every closed internal energy is at least $E+\delta$. Internal energies above $E_{\max}+1$ obey the same closed lower bound. Restrict the closed model to the actual channel space of $\lambda_n$, on which (4) holds, and put $f_{\mathrm c}=(1-P_{\mathrm o})f_0$.

The full, unprojected Hamiltonian source identity is

$$
(K-E)f_0=S D_n\psi+D_nQ\psi.
\tag{24}
$$

Its right side has norm at most $CR_n^{-5/2}$ in $D(K^{1/2})^*$, by (14). The closed inverse has norm $C_{E_{\max}}/\delta$ from this form dual to $D(K^{1/2})$, since $K\ge E+\delta$ there. Consequently

$$
\boxed{\|f_{\mathrm c}\|_{D(K^{1/2})}
\le C\delta^{-1}R_n^{-5/2}.}
\tag{25}
$$

The angular channel projection in this argument commutes with $K$. It need not commute with an individual charge: the source in (24) is projected in its form-dual sense, and the contraction estimate for $(1+K)^{-1/2}S$ controls its first term. The full conic estimate above is what permits (25); a finite Schwartz open projection alone would not control this infinite closed source.

Pairing the open projection of (24) with $f$ gives

$$
T_y[f]\ge\delta\|f\|^2-CR_n^{-5/2}.
\tag{26}
$$

Suppose $\delta\ge A R_n^{-3/2}$, where $A>0$ is fixed. Equations (15) and (25) imply

$$
\|f\|^2
\ge1-CR_n^{-1}-C A^{-2}R_n^{-2}-C_Nn^{-N}
\ge\tfrac12
\tag{27}
$$

for sufficiently large $n$, uniformly in $\delta$ in this range. Combining (21), (26), and (27) gives

$$
\delta\le C'R_n^{-3/2}.
\tag{28}
$$

Choose the fixed constant $A=2C'$. This excludes the supposed range; hence $\delta<A R_n^{-3/2}$ always. Since $R_n=c n^{2/3}$, this is (1), after enlarging $C$. For large $n$ this upper bound is less than one, so the truncation by one in (23) is inactive. If the threshold set is empty, (23) has $\delta=1$, and the same proof gives a contradiction for large $n$.

## Scope

The quantitative conclusion comes from three actual estimates: the $n^{2/3}$ centrifugal core, the complete $r^{5/2}$ first-order source, and the retained dilation identity (18). The source-to-current conversion loses one radius and gives $R_n^{-3/2}=O(n^{-1})$.

At an admitted threshold the closed gap used in (25) vanishes, and the open kinetic lower bound in (26) does not control the newly threshold channel. Equation (18) remains valid, but this proof gives no contradiction there or inside its $C/n$ neighborhood. It therefore supplies a quantitative off-threshold exclusion for the actual SU(3) operator while leaving the near-threshold above-bottom matching problem unresolved.
