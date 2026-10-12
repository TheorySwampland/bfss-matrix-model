# The perpendicular fermion algebra

Status: the actual perpendicular fermion bilinears satisfy the full $\mathfrak{so}(16)$ commutator relations up to an explicit multiplication error of norm at most $32$, independent of rank. Each generator is also within norm $16$ of its exact total-fermion counterpart. Testing these relations with radial Clifford insertions gives a rank-independent radial derivative estimate near the particular purified $K_8$ Gram witness, even when the actual seed is not identified with its purifying vector. This does not assume or prove that the witness exhausts the full selected kernel. Written 2026-10-12; this is a new derivation without a separate independent review.

## Perpendicular compression

At a nonzero configuration let $d=N^2-1$ and

$$
\mathscr V=\mathbb R^d\otimes\mathbb R^{16},
\qquad
\{\theta(v),\theta(w)\}=\langle v,w\rangle.
\tag{1}
$$

The normalized radial coefficient vectors are

$$
(e_\alpha)_{A,s}
=\frac1r\sum_i X_i^A(\gamma^i)_{s\alpha},
\qquad
C_\alpha=\sqrt2\,\theta(e_\alpha).
\tag{2}
$$

Symmetry of $\sum_AX_i^AX_j^A$ and the spatial Clifford relation give $\langle e_\alpha,e_\beta\rangle=\delta_{\alpha\beta}$. Therefore

$$
P=\sum_{\alpha=1}^{16}|e_\alpha\rangle\langle e_\alpha|,
\qquad Q=I-P,
\qquad \operatorname{rank}P=16.
\tag{3}
$$

For any real skew matrix $A$ on $\mathscr V$, define the Hermitian fermion quantization

$$
\mathfrak h(A)=i\theta^tA\theta.
\tag{4}
$$

The Clifford conditional expectation kills the radial quadratic and mixed radial-perpendicular terms. Since $A$ is skew, no scalar term remains. Thus

$$
\mathbb E(\mathfrak h(A))=\mathfrak h(QAQ).
\tag{5}
$$

For an increasing spatial pair or triple $I$, put

$$
A_I=I_d\otimes\gamma^I,
\qquad
G_I=\mathfrak h(A_I)=iF_I,
\qquad
H_I=\mathfrak h(QA_IQ)=i\mathbb E(F_I).
\tag{6}
$$

These $H_I$ are precisely the perpendicular multipliers in [the complete radial form](selected-radial-form.md). Every $H_I$ commutes with every radial $C_\alpha$, while $G_I$ generally does not. All statements below are pointwise statements about finite-dimensional multiplication operators; no derivative of $P$ is taken.

## Quantization norm

The CAR imply

$$
[\mathfrak h(A),\mathfrak h(B)]
=2i\,\mathfrak h([A,B]).
\tag{7}
$$

If the skew normal form of $A$ has blocks $\sigma_j\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, then $\mathfrak h(A)$ is a sum of commuting Hermitian terms with eigenvalues $\pm\sigma_j$. Consequently, on the full fermion module,

$$
\boxed{\|\mathfrak h(A)\|=\sum_j|\sigma_j|=\frac12\|A\|_1.}
\tag{8}
$$

The associated upper bound remains valid after restriction to any physical subspace. Here $\|\cdot\|_1$ is the coefficient-matrix trace norm, not a trace over the exponentially large fermion module.

## Exact bracket defect

For real skew $A,B$, set

$$
\Delta(A,B)
=Q(BPA-APB)Q.
\tag{9}
$$

It is real skew, and direct compression gives

$$
[QAQ,QBQ]=Q[A,B]Q+\Delta(A,B).
\tag{10}
$$

Thus, writing $H_A=\mathfrak h(QAQ)$,

$$
\boxed{
[H_A,H_B]
=2iH_{[A,B]}+E(A,B),
\qquad
E(A,B)=2i\mathfrak h(\Delta(A,B)).
}
\tag{11}
$$

Both products in (9) have rank at most $16$, so $\operatorname{rank}\Delta\leq32$. More usefully,

$$
\begin{aligned}
\|QAPBQ\|_1
&\leq\|QAP\|_2\|PBQ\|_2
\leq16\|A\|\|B\|,\\
\|\Delta(A,B)\|_1&\leq32\|A\|\|B\|.
\end{aligned}
\tag{12}
$$

Equations (8) and (11) prove the rank-independent estimate

$$
\boxed{\|E(A,B)\|\leq32\|A\|\|B\|.}
\tag{13}
$$

The 120 gamma matrices of ranks two and three form a basis of $\mathfrak{so}(16)$. Write

$$
[\gamma^I,\gamma^J]=\sum_Kc_{IJ}^{\ K}\gamma^K.
\tag{14}
$$

For this monomial basis a nonzero bracket is a single basis element with coefficient $+2$ or $-2$, with the volume-element sign included when duality is used. Since $\|A_I\|=1$, (11) becomes

