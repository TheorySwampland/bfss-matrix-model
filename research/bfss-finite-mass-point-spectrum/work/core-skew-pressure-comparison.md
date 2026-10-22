# Real-skew reduction and an actual-adjoint compression obstruction

Batch 78 continuation: [universal determinant and oscillator pressure](core-universal-fractional-determinant.md) are proved for the positive Stieltjes class. This does not include the ordinary concave cap functions obstructed below, so the actual-adjoint counterexample remains valid.

## Result

The pointwise-in-spinor concave-function comparison fails even for a genuine BFSS adjoint tuple at matrix rank $N=5$. An explicit full-nine tuple of traceless Hermitian matrices $y_i\in M_5(\mathbb C)$, constructed below from the preceding Gaussian-integer example, satisfies

$$
\frac12\operatorname{Tr}\varphi(A_y^2)
-\operatorname{Tr}\varphi(B_{v,y}^*B_{v,y})>264,
\qquad \varphi(s)=\min(s,54039).
\tag{1}
$$

The proof uses exact integer inertia certificates of size at most 64 and an analytic bound on the complementary adjoint block. No numerical eigenvalue bound is a premise. This strengthens [the preceding compression obstruction](core-nine-direction-compression-obstruction.md), which supplied only a general self-adjoint color example.

There is also an exact structural reduction: for each fixed trace function, the universal comparison over arbitrary Hermitian color tuples is equivalent to its universal comparison over actual BFSS adjoint tuples, provided all finite matrix ranks are allowed. This holds both for the pointwise compression and for the original averaged operator $M=L^*L$. Real-skew color tuples already contain arbitrary Hermitian tuples by realification.

Equation (1) does **not** refute the pointwise logarithmic-determinant or logcosh comparison, or any comparison with the averaged $M$. Those inequalities remain open outside the established classes. The new result rules out the proposed rescue of full pointwise concave majorization by real-skew or actual-adjoint structure alone. It is compatible with [the quadratic averaged-pressure stability estimate](core-quadratic-pressure-stability.md).

This is a seventy-second-batch algebra exploration, pending independent review. The exact unit `ENTRY.md` was reread in full; the forum was closed and no partner unit was used. The original increasing-rank positive point-spectrum question remains unresolved.

## Common trace defect

Use the real symmetric Spin(9) matrices and the fixed real unit spinor $v=e_0\in S_+$ from the preceding certificate. For a Hermitian color tuple $D=(D_1,\ldots,D_9)$ on $\mathbb C^n$, write

$$
\begin{gathered}
A_D=\sum_i\gamma_i\otimes D_i,\qquad
\Lambda_D=\sum_iD_i^2,\\
R_vz=\sum_i\gamma_i v\otimes z_i,\qquad
P_v=|v\rangle\langle v|\otimes I_n,\qquad
B_{v,D}=(I-P_v)A_DR_v,\\
(M_D)_{ij}=\delta_{ij}\Lambda_D-D_jD_i.
\end{gathered}
\tag{2}
$$

For either $X_D=B_{v,D}^*B_{v,D}$ or $X_D=M_D$, define

$$
F_\varphi^X(D)
=\frac12\operatorname{Tr}\varphi(A_D^2)
-\operatorname{Tr}\varphi(X_D),
\qquad \varphi(0)=0.
\tag{3}
$$

Write $F_\varphi^B$ for the compression choice. The defect is additive under orthogonal direct sums of color tuples and invariant under simultaneous color-unitary conjugation. Since all spinor maps in (2) are real, replacing $D_i$ by $-\overline{D_i}=-D_i^{\mathsf T}$ preserves both squared spectra in (3), including for $X=M$.

The exact first moments agree for every fixed real $v\in S_+$, even in nine spatial directions:

$$
\frac12\operatorname{Tr}A_D^2
=\operatorname{Tr}B_{v,D}^*B_{v,D}
=\operatorname{Tr}M_D
=8\operatorname{Tr}\Lambda_D.
\tag{4}
$$

For the middle equality, $R_vR_v^*=P_v+P_-$, where $P_-$ is the negative-chirality projection. The real skew symmetry of $\gamma_i\gamma_j$ gives $P_vA_D^2P_v=|v\rangle\langle v|\otimes\Lambda_D$. The trace of every Clifford bivector on $S_-$ vanishes, so $\operatorname{Tr}A_D^2(P_v+P_-)=9\operatorname{Tr}\Lambda_D$. Finally, $R_v^*A_DP_vA_DR_v$ has blocks $D_iD_j$ and trace $\operatorname{Tr}\Lambda_D$. Their difference proves the stated compression identity. The identities for $A_D$ and $M_D$ follow directly from (2).

## Realification

Write $D_i=R_i+iS_i$, where $R_i^{\mathsf T}=R_i$ and $S_i^{\mathsf T}=-S_i$. The doubled real color matrices

$$
K_i=\begin{pmatrix}S_i&R_i\\-R_i&S_i\end{pmatrix}
=\operatorname{Real}(-iD_i)
\tag{5}
$$

