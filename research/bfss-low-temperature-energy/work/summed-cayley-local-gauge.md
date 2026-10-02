# Summed Cayley local gauge

For the explicit zero-spectator radial family, one smooth residual-equivariant color unitary bounds the passive mean-color coefficient in every corner direction. The unitary equals the identity on the entire radial family and its color orbit, so the static isometry there is unchanged. Its normal derivatives remove precisely the normal component of the mean connection; the tangential component has an independent uniform bound.

This extends the single-direction repair in [Cayley adaptive gauge](cayley-adaptive-gauge.md) to all directions along this family. It does not give a neighborhood of rank-uniform width, a coefficient bound on the whole radial core, or an expander-spectator statement. The [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), [charged obstruction](adaptive-charged-derivative-obstruction.md), and [connection obstruction](dilation-connection-obstruction.md) fix the conventions.

All twenty-three equations passed the [independent review](summed-cayley-local-gauge-review.md), including a separate check of the equivariant normal-jet extension.

## Statement

Take even \(n\ge6\), arbitrary \(q\ge1\), and the zero spectator tuple. On the full Hermitian corner space \(\mathcal A=(\operatorname{Herm}_n)^9\), let \(a(R)\), \(R\ge2\), be

\[
\begin{aligned}
a_1(R)&=\operatorname{diag}(R,0,-2R,R,1,-1,\ldots,1,-1),\\
a_2(R)&=E_{12}+E_{21},\qquad
a_3(R)=E_{23}+E_{32},\qquad
a_I(R)=0\quad(I\ge4).
\end{aligned}
\tag{1}
\]

Use the actual frame \(V\), compression \(F=V^*(1_9\otimes p\otimes1_q)V\), \(p=1+\sum_I A_I^2\), and

\[
B=F^{1/4},\qquad
C=O_y(B)B,\qquad
O_y(B)=i(B-iy)(B+iy)^{-1},\qquad y=3^{1/4}.
\tag{2}
\]

The input space is \(\mathbb C^8\otimes\mathbb C^n\otimes\mathbb C^q\). With \(\alpha=V^*dV\), set

\[
M_C=(dC)C^{-1}-C\alpha C^{-1},\qquad
K_C=\operatorname{skew}M_C,\qquad
m_C=\frac1{8q}\operatorname{Tr}_{\rm flavor}K_C.
\tag{3}
\]

There exists a smooth map \(u:\Omega\to U(n)\), where \(\Omega=\{A:\sum_I A_I^2>0\}\), satisfying

\[
u(gAg^*)=g\,u(A)g^*,\qquad
u(g\,a(R)g^*)=1_n,
\qquad
\widehat C=(1_8\otimes u\otimes1_q)C,
\tag{4}
\]

such that a numerical constant \(C_*\), independent of \(n,q,R\), obeys

\[
\boxed{
\|m_{\widehat C}(H)\|_{\rm HS}
\le C_*\|H\|_{\rm HS}
\quad
\text{at every }g\,a(R)g^*,\quad R\ge2,\quad H\in\mathcal A.
}
\tag{5}
\]

Here \(\|H\|_{\rm HS}^2=\sum_I\operatorname{Tr}H_I^2\). Consequently the mean-color Gram constant \(b_K\) in [the harmonic generator bound](harmonic-adaptive-generator.md) is uniformly bounded on this family for the complete collection of corner derivatives. Restricting to traceless variations preserves (5). The map \(u\) may depend on \(n\) and \(q\); its value and first jet on the indicated family are constrained by the construction, not chosen independently at each point.

Multiplication by the unitary in (4) preserves \(\widehat C^*\widehat C=C^*C=B^2\) on all of \(\Omega\). The normalized Gaussian vacuum is therefore unchanged. On the family itself \(\widehat C=C\), so every static compression is exactly the original one.

## Orbit geometry

Write \(m_+=m_-=(n-4)/2\). The stabilizer of \(a(R)\) in \(U(n)\), for every \(R>1\), is

\[
H=
U(1)_{\{1,2,3\}}\times U(1)_{\{4\}}
\times U(m_+)_{\rm bulk,+}\times U(m_-)_{\rm bulk,-}.
\tag{6}
\]

The first factor acts by a common scalar on the connected three-color chain. Although colors \(1\) and \(4\) have the same \(a_1\) eigenvalue, \(a_2\) separates them. The \(SU(n)\) stabilizer is the intersection of (6) with determinant one. In particular no choice of a basis within a bulk sign eigenspace is required.

For anti-Hermitian \(X\) orthogonal to the Lie algebra of (6), put \(\delta_X a=([X,a_I])_I\). Then

