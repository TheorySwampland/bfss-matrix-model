# SU(3) completed pole column

Date: 2026-10-23. Batch: 094. At an actual core Dirichlet level, the completed low boundary Schur inverse has a polynomial bound on its entire core-residue input range, including the output in the complementary low directions. This bound survives the full high-frequency return at the active height. After eliminating the low residue complement, the remaining residue-range Schur inverse is at most \(16\zeta L/\lambda\). The uncontrolled inverse is therefore localized more precisely to the low residue complement; no full smallest-singular-value bound follows.

The research [entry](../ENTRY.md) was read fully, together with the newest current section of [status](../STATUS.md). Inputs are the actual [matched conormal response](su3-matched-conormal-response.md), the [exponential boundary return](su3-exponential-boundary-return.md), and the actual conormal tail and residue normalization in [low boundary core pole](su3-low-boundary-core-pole.md). The companion [low pole column](su3-low-pole-column.md) proves the direct low-block result using its exact interface realization. Here the inverse is that of the completed physical matching problem, after the high return is included. The fixed physical trace constant is not numerically evaluated. These new deductions await independent review.

## Actual completed low operator

Keep the full physical SU(3) Hamiltonian \(H\ge0\), its form space \(\mathcal V=D((H+1)^{1/2})\), the unit ball \(\Omega\), and \(\Sigma=S^{71}\). The complete physical matching map is

\[
\mathcal M(z)=\Lambda_\Omega(z)+\Lambda_{\rm ext}(z),
\qquad
\mathsf M(z)=A_\Sigma^{-1/2}\mathcal M(z)A_\Sigma^{-1/2},
\quad A_\Sigma=(1-\Delta_\Sigma)^{1/2}.
\tag{1}
\]

Both conormals point out of their own domains and carry the factor \(1/2\). The exterior is the whole physical exterior. The normalized map \(\mathsf M\) acts on boundary \(L^2\); it is the original matching map between the fixed \(H^{1/2}\) and \(H^{-1/2}\) spaces.

Let \(P=P_L\) select spherical degrees below the integer \(L\), and put \(Q=1-P\). Take

\[
p=1+M,\qquad z=\lambda+i\zeta,\qquad
620\le\lambda\le M,\quad 0<\zeta\le1,
\qquad
L\ge A\sqrt p+1024\log\!\left(\frac{C_1p}{\zeta}\right).
\tag{2}
\]

Here \(\lambda\) is an actual unit-ball physical Dirichlet level. The fixed constants \(A,C_1\) are those of the accepted high-frequency elimination, enlarged below. In particular \(A\ge256\), and the actual high block \(T_Q=Q\mathsf M Q\) is invertible. The remaining physical low operator is

\[
\boxed{
S_L(z)=P\mathsf M(z)P
-P\mathsf M(z)Q\,T_Q(z)^{-1}\,Q\mathsf M(z)P.
}
\tag{3}
\]

Every block in (3) includes the actual exterior reinjection. The second term is the complete high-mediated return, not a replacement local model. The finite-dimensional inverse \(S_L(z)^{-1}\) exists at nonreal \(z\). For example, if \(x\ne0\) is a low vector and \(y=-T_Q^{-1}Q\mathsf M Px\), the exact optical identity gives

\[
-\operatorname{Im}\langle x,S_L(z)x\rangle
=\zeta\left\|\mathcal P_D(z)A_\Sigma^{-1/2}(x+y)\right\|^2>0.
\tag{4}
\]

No quantitative lower bound on (4) over all low vectors is assumed.

## Complete physical source and its tail

Let \(\mathcal E_\lambda=\ker(H_{\Omega,D}-\lambda)\), let \(I_\lambda:\mathcal E_\lambda\to\mathcal V\) be zero extension, and let \(B_\lambda a=\partial_na/2\). The accepted identities and estimates are

\[
\begin{aligned}
\|I_\lambda a\|&=\|a\|,
&q_H[I_\lambda a]&=\lambda\|a\|^2,
&\tau I_\lambda a&=0,\\
(H-\lambda)I_\lambda&=\tau^*B_\lambda\quad\text{in }\mathcal V^*,
&\|B_\lambda\|_{L^2}&\le\sqrt{3\lambda/2},
&\|QB_\lambda\|_{L^2}&\le t_L:=2^{12}e^{-L/512}.
\end{aligned}
\tag{5}
\]

The surface source in (5) is a form-dual vector, not a bulk \(L^2\) vector. Write

\[
C_\lambda=PA_\Sigma^{-1/2}B_\lambda:
\mathcal E_\lambda\longrightarrow\mathcal F_L:=PL^2(\Sigma)_{\rm phys}.
\qquad
C_\lambda^*C_\lambda\ge\frac{\lambda}{8L}I.
\tag{6}
\]

The residue range \(\mathscr R_\lambda=\operatorname{Ran}C_\lambda\) therefore retains the whole core eigenspace, including its multiplicity.

