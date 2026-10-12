# High-grade amplitude and fermion norm

Date: 2026-10-12. Status: implemented exact finite-coupling scalar amplitudes for the eighth-charge grades eight and six and the ninth-charge grades nine and seven, together with exact fermion norms for grades eight, six, and nine. Bosonic integration is a separate step. These components alone do not determine the full norm, energy, or existence of a bound state.

The [normal-order derivation](eight-charge-normal-order.md) supplies the complete grade-eight and grade-six input. The implementation consists of the shared [charge coefficient module](eight_charge_common.py), the [positive-word amplitude module](eight_charge_high_grade.py), the [adjoint grade-seven module](eight_charge_adjoint_high_grade.py), and the [exact high-grade norm module](eight_charge_high_grade_norm.py).

## Convention

Remove the dimensionless Gaussian $A(X)=e^{-|X|^2/2}$ and write each positive charge as

$$
q_i=u_i(X)\wedge+\sum_\mu d^c_{i\mu}\wedge\partial_\mu
+\iota(v_i(X))+\sum_\mu\iota(d^a_{i\mu})\partial_\mu.
\tag{1}
$$

Indices $i=0,\ldots,7$ are in operator order: charge seven acts first. The coordinate index $\mu=0,\ldots,71$ runs over the nine spatial coordinates and eight color coordinates. Each creator or annihilator coefficient has 64 entries. A contraction such as $v_i\cdot u_j$ is complex bilinear: no additional conjugation is present. Hermitian conjugation belongs in Slater projections and norms.

`ChargeData` supplies the symbols $(u_i,v_i)$, their first and second derivatives, and the constant derivative coefficients $(d_i^c,d_i^a)$. These arrays already include the kinetic factor $-i$ and the conversion from the real Clifford basis. The Gaussian-conjugated symbol contains the derivative of the Gaussian; it must not be added again.

Let $p$ be the prefactor retained by `PositiveWordPoint`. The full eight-charge trial uses $p=1/16$. All amplitude routines multiply by $p$, and all exact norm routines multiply by $|p|^2$.

## Grade-six input

For $j<l$, let $K_{jl}$ be the increasing list obtained by omitting $j,l$ from $0,\ldots,7$, and define

$$
\begin{aligned}
\sigma_{jl}&=(-1)^{l-j-1},\\
A_{jl}&=v_j\cdot u_l+\sum_\nu d^a_{j\nu}\cdot J^u_{l\nu},\\
W_{jlt}&=
\begin{cases}
\displaystyle\sum_\nu d^c_{t\nu}\bigl(J^v_{j\nu}\cdot u_l\bigr),&t<j,\\
\displaystyle\sum_\nu J^u_{t\nu}\bigl(d^a_{j\nu}\cdot u_l\bigr),&t>j.
\end{cases}
\end{aligned}
\tag{2}
$$

Here $J^u_{i\mu}=\partial_\mu u_i$ and $J^v_{i\mu}=\partial_\mu v_i$. For $t\in K_{jl}$, let $U_{jl}^{(t\to W)}$ be the ordered six-fold wedge with its $u_t$ slot replaced by $W_{jlt}$. The complete component is

$$
F_6=p\sum_{j<l}\sigma_{jl}
\left[A_{jl}\bigwedge_{t\in K_{jl}}u_t
+\sum_{t\in K_{jl}}U_{jl}^{(t\to W)}\right].
\tag{3}
$$

There are $\binom82(1+6)=196$ decomposable six-vectors. A term either contains six original creator vectors or five original vectors and one replacement. This special form controls both the derivative calculation and the exact fermion norm.

The first jets required by the ninth charge are obtained directly from the constant Hessians $H^u,H^v$:

$$
\partial_\mu A_{jl}
=J^v_{j\mu}\cdot u_l+v_j\cdot J^u_{l\mu}
+\sum_\nu d^a_{j\nu}\cdot H^u_{l\nu\mu},
\tag{4}
$$