\[
\boxed{\ \|X\|_{\rm HS}\le\|\delta_Xa\|_{\rm HS}\quad(R\ge2).\ }
\tag{7}
\]

To check (7), all off-diagonal matrix entries outside the \(1,4\) pair and the two bulk stabilizer blocks are controlled by \([X,a_1]\), since the corresponding nonzero eigenvalue differences have absolute value at least one. The \(1,4\) entries occur without other contributions in the \(4,2\) and \(2,4\) entries of \([X,a_2]\). The remaining diagonal part is supported on the first three colors, has sum zero, and satisfies \(\sum_{i=1}^3|X_{ii}|^2\le |X_{11}-X_{22}|^2+|X_{22}-X_{33}|^2\). These two differences appear in \([X,a_2]_{12}\) and \([X,a_3]_{23}\). The matrix entries just used for the \(1,4\) pair and for the diagonal differences are disjoint, proving (7) by summing their squares.

Let \(P_{\rm h}\) be the physical color projection onto \(\{1,3,4\}\), and \(P_{\rm l}=1-P_{\rm h}\). The \(a_1\) gap between these sets is at least \(R-1\), so

\[
\|P_{\rm h}XP_{\rm l}\|_{\rm HS}
\le\frac2R\|\delta_Xa\|_{\rm HS}.
\tag{8}
\]

The radial velocity \(\dot a\) has norm \(\sqrt6\) and is orthogonal to every \(\delta_Xa\): its only nonzero matrix is diagonal and commutes with \(a_1\). Thus the tangent space of the orbit-radial family splits orthogonally into orbit and radial directions.

## Exact spectral splitting

The spectator factor is an identity throughout this section. In the first eight spatial coordinates write \(e_{I,j}\) for a spatial-color basis vector. The only nontrivial two-planes of the frame are

\[
\begin{array}{lll}
u_1=(Re_{1,1}+e_{2,2})/\sqrt{R^2+1},
&
v_1=(e_{1,1}-Re_{2,2})/\sqrt{R^2+1},
\\[2pt]
u_2=(e_{2,1}+e_{3,3})/\sqrt2,
&
v_2=(e_{2,1}-e_{3,3})/\sqrt2,
\\[2pt]
u_3=(-2Re_{1,3}+e_{3,2})/\sqrt{4R^2+1},
&
v_3=(e_{1,3}+2Re_{3,2})/\sqrt{4R^2+1}.
\end{array}
\tag{9}
\]

The normalized orbit columns are \(u_1,u_2,u_3\), together with \(e_{1,4}\) and the signed \(e_{1,j}\) for bulk colors. Write their isometry as \(U\). At \(A_9=0\), the actual frame is

\[
V=\begin{pmatrix}1-UU^*\\-iU^*\end{pmatrix},
\qquad
F=(1-UU^*)P_8(1-UU^*)+UpU^*,
\quad P_8=1_8\otimes p.
\tag{10}
\]

The vectors \(u_1,u_2,u_3\) have respective \(F\)-eigenvalues \(p_1=R^2+2,\ p_2=3,\ p_3=4R^2+2\). The vectors \(v_1,v_2,v_3\) have eigenvalues

\[
f_1=4-\frac2{R^2+1},\qquad
f_2=\frac{5R^2+4}{2},\qquad
f_3=4-\frac2{4R^2+1}.
\tag{11}
\]

The remaining input directions have their scalar color frequencies \(p_j\), where \(p_4=R^2+1\), the bulk value is \(2\), and the other values are already listed.

Let \(\Pi_{\rm H},\Pi_{\rm L}\) be the spectral subspaces obtained by putting \(u_1,u_3,v_2\) and the remaining high-color directions in \(\Pi_{\rm H}\), with the other directions in \(\Pi_{\rm L}\). At \(R\ge2\),

\[
\begin{gathered}
R^2\Pi_{\rm H}\le F\Pi_{\rm H}\le \tfrac92R^2\Pi_{\rm H},
\qquad
2\Pi_{\rm L}\le F\Pi_{\rm L}\le4\Pi_{\rm L},\\
P_{\rm l}^{\rm amb}V\Pi_{\rm H}=0,\qquad
\|P_{\rm h}^{\rm amb}V\Pi_{\rm L}\|\le R^{-1}.
\end{gathered}
\tag{12}
\]

The last assertion has only two contributions: the high-color components of \(v_1\) and \(v_3\), of lengths \((R^2+1)^{-1/2}\) and \((4R^2+1)^{-1/2}\). The input vector \(u_2\) maps to \(-ie_{9,2}\), which is entirely low color. The high input vectors \(u_1,u_3\) map instead to high-color ninth-coordinate vectors. These physical-image statements, not merely the eigenvalue ranges, control the orbit derivative.

