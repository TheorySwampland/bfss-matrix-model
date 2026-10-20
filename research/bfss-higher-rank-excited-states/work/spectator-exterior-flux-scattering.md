# Spectator exterior flux scattering

Date: 2026-10-20. Batch: 068. Status: a new exact smooth-cutoff exterior scattering construction, optical identity, and square-root-logarithmic physical source estimate; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [full thin return](spectator-thin-section-quantum-return.md), [weighted return balance](spectator-return-flux-balance.md), [complete incoming-flux gain](spectator-incoming-flux-gain.md), and the explicit remaining input in the [rest action observation](spectator-rest-action-observation.md). No earlier coefficient or return certificate is rerun.

## Result

The actual complete finite-flight flux map has an exact unitary completion compatible with the smooth retained cutoff. Its exterior Schur map is unitary, and an internal source reaches the exterior with gain \(O(\sqrt L)\), even though its internal inverse has norm \(O(L)\).

For physical incoming and outgoing discarded traces \(y_-,y_+\), the result is

$$
\boxed{
\left\|
\binom{0}{-y_+}
-
\mathsf S\binom{y_-}{0}
\right\|
\le C\sqrt L\,\|g\|,
\qquad
\bigl|\|y_+\|-\|y_-\|\bigr|
\le C\sqrt L\,\|g\|.
}
\tag{1}
$$

Here \(g\) is the actual finite-flight source. On the minimal domain it is bounded by the localized physical residual divided by \(h\), with every nontransported collar commutator or additional incoming side interface retained. Thus the exterior source gain is \(\sqrt L/h\), while the internal source gain remains \(L/h\).

The zero in the first output of (1) is an exact physical consistency condition. It is not an absent rest input assumption. For zero source, the physical discarded scattering preserves flux on data satisfying this condition. Local internal escape therefore does not itself yield dissipative exterior scattering or a global spectral gap.

## Actual section and completion

Work at a fixed real spectral parameter with the actual common section

$$
\Sigma=\{v=0,\ p=0,\ p_v<0\},
\qquad
(s,c_\perp,a,b)\in
\mathbb R^5\oplus\mathbb R^6\oplus\mathbb R^3
\oplus\mathbb R^{30}.
$$

Its trace Hilbert space \(\mathcal H\) contains all forty-four tangential variables, the full Clifford and intertwiner fiber, and the inherited physical-sector trace image. The norm is positive crossing flux, including the \(|p_v|^{1/2}\) normalization. The incoming and outgoing wider patches cover the relevant retained patch and its complete finite-flight preimage. Any uncovered physical interface is an additional external channel.

Let \(U\) be the complete finite-flight transfer in the exact compact first-order model. It is unitary. Proper pullback gives the actual transfer modulo \(O(\theta^N)\), where \(\theta=h/r^2\); finite extra localization scales can be included by replacing \(\theta\) with their largest effective parameter. The arbitrary completion of a compact model away from the covered patches is not a global scattering construction.

Choose commuting self-adjoint smooth cutoffs

$$
E=\cos\Theta,\qquad F=\sin\Theta,\qquad E^2+F^2=I,
\qquad M=EUE.
\tag{2}
$$

The matrix with entries \(EUE,EUF,FUE,FUF\) is not generally unitary: \(E,F\) are not orthogonal projections. Instead use the exact three-port unitary

$$
\boxed{
\widehat U=
\begin{pmatrix}
EUE&EUF&F\\
-F&E&0\\
-FUE&-FUF&E
\end{pmatrix}
=
\begin{pmatrix}M&\widehat N\\ \widehat K&\widehat D\end{pmatrix},
}
\tag{3}
$$

where the internal space is \(\mathcal H\), the exterior space is \(\mathcal H\oplus\mathcal H\), and

$$
\widehat N=(EUF,\ F),\qquad
\widehat K=\binom{-F}{-FUE},\qquad
\widehat D=
\begin{pmatrix}E&0\\-FUF&E\end{pmatrix}.
\tag{4}
$$

This follows by composing two rotations
\(\left(\begin{smallmatrix}E&F\\-F&E\end{smallmatrix}\right)\)
and \(\operatorname{diag}(U,I,I)\), with the evident port ordering. In particular,

$$
\widehat N\widehat N^*=I-MM^*,\qquad
\widehat K^*\widehat K=I-M^*M.
\tag{5}
$$