$$
\boxed{
[H_I,H_J]=2i\sum_Kc_{IJ}^{\ K}H_K+E_{IJ},
\qquad \|E_{IJ}\|\leq32.
}
\tag{15}
$$

In particular, a nonzero basis bracket gives $[H_I,H_J]=\pm4iH_K+E_{IJ}$. Even when the original basis bracket is zero, the compressed bracket can be nonzero, but (15) bounds it by $32$. The defect is itself a perpendicular quadratic fermion multiplier and commutes with the radial Clifford algebra.

## Comparison with the total algebra

There is a second useful rank-independent statement. Since

$$
A-QAQ=PA+QAP,
\tag{16}
$$

this skew matrix has rank at most $32$ and trace norm at most $32\|A\|$. Therefore

$$
\boxed{
\|\mathfrak h(A)-H_A\|\leq16\|A\|,
\qquad
\|G_I-H_I\|\leq16.
}
\tag{17}
$$

The total family satisfies the exact relations

$$
[G_I,G_J]=2i\sum_Kc_{IJ}^{\ K}G_K.
\tag{18}
$$

Thus the perpendicular family differs by bounded operators from the generators of an exact compact Lie group representation. This does not mean that the exact representation acts on the Clifford multiplicity factor alone: the $G_I$ need not commute with $C_\alpha$. If $B$ is any bounded radial Clifford matrix, the commutation of $H_I$ with $B$ nevertheless gives

$$
\|[G_I,B]\|=\|[G_I-H_I,B]\|\leq32\|B\|.
\tag{19}
$$

Any argument using the exact total representation together with radial matrix coefficients must retain this distinction.

## Inserted second moment

The actual algebra can be tested without applying a large generator to an uncontrolled error vector. For any fermion vector $\psi$ and any bounded radial Clifford matrix $B$, commutation of $B$ with the perpendicular generators gives

$$
\boxed{
\begin{aligned}
&\langle H_I\psi,BH_J\psi\rangle
-\langle H_J\psi,BH_I\psi\rangle\\
&\qquad=2i\sum_Kc_{IJ}^{\ K}
\langle\psi,BH_K\psi\rangle
+\langle\psi,BE_{IJ}\psi\rangle,\\
&\left|\langle\psi,BE_{IJ}\psi\rangle\right|
\leq32\|B\|\|\psi\|^2.
\end{aligned}
}
\tag{20}
$$

For $B=I$, this implies

$$
\left|
\operatorname{Im}\langle H_I\psi,H_J\psi\rangle
-\sum_Kc_{IJ}^{\ K}\langle\psi,H_K\psi\rangle
\right|\leq16\|\psi\|^2.
\tag{21}
$$

The freedom to insert arbitrary radial $B$ in (20) retains correlations lost by the scalar Gram in [the descendant Gram constraint](selected-gram-constraint.md). Equations (20)--(21) can also be integrated against a compact scalar weight. They are multiplication identities and create no domain or commutator-of-cutoff term.

More generally, if $T_{IJ}$ are bounded radial matrices with $T_{IJ}=-T_{JI}$, then

$$
\begin{aligned}
\sum_{I,J}T_{IJ}H_IH_J
&=i\sum_{I,J,K}T_{IJ}c_{IJ}^{\ K}H_K
+\frac12\sum_{I,J}T_{IJ}E_{IJ},\\
\left\|\frac12\sum_{I,J}T_{IJ}E_{IJ}\right\|
&\leq16\sum_{I,J}\|T_{IJ}\|.
\end{aligned}
\tag{22}
$$

This converts antisymmetric quadratic contractions, including the two-generator part of the complete radial form, to terms linear in the actual generators plus a rank-independent remainder. It does not bound the symmetric sum of their squares or permit the scalar cubic shift to be omitted.

## Bound near the purified witness

The inserted identity has a concrete consequence beyond the scalar Gram test. Use the unit purification $u$ from [the descendant Gram constraint, equation (19)](selected-gram-constraint.md), with reduced density $P_+/128$, and let

$$
K=21\Pi_{44}-11\Pi_{84},
\qquad
R_1=\frac{iZ_{12}}8,
\quad R_2=\frac{iZ_{23}}8,
\quad R_3=\frac{iZ_{13}}8.
\tag{23}
$$

Then $[R_a,R_b]=i\epsilon_{abc}R_c$, $\|R_a\|\leq2$, and each $R_a$ commutes with $K$. Put $a_0=16/9$ and

$$
\widehat G_a=H_a+a_0R_a.
\tag{24}
$$

These are auxiliary combinations of the perpendicular and radial generators, distinct from the total generators $G_I$ in (6). Their exact relations are

$$
\begin{aligned}
[\widehat G_a,\widehat G_b]
&=4i\epsilon_{abc}\widehat G_c
+i(a_0^2-4a_0)\epsilon_{abc}R_c+E_{ab},\\
[\widehat G_a,R_b]&=ia_0\epsilon_{abc}R_c.
\end{aligned}
\tag{25}
$$

