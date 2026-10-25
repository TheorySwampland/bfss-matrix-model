# Normal Hodge vacuum debt

The physical normal bosonic Hessian and the full fast fermion matrix have matching zero-point energies up to a debt quadratic in the internal curvature and inverse cubic in the intrinsic gap. The comparison uses the actual horizontal normal space. It does not replace its trace by an unconstrained vector trace or omit its longitudinal correction. No bound on the condition number of the color inertia is needed.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. This is a new finite-dimensional deduction without independent review. The physical normalization is the one used in [centered normal curvature](centered-normal-curvature.md) and [single-spinor normal mass](single-spinor-normal-mass.md). Frozen normal coefficients are the scope; moving-coordinate kinetic terms and the full local heat comparison remain separate.

## Finite-dimensional statement

Let \(\mathscr V\) be the complexification of the real offblock color space, with dimension \(\Delta\). For a block-diagonal Hermitian background \(b_I\), put

\[
D_I=i\operatorname{ad}_R(b_I)\big|_{\mathscr V},
\qquad
\operatorname{ad}_R(b_I)w=[b_I,w]_R,
\qquad
1\le I\le9.
\]

Each \(D_I\) is Hermitian. In a real color basis it is purely imaginary, which gives the particle-hole pairing used by the Majorana ground-energy formula below. The matrix estimates themselves hold for arbitrary finite Hermitian \(D_I\).

Define

\[
\begin{aligned}
M&=\sum_I D_I^2\succeq g^2I,
& R&=M^{1/2},\\
Gv&=(D_Iv)_I,
& U&=GR^{-1},\\
Q&=UU^*,
& P&=I-Q,
& \mathscr H&=\ker G^*.
\end{aligned}
\tag{1}
\]

Thus \(U\) is an isometry, \(Q\) is the longitudinal projector, and \(P\) is the physical normal projector. Put

\[
C_{IJ}=[D_I,D_J],
\qquad
\mathcal C=(C_{IJ})_{I,J=1}^9,
\qquad
\mathcal L=\|\mathcal C\|_{\rm HS}^2
=\sum_{I,J}\|C_{IJ}\|_{\rm HS}^2.
\tag{2}
\]

Each color commutator is anti-Hermitian, but the full vector matrix \(\mathcal C\) is Hermitian: its color adjoint and its spatial transpose both reverse the sign.

In these conventions the normalized full bosonic Hessian is

\[
I_9\otimes M-GG^*+2\mathcal C.
\]

Indeed, the square of the linearized commutator contributes \(I_9\otimes M-GG^*+\mathcal C\), and the quadratic term paired with the background commutator supplies the other \(\mathcal C\). Its physical normal restriction is therefore

\[
A_H
=\left.P(I_9\otimes M+2\mathcal C)P\right|_{\mathscr H}.
\tag{3}
\]

Tensor-factor order is understood so that color matrices act identically on each of the nine spatial components. Below write \(\overline R=I_9\otimes R\) and \(\overline M=I_9\otimes M\) for this convention.

Let the full fast fermion matrix and its curvature be

\[
h=\sum_I\Gamma^I\otimes D_I,
\qquad
\mathcal C_F=\sum_{I<J}\Gamma^I\Gamma^J\otimes C_{IJ},
\qquad
h^2=I_{16}\otimes M+\mathcal C_F.
\tag{4}
\]

Assume, for some \(0<\eta<1\),

\[
\boxed{
\|2\mathcal C\|\le\eta g^2,
\qquad
\|\mathcal C_F\|\le\eta g^2.
}
\tag{5}
\]

These conditions keep both relevant frequency squares above \((1-\eta)g^2\). Then

\[
\boxed{
\left|
\frac12\operatorname{Tr}_{\mathscr H}\sqrt{A_H}
-\frac14\operatorname{Tr}|h|
\right|
\le\left[10+(1-\eta)^{-3/2}\right]
\frac{\mathcal L}{g^3}.
}
\tag{6}
\]

The numerical constant is deliberately nonoptimal. At commuting backgrounds, \(\mathcal C=0\), and the two terms agree exactly. Formula (6) is an absolute difference estimate; in particular it bounds the positive vacuum debt needed in a heat upper comparison.