The first exterior input contains the original independent rest input \(EUF\). The second is an explicit cutoff-completion port. It cannot be silently interpreted as an additional physical scattering channel.

## Schur map and optical identity

Use the accepted retained-return bound

$$
\mathscr R=(I-M)^{-1},\qquad \|\mathscr R\|\le CL.
\tag{6}
$$

Closing only the internal port gives the complete exterior map

$$
\mathsf S=\widehat D+\widehat K\mathscr R\widehat N.
\tag{7}
$$

For exterior input \(y\), put \(x=\mathscr R\widehat Ny\). Then
\(\widehat U(x,y)=(x,\mathsf Sy)\). Unitarity of \(\widehat U\) proves \(\|\mathsf Sy\|=\|y\|\). Applying the same argument to \(\widehat U^*\), using \((I-M^*)^{-1}=\mathscr R^*\), gives the inverse \(\mathsf S^*\). Hence

$$
\mathsf S^*\mathsf S=\mathsf S\mathsf S^*=I.
\tag{8}
$$

There are two exact positive optical identities:

$$
\begin{aligned}
(\mathscr R\widehat N)(\mathscr R\widehat N)^*
&=\mathscr R(I-MM^*)\mathscr R^*
=\mathscr R+\mathscr R^*-I,\\
(\widehat K\mathscr R)^*(\widehat K\mathscr R)
&=\mathscr R^*(I-M^*M)\mathscr R
=\mathscr R+\mathscr R^*-I.
\end{aligned}
\tag{9}
$$

Thus both incoming excitation and outgoing source transfer have the same gain:

$$
\boxed{
\|\mathscr R\widehat N\|
=\|\widehat K\mathscr R\|
\le \sqrt{2\|\mathscr R\|+1}
\le C\sqrt L.
}
\tag{10}
$$

The stronger exact reciprocity relation is

$$
\boxed{
\mathsf S^*\widehat K\mathscr R
=\widehat N^*\mathscr R^*
=(\mathscr R\widehat N)^*.
}
\tag{11}
$$

Indeed, the block orthogonality relation is
\(\widehat D^*\widehat K=-\widehat N^*M\).
Substitute it and (9) into the left side of (11), and use
\(M\mathscr R=\mathscr R-I\).

For general internal and direct exterior sources,

$$
x=Mx+\widehat Ny+f,\qquad
z=\widehat Kx+\widehat Dy+q,
$$

elimination therefore gives

$$
\boxed{
z=\mathsf S\bigl(y+(\mathscr R\widehat N)^*f\bigr)+q.
}
\tag{12}
$$

An internal source is exactly equivalent to the displayed additional exterior input. Estimating \(\mathscr Rf\) first would lose the square-root improvement.

## Physical port identity

Let the localized physical traces satisfy

$$
b_+=Ub_-+g,\qquad
Eb_-=Eb_+=x,\qquad y_\pm=Fb_\pm.
\tag{13}
$$

The equality of the retained traces uses the same stationary coefficient on the common section; no equality is assumed on the wider discarded patches. Since \(E^2+F^2=I\),

$$
b_-=Ex+Fy_-.
$$

Insert physical exterior input \((y_-,0)\) in (3). The first exterior output is

$$
-Fx+Ey_-=-FEb_-+EFb_-=0.
\tag{14}
$$

The second is \(-FUb_-=-y_++Fg\), while the internal source is \(f=Eg\). Let \(\iota_2 a=(0,a)\). Equations (7) and (13)–(14) give the exact identity

$$
\boxed{
\binom{0}{-y_+}
=\mathsf S\binom{y_-}{0}+\mathsf B g,
\qquad
\mathsf B=\widehat K\mathscr R E-\iota_2F.
}
\tag{15}
$$

By (10),

$$
\|\mathsf B\|\le C\sqrt L.
\tag{16}
$$

Equations (8), (15), and the reverse triangle inequality prove (1). A squared version is

$$
\left|\|y_+\|^2-\|y_-\|^2\right|
\le C\sqrt L\,\|y_-\|\,\|g\|
+CL\|g\|^2.
\tag{17}
$$

No rest input norm has been set to zero.

To expose the physical output separately, define

$$
\begin{aligned}
Q&=E-F\mathscr R EUF,\\
T&=FUF+FUE\mathscr R EUF,\\
C&=F+FUE\mathscr R E.
\end{aligned}
\tag{18}
$$