For an arbitrary seed $\Phi$, a complex scalar $z$, and error vectors $e_a$, suppose

$$
Y_a:=\widehat G_a\Phi=zKR_au+e_a,
\qquad
\delta=\left(\sum_{a=1}^3\|e_a\|^2\right)^{1/2}.
\tag{26}
$$

There is no identification of $\Phi$ with $u$. Let $n=\|\Phi\|$ and $c_0=\sqrt{231/2}$. The purified trace gives

$$
\|KR_au\|^2=c_0^2,
\qquad
\sum_{\mathrm{cyc}}
\left(
\langle KR_au,R_cKR_bu\rangle
-\langle KR_bu,R_cKR_au\rangle
\right)=-3ic_0^2.
\tag{27}
$$

To prove these constants, use $K^2=10K+231$ on $S_+$ and trace orthogonality of the degree-eight $K$ against words of degree at most six. The normalized trace of $R_a^2$ is $1/2$. Cyclicity then turns each difference of cubic traces into $-i$ times that quadratic trace.

On the other hand, commuting the operators in the same cyclic expression using (25) gives

$$
\begin{aligned}
&\sum_{\mathrm{cyc}}
\left(\langle Y_a,R_cY_b\rangle-\langle Y_b,R_cY_a\rangle\right)\\
&\quad=i(4-2a_0)\sum_c\langle\Phi,R_cY_c\rangle
+i(a_0^2-4a_0)\sum_c\|R_c\Phi\|^2
+\sum_{\mathrm{cyc}}\langle\Phi,R_cE_{ab}\Phi\rangle.
\end{aligned}
\tag{28}
$$

Since $4-2a_0=4/9$, $a_0^2-4a_0=-320/81$, and $\|E_{ab}\|\leq32$, equations (26)--(28) imply

$$
\begin{aligned}
\frac{693}{2}|z|^2
\leq{}&\frac{8c_0}{3}|z|n+\frac{6464}{27}n^2
+8\sqrt3c_0|z|\delta+4\delta^2
+\frac{8\sqrt3}{9}n\delta.
\end{aligned}
\tag{29}
$$

The two error terms from the cyclic left side are bounded by $8\sqrt3c_0|z|\delta+4\delta^2$. The last term in (29) is the error in $\sum\langle\Phi,R_cY_c\rangle$. Thus no large generator is ever applied to $e_a$. Substitution of $|z|=n+\delta$ leaves strictly positive coefficients for $n^2$, $n\delta$, and $\delta^2$ on the left minus the right; the difference increases thereafter. Consequently

$$
\boxed{|z|\leq\|\Phi\|+\delta.}
\tag{30}
$$

To express this in the actual row normalization, choose a complex scalar $\lambda$ and define the coefficient discrepancies

$$
\begin{aligned}
h_I&=\frac1{16}\sum_{\alpha,\beta}(\gamma^I)_{\alpha\beta}
\left(D_{\alpha\beta}\Phi-\lambda KC_\beta C_\alpha u\right),
&& I\in\{12,23,13\},\\
h_0&=-\frac{i}{\sqrt2}\Phi'-\lambda Ku.
\end{aligned}
\tag{31}
$$

The actual two-form rows in the complete radial form give exactly

$$
e_a=-\frac{16\sqrt2r}{9}h_a,
\qquad
z=-\frac{8i\sqrt2r}{9}\lambda.
\tag{32}
$$

Since $\|Ku\|=\sqrt{231}$, (30)--(32) yield the rank-independent pointwise estimate

$$
\boxed{
\|\Phi'\|
\leq\frac{9\sqrt{231}}{8r}\|\Phi\|
+2\sqrt{462}\left(\sum_{I=12,23,13}\|h_I\|^2\right)^{1/2}
+\sqrt2\|h_0\|.
}
\tag{33}
$$

Exact matching to this purified witness therefore implies $r\|\Phi'\|\leq(9\sqrt{231}/8)\|\Phi\|$, even with an arbitrary seed $\Phi$. Small matching errors satisfy the stable version (33). These estimates concern the specified witness and its measured coefficient discrepancy, not all row arrays for which the selected output is small.

## Coercivity boundary

The scalar Gram counterexample assigns abstract vectors and does not impose (15) or the inserted moment identity (20). The explicit estimate (33) shows that these additional constraints do remove arbitrarily large derivative scaling of that particular purified witness. However, no bound of its discrepancies $h_I,h_0$ by the complete selected output has been established. The complete kernel of the algebraic selected map has not been characterized here.

A rank-independent selected-energy or radial-derivative bound would need a quantitative argument combining the actual row formula, the cubic shift in its three-form component, and the algebra above. In particular, the shift by $16r^3\tau_I$ changes a linear commutator term by a scalar of order $r^3|\tau|$; the bounded unshifted defect does not make that new term bounded. No such term is silently absorbed into the constant in (13), (17), or (22).