Fix \(T\ge1\) so that the accepted compact-collar physical trace estimate reads

\[
\|\tau v\|_{H^{1/2}}
\le T\|v\|_{\mathcal V},
\qquad
\|v\|_{\mathcal V}^2=q_H[v]+\|v\|^2.
\tag{7}
\]

The same constant applies to every physical Clifford and angular component. In particular \(\|\tau^*g\|_{\mathcal V^*}\le T\|g\|_{H^{-1/2}}\). Spectral calculus for the full physical operator gives

\[
\|R_H(z)\|_{\mathcal V^*\to\mathcal V}
=\sup_{t\ge0}\frac{1+t}{|t-z|}
\le\frac{2p}{\zeta},
\qquad R_H(z)=(H-z)^{-1}.
\tag{8}
\]

Every physical point branch and continuous spectral component is retained in (8).

## An exact full-column reconstruction

The complete conormal source has the actual physical response

\[
U_\lambda(z)
=R_H(z)\tau^*B_\lambda
=I_\lambda+(z-\lambda)R_H(z)I_\lambda.
\tag{9}
\]

At \(z=\lambda+i\zeta\), its spectral multiplier is \((t-\lambda)/(t-\lambda-i\zeta)\). Nonnegativity of \(H\), together with (5), proves both contractions

\[
\boxed{
\|U_\lambda(z)a\|\le\|a\|,
\qquad q_H[U_\lambda(z)a]\le\lambda\|a\|^2.
}
\tag{10}
\]

These control the complete bulk field, including all exterior outputs. They use neither a gap in the exterior spectrum nor absence of a physical atom at \(\lambda\).

The source corresponding to \(C_\lambda a\) in the normalized low equation is the actual physical surface source \(\tau^*PB_\lambda a\). Its solution is consequently

\[
\begin{aligned}
u_{L,\lambda}(z)
&=R_H(z)\tau^*PB_\lambda
=U_\lambda(z)-v_{L,\lambda}(z),\\
v_{L,\lambda}(z)
&=R_H(z)\tau^*QB_\lambda,
\qquad
\|v_{L,\lambda}(z)\|_{\mathcal E_\lambda\to\mathcal V}
\le\frac{2Tp}{\zeta}t_L.
\end{aligned}
\tag{11}
\]

There is no approximation in the first line. It is the complete physical reinjection of the actual omitted conormal tail.

Let \(\Gamma=A_\Sigma^{1/2}\tau:\mathcal V\to L^2(\Sigma)_{\rm phys}\). Since the high source is zero, the exact block inverse of (1) gives

\[
\boxed{
S_L(z)^{-1}C_\lambda
=P\Gamma\,[U_\lambda(z)-v_{L,\lambda}(z)].
}
\tag{12}
\]

In particular the inverse in (12) is the completed one in (3), rather than the inverse of the direct low compression. Equations (7), (10) and (11) prove the full-column estimate

\[
\boxed{
\|S_L(z)^{-1}C_\lambda\|
\le T\sqrt p+\frac{2T^2p}{\zeta}t_L.
}
\tag{13}
\]

The output in (13) is the whole low space. It includes the component orthogonal to the residue range.

## Small residue sandwich after the full return

The exact complete-source sandwich from (9) is

\[
N_\lambda(z)
=B_\lambda^*\tau U_\lambda(z)
=(z-\lambda)I+(z-\lambda)^2I_\lambda^*R_H(z)I_\lambda,
\qquad
\|N_\lambda(\lambda+i\zeta)\|\le\zeta.
\tag{14}
\]

Its small size alone would not control the complementary output in (13). To identify its counterpart for the completed low inverse, use (11)--(12) without deleting either tail term:

\[
\begin{aligned}
C_\lambda^*S_L(z)^{-1}C_\lambda-N_\lambda(z)
&=-(QB_\lambda)^*\tau U_\lambda(z)
-(PB_\lambda)^*\tau v_{L,\lambda}(z),\\
\left\|C_\lambda^*S_L(z)^{-1}C_\lambda-N_\lambda(z)\right\|
&\le\frac{5T^2p^{3/2}}{\zeta}t_L.
\end{aligned}
\tag{15}
\]

For the second line, (5) gives \(\|PB_\lambda\|_{H^{-1/2}}\le2\sqrt p\), while (10) gives \(\|U_\lambda\|_{\mathcal V}\le\sqrt p\). The first term costs \(T\sqrt p\,t_L\), and the second at most \(4T^2p^{3/2}t_L/\zeta\).

Enlarge the fixed cutoff constant in (2) so that \(C_1\ge2^{10}T\). Its existing logarithmic term then implies

\[
\frac{2T^2p}{\zeta}t_L\le\frac{\zeta}{128p},
\qquad
\frac{5T^2p^{3/2}}{\zeta}t_L\le\frac{\zeta}{32}.
\tag{16}
\]

