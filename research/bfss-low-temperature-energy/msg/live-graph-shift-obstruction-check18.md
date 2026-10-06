# Graph shift surviving interaction check

## Result and scope

The leakage translation does not by itself convert the retained graph reference into independent oscillators with the diagonal root-gap frequencies. Actual capped BFSS matrices exhibit both of the interactions left in the proposed reference:

* A four-color path has a slow-dependent fast curl with a negative interference term, even though the leakage and proposed shift vanish and every fast coordinate is transverse to the actual diagonal difference.
* A three-color path has a slow-output fast-fast commutator. Its square is quartic in the fast coordinates and its pairing with slow curvature reduces the fast quadratic term. A separate example with a genuinely nonzero translation shows that this interaction survives the completed leakage square.

These examples rule out an exact unchanged diagonal-oscillator identification after this translation alone. They do not rule out a capped form comparison with a coefficient loss, a scalar allowance, a further squeeze, or a tractable interacting reference. Negative curvature is stated below only in the parameter range where it actually occurs.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [shift task](live-graph-shift-task18.md) were read. The retained coefficient is the one in [the checked graph supercharge construction](live-graph-supercharge18.md#reference-retaining-slow-leakage). The present record checks its multiplication polynomial; the parent branch owns the complete translation, connection, half-Yukawa, and Gauss-domain accounting. No frozen source or status was changed.

## Retained coefficient after translation

Write `P_s,P_f` for the slow and fast color projections, to avoid confusing them with individual matrices below. With `B=D+A` and `C_UV` in the established Hermitian commutator convention,

\[
C_{r,IJ}=P_s(C_{BB,IJ}+C_{YY,IJ})
+P_f(C_{BY,IJ}+C_{BB,IJ}),
\qquad
V_r=\frac N2\sum_{I<J}\|C_{r,IJ}\|_{\rm HS}^2.
\tag{1}
\]

Set

\[
T_DY=C_{DY},\qquad T_AY=P_fC_{AY},\qquad
L=P_fC_{BB},
\]

where `(T_DY)_ij=−i d_ij∧Y_ij`. Assume the proposed shift has its stated sign, so that `T_DY_0=L_parallel`, and put `Z=Y+Y_0`. The two retained output sectors are then exactly

\[
P_fC_r=T_DZ+T_AZ+L_\perp-T_AY_0,
\tag{2}
\]
\[
P_sC_r=P_sC_{BB}
+P_s\bigl(C_{ZZ}-C_{Z,Y_0}+C_{Y_0Y_0}\bigr).
\tag{3}
\]

Here `C_Z,Y0` denotes the polarized mixed commutator, `−i([Z_I,(Y_0)_J]+[(Y_0)_I,Z_J])`. Orthogonality of `L_perp` to the range of `T_D` does not imply orthogonality to `T_AZ`. Equation (3) retains a quadratic fast coefficient and, when the shift is nonzero, additional linear and constant terms.

The physical cap remains the original one in the translated coordinates:

\[
\sum_I(Z_I-(Y_0)_I)^2\le\tau^2 I.
\tag{4}
\]

There is no replacement by `Σ Z_I²≤τ²I`. The examples below evaluate the original cap explicitly.

## Convention

Use unnormalized root matrices

\[
H_{ij}=E_{ij}+E_{ji},\qquad A_{ij}=E_{ij}-E_{ji}.
\]

Both `H_ij` and `iA_ij` are Hermitian of squared Hilbert–Schmidt norm two. Thus the real physical coordinate corresponding to a matrix coefficient `b` is `√2b`. The bosonic BFSS potential is

\[
V_N(X)=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{5}
\]

The prefactor `N` is displayed throughout; it is four or three in the corresponding example. All matrices are traceless.

## Fast curl on a four-color path

Let

\[
D=s\operatorname{diag}(-3/2,-1/2,1/2,3/2),
\qquad R/2<\sqrt2s<R,
\]
\[
B_1=D,\qquad B_2=D+aH_{12},\qquad B_3=0,
\qquad
Y_1=Y_2=0,\qquad Y_3=bH_{24}+cH_{14}.
\tag{6}
\]

All other spatial coordinates vanish. The actual diagonal tuple is `(D,D,0,…,0)`, so adjacent distances are `√2s`, distance-two pairs have distance `2√2s`, and the endpoint pair `14` has distance `3√2s`. The slow graph is exactly `12,23,34`, of degree two. The fast coordinates in (6) are in spatial direction three, hence transverse to every corresponding actual diagonal difference.

Only one slow off-diagonal spatial matrix is nonzero. The slow commutator is `[B_1,B_2]=−saA_12`, which is slow, so

\[
L=P_fC_{BB}=0,\qquad Y_0=0.
\]

Nevertheless,

\[
T_AY\big|_{23}
=-ia(bA_{14}+cA_{24})\ne0.
\tag{7}
\]

Every nonzero commutator in this example belongs to the retained coefficient. In particular, its retained potential equals the full physical potential. Direct multiplication gives

\[
[X_1,X_3]=-2sbA_{24}-3scA_{14},
\]
\[
[X_2,X_3]=(ac-2sb)A_{24}+(ab-3sc)A_{14},
\]
\[
\boxed{
V_r=V_N
=N\left[s^2a^2+(8s^2+a^2)b^2
+(18s^2+a^2)c^2-10asbc\right].
}
\tag{8}
\]

The slow potential is `Ns²a²`; the diagonal fast harmonic potential is `N(8s²b²+18s²c²)`. The exact difference is

\[
V_r-V_{\rm slow}-V_{D,\rm fast}
=N\left[a^2(b^2+c^2)-10asbc\right].
\tag{9}
\]

At `b=c=t/√2`, this becomes `Nt²(a²−5as)`, which is negative for `0<a<5s` and `t≠0`.

The slow vertex cap is satisfied if `a²≤σ²`. Since `Y_3` is a star matrix with two edges, its squared operator norm is `b²+c²`; hence the full Gram cap is satisfied if `b²+c²≤τ²`. One may choose all inequalities strictly with arbitrarily small positive `σ,τ`. The negative sign in (9) therefore survives on nontrivial capped regions. The family respects the fixed axial slice `X_1=D`; no axial off-diagonal perturbation is used.

In the normalized real fast coordinate `z=(√2b,√2c)`, the fast quadratic potential is `Nz^T K(a)z/2`, with

\[
K(a)=\begin{pmatrix}
8s^2+a^2&-5as\\
-5as&18s^2+a^2
\end{pmatrix},
\qquad
\operatorname{spec}K(a)
=13s^2+a^2\pm5s\sqrt{s^2+a^2}.
\tag{10}
\]

The matrix is positive: the first distinguished commutator already supplies `diag(4s²,9s²)` as a lower bound for `K(a)`. Thus this is a surviving slow-dependent oscillator matrix and negative interference relative to the diagonal comparator, not a negative fast Hessian. At a fixed slow coordinate it can be diagonalized; a transformation depending on that coordinate would require its own derivative connection in the complete form.

On the stated cap, the negative contribution can for example be bounded below by `−5Nσsτ²`. This bound is deliberately coarse. Its existence illustrates why the example is not an impossibility theorem for a comparison with an allowance or coefficient loss.

Although `Y_0` vanishes at these configurations, its derivatives in omitted slow directions need not vanish. No full kinetic connection has been discarded in drawing the potential conclusion.

## Slow-output fast square on a three-color path

Now put

\[
D=\operatorname{diag}(-s,0,s),\qquad R/2<s<R,
\]
\[
U=H_{12}+H_{23},\qquad W=i(A_{12}+A_{23}),
\qquad F=iA_{13},\qquad G=H_{13},
\]
\[
B_1=D,\qquad B_2=aU,\qquad B_3=bW,
\qquad Y_1=0,\qquad Y_2=yF,\qquad Y_3=zG.
\tag{11}
\]

The actual diagonal graph remains the path `12,23`, with only `13` fast. Here

\[
[U,W]=-2i(E_{11}-E_{33}),\qquad
[F,G]=2i(E_{11}-E_{33}).
\]

There is no fast-output slow leakage and no fast-output mixed curl: `L=T_AY=0`, so again `Y_0=0`. But the slow output in (1) is

\[
C_{r,23}=2(yz-ab)(E_{11}-E_{33}).
\tag{12}
\]

Consequently

\[
\boxed{
V_r=2Ns^2(a^2+b^2)+4Ns^2(y^2+z^2)
+4N(yz-ab)^2.
}
\tag{13}
\]

The last term is an interacting quartic fast potential, not a sum of independent quadratic oscillators. Its signed slow-curvature contribution is `−8Nab yz`. It cannot be removed merely by observing that the pure fast quartic `4Ny²z²` is nonnegative.

The difference between the full physical potential and this retained potential is precisely

\[
V_N-V_r=2N(az-by)^2.
\tag{14}
\]

In particular, at `a=b=u` and `y=z=v`, that difference vanishes identically. Along this actual full-potential subfamily,

\[
V_r(u,v)-V_r(u,0)
=8N(s^2-u^2)v^2+4Nv^4.
\tag{15}
\]

The retained fast Hessian at `y=z=0`, in the unnormalized amplitudes `(y,z)`, is

\[
8N\begin{pmatrix}s^2&-ab\\-ab&s^2\end{pmatrix}.
\tag{16}
\]

It has a negative direction if `|ab|>s²`; for `a=b=u`, the negative direction is `y=z` when `u²>s²`. This direction also belongs to the full physical potential by (14). The Hessian is not negative definite, and the complete potential remains a sum of nonnegative commutator squares.

The caps are exact:

\[
\max_i s_i^A=2(a^2+b^2),\qquad
\sum_IY_I^2=(y^2+z^2)(E_{11}+E_{33}).
\tag{17}
\]

Thus the instability on the symmetric subfamily requires `σ²≥4u²>4s²`. It does not challenge the regime of a fixed slow cap and a much larger fast gap `r=2s`. Indeed, `|ab|≤σ²/4` on the cap, so the quadratic contribution of (13) is bounded below by `4N(s²−σ²/4)(y²+z²)` in this example.

Even in the stable small-cap regime, the signed correction and quartic interaction remain. Relative to the slow potential plus the diagonal fast harmonic potential,

\[
V_r-V_{\rm slow}-V_{D,\rm fast}
=4Ny^2z^2-8Nab yz.
\tag{18}
\]

This is negative with arbitrarily small positive caps, by choosing `a=b=u`, `y=z=v`, and `0<v²<2u²`. But it has the explicit capped lower bound `−Nσ²τ²`, since `|ab|≤σ²/4` and `|yz|≤τ²/2`. The example therefore distinguishes the failure of an exact uncoupled identification from the possibility of a useful capped comparison.

## Nonzero shift with surviving fast square

To check that the preceding issue is not an artifact of choosing `Y_0=0`, retain the three-color background and use

\[
B_1=D+aH_{12},\qquad B_2=bH_{23},\qquad B_3=0.
\tag{19}
\]

This is an ambient fixed-graph example; unlike (6) and (11), its first matrix is not in the diagonal axial slice. The diagonal tuple and graph are still fixed. The leakage is

\[
L_{12}=-iabA_{13}.
\]

For the upper root `13`, `d_13=(-2s,0,…,0)`. The task's proposed contraction formula gives the actual Hermitian shift

\[
(Y_0)_2=-qH_{13},\qquad q=\frac{ab}{2s},
\qquad (Y_0)_I=0\quad(I\ne2).
\tag{20}
\]

Here the leakage lies entirely in the diagonal-curl range. Set `Z_2=0` and `Z_3=v iA_13`, so that the original fast coordinates are `Y_2=qH_13`, `Y_3=v iA_13`. The fast-color part of the spatial `(I,J)=(1,2)` coefficient cancels exactly. The surviving retained coefficients are

\[
C_{r,12}=isbA_{23},\qquad
C_{r,13}=-2svH_{13},\qquad
C_{r,23}=-2qv(E_{11}-E_{33}).
\tag{21}
\]

Therefore

\[
\boxed{
V_r=Ns^2b^2+4N(s^2+q^2)v^2.
}
\tag{22}
\]

The term `4Nq²v²` is precisely the surviving slow-output `Y²` square. Removing the fast leakage source has not removed that slow-dependent fast coefficient. It is nonnegative in this example; its role is to disprove an exact unchanged-frequency identification, not to produce an instability.

The cap conditions are

\[
\max_i s_i^A=a^2+b^2\le\sigma^2,
\qquad
\sum_IY_I^2=(q^2+v^2)(E_{11}+E_{33})\le\tau^2I.
\tag{23}
\]

Thus the example can be placed strictly inside nonzero caps by choosing small nonzero `a,b,v`. The translated cap is `q²+v²≤τ²` on the selected slice, rather than merely `v²≤τ²`. All signs and the physical factor in (20)–(22) have been checked directly.

## Independent verification and conclusion

A separate algebra reviewer independently checked the four-color curl, the three-color slow-output square, and the active-shift example. Exact symbolic matrix multiplication with SymPy through `uv` confirmed (8), (13), (14), and every retained component in (21), including the physical `N/2` potential normalization. The conclusions use actual Hermitian matrix entries and both root orientations.

Equations (2)–(3) and these examples identify the remaining reference as an interacting, slow-dependent form. On bounded caps, the examples do not show an unbounded scalar deficit; their negative terms can be estimated with explicit cap-dependent allowances. In a large-gap regime, the negative Hessian example is excluded by a small slow-amplitude/gap ratio, but the exact interaction still survives.

No fermion or Gauss generator is replaced in these calculations. The paired half-Yukawa term, translation-induced derivative connection, regulator in transported coordinates, and original physical Gauss constraint remain required in any complete form or heat argument. The fact that one potential slice has `Y_0=0` does not remove ambient derivatives of that shift. A further oscillator comparison would need to control the remaining fast curl and slow-curvature square together with those complete terms. No impossibility of such a comparison, moving-chart theorem, or thermal conclusion is established here.