## Tangential coefficient

Use \(X_{\rm in}=1_8\otimes X\otimes1_q\), \(X_{\rm amb}=1_9\otimes X\otimes1_q\), and \(T_X=V^*X_{\rm amb}V\). Exact equivariance gives

\[
\alpha(\delta_Xa)=T_X-X_{\rm in},\qquad
dC[\delta_Xa]=[X_{\rm in},C],\qquad
\boxed{M_C(\delta_Xa)=X_{\rm in}-CT_XC^{-1}.}
\tag{13}
\]

A stabilizer component of \(X\) makes the last expression zero. It can therefore be discarded before using (7).

Equations (7), (8), and (12) yield

\[
\|\Pi_{\rm H}T_X\Pi_{\rm L}\|_{\rm HS}
\le\frac{C\sqrt q}{R}\|\delta_Xa\|_{\rm HS},
\qquad
\|T_X\|_{\rm HS}\le3\sqrt q\|X\|_{\rm HS}.
\tag{14}
\]

Indeed the first term splits into \(V_{\rm H}^*X_{\rm hl}P_{\rm l}^{\rm amb}V_{\rm L}\) and \(V_{\rm H}^*X_{\rm hh}P_{\rm h}^{\rm amb}V_{\rm L}\). The first uses (8), and the second uses the leakage bound in (12). Tensoring over nine spatial directions and \(q\) spectator colors costs at most \(3\sqrt q\) in Hilbert–Schmidt norm. The opposite off-diagonal block obeys the same estimate because \(T_X^*=-T_X\).

On either equal-type block \({\rm HH}\) or \({\rm LL}\), conjugation by \(C\) has uniformly bounded Hilbert–Schmidt norm. On the \({\rm HL}\) block it costs at most \(C\sqrt R\), and on the opposite block at most \(C/\sqrt R\). This follows from (12); the Cayley factor is unitary and commutes with \(B\). Hence (13)–(14) prove

\[
\|M_C(\delta_Xa)\|_{\rm HS}
\le C\sqrt q\,\|\delta_Xa\|_{\rm HS},
\qquad
\boxed{\|m_C(\delta_Xa)\|_{\rm HS}
\le C\|\delta_Xa\|_{\rm HS}.}
\tag{15}
\]

The normalized flavor partial trace has Hilbert–Schmidt norm \((8q)^{-1/2}\). This is a bound in the actual corner tangent metric; an unnormalized Lie algebra generator is not substituted for \(\delta_Xa\).

## Radial coefficient

Let \(Z(R)\) be the real orthogonal change of basis using the pairs \((u_1,v_1)\), \((u_3,v_3)\), and fixed vectors elsewhere. Set \(W_R=\dot Z Z^*\). Directly differentiating (10) gives

\[
\alpha(\dot a)=-W_R,\qquad
\|W_R\|_{\rm HS}\le C\sqrt q\,R^{-2},\qquad
\operatorname{Tr}_{\rm flavor}W_R=0.
\tag{16}
\]

For example, when \(\dot u=\vartheta'v\), \(\dot v=-\vartheta'u\), the corresponding connection is \(v\dot v^*+u\dot u^*=-W_R\). The angular speeds in the two planes are bounded by \(1/(R^2+1)\) and \(2/(4R^2+1)\). Each off-diagonal entry has different spatial flavors, proving the last identity.

Write \(c_\nu(R)=O_y(b_\nu(R))b_\nu(R)\), where \(b_\nu^4\) runs through the eigenvalues above, and write \(O_y(b)=e^{i\theta(b)}\). The moving-basis terms cancel exactly in (3):