are skew symmetric. Complexifying their real color space and splitting the two eigenspaces of its complex structure gives a simultaneous unitary equivalence

$$
iK_i\simeq D_i\oplus(-\overline{D_i}).
\tag{6}
$$

Consequently both squared spectra in (3) are doubled, and

$$
F_\varphi^X(iK)=2F_\varphi^X(D).
\tag{7}
$$

Conversely, $iK_i$ is itself a Hermitian tuple. Thus a universal sign assertion over real-skew color tuples is equivalent to the same assertion over unrestricted Hermitian color tuples, with dimension allowed to vary.

In particular, let $\mathscr K=\sum_i\gamma_i\otimes K_i$ and let $\mathscr C_v=(I-P_v)\mathscr K R_v$ be real. Direct realification gives

$$
\begin{aligned}
\det(I+t\mathscr K)&=\det(I+t^2A_D^2),\\
\det(I+t^2\mathscr C_v^{\mathsf T}\mathscr C_v)
&=\det(I+t^2B_{v,D}^*B_{v,D})^2.
\end{aligned}
\tag{8}
$$

The first equality uses $\det\operatorname{Real}(I-itA_D)=|\det(I-itA_D)|^2$. Therefore the Pfaffian determinant conjecture stated in the preceding note is precisely as strong as the general Hermitian pointwise determinant conjecture. Eigenvalue pairing does not remove the underlying question. In the preceding majorization counterexample, realification moves the failure from the first paired comparison to a higher partial sum.

## Adjoint amplification

For any positive integer $m$, define actual traceless Hermitian matrices of size $n+m$ by

$$
y_i^{(m)}=\operatorname{diag}(D_i,0_m)
-\frac{\operatorname{tr}D_i}{n+m}I_{n+m}.
\tag{9}
$$

The scalar subtraction does not affect the adjoint action. The complexified traceless color space has an orthogonal invariant decomposition into the traceless $n\times n$ block, a zero-action space of dimension $m^2$, and the two off-diagonal block spaces. On an $n\times m$ off-diagonal block, $\operatorname{ad}_{y_i^{(m)}}$ acts by $Z\mapsto D_iZ$, giving $m$ copies of $D_i$. On the opposite block, it acts by $W\mapsto-WD_i$, giving $m$ copies of $-D_i^{\mathsf T}$. Hence

$$
\operatorname{ad}_{y^{(m)}}
\simeq\operatorname{ad}_D\big|_{M_n^0}
\oplus0_{m^2}\oplus D^{\oplus m}
\oplus(-\overline D)^{\oplus m}.
\tag{10}
$$

Here $M_n^0$ denotes all traceless complex $n\times n$ matrices, equipped with the Hilbert–Schmidt inner product. Applying (3) gives the exact amplification formula

$$
\boxed{\quad
F_\varphi^X(\operatorname{ad}_{y^{(m)}})
=F_\varphi^X(\operatorname{ad}_D|_{M_n^0})
+2mF_\varphi^X(D).
\quad}
\tag{11}
$$

The complement is fixed as $m$ varies. If $F_\varphi^X(D)>0$, a sufficiently large finite $m$ therefore produces an actual-adjoint failure. Conversely, an inequality valid for all Hermitian tuples applies to every actual adjoint tuple. For each fixed $\varphi$ and, in the compression case, each fixed real spinor $v$, the universal inequalities are equivalent. This includes $\varphi(s)=\log(1+us)$ and $\varphi(s)=\log\cosh(c\sqrt s)$ at each prescribed nonnegative parameter.

The equivalence concerns unrestricted tuples and all finite ranks. It does not assert equivalence under a separately imposed color cap, energy localization, or other physical condition. Nor does it identify the two choices of $X$: the pointwise and averaged comparisons remain different assertions.

## A rank-five construction