$$
\partial_\mu W_{jlt}=
\begin{cases}
\displaystyle\sum_\nu d^c_{t\nu}
\left(H^v_{j\nu\mu}\cdot u_l+J^v_{j\nu}\cdot J^u_{l\mu}\right),&t<j,\\
\displaystyle\sum_\nu\left[
H^u_{t\nu\mu}(d^a_{j\nu}\cdot u_l)
+J^u_{t\nu}(d^a_{j\nu}\cdot J^u_{l\mu})\right],&t>j.
\end{cases}
\tag{5}
$$

No higher bosonic derivative tensor is needed for this grade.

## Grade-seven amplitude

Choose the adjoint of either positive top charge. Its annihilator derivative vanishes identically. Write its creator symbol as $u_\dagger$, creator derivative as $D_\mu$, and annihilator symbol as $v_\dagger$. The complete grade-seven output is the creator action on (3) plus the annihilator action on

$$
F_8=p\,u_0\wedge\cdots\wedge u_7.
\tag{6}
$$

For a term $c\,v_0\wedge\cdots\wedge v_5$ of the unscaled sum in (3), the creator contribution is

$$
\left(cu_\dagger+\sum_\mu D_\mu\partial_\mu c\right)
\wedge v_0\wedge\cdots\wedge v_5
+c\sum_{\mu,s}D_\mu\wedge
v_0\wedge\cdots\wedge\partial_\mu v_s\wedge\cdots\wedge v_5.
\tag{7}
$$

The annihilator contribution is

$$
p\sum_{l=0}^7(-1)^l(v_\dagger\cdot u_l)
\bigwedge_{i\ne l}u_i.
\tag{8}
$$

For a seven-frame $T$, project all columns by $T^\dagger$. In the second term of (7), fix the replaced slot $s=0,\ldots,5$ and let $B$ be the projected $7\times5$ matrix of the other five columns in order. Define

$$
K_{ab}=\sum_\mu(T^\dagger D_\mu)_a
\bigl(T^\dagger\partial_\mu v_s\bigr)_b,
\qquad a,b=0,\ldots,6.
\tag{9}
$$

The coordinate sum of determinants is exactly

$$
\sum_\mu\det\bigl[T^\dagger D_\mu,
T^\dagger v_0,\ldots,T^\dagger\partial_\mu v_s,\ldots,T^\dagger v_5\bigr]
=(-1)^s\sum_{a<b}(-1)^{a+b+1}
\det B_{\widehat a\widehat b}\,(K_{ab}-K_{ba}).
\tag{10}
$$

Moving the differentiated column next to the leading $D_\mu$ gives $(-1)^s$; expansion in the first two columns gives $(-1)^{a+b+1}$. Thus each slot needs 21 five-by-five determinants rather than a separate determinant for every coordinate. The complete implementation uses $196\cdot6\cdot21=24696$ such cofactors, plus the nonderivative determinants. Equation (9) is bilinear, without conjugating either differential coefficient.

The API is `AdjointOneAnnPoint(point, adjoint).amplitude(T)`, with `T.shape == (64, 7)`. Construction rejects an adjoint whose annihilator derivative is nonzero; otherwise (7)–(8) include the whole grade-seven component. The implementation also supports the analogous component of shorter positive words.

## Exact grade-six norm

Take a reduced QR factorization

$$
U=(u_0,\ldots,u_7)=QR,
\qquad Q^\dagger Q=I_8,
\qquad S=\operatorname{span}(Q).
\tag{11}
$$

The space $S$ contains every original creator column. A dependent $U$ is allowed: QR still supplies an eight-frame containing its columns. Split each replacement as $W=QQ^\dagger W+W_\perp$. Since each term of (3) has at most one replacement, there are only two orthogonal sectors:

$$
F_6=p\left[
\sum_{|I|=6}a_I\,q_I
+\sum_{|J|=5}q_J\wedge b_J\right],
\qquad b_J\in S^\perp.
\tag{12}
$$

There are 28 scalar coefficients $a_I$ and 56 outside vectors $b_J$. For each term, its contribution to $a_I$ is its coefficient times the six-by-six minor of all six projected columns. For a replacement in slot $s$, its contribution to $b_J$ is

