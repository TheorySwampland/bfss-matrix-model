# Low rank buffer curvature

An arbitrary rank-\(q\) buffer changes the core curvature in a subspace of defining color dimension at most \(9q\). For a core tuple of operator width \(R\), this yields a coefficient-one pointwise lower bound for the full original quartic potential with scalar debt \(O(NqR^4)\), independent of the buffer amplitude. A comparable estimate holds for the trace-free protected core rows.

Deleting the buffer range once does not remove the curvature obstruction. An explicit commuting rank-five tuple has a rank-one buffer, yet its core compressed to the complement of all buffer ranges remains noncommuting. Thus a pointwise comparison retaining a fixed positive fraction of that compressed intrinsic potential still requires a debt of order \(NR^4\). Neither the positive inequality nor this example is a heat comparison.

The [entry](../ENTRY.md) and [protected core curvature obstruction](protected-core-curvature-obstruction.md) were read in full. The Markdown style skill was applied. The result concerns the buffer-curvature step at selected fluctuation \(Y=0\); the full mixed Yukawa and differential comparison remain separate. These deductions have not undergone independent review.

## Buffer support

Use the core, halo, and buffer projections \(P_0,P_h,Q\) from the protected-core note, with

\[
n=\operatorname{rank}P_0,\qquad q=\operatorname{rank}Q.
\tag{1}
\]

At \(Y=0\), the core couples outside itself only through \(Q\). Write

\[
B_I=P_0X_IP_0,\qquad Z_I=P_0X_IQ,
\qquad \max_I\|B_I-c_I P_0\|_{\rm op}\le R.
\tag{2}
\]

The scalar \(c_I\) may be removed in all following commutators, so write \(B_I\) for the resulting tuple of width \(R\). Define the defining-color subspace and its orthogonal projection by

\[
\mathcal L=\operatorname{span}_{I=1}^9\operatorname{ran}Z_I,
\qquad L=\operatorname{proj}_{\mathcal L},
\qquad \ell=\dim\mathcal L\le\min\{n,9q\}.
\tag{3}
\]

No lower singular-value condition on the stacked \(Z_I\) is assumed. With

\[
F_{IJ}=[B_I,B_J],\qquad
C_{IJ}=Z_IZ_J^*-Z_JZ_I^*,
\]

the actual core block obeys

\[
\boxed{
P_0[X_I,X_J]P_0=F_{IJ}+C_{IJ},
\qquad C_{IJ}=LC_{IJ}L.
}
\tag{4}
\]

The halo commutators and all other blocks of the full commutator are left inside the nonnegative original quartic norm.

## Full core block

The map \(T\mapsto LTL\) is an orthogonal projection in Hilbert–Schmidt norm. Equation (4) therefore gives the exact estimate

\[
\begin{aligned}
\|F_{IJ}+C_{IJ}\|_{\rm HS}^2
&=\|F_{IJ}-LF_{IJ}L\|_{\rm HS}^2
+\|LF_{IJ}L+C_{IJ}\|_{\rm HS}^2\\
&\ge \|F_{IJ}\|_{\rm HS}^2-\|LF_{IJ}L\|_{\rm HS}^2.
\end{aligned}
\tag{5}
\]

Since \(\|F_{IJ}\|_{\rm op}\le2R^2\), the subtracted term is at most \(4\ell R^4\). Let

\[
V_0(B)=\frac N2\sum_{I<J}\|[B_I,B_J]\|_{\rm HS}^2
\]

be the intrinsic core potential with inherited ambient mass \(N\). There are 36 spatial pairs. Taking the core block of each full commutator and then using (5) proves

\[
\boxed{
V_{\rm full}(X)\ge V_0(B)-72N\ell R^4
\ge V_0(B)-648NqR^4.
}
\tag{6}
\]

The coefficient of \(V_0\) is one. The estimate is uniform in every buffer entry, including the buffer diagonal block and arbitrary core–buffer amplitudes. It uses the full core matrix block of the original quartic norm, rather than only its trace-free core projection.

This is a genuine pointwise improvement over a debt depending on the buffer amplitude. For fixed \(R\), the debt is \(O_R(Nq)\). If \(R\) grows with the shell radius, its fourth power remains explicit.

