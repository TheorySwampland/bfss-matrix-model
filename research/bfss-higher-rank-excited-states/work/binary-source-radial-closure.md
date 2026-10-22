# Binary source radial closure

Date: 2026-10-22. Batch: 077. Status: the actual degree-five/degree-seven cancellation has an exact differential intertwiner for the normal kinetic operator. The genuine triangle scalar potential breaks that cancellation with a strictly positive radial derivative. This gives an explicit forced reconstruction of the two selected angular coefficients. A new finite calculation identifies the first unobserved tangential Hermite row of the original Gaussian profile, including its exact norm. These results do not close the full physical forcing or prove exhaustive point coupling.

The unit [ENTRY](../ENTRY.md) was read in full. The source and its exact angular pieces are those of [fixed-type crossing packet](fixed-type-crossing-packet.md). The source-kernel equation is the one derived in [source adjoint reduction](binary-source-adjoint-reduction.md). All statements concern the original \((\Lambda,C)=((6,6,6,0),-1)\) family. No old coefficient certificate was rerun.

## Selected radial coefficient

Use the actual pulled-back field and the original tangential Gaussian/odd-Hermite average, including the fixed normal cutoff, as in the adjoint reduction. Its two angular contractions are \(a_5(s)\) and \(a_7(s)\), with \(s=|q|>0\). The subscripts refer to the actual harmonic degrees of \(T_5,T_7\), not to a truncation of the physical field.

Write

$$
\mathsf T=s\partial_s,\qquad
\mathscr D(a_5,a_7)
 =(\mathsf T-5)a_5+(\mathsf T+13)a_7.
\tag{1}
$$

The exact original Gaussian-family annihilator gives \(\mathscr D a=0\). Set \(b=a_5+a_7\). Then

$$
\boxed{
a_5=\frac{\mathsf T+13}{18}\,b,\qquad
a_7=\frac{5-\mathsf T}{18}\,b.
}
\tag{2}
$$

Thus the annihilator permits an entire radial function \(b\); it does not set either angular component to zero. For compactly supported smooth coefficients with their natural regularity at zero, integration in \(s^7ds\) gives the useful exact graph identity

$$
\boxed{
162\bigl(\|a_5\|^2+\|a_7\|^2\bigr)
=\|\mathsf Tb\|^2+65\|b\|^2.
}
\tag{3}
$$

Indeed the pointwise sum in (2) is
\((|\mathsf Tb|^2+8\operatorname{Re}\langle\mathsf Tb,b\rangle+97|b|^2)/162\), and
\(\operatorname{Re}\langle\mathsf Tb,b\rangle_{L^2(s^7ds)}=-4\|b\|^2\).
The same identity extends to the corresponding Euler graph by closure. On a truncated annulus one can use (2) directly, retaining its boundary data.

## Kinetic intertwiner

The actual compensated normal Casimir eigenvalues are \(55\) and \(91\). The radial Laplacians in dimension eight therefore are

$$
\begin{aligned}
\mathscr L_5
&=\partial_s^2+\frac7s\partial_s-\frac{55}{s^2}
=s^{-2}(\mathsf T-5)(\mathsf T+11),\\
\mathscr L_7
&=\partial_s^2+\frac7s\partial_s-\frac{91}{s^2}
=s^{-2}(\mathsf T-7)(\mathsf T+13).
\end{aligned}
\tag{4}
$$

Using \(\mathsf T s^{-2}=s^{-2}(\mathsf T-2)\), direct multiplication gives

$$
\boxed{
\mathscr D\operatorname{diag}(\mathscr L_5,\mathscr L_7)
=s^{-2}(\mathsf T-7)(\mathsf T+11)\mathscr D.
}
\tag{5}
$$

The free normal kinetic operator consequently preserves the cancellation exactly. Discarding one of the centrifugal terms would destroy this identity and give a false extra observation.

For any scalar radial multiplier \(V(s)\),

$$
\boxed{
\mathscr D(Va)=V\mathscr Da+sV'(s)(a_5+a_7).
}
\tag{6}
$$

Combining (5)--(6), suppose the two actual contractions obey the forced reference equation

$$
\left[
-\frac{h^2}{2}\operatorname{diag}(\mathscr L_5,\mathscr L_7)
+V(s)-e
\right]a=f.
\tag{7}
$$

Here \(f\) must contain every difference between this scalar normal reference and the actual pulled-back physical equation. For a source-annihilated field, the exact consequence is