## Square-root trace remainder

If \(A\succeq aI>0\) and \(A+tK\succeq aI\) for \(0\le t\le1\), then

\[
\boxed{
-\frac{\|K\|_{\rm HS}^2}{8a^{3/2}}
\le
\operatorname{Tr}\sqrt{A+K}-\operatorname{Tr}\sqrt A
-\frac12\operatorname{Tr}(A^{-1/2}K)
\le0.
}
\tag{7}
\]

To see this directly, diagonalize \(A+tK\). The second derivative of the trace is

\[
\sum_{j,k}
\frac{f'(\lambda_j)-f'(\lambda_k)}{\lambda_j-\lambda_k}
|K_{jk}|^2,
\qquad f(x)=\sqrt x,
\]

with diagonal coefficient \(f''(\lambda_j)\). Every divided difference lies between \(-1/(4a^{3/2})\) and zero. Taylor's integral remainder proves (7). All constants are independent of the matrix dimension and of its largest eigenvalue.

## Commutator estimate without an upper inertia bound

For any two rectangular matrices \(X,Y\),

\[
\bigl\||X|-|Y|\bigr\|_{\rm HS}
\le\sqrt2\,\|X-Y\|_{\rm HS}.
\tag{8}
\]

One elementary proof embeds \(X\) in the Hermitian matrix

\[
\mathbb X=\begin{pmatrix}0&X^*\\X&0\end{pmatrix}.
\]

For Hermitian matrices, a scalar Lipschitz function with constant one is Lipschitz in Hilbert–Schmidt norm: expand the squared norm in the two spectral bases and use the scalar Lipschitz inequality term by term. Apply this fact to \(f(x)=|x|\) and the two Hermitian embeddings, then discard the nonnegative contribution from the other diagonal block of their absolute values. This gives (8).

Conjugate all the \(D_I\) simultaneously by \(e^{itD_J}\), apply (8) to their column map \(G\), and differentiate at \(t=0\). The result is

\[
\|[R,D_J]\|_{\rm HS}^2
\le2\sum_I\|[D_I,D_J]\|_{\rm HS}^2.
\]

Consequently,

\[
\boxed{
\sum_J\|[R,D_J]\|_{\rm HS}^2\le2\mathcal L.
}
\tag{9}
\]

This step is what removes a possible ratio between the largest and smallest background frequencies.

## Horizontal compression of the reference inertia

Let

\[
B_H=\left.P\overline M P\right|_{\mathscr H},
\qquad
R_H=\left.P\overline R P\right|_{\mathscr H},
\qquad
K=P\overline R U.
\tag{10}
\]

Both \(B_H\) and \(R_H\) have the indicated gap bounds \(B_H\succeq g^2\) and \(R_H\succeq g\). Also

\[
B_H=R_H^2+KK^*.
\]

Since \(PU=0\),

\[
K=P(\overline R U-UR),
\qquad
\overline R U-UR=([R,D_I]R^{-1})_I.
\]

Equation (9) proves

\[
\boxed{\|K\|_{\rm HS}^2\le\frac{2\mathcal L}{g^2}.}
\tag{11}
\]

The longitudinal trace is not simply \(\operatorname{Tr}R\). Its exact excess is

\[
\begin{aligned}
\delta
&:=\operatorname{Tr}(U^*\overline R U)-\operatorname{Tr}R\\
&=\frac12\sum_I
\operatorname{Tr}[D_I,M^{-1}][D_I,R].
\end{aligned}
\tag{12}
\]

The formula follows by expanding the two commutators and cycling the ordinary finite-dimensional trace. In an eigenbasis of \(R\), with eigenvalues \(r_a\), it becomes

\[
\delta
=\frac12\sum_{I,a,b}
|[R,D_I]_{ab}|^2
\frac{r_a+r_b}{r_a^2r_b^2}.
\]

Thus

\[
\boxed{0\le\delta\le\frac{2\mathcal L}{g^3}.}
\tag{13}
\]