## Trace-free core row

The protected intrinsic Clifford rows carry \(\operatorname{tf}_0(F+C)\), not the full core block in (4). Although \(C\) is supported on \(\mathcal L\), its trace-free part need not be. The same rank dependence survives with a different constant.

Suppose \(0<\ell<n\). In the space of traceless core matrices, let

\[
\mathscr W_L=\{\operatorname{tf}_0 C:C=LCL\}.
\]

For traceless \(F\), the orthogonal projection onto this subspace has squared norm

\[
\boxed{
\|\operatorname{proj}_{\mathscr W_L}F\|_{\rm HS}^2
=\|LFL\|_{\rm HS}^2+
\frac{|\operatorname{Tr}(LF)|^2}{n-\ell}.
}
\tag{7}
\]

To see this, split \(\mathscr W_L\) into the traceless matrices supported on \(L\) and the orthogonal one-dimensional direction \(L-(\ell/n)P_0\). Their projection norms are respectively \(\|LFL\|_{\rm HS}^2-|\operatorname{Tr}(LF)|^2/\ell\) and \(|\operatorname{Tr}(LF)|^2/[\ell(1-\ell/n)]\).

For \(F=F_{IJ}\), tracelessness and the operator bound give

\[
|\operatorname{Tr}(LF_{IJ})|
\le2R^2\min\{\ell,n-\ell\},
\qquad
\|\operatorname{proj}_{\mathscr W_L}F_{IJ}\|_{\rm HS}^2
\le8\ell R^4.
\tag{8}
\]

An arbitrary vector in \(\mathscr W_L\) can cancel at most this projection. Hence the actual protected core-row scalar potential satisfies

\[
\boxed{
\frac N2\sum_{I<J}
\|\operatorname{tf}_0(F_{IJ}+C_{IJ})\|_{\rm HS}^2
\ge V_0(B)-144N\ell R^4.
}
\tag{9}
\]

At \(\ell=0\) the statement is exact. At \(\ell=n\), the trivial bound \(V_0(B)\le72NnR^4\) proves (9) as well. This argument avoids treating \(\operatorname{tf}_0 C\) as an \(L\)-supported matrix.

## One core compression

Put \(P_1=P_0-L\), and let

\[
B_I^{(1)}=P_1B_IP_1,\qquad D_I=P_1B_IL.
\tag{10}
\]

The original buffer has no \(P_1\) incidence, because \(P_1Z_I=0\). The new incident core coupling is \(D_I\), and \(\|D_I\|_{\rm op}\le R\). Direct multiplication gives

\[
\boxed{
P_1[X_I,X_J]P_1
=[B_I^{(1)},B_J^{(1)}]
+C^{\rm new}_{IJ},
\qquad
C^{\rm new}_{IJ}=D_ID_J^*-D_JD_I^*.
}
\tag{11}
\]

Since \(D_I\) has at most \(\ell\) columns,

\[
\|C^{\rm new}_{IJ}\|_1\le2\ell R^2,\qquad
\|C^{\rm new}_{IJ}\|_{\rm op}\le2R^2,\qquad
\|C^{\rm new}_{IJ}\|_{\rm HS}^2\le4\ell R^4.
\tag{12}
\]

Let \(V_1(B^{(1)})\) be the intrinsic compressed potential with the same ambient coefficient \(N/2\). For \(0<\eta<1\), the squared-norm inequality \(\|A+C\|^2\ge(1-\eta)\|A\|^2-(\eta^{-1}-1)\|C\|^2\) proves

\[
\boxed{
V_{\rm full}(X)
\ge(1-\eta)V_1(B^{(1)})
-72N\ell R^4(\eta^{-1}-1).
}
\tag{13}
\]

The same estimate holds for just the trace-free \(P_1\) core rows, because trace-free projection contracts the Hilbert–Schmidt norm and leaves the intrinsic commutator unchanged.

There is also a coefficient-one comparison between the two intrinsic potentials:

\[
\boxed{
V_1(B^{(1)})-144N\ell R^4
\le V_0(B)
\le V_1(B^{(1)})+432N\ell R^4.
}
\tag{14}
\]

