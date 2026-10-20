# Binary asymmetric four-column radiation

Date: 2026-10-20. Batch: 066. Status: the new asymmetric one-fermion row restores rank four on the specified physical four-column family at nearby nonsymmetric resonant configurations. Its smallest observed singular value vanishes linearly at the symmetric point. This is a coefficient-family result; it is not a replacement of the original transported source, an additional captured-current theorem, or coverage of a full matching kernel. The unit [ENTRY](../ENTRY.md) was reread in full. No coefficient calculation is rerun here.

## Resonant family

Keep the designated long root aligned with $e$ and use the actual resonance ellipse

$$
\begin{aligned}
c_1&=-\frac{s}{2}e,\qquad c_3=\frac{s}{2}e,\\
c_2&=xe+z(x)u,\qquad
z(x)=\sqrt2s\sqrt{1-\frac{4x^2}{9s^2}},\\
r_{12}+r_{23}&=3s,\qquad \eta=x/s.
\end{aligned}
\tag{1}
$$

The source energy $r_{12}+r_{23}+s$ and output energy $4s$ remain equal. The positive-Gaussian and radial-spin frames in [the axial jet construction](late-triangle-axial-jet-frame.md) give smooth normalized extensions of the four columns $S_{RC},S_{CL},S_{RE},S_{EL}$ from [four-column radiation](binary-four-column-radiation.md). Keep their complete Cartan factors, physical ordinary type, conjugation sign and companion completion.

The observation uses the accepted unit row $t_{1,A}$ and the new unit row

$$
t_{5,A}=\frac14\sum_{\mu,\nu}(U_A)_{\mu\nu}
F_{13,\mu}^\dagger B_{13,u}^\dagger
(B_{31,z}^\dagger)^2\Omega\otimes c_{A,\nu},
\qquad U_C=J,\quad U_E=L.
\tag{2}
$$

The factor $1/4$ includes the identical-boson factorial. These two rows are orthogonal by their rootwise fermion counts. The two Cartan colors remain orthogonal.

## Complete observed matrix

The [complete canonical calculation](late-triangle-canonical-geometry.md) fixes the symmetric first row as $(-4/3,-4/3)s^{-7/2}$. The [new exact jet](late-triangle-asymmetry-jet.md) proves

$$
\left.\partial_x\langle t_{5,A},b_{3,PT}(x)S_{RA}(x)\rangle\right|_{x=0}
=\frac23s^{-9/2}.
\tag{3}
$$

This is a derivative of the chosen horizontal source extension. It includes the full static denominator and frame derivatives. The geometric contribution to this row vanishes throughout (1): the long root remains aligned, the bosonic neutral trace annihilator kills $B_{13,u}(B_{31,z})^2$ by $u\cdot z=0$, and a neutral fermion pair cannot reach a target containing only one $F_{13}$.

There is an exact stronger zero for the other input column:

$$
\langle t_{5,A},b_{3,PT}(x)S_{AL}(x)\rangle=0.
\tag{4}
$$

Indeed the input $S_{AL}$ contains its original $F_{31}$, absent from (2). Removing all three incoming quanta and creating all four outgoing quanta requires seven external fast legs. The third canonical coefficient has at most five. This exclusion persists along the whole small family (1).

The exact symmetry $\kappa=C\,U(-S_e)W_{13}$ of [principal radiation](binary-principal-radiation-tensor.md#symmetry-reduction) sends $x$ to $-x$. In the compatible horizontal extensions, $S_{RA},S_{AL}$ and $t_{1,A}$ have the same relevant even character, whereas $t_{5,A}$ has the opposite character. Smoothness and (3)–(4) therefore give the full observed matrix

$$
\boxed{
\mathcal O_{15,A}(x)b_{3,PT}(x)
\begin{pmatrix}S_{RA}(x)&S_{AL}(x)\end{pmatrix}
=s^{-7/2}
\begin{pmatrix}
-4/3+O(\eta^2)&-4/3+O(\eta^2)\\
2\eta/3+O(\eta^3)&0
\end{pmatrix}.
}
\tag{5}
$$

The constants are uniform on a fixed small dimensionless family. No unknown geometric scalar remains in (5).

Its determinant and singular values satisfy

$$
\begin{aligned}
\det M_A(x)
&=s^{-7}\left(\frac89\eta+O(\eta^3)\right),\\
\sigma_{\max}(M_A(x))
&=s^{-7/2}\left(\frac{4\sqrt2}{3}+O(\eta^2)\right),\\
\sigma_{\min}(M_A(x))
&=s^{-7/2}\left(\frac{\sqrt2}{3}|\eta|+O(|\eta|^3)\right).
\end{aligned}
\tag{6}
$$

Hence, for some fixed $\eta_0>0$ and $0<|\eta|<\eta_0$, the two color blocks together have rank four on this physical four-column family. In particular, if $J_4(x)$ denotes its isometry,

$$
\boxed{
\|b_{3,PT}(x)J_4(x)a\|
\ge c\,s^{-7/2}|\eta|\,\|a\|,
\qquad a\in\mathbb C^4.
}
\tag{7}
$$

The physical angular embedding and the opposite-orientation companions preserve the normalized entries as in the original four-column construction. The odd shape profile on the source side is compatible with the opposite character of (2): the odd coefficient in (5) sends it into an even target profile. This does not assign a forbidden nonzero physical value on the symmetric fixed stratum.

## Scope of the original source

At $x=0$, the complete four previously tested rows still have rank two and the kernel computed in the canonical-geometry note. Equation (7) uses the additional row (2) away from that point; it does not contradict that result.

For the unchanged transported source, differentiating the coefficient also differentiates its internal direction. The [axial jet construction](late-triangle-axial-jet-frame.md) identifies the normalized symmetric-short companion $S_{QA}$ and the exact existing coupling

$$
\langle t_{5,A},b_{3,PT}(0)S_{QA}\rangle=2s^{-7/2}.
\tag{8}
$$

Thus a source-direction derivative $\alpha_A S_{QA}$ adds $2\alpha_A s^{-7/2}$ to (3). That correction must be evaluated using the actual transport and Jacobi flow before claiming a derivative for the original source. Likewise a passage estimate must retain the full switched phase and control the smaller remaining error after including this jet. The fixed-family rank statement (7) alone does not perform either step.

The tested input family remains finite dimensional. A kernel of an unrelated outgoing observation or an arbitrary Hermitian matching coordinate has not been shown to belong to it. No full-radiation or full-matching injectivity conclusion follows from (7).