Let $D_i^{(0)}\in M_4(\mathbb C)$ be the exact Gaussian-integer tuple in [the preceding certificate](core-nine-direction-compression-obstruction.md#integer-color-tuple). Define

$$
\widetilde D_i=D_i^{(0)}+200\delta_{i9}I_4,
\qquad
y_i=\operatorname{diag}(\widetilde D_i,0)
-\frac{\operatorname{tr}\widetilde D_i}{5}I_5.
\tag{12}
$$

Thus the ninth diagonal data change from $(15,14,15,14)$ to $(215,214,215,214)$; every other entry stays as displayed in the source tuple. The nine-by-nine real coordinate minor used there becomes

$$
-24501520832\ne0.
\tag{13}
$$

The linear map $D\mapsto\operatorname{diag}(D,0)-\operatorname{tr}(D)I_5/5$ is injective: its bottom-right entry first forces $\operatorname{tr}D=0$, and its upper block then forces $D=0$. The actual tuple (12) therefore has spatial rank nine.

Write $\widetilde H_A=A_{\widetilde D}^2$ and $\widetilde H_B=B_{v,\widetilde D}^*B_{v,\widetilde D}$. The shifted exact certificate gives

| Hermitian matrix | Positive eigenvalue | Negative eigenvalue | Zero eigenvalue |
| --- | ---: | ---: | ---: |
| $54389I_{64}-\widetilde H_A$ | 64 | 0 | 0 |
| $54039I_{64}-\widetilde H_A$ | 63 | 1 | 0 |
| $\widetilde H_B-54346I_{36}$ | 1 | 35 | 0 |

Therefore

$$
\lambda_1(\widetilde H_A)<54389,
\quad\lambda_2(\widetilde H_A)<54039,
\quad\lambda_1(\widetilde H_B)>54346.
\tag{14}
$$

For $L=54039$, (4) rewrites the capped defect as

$$
\begin{aligned}
F_{\min(s,L)}^B(\widetilde D)
&=\operatorname{Tr}(\widetilde H_B-L)_+
-\frac12\operatorname{Tr}(\widetilde H_A-L)_+\\
&>(54346-54039)-\frac12(54389-54039)
=132.
\end{aligned}
\tag{15}
$$

Exactly one eigenvalue of $\widetilde H_A$ exceeds $L$; additional eigenvalues of $\widetilde H_B$ above $L$, if any, only improve this lower bound.

The complementary adjoint block has zero capped defect. Indeed the original certificate already proved $\|A_{D^{(0)}}\|^2<8112$. On the full matrix color space,

$$
A_{\operatorname{ad}_{D^{(0)}}}
=\sum_i\gamma_i\otimes(D_i^{(0)}\otimes I_4)
-\sum_i\gamma_i\otimes(I_4\otimes(D_i^{(0)})^{\mathsf T}).
\tag{16}
$$

After a tensor permutation, the two summands have norms $\|A_{D^{(0)}}\|$ and $\|A_{D^{(0)}}^{\mathsf T}\|$, respectively. The second statement uses $\gamma_i^{\mathsf T}=\gamma_i$. Restriction to the traceless color space cannot increase the norm, so

$$
\|A_{\operatorname{ad}_{\widetilde D}|_{M_4^0}}\|^2
=\|A_{\operatorname{ad}_{D^{(0)}}|_{M_4^0}}\|^2
<4\cdot8112=32448<L.
\tag{17}
$$

Because $R_v$ is an isometry and $I-P_v$ is a projection, the same upper bound applies to $\|B_{v,\operatorname{ad}_{\widetilde D}|_{M_4^0}}\|^2$. The capped function equals the identity on both complementary spectra. Equation (4) then gives

$$
F_{\min(s,L)}^B(\operatorname{ad}_{\widetilde D}|_{M_4^0})=0.
\tag{18}
$$

For $N=5$, the color dimensions in (10) are $15+1+4+4=24$. Equations (11), (15), and (18), with $m=1$, prove (1). This is a counterexample in the prescribed actual adjoint class, including its real-skew color representation and its paired fermionic spectrum.

## Exact reproduction

The following code reuses the complete integer-only certificate from the preceding note. Run it from the repository root with `uv run python <file.py>`, or pass the block to `uv run python -`. Each source substitution is checked to occur exactly once. The unshifted norm certificate is an already established input; this calculation certifies the changed tuple and its spatial minor.

```python
from pathlib import Path

path = Path(
    "research/bfss-finite-mass-point-spectrum/work/"
    "core-nine-direction-compression-obstruction.md"
)
source = path.read_text().split("```python\n", 1)[1].split("\n```", 1)[0]
replacements = [
    ("[15, 14, 15, 14]", "[215, 214, 215, 214]"),
    ("shifted(ha_r,8112,-1)", "shifted(ha_r,54389,-1)"),
    ("shifted(ha_r,7785,-1)", "shifted(ha_r,54039,-1)"),
    ("shifted(hb_r,-7964)", "shifted(hb_r,-54346)"),
    ("assert minor[8][8] == -995920832",
     "assert minor[8][8] == -24501520832"),
]
for old, new in replacements:
    assert source.count(old) == 1
    source = source.replace(old, new)
exec(compile(source, str(path) + ":shifted-certificate", "exec"))
```

The output is

```text
(64, 0, '++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++')
(63, 1, '+++++++++++++++++++++++++++++++++++++++++++++++++++++++++-++++++')
(1, 35, '-----------------------------------+')
spatial minor determinant: -24501520832
```

All Hermitian Bareiss divisions are exact, with nonzero pivots. The second sign string has 57 plus signs, one minus sign, and six plus signs. Floating-point exploration selected the scalar shift and separated the thresholds; it supplies no premise of the displayed bounds. No all-time determinant or logcosh sign is inferred from that exploration.

## Remaining question

A coefficientwise Pfaffian comparison or a direct determinant inequality might still prove the pointwise logarithmic-determinant conjecture. Such a proof must succeed for unrestricted Hermitian tuples as well, by (5)–(8). Alternatively, the spinor average may supply an inequality unavailable pointwise. The original pressure problem retains that distinction: a failure for the cap function at one spinor does not establish a failure for logcosh after averaging.

The analytic reductions, the shifted exact certificate, and the adjoint block construction are the substantive new results. They identify the precise limit of the proposed real-skew rescue while leaving the successful spatial-rank-eight, commuting-direction, local, and quadratic-stability pressure estimates intact.