$$
\sigma_{jl}(-1)^{5-s}
\det\bigl[(Q^\dagger U_{jl,\widehat s})_J\bigr]\,W_\perp.
\tag{13}
$$

The sign moves the outside vector past the $5-s$ later columns. All terms must be summed into $a_I,b_J$ before taking their norms; the decomposition retains interference between all 196 terms. Orthonormality then gives the exact fermion norm

$$
\boxed{\|F_6\|^2=|p|^2
\left(\sum_{|I|=6}|a_I|^2+\sum_{|J|=5}\|b_J\|^2\right).}
\tag{14}
$$

Likewise,

$$
\boxed{\|F_8\|^2=|p|^2|\det R|^2.}
\tag{15}
$$

No random Slater frame, exterior-space dimension factor, or noisy squared inner amplitude occurs in (14)–(15).

## Exact grade-nine norm

Only the creator action on (6) reaches degree nine. For an invertible $R$, introduce $B_{\mu a}=(J^u_{\mu}R^{-1})_a$, where $J^u_\mu$ is the $64\times8$ matrix of differentiated creator columns. For implementation, avoid this inverse altogether and use the polynomial weighted vector

$$
d=\det R,
\qquad \widetilde B_{\mu a}
=\bigl(J^u_\mu\operatorname{adj}R\bigr)_a.
\tag{16}
$$

For full rank, $\widetilde B=dB$. The entries of $\operatorname{adj}R$ are 64 signed seven-by-seven minors. Equation (16) remains defined at rank seven, where $d=0$ but the derivative of the eight-fold wedge need not vanish. No condition-number threshold, inverse, or discarded bosonic point is needed. The identities extend to lower rank as polynomial identities.

Let $P_\perp=I-QQ^\dagger$ and set

$$
\begin{aligned}
D^\perp_\mu&=P_\perp D_\mu,
&\widetilde B^\perp_{\mu a}&=P_\perp\widetilde B_{\mu a},\\
\widetilde\xi_a&=\sum_\mu\left[
(q_a^\dagger D_\mu)\widetilde B^\perp_{\mu a}
-(q_a^\dagger\widetilde B_{\mu a})D^\perp_\mu\right],\\
\widetilde v&=dP_\perp u_\dagger-\sum_a\widetilde\xi_a,\\
\widetilde\beta_a&=\sum_\mu D^\perp_\mu\wedge\widetilde B^\perp_{\mu a}.
\end{aligned}
\tag{17}
$$

Writing $\Omega=q_0\wedge\cdots\wedge q_7$ and $\Omega_{\widehat a}$ for the ordered wedge omitting $q_a$, the full grade-nine component is

$$
G_9=p\left[\Omega\wedge\widetilde v
+\sum_{a=0}^7(-1)^a\Omega_{\widehat a}\wedge\widetilde\beta_a\right].
\tag{18}
$$

The two sectors are orthogonal, as are the eight seven-fold basis wedges. Store each outside two-form as the antisymmetric matrix

$$
\widetilde\beta_a[r,s]
=\sum_\mu\left[D^\perp_\mu[r]\widetilde B^\perp_{\mu a}[s]
-D^\perp_\mu[s]\widetilde B^\perp_{\mu a}[r]\right].
\tag{19}
$$

Its squared norm is half the squared Frobenius norm, because both ordered off-diagonal entries are stored. Therefore

$$
\boxed{\|G_9\|^2=|p|^2\left[
\|\widetilde v\|^2+\frac12\sum_a\|\widetilde\beta_a\|_{\mathrm F}^2\right].}
\tag{20}
$$

The $1/2$ in (20) is the antisymmetric-matrix norm convention. It is separate from the additional factor $1/2$ multiplying the complete ninth-charge squared norm in the positive energy numerator.

## API and validation

`HighGradeNormPoint(point, adjoint)` reuses an existing `PositiveWordPoint`. Its three norm methods return real scalars and include `abs(point.prefactor)**2`:

| Method | Returned quantity |
| --- | --- |
| `norm_six()` | Complete $\|F_6(X)\|^2$ |
| `norm_eight()` | Complete $\|F_8(X)\|^2$ |
| `adjoint_norm_nine()` | Complete $\|G_9(X)\|^2$, before the energy factor $1/2$ |