In particular \(\operatorname{Tr}R_H=8\operatorname{Tr}R-\delta\). Operator monotonicity and trace concavity of the square root applied to \(B_H=R_H^2+KK^*\) give

\[
\operatorname{Tr}R_H
\le\operatorname{Tr}\sqrt{B_H}
\le\operatorname{Tr}R_H+\frac{\|K\|_{\rm HS}^2}{2g}.
\]

Combining this with (11)–(13) yields

\[
\boxed{
\left|\operatorname{Tr}_{\mathscr H}\sqrt{B_H}
-8\operatorname{Tr}R\right|
\le\frac{2\mathcal L}{g^3}.
}
\tag{14}
\]

No longitudinal bosonic modes have been included in the trace on the left.

## Projected first derivative

The full spatial trace satisfies

\[
\operatorname{Tr}(\overline R^{-1}\mathcal C)=0,
\tag{15}
\]

because \(C_{II}=0\). The actual horizontal first derivative is instead

\[
\ell_H
=\operatorname{Tr}_{\mathscr H}
B_H^{-1/2}P\mathcal CP.
\tag{16}
\]

It need not vanish. The following estimate retains its longitudinal and compression corrections:

\[
\boxed{|\ell_H|\le\frac{16\mathcal L}{g^3}.}
\tag{17}
\]

First compare its inverse square root with the compressed inverse of \(\overline R\). Applying (8) to the rectangular rows \([R_H\ K]\) and \([R_H\ 0]\), and then taking inverses, gives

\[
\|B_H^{-1/2}-R_H^{-1}\|_{\rm HS}
\le\frac{\sqrt2}{g^2}\|K\|_{\rm HS}.
\]

The exact block inverse relation gives

\[
R_H^{-1}-P\overline R^{-1}P
=R_H^{-1}P\overline R Q\overline R^{-1}P,
\]

and therefore

\[
\boxed{
\|B_H^{-1/2}-P\overline R^{-1}P\|_{\rm HS}
\le\frac{1+\sqrt2}{g^2}\|K\|_{\rm HS}.
}
\tag{18}
\]

In view of (11), substituting the second operator in (18) into (16) changes its trace by at most \((2+\sqrt2)\mathcal L/g^3\).

For the remaining trace, (15) implies the exact identity

\[
\operatorname{Tr}P\overline R^{-1}P\mathcal C
=-Z-\operatorname{Tr}P\overline R^{-1}Q\mathcal C,
\qquad
Z=\operatorname{Tr}U^*\overline R^{-1}\mathcal CU.
\tag{19}
\]

The extra off-diagonal term in (19) cannot be omitted. The block inverse relation also gives

\[
\|P\overline R^{-1}Q\|_{\rm HS}
\le g^{-2}\|K\|_{\rm HS},
\]

so that term has absolute value at most \(\sqrt2\mathcal L/g^3\).

It remains to control \(Z\). Writing out its spatial indices and antisymmetrizing in \(I,J\) gives

\[
\boxed{
\begin{aligned}
Z={}&-\frac12\sum_{I,J}
\operatorname{Tr}(R^{-2}C_{IJ}R^{-1}C_{IJ})\\
&+\sum_{I,J}
\operatorname{Tr}[D_J,R^{-2}]D_I R^{-1}C_{IJ}.
\end{aligned}
}
\tag{20}
\]

The noncommuting order of the first line is part of the identity. In general it cannot be written as \(-\tfrac12\operatorname{Tr}R^{-3}C_{IJ}^2\).

The first line has absolute value at most \(\mathcal L/(2g^3)\). For the second line, use

\[
[D_J,R^{-2}]
=-R^{-1}[D_J,R]R^{-2}
-R^{-2}[D_J,R]R^{-1}
\]

and \(\|D_I R^{-1}\|\le1\). It follows that

\[
\|[D_J,R^{-2}]D_I R^{-1}\|_{\rm HS}
\le\frac{2}{g^3}\|[R,D_J]\|_{\rm HS}.
\]

Cauchy–Schwarz in the nine spatial indices and (9) now give