The first column of \(\mathsf S\) is \((Q,-T)^{\mathsf T}\). Therefore

$$
\boxed{
Q^*Q+T^*T=I,\qquad
Qy_-=F\mathscr R E g,\qquad
y_+=Ty_-+Cg,\qquad
\|C\|\le C_0\sqrt L.
}
\tag{19}
$$

The apparent contraction of \(T\) is precisely the flux \(Qy\) in the completion output. On a homogeneous physical stationary trace, \(Qy_-=0\), and

$$
\|Ty_-\|=\|y_-\|.
\tag{20}
$$

This identifies what would be lost by treating smooth cutoff completion as physical absorption.

## Minimal-domain source

The identities are first proved for compact smooth physical vectors in a properly localized flow tube. In the exact first-order normal form

$$
hD_t+A(t),\qquad A(t)=A(t)^*,
$$

Duhamel's formula gives the inhomogeneous transfer \(g\). The finite flight time and flux normalization yield

$$
\|g\|
\le \frac C h
\left(
\|B_{\mathrm{fl}}P_{\min}u\|
+\|[P,B_{\mathrm{fl}}]u\|
\right)
+O(\theta^N)\mathcal G_h(u),
\qquad
\mathcal G_h(u)=\|u\|+h^{-1}\|P_{\min}u\|.
\tag{21}
$$

For a fully transported cutoff on a covered wider tube, the commutator term vanishes in the exact model and becomes an arbitrarily high-order proper microlocal remainder after pullback. For a nontransported cutoff it remains in (21), unless its contribution has instead been resolved into actual incoming and outgoing side-section columns. In particular, an order-one rest input or an alignment-collar input cannot be hidden in an unnamed negligible error.

Every operator used to form the local trace is properly cut off in the full phase space. The core Green identity, finite-flight Duhamel identity, and (21) are graph continuous at fixed \(h\). Approximating \(u\in D(P_{\min})\) by the physical core therefore extends (13) and (15)–(21). No unlocalized boundary trace is assigned to arbitrary minimal-domain vectors, and no global self-adjoint extension of \(P_{\min}\) is chosen.

Combining (1) and (21) gives

$$
\boxed{
\left\|
\binom{0}{-y_+}
-
\mathsf S\binom{y_-}{0}
\right\|
\le
\frac{C\sqrt L}{h}
\left(
\|B_{\mathrm{fl}}P_{\min}u\|
+\|[P,B_{\mathrm{fl}}]u\|
\right)
+O(\theta^N L^2)\mathcal G_h(u).
}
\tag{22}
$$

The same scale controls the difference of the incoming and outgoing flux norms. The internal amplitude estimate remains

$$
\|x\|\le C\sqrt L\,\|y_-\|+CL\|g\|.
\tag{23}
$$

Actual microlocal unitarity and parametrix defects contribute the displayed high-order remainders after the \(O(L)\) inverses. All these statements are uniform on the compact normalized branch where the accepted return estimate holds. An uncovered branch must be added to the exterior data; completing an abstract model does not prove that branch absent.

## Global matching still required

If an actual exterior evolution \(V\) is later constructed between the physical outgoing and incoming rest sections, its matching equation has the form

$$
y_-=Vy_++s,
\qquad
(I-VT)y_-=VCg+s,
\tag{24}
$$

together with the consistency relation in (19). This note does not construct \(V\) or assert that \(I-VT\) is invertible.

The precise weak optical bound is already fixed. If such a \(V\) is contractive and \(a=(I-VT)y\), then

$$
\boxed{
\|Qy\|^2
+\|(I-V^*V)^{1/2}Ty\|^2
=2\operatorname{Re}\langle y,a\rangle-\|a\|^2
\le2\|y\|\,\|a\|.
}
\tag{25}
$$

It follows from (19) by subtracting \(\|VTy\|^2\) from \(\|y\|^2\). A unitary exterior return contributes no second positive term. Moreover \(Qy=0\) for homogeneous physical data. Thus the accepted local internal inverse, even together with exact exterior flux conservation, supplies no positive coercive term for a recurrent physical exterior input.

The new content is the complete optical scattering construction and the \(\sqrt L/h\) source transfer, including the actual consistency port. A global conclusion still requires a proved property of the actual exterior matching operator, or an observation controlling its complete physical rest input. The independent rest column identified in batch 067 remains present.