The component arrays are computed lazily and cached per bosonic point. `amplitude_six(T)` and `adjoint_amplitude_nine(T)` reconstruct scalar overlaps from the orthogonal decompositions for bounded validation; production norm evaluation does not require these frames. No additional combinatorial factor should multiply the exact norms.

The [grade-seven result](eight-charge-adjoint-grade-seven-result.json) records directional first-jet errors at most $7.02\times10^{-11}$ and a relative discrepancy of $1.64\times10^{-15}$ between the cofactor algorithm and direct derivative determinants. At $g=3^{-3/2}$, its ten-frame benchmark took approximately 0.0312 seconds per grade-seven amplitude, with about 235 MiB peak process memory.

The [exact-norm result](eight-charge-high-grade-norm-result.json) records scalar-amplitude reconstruction against the original routines at a generic point and a synthetic rank-seven creator matrix. Maximum relative discrepancies were $7.45\times10^{-16}$ for grade six and $2.50\times10^{-16}$ for grade nine. The rank-seven case specifically exercises the nonzero derivative contribution when the top wedge vanishes. Ten independent bosonic points took approximately 0.00964 seconds per complete set of three exact norms, with about 119 MiB peak process memory. These timings are local bounded measurements, not uniform runtime guarantees.

Reproduce the saved checks and timing from the research-unit directory with:

```sh
uv run --no-project --with numpy --with scipy --with sympy python work/eight_charge_adjoint_high_grade.py --samples 10 --output <grade-seven-result.json>
uv run --no-project --with numpy --with scipy --with sympy python work/eight_charge_high_grade_norm.py --samples 10 --output <high-grade-norm-result.json>
```

## Integration boundary

Equations (14), (15), and (20) perform the fermionic sum exactly at fixed $X$. They remove the Slater-frame variance from those components only. The scalar grade-seven routine remains suitable for a separate frame integration or a future exact norm reduction.

The Gaussian-weighted integral over the 72 real bosonic coordinates, its width dependence, and the other exterior grades remain separate tasks. A production energy numerator must include every ninth-charge grade and apply the energy factor $1/2$; a production denominator must include every eighth-charge grade. Exact high-grade fermion norms do not by themselves give a complete Rayleigh quotient or a binding conclusion.

## Prospective grade-seven norm

The complete grade-seven norm also admits a finite exact exterior decomposition, but it is not implemented here. Relative to $S\oplus S^\perp$, its sectors are $\Lambda^{7-h}S\otimes\Lambda^hS^\perp$ for $h=0,1,2,3$. Their coefficient counts are respectively $8$, $1568$, $86240$, and $1940400$. Dense complex128 storage for all four is approximately 32.5 MB. The third outside degree occurs only when the derivative creator acts on an original $u_i$ in a term already containing a replacement $W$.

A useful factorization contracts the coordinate derivative before forming these tensors. Precompute the eight reusable two-forms and 168 replacement two-forms

$$
K_i=\sum_\mu D_\mu\wedge J^u_{i\mu},
\qquad L_{jlt}=\sum_\mu D_\mu\wedge\partial_\mu W_{jlt}.
\tag{21}
$$

For an ordered wedge, the derivative in slot $s$ is then $(-1)^sK_i$ or $(-1)^sL_{jlt}$ wedged with the remaining five columns. This leaves vector sources over six original columns, two-form sources over five original columns, and $840=28\cdot6\cdot5$ terms with four original columns and $K_i\wedge W$. The annihilator contribution (8) lies entirely in $\Lambda^7S$.

The 840 terms should be aggregated before filling a dense three-form. Let $s$ be the replacement slot and $r\ne s$ the differentiated original slot. For a four-element inside subset $I$, accumulate a 64-vector

$$
E_{iI}=\sum_{(j,l,t):\,i\in K_{jl},\,i\ne t}
\sigma_{jl}(-1)^{r+s+\mathbf1_{r<s}}
\det\bigl[(Q^\dagger U_{jl,\widehat r\widehat s})_I\bigr]\,W_{jlt}.
\tag{22}
$$