$$
\boxed{\mathscr Df=sV'(s)b.}
\tag{8}
$$

Thus a second weighted annihilator, or zero right side in (8), would remove the radial cancellation whenever \(V'\ne0\). Equation (8) does not make the physical forcing vanish.

## Actual triangle potential

At a fixed regular shape with short lengths \(a,b>0\), the genuine scalar splitting is

$$
\delta_{a,b}(s)
=\sqrt{a^2+\frac32s^2}
+\sqrt{b^2+\frac32s^2}-a-b,
\qquad
s\delta'_{a,b}(s)
=\frac32s^2\left[
\frac1{\sqrt{a^2+\frac32s^2}}
+\frac1{\sqrt{b^2+\frac32s^2}}
\right]>0.
\tag{9}
$$

The derivative is positive for every \(s>0\). This is the actual occupation potential, not an added observation potential.

For the original central shape \(a=b=a_0\), put

$$
\delta_0(s)=2\sqrt{a_0^2+\frac32s^2}-2a_0,\qquad
v_0(s)=s\delta_0'(s)
=\frac{3s^2}{\sqrt{a_0^2+\frac32s^2}}.
\tag{10}
$$

Its logarithmic derivative satisfies

$$
\frac{\mathsf Tv_0}{v_0}
=2-\frac{(3/2)s^2}{a_0^2+(3/2)s^2},
\qquad 1\le\frac{\mathsf Tv_0}{v_0}\le2.
\tag{11}
$$

With \(V=\delta_0\), equations (2) and (8) give the complete forced reconstruction of this selected radial pair:

$$
\boxed{
b=v_0^{-1}\mathscr Df,\qquad
a_5=\frac{\mathsf T+13}{18}
\bigl(v_0^{-1}\mathscr Df\bigr),\qquad
a_7=\frac{5-\mathsf T}{18}
\bigl(v_0^{-1}\mathscr Df\bigr).
}
\tag{12}
$$

If \(\mathscr Df=0\), both selected coefficients vanish for \(s>0\); the radial \(L^2\) condition leaves no point-supported coefficient at the origin. This proves an actual scalar-potential closure mechanism for the observed angular pair. It does not control components orthogonal to that pair or supply the unproved physical condition \(\mathscr Df=0\).

On a fixed normal support \(s\le s_0\), (3), (10)--(11) imply

$$
\|a_5\|+\|a_7\|
\le C(a_0,s_0)
\left(
\|s^{-2}\mathscr Df\|
+\|s^{-2}\mathsf T\mathscr Df\|
\right).
\tag{13}
$$

This estimate explicitly requires the indicated weighted forcing graph. It is not an unweighted \(L^2\) estimate for \(f\).

On an annulus \(c\rho\le s\le C\rho\), the pointwise formula (12) instead has coefficient cost at most
\(C(a_0,c,C)\rho^{-2}\)
against \(\mathscr Df\) and its Euler derivative. At the original contact scale \(\rho=h^{5/16}\), a forcing coefficient \(h^{2/3}\) is thereby accompanied by

$$
h^{2/3}\rho^{-2}=h^{1/24}.
\tag{14}
$$

This is only the coefficient balance on that annulus. The actual Euler graph of the unobserved field, its behavior near \(s=0\), and its collar terms remain; no absorption or global smallness follows from (14).

## Original tangential Hermite row

The source uses width \(\sigma=h^{2/3}\), an even Gaussian in \(x=R-R_0\), and the first odd Hermite function in \(C\), with \(R_0=\sqrt2a_0\). Before the fixed chart cutoff, let

$$
g_{jk}(R,C)=\varphi_j^\sigma(R-R_0)\varphi_k^\sigma(C),
\qquad g=g_{01}.
\tag{15}
$$

The \(\varphi_j^\sigma\) are normalized Hermite functions at width \(\sigma\). The actual scalar operator contains the tangential part

$$
H_{\rm sh}=\frac12(p_R^2+p_C^2)+FR,\qquad
p_R=-ih\partial_R,\quad p_C=-ih\partial_C,\quad F=2\sqrt2.
\tag{16}
$$

The additional mechanical-axis operator, the density term \(6h^2/R^2\), the variable splitting \(\delta\), internal matrices and full physical complement are not included in \(H_{\rm sh}\); they must remain in the full forcing.

The exact Hermite ladder identities give

$$
\begin{aligned}
\frac{p_R^2+p_C^2}{2}g_{01}
&=\frac{h^2}{4\sigma^2}
\bigl(4g_{01}-\sqrt2\,g_{21}-\sqrt6\,g_{03}\bigr),\\
(FR-FR_0)g_{01}
&=\frac{F\sigma}{\sqrt2}\,g_{11}.
\end{aligned}
\tag{17}
$$

Since \(\sigma=h^{2/3}\), both contributions to the new off-diagonal row have the same scale. With \(E_{\rm sh}=FR_0+h^{2/3}\),

$$
\boxed{
(H_{\rm sh}-E_{\rm sh})g_{01}
=h^{2/3}v_{\rm sh},\qquad
v_{\rm sh}
=2g_{11}-\frac{\sqrt2}{4}g_{21}
-\frac{\sqrt6}{4}g_{03},\qquad
\|v_{\rm sh}\|^2=\frac92.
}
\tag{18}
$$

The three output profiles are orthogonal to \(g_{01}\) and to each other. The resulting finite auxiliary tangential Gram is exactly

$$
\boxed{
\operatorname{Gram}[g_{01},H_{\rm sh}g_{01}]
=
\begin{pmatrix}
1&E_{\rm sh}\\
E_{\rm sh}&E_{\rm sh}^2+\frac92h^{4/3}
\end{pmatrix}.
}
\tag{19}
$$

Thus the normalized additional tangential row is
\((\sqrt2/3)v_{\rm sh}\), and extracting it from this scalar differential action costs \(h^{-2/3}\). This calculation concerns the original tangential factor of the physical construction; it is not the full filtered physical source Gram.

The original fixed chart cutoff and exact common normalization can be restored without changing the source. Write
\(g^{\rm cut}=n_g^{-1}\theta g_{01}\)
with the original \(\theta\). Then the exact identity is

$$
(H_{\rm sh}-E_{\rm sh})g^{\rm cut}
=h^{2/3}n_g^{-1}\theta v_{\rm sh}
+n_g^{-1}[H_{\rm sh},\theta]g_{01}.
\tag{20}
$$

The last term is retained. Its source-side norm is \(O(h^N)\) for every fixed \(N\), since the fixed cutoff transition is separated from the Gaussian center and \(\sigma=h^{2/3}\). The finite Gram of the three cut auxiliary profiles differs from their uncut Gram by the same kind of exponentially small tail. They all use the old common scalar \(n_g\), not independently normalized new preparations.

For an arbitrary pulled-back field \(z\), integration by parts transfers (20) to its exact tangential observation. If
\(\mathcal G_{jk}z=\langle g_{jk},z\rangle_{R,C}\),
the uncut identity is

$$
\mathcal G_{01}H_{\rm sh}z
=E_{\rm sh}\mathcal G_{01}z
+h^{2/3}\left(
2\mathcal G_{11}z
-\frac{\sqrt2}{4}\mathcal G_{21}z
-\frac{\sqrt6}{4}\mathcal G_{03}z
\right).
\tag{21}
$$

Equation (20) supplies its exact cutoff version. The original Gaussian annihilator controls only the stated \(01\) profile after the whole original pullback. It does not set the \(11,21,03\) observations to zero. Equation (21) therefore exhibits actual unobserved forcing that a scalar radial argument must retain.

## Full physical implication

The preceding calculations use exact source factors and genuine scalar terms of the physical contact operator. Applying (12) to a full point eigenvector requires the complete forcing in (7), after its actual tubular filter, endpoint conjugation, fixed tangential average and physical complementary reconstruction. The separate [source potential return](binary-source-potential-return.md) calculation retains those operations; they are not replaced here by a scalar eigenvalue equation.

In particular, the shape-dependent \(\delta(R,C,s)\) cannot be pulled through the fixed Gaussian average as \(\delta_0(s)\) without retaining its difference. Nor can the exact tubular \(\chi(H_\Omega)\) be replaced by \(\chi(\lambda)\) on a restricted full-space eigenvector. Higher occupation, Clifford and threshold components remain in those forcing terms.

The new normal identity (5) shows precisely why free kinetic energy alone does not close the original radial annihilator. The positive multiplier (10) shows precisely how the actual triangle potential can break it. The finite calculation (18)--(21) identifies a concrete, nonzero first tangential return row and its \(h^{2/3}\) scale. No relative bound for all these unobserved rows, no vanishing of the complete physical forcing, and no exhaustive point-kernel coverage is established.