\[
M_C(\dot a)
=W_R+Z\operatorname{diag}\!\left(\frac{\dot c_\nu}{c_\nu}\right)Z^*,
\qquad
K_C(\dot a)
=W_R+iZ\operatorname{diag}\!\left(\theta'(b_\nu)\dot b_\nu\right)Z^*,
\qquad
\theta'(b)=\frac{2y}{b^2+y^2}.
\tag{17}
\]

For high eigenvalues \(b_\nu\asymp\sqrt R\), \(\dot b_\nu=O(R^{-1/2})\), so their phase derivatives are \(O(R^{-3/2})\). For the two varying bounded eigenvalues \(f_1,f_3\), they are \(O(R^{-3})\). All bulk modes are constant. Only a numerical number of spatial-color directions, each with multiplicity \(q\), varies with \(R\). Thus

\[
\boxed{
\|m_C(\dot a)\|_{\rm HS}\le CR^{-3/2}.
}
\tag{18}
\]

In particular the radial mean is uniformly bounded and integrable at infinity. If the Cayley phase were omitted, the same calculation would give exactly zero radial mean, but the construction here keeps the prescribed matched Cayley factor.

## One equivariant extension

Consider the orbit-radial submanifold

\[
\mathcal M=\{g\,a(R)g^*:g\in U(n),\ R>3/2\}
\cong U(n)/H\times(3/2,\infty).
\tag{19}
\]

The stabilizer (6) is constant. The quantity \(\operatorname{Tr}a_1(R)^2=6R^2+n-4\) recovers \(R\), so the parameterization is injective, and the radial derivative is independent of the orbit tangent. Compactness of \(U(n)/H\), together with this proper radial coordinate on closed subintervals, gives an embedded submanifold. One may restrict the ambient open set by \(\operatorname{Tr}A_1^2>6(3/2)^2+n-4\) to make this family relatively closed.

Equip the full Hermitian ambient space with its Euclidean metric. There is an equivariant tubular neighborhood with orthogonal normal coordinates \(A=x+\nu\), \(x\in\mathcal M\), \(\nu\perp T_x\mathcal M\). Choose its smooth positive radius \(\epsilon(R)\le1\); it may shrink with \(R,n,q\). Concretely, local normal coordinates exist around every point by the inverse function theorem; compactness of the group orbit gives a positive common radius on each compact radial interval, and a smooth positive radial minorant gives a variable-radius tube. Shrinking this radius also keeps the tube inside the gapped set. The bound \(\epsilon\le1\) prevents tube points with \(R\to\infty\) from accumulating at a finite ambient point. Uniqueness of the local normal projection and the invariant metric make the projection equivariant.

The one-form \(m_C\) is smooth and equivariant. This follows from the exact equivariance of \(V,F,C\), followed by the color-equivariant flavor partial trace. Therefore its restriction to the normal bundle is compatible with the stabilizer. Choose a smooth radial function \(\sigma(R)\), zero for \(R\le7/4\) and one for \(R\ge2\), and an invariant smooth normal cutoff \(\chi(x,\nu)=h(\|\nu\|^2/\epsilon(R(x))^2)\), with \(h=1\) near zero and \(h=0\) before its argument reaches one. Define

\[
u(x+\nu)=\exp\!\left[-\sigma(R(x))\chi(x,\nu)m_C|_x(\nu)\right]
\quad\text{inside the tube},\qquad
u=1_n\quad\text{outside it}.
\tag{20}
\]

Because the exponent is anti-Hermitian, this is unitary. The normal cutoff makes extension across the tube boundary smooth, and the radial cutoff makes the map identically one before reaching the endpoint \(R=3/2\). Thus extension by the identity is smooth on the entire gapped domain. Equivariance of the exponent proves (4), including under the nontrivial bulk stabilizer. Its actual first jet at every \(x=g\,a(R)g^*\), \(R\ge2\), is

\[
u(x)=1_n,\qquad
du|_x(H)=-m_C|_x(P_{\rm N}H),
\qquad du|_x(T)=0\quad(T\in T_x\mathcal M).
\tag{21}
\]

These jets come from the single map (20). In particular all scalar-trace variations are normal to \(\mathcal M\), so (21) prescribes their derivatives consistently on the full Hermitian base as well.

The exact transformation law is

\[
m_{\widehat C}=du\,u^*+u\,m_Cu^*.
\tag{22}
\]

At the stated \(R\ge2\) points of \(\mathcal M\), equations (21)–(22) leave

\[
m_{\widehat C}|_x(H)
=m_C|_x(P_{\rm T}H).
\tag{23}
\]

The orbit and radial parts of \(P_{\rm T}H\) are orthogonal. Equations (15), (18), and \(\|\dot a\|=\sqrt6\) therefore prove (5), uniformly in all the stated parameters.

## Scope

The construction controls the complete directional Gram norm of the passive mean on the stated family. It does not force that mean to vanish on orbit directions, and thus does not contradict the equivariant finite-flavor obstruction. Nor does it set the entire passive connection to zero: the curvature obstruction remains relevant on an open region.

The tubular cutoff supplies a genuine smooth global unitary, but its neighborhood width and higher derivatives are not estimated uniformly. The row and column sums of the full coefficient family, the exact vacuum trace, a support cutoff, and the complete physical kinetic form remain separate estimates. This source alone supplies no integrated Gibbs comparison or normal-carrier recovery theorem.

The zero spectator assumption is substantive. In the expander family, the high-frequency \(w\) modes have a physical component in retained color \(2\) of order one. The leakage statement (12) then fails, so the orbit argument (14) cannot be transferred to that family.