The complete contribution from these derivative terms is $\sum_{i,I}q_I\wedge K_i\wedge E_{iI}$. There are only $8\cdot70$ accumulated vectors, occupying about 0.6 MB. In an orthonormal outside basis, the largest sector is therefore filled by

$$
C^{(3)}_{I,abc}=\sum_{i=0}^7\left[
K_i^\perp[a,b]E_{iI}^\perp[c]
-K_i^\perp[a,c]E_{iI}^\perp[b]
+K_i^\perp[b,c]E_{iI}^\perp[a]\right],\qquad a<b<c.
\tag{23}
$$

Equation (23) uses about $4.66\times10^7$ complex products; chunking the outside triples avoids large broadcast temporaries. The remaining sectors follow by assigning zero, one, or two outside indices to the same factors and accumulating the signed inside wedges. The two-form sources over five original columns can be assembled by matrix multiplication between their 56 inside minors and their projected two-form entries. In particular, the 168 original-derivative terms reuse just eight $K_i$, whereas the replacement multiplication and derivative combine into $u_\dagger\wedge W_{jlt}+L_{jlt}$.

A direct batched construction of the 168 matrices $L_{jlt}$ requires about $5.0\times10^7$ complex multiply-accumulate terms from matrices of size $64\times72$ and $72\times64$. Together with (22)–(23) and the smaller sectors, this gives a concrete construction of order $10^8$ complex operations and modest auxiliary storage. It avoids a naive separate tensor update for each coordinate derivative, which would exceed $10^{11}$ operations in the largest sector. No wall-clock estimate has been measured, so the existing 0.1-second amplitude budget should not be assumed for this extension.

The top-adjoint derivative vectors span 40 fermion directions before projection, arising from five spinor modes for each of eight colors. This restriction alone does not materially shrink the 56-dimensional outside space or the dense tensor bound, since the other factors can have components outside that derivative span. A further reduction would require an additional identity among the actual $K_i$ and $E_{iI}$, not merely the derivative rank. The factorization above is already a bounded route to exact grade-seven fermion summation for a future calculation; no new computation was started for this prospective extension.

## Shared coupling evaluation

The [shared-coupling module](eight_charge_shared_coupling.py) reuses the intermediate jets across widths at one dimensionless bosonic point. Symbols and their first jets are affine in $g$; the scalars $A$, replacements $W$, and their first spatial jets have degree at most two. Three deterministic evaluations at $g=-1,0,1$ therefore recover their coefficients algebraically, subject to floating-point roundoff. The assembled determinants are still evaluated directly at each requested coupling. This is neither interpolation of the expensive complete amplitudes nor an inner Monte Carlo estimate.

`SharedCouplingPoint(x, prefactor=1/16).at_coupling(g)` returns a `PositiveWordPoint` and an `AdjointOneAnnPoint`. Alternatively, `.evaluate(couplings, frames)` returns exact norms in the column order $F_6,F_8,G_9$ and deterministic grade-seven amplitudes for the shared frames. The outer driver remains responsible for its Gaussian importance weight, grade-seven exterior dimension factor, energy factor $1/2$, and physical width factor. The coupling for dimensionless width $\omega$ is $g=\omega^{-3/2}$.

The [bounded comparison](eight-charge-shared-coupling-result.json) used widths $2.5,3,3.5,4,4.5$ and two shared frames. Maximum relative discrepancies against separate direct evaluations were $4.33\times10^{-16}$ for norms and $2.77\times10^{-15}$ for amplitudes. With charge Hessian caches warmed, one bosonic point took 0.745 seconds using shared jets versus 0.950 seconds directly, a factor of 1.275. The initial three-model Hessian cache took another 0.271 seconds; peak process memory during the comparison was approximately 649 MiB.

This optimization pays off only when enough widths require fresh evaluation. Reusing an already computed width is cheaper; if only three widths remain new, the three-source cache is unlikely to improve on direct evaluation. Recovering the full grade-seven coupling polynomial is also unattractive for five widths: its degree is at most nine and its guaranteed factor is only $g$, leaving nine generic coefficients. No additional integrated curve was run by this module.