\[
|Z|\le\left(\frac12+6\sqrt2\right)\frac{\mathcal L}{g^3}.
\tag{21}
\]

Equations (18)–(21) yield the slightly sharper coefficient \(5/2+8\sqrt2<14\); (17) uses a convenient rounded constant.

As a check on the nature of this term, if \(R=rI\), then \(K=0\), the compression and off-diagonal errors vanish, and (20) gives

\[
\boxed{\ell_H=-\frac{\mathcal L}{2r^3}.}
\tag{22}
\]

Thus the horizontal first derivative is not zero even in this simple case. Its dependence on the original matrices is already quadratic in their curvature.

## Bosonic trace

Apply (7) to \(B_H\) with perturbation \(2P\mathcal CP\), using (5). Its linear term is exactly \(\ell_H\). Together with (14) and (17), this proves

\[
\boxed{
\left|\operatorname{Tr}_{\mathscr H}\sqrt{A_H}
-8\operatorname{Tr}R\right|
\le\left[18+\frac1{2(1-\eta)^{3/2}}\right]
\frac{\mathcal L}{g^3}.
}
\tag{23}
\]

The Hilbert–Schmidt norm of the compressed perturbation is at most \(2\sqrt{\mathcal L}\). This accounts for the coefficient in its second-order remainder.

## Fermionic trace and physical zero point

The Clifford bivectors are orthogonal under the spin trace. Consequently,

\[
\operatorname{Tr}_{\rm spin}\mathcal C_F=0,
\qquad
\|\mathcal C_F\|_{\rm HS}^2
=16\sum_{I<J}\|C_{IJ}\|_{\rm HS}^2
=8\mathcal L.
\tag{24}
\]

The first derivative of the fermionic square-root trace at \(I_{16}\otimes M\) therefore vanishes exactly. Equation (7) gives

\[
\boxed{
0\le16\operatorname{Tr}R-\operatorname{Tr}|h|
\le\frac{\mathcal L}{(1-\eta)^{3/2}g^3}.
}
\tag{25}
\]

The real physical normal space has dimension \(8\Delta\), so the bosonic ground energy is \(\tfrac12\operatorname{Tr}_{\mathscr H}\sqrt{A_H}\). There are \(16\Delta\) real fast Majoranas. Their purely imaginary Hermitian one-particle matrix has paired eigenvalues, and their ground energy is \(-\tfrac14\operatorname{Tr}|h|\). Combining (23) and (25) proves (6), with room in the displayed numerical constant.

## Rank and scope

For the BFSS adjoint action on a block pair, \(C_{IJ}\) is the left-minus-right action of the internal commutators, up to a common sign. Tracelessness of those commutators gives

\[
\mathcal L
=4\sum_{p<q}\sum_{I<J}
\left[
 n_q\|[B_I^p,B_J^p]_R\|_{\rm HS}^2
+n_p\|[B_I^q,B_J^q]_R\|_{\rm HS}^2
\right].
\tag{26}
\]

The factor includes the realification of each complex pair space and the two ordered spatial indices. In particular, with local rank \(n=\sum_p n_p\) and ambient internal potential \(V_B=(N/2)\sum_{p,I<J}\|[B_I^p,B_J^p]_R\|_{\rm HS}^2\),

\[
\mathcal L\le\frac{8n}{N}V_B.
\tag{27}
\]

The finite-dimensional estimate therefore has the same \(n/(Ng^3)\) internal-potential scale as the earlier centered-curvature form bound, while matching the complete physical bosonic and fermionic zero points directly.

The hypotheses include the explicit curvature stability (5), not merely a small Hilbert–Schmidt norm relative to dimension. A uniformly small internal-block operator norm relative to a separating scalar gap supplies one sufficient regime, but the proof itself uses only (1) and (5). It makes no claim about the Gibbs prevalence of that regime.

Finally, (6) is a statement about frozen normal frequency matrices. It does not justify replacing the actual local kinetic metric by a flat product, suppressing the normal connection, or tracing charged and slow sectors independently. Those operations still require the physical local operator comparison. No ghost heat trace or unphysical extra mode has been used to establish (6).