For completeness, write a core commutator in its \(P_1,L\) blocks. The upper-left block is \(F^{(1)}+C^{\rm new}\). Its cross term has absolute value at most \(2\|F^{(1)}\|_{\rm op}\|C^{\rm new}\|_1\le8\ell R^4\), and \(\|C^{\rm new}\|_{\rm HS}^2\le4\ell R^4\). The two off-diagonal blocks together contribute at most \(8\ell R^4\), because each has at most \(\ell\) columns or rows and operator norm at most \(2R^2\). The lower-right block contributes at most \(4\ell R^4\). Summing gives a per-pair upper error \(24\ell R^4\); keeping only the upper-left block gives a lower error \(8\ell R^4\). Multiplication by \(36N/2\) proves (14).

All projections in (3) and (10) are pointwise functions of the buffer. No derivative or coordinate-change assertion is implicit in (11)–(14).

## Commuting compression example

The scalar debt in a one-step compressed-potential comparison cannot in general be replaced by a bound independent of \(R\). Work first in five defining colors. Let

\[
\mathsf D=\operatorname{diag}(-2,-1,0,1,2),\qquad
v=\frac1{\sqrt5}(1,1,1,1,1)^{\mathsf T},
\qquad Q=vv^*,\qquad P_0=I-Q.
\tag{15}
\]

For \(t>0\), take the traceless commuting tuple

\[
X_1=t\mathsf D,\qquad
X_2=t(\mathsf D^2-2I),\qquad
X_I=0\quad(I\ge3).
\tag{16}
\]

Both nonzero matrices have operator norm \(2t\). Thus the core compressions have width \(R=2t\), while \(V_{\rm full}(X)=0\).

The two original core–buffer columns are proportional to \(\mathsf Dv\) and \((\mathsf D^2-2I)v\). These are already orthogonal to \(v\) and span a two-dimensional \(\mathcal L\). Its orthogonal complement within the core has the orthonormal basis

\[
e_3=\frac1{\sqrt{10}}(-1,2,0,-2,1)^{\mathsf T},
\qquad
e_4=\frac1{\sqrt{70}}(1,-4,6,-4,1)^{\mathsf T}.
\tag{17}
\]

In this basis, the compressed tuple is

\[
B_1^{(1)}
=t\begin{pmatrix}0&2/\sqrt7\\2/\sqrt7&0\end{pmatrix},
\qquad
B_2^{(1)}
=t\begin{pmatrix}-2/5&0\\0&-10/7\end{pmatrix}.
\tag{18}
\]

Subtracting its scalar part would not change the following commutator. Direct calculation yields

\[
\boxed{
\|[B_1^{(1)},B_2^{(1)}]\|_{\rm HS}^2
=\frac{10368}{8575}t^4,
\qquad
V_1(B^{(1)})
=\frac{5184}{8575}Nt^4
=\frac{324}{8575}NR^4,
\qquad
V_{\rm full}(X)=0.
}
\tag{19}
\]

Here \(q=1\) and \(\ell=2\). Additional zero colors may be included in the core, and arbitrary commuting scalar halo colors may be appended. They leave the active calculation and the buffer rank unchanged; \(N\) in (19) is then the inherited ambient kinetic mass.

Consequently a pointwise lower estimate \(V_{\rm full}\ge cV_1-E\), with fixed \(c>0\), requires \(E\ge(324c/8575)NR^4\) on this family. If \(R=D^\alpha\), an \(O(Nq\log(\mathrm e+D))\) scalar debt cannot suffice uniformly. The example concerns the enlarged ordinary coordinate class and does not assert membership in a nearest-point localization class.

## Operator boundary

The buffer defect occupies only \(O(q)\) defining colors, so (6) and (9) retain the full intrinsic core quartic with rank-controlled scalar loss. Removing those colors changes only \(O(nq)\) matrix coordinates, but the scalar potential debt remains proportional to \(R^4\), and the projection depends on the buffer.

The mixed core–external Yukawa terms have not been bounded here. Nor has a kinetic comparison been established for the buffer-dependent \(P_1\) coordinates. The commuting example rules out a scalar potential comparison with only logarithmic width loss; it does not rule out a full quantum heat comparison in which the retained buffer dynamics, fermionic cancellation, or a valid bracketing argument supplies a different mechanism.