Thus the same natural energy cutoff, with a changed fixed constant, pays the actual \(1/\zeta\) reinjection cost. Combining (13)--(16) yields

\[
\boxed{
\|S_L(z)^{-1}C_\lambda\|\le2T\sqrt p,
\qquad
\|C_\lambda^*S_L(z)^{-1}C_\lambda\|\le2\zeta.
}
\tag{17}
\]

Both estimates hold also at the reflected energy \(\lambda-i\zeta\).

## An actual residue-range Schur inverse

Let \(\Pi_\lambda\) be the orthogonal projection of \(\mathcal F_L\) onto \(\mathscr R_\lambda\). By (6) and the first inequality in (17),

\[
\boxed{
\|S_L(z)^{-1}\Pi_\lambda\|
\le K_{M,L,\lambda}:=2T\sqrt{\frac{8pL}{\lambda}}.
}
\tag{18}
\]

This controls the whole inverse column of every unit vector in the physical core-residue range. The reflected estimate gives \(\|\Pi_\lambda S_L(z)^{-1}\|\le K_{M,L,\lambda}\) as well.

Put \(\Pi_\lambda^\perp=1-\Pi_\lambda\) within \(\mathcal F_L\). Its compression \(S_{\perp\perp}=\Pi_\lambda^\perp S_L\Pi_\lambda^\perp\) is invertible at nonreal \(z\) by strict dissipation, but its inverse has no bound here. Define the actual second Schur operator

\[
\mathfrak S_\lambda
=\Pi_\lambda S_L\Pi_\lambda
-\Pi_\lambda S_L\Pi_\lambda^\perp
S_{\perp\perp}^{-1}
\Pi_\lambda^\perp S_L\Pi_\lambda.
\tag{19}
\]

All its complementary low and high returns are therefore included. The exact block inverse identity and (6), (17) prove

\[
\boxed{
\mathfrak S_\lambda(z)^{-1}
=\Pi_\lambda S_L(z)^{-1}\Pi_\lambda\big|_{\mathscr R_\lambda},
\qquad
\|\mathfrak S_\lambda(z)^{-1}\|
\le\frac{16L\zeta}{\lambda}.
}
\tag{20}
\]

For the norm bound, write \(C_\lambda=V_\lambda(C_\lambda^*C_\lambda)^{1/2}\), where \(V_\lambda\) is an isometry onto the residue range, and conjugate the second inequality of (17) by \((C_\lambda^*C_\lambda)^{-1/2}\). This is a bound for the inverse of the actual operator (19), not only for a quadratic test of the direct core pole.

There is also a concrete restriction on any remaining small singular vector. For every \(x\in\mathcal F_L\), the row form of (18) gives

\[
\boxed{
\|\Pi_\lambda x\|
\le K_{M,L,\lambda}\|S_L(\lambda+i\zeta)x\|.
}
\tag{21}
\]

The corresponding statement holds for the adjoint. Thus any badly conditioned direction must have a quantitatively small component in the captured core-residue range. Equation (21) supplies no estimate on its complementary component.

## Active height and remaining scope

Take the unchanged active height and the accepted degree cutoff with the enlarged \(C_1\):

\[
\zeta_M=2^{-19500}\sqrt M\,p^{-5},
\qquad
L_M=\left\lceil A\sqrt p+
1024\left(\log C_1+19500\log2+6\log p-\tfrac12\log M\right)
\right\rceil.
\tag{22}
\]

For every actual core level \(\lambda\in[M/2,M]\), the estimates above are evaluated at the actual energy \(z=\lambda+i\zeta_M\). Since \(p/\lambda\le3\) in this range and \(L_M=O(\sqrt M)\), they give

\[
\boxed{
\|S_{L_M}(\lambda+i\zeta_M)^{-1}\Pi_\lambda\|
\le4\sqrt6\,T\sqrt{L_M}=O(M^{1/4}),
\qquad
\|\mathfrak S_\lambda(\lambda+i\zeta_M)^{-1}\|
\le\frac{16L_M\zeta_M}{\lambda}=O(M^{-5}).
}
\tag{23}
\]

The first estimate has no inverse-height loss. The second controls an actual inverse after both complementary eliminations. They hold on the full degenerate core eigenspace and in each compatible ordinary component, without discarding any child spectrum.

These are estimates at the actual Dirichlet levels, with the specified nonzero height. They give neither a uniform estimate between those levels nor a bound for the low residue-complement inverse. The residue range can be a proper subspace of the full low boundary space, and a physical eigenbranch may occupy the remaining directions. A core Dirichlet atom is still an artificial boundary pole, not a physical eigenstate.

The new controlled piece is the entire completed inverse column on that pole range, together with its genuine range Schur inverse and the localization (21) of any unresolved small singular vector. The quantitative exterior return on the complementary directions remains the missing part of the high-energy matching estimate.
