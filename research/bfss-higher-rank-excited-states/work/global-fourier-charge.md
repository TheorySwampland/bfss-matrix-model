# Global Fourier charge

Date: 2026-10-12. Status: exact changes of variables and algebraic deductions for the actual BFSS charge; no positive-point-spectrum theorem. The new deductions have not been independently reviewed.

## Result

A partial Fourier transform gives an exact global first-order BFSS equation with a useful geometric structure. After fixing one real charge, Fourier transformation in all color components of one spatial matrix turns its derivative part into the horizontal Dirac operator of a step-two nilpotent group. The remaining multiplier is a Clifford-valued mass whose square is

\[
\frac12\left(|k|^2+\sum_{1\le i<j\le8}|[x_i,x_j]_{\mathfrak g}|^2\right).
\]

The horizontal fields generate every missing derivative by their commutators. However, their Dirac combination has exact oscillator-spin kernels in every regular nonzero central representation. It fails the injectivity condition needed to obtain a subelliptic Dirac estimate from this bracket generation. Residual gauge neutrality does not automatically remove these kernels.

A separate exact calculation tests whether all eight complex annihilating charges remedy the problem. Their common principal-symbol kernel has dimension \(2^{8(N^2-1)-8}\) at every nonzero real physical covector. Adding them to the Hamiltonian equation leaves its complex characteristic variety unchanged. At fixed \(E>0\), the local joint solution space is exactly one factor in the usual 256-dimensional charge multiplet, with no additional charge-algebra compatibility condition.

These statements address the actual global differential operator and its local physical symbol. They exclude two proposed analytic shortcuts, rather than supplying a BFSS absence theorem. They do not use another one-ended comparison operator.

## Exact partial Fourier transform

Put \(d=N^2-1\), choose an orthonormal color basis \(t_a\), and use the real bracket

\[
[t_a,t_b]_{\mathfrak g}=f^{abc}t_c,
\qquad [X,Y]_{\mathfrak g}=(XY-YX)/i.
\]

Fix a real unit spinor \(v\) satisfying \(\Gamma^9v=v\). Write

\[
A_i^a=\psi^a(\Gamma^iv)\quad(1\le i\le8),
\qquad B^a=\psi^a(v).
\]

For an orthonormal basis \(w_1,\ldots,w_7\) of

\[
W_7=v^\perp\cap\ker(\Gamma^9-1),
\]

put \(C_A^a=\psi^a(w_A)\). The \(8d+d+7d=16d\) matrices \(A_i^a,B^a,C_A^a\) are an orthonormal Majorana system: their anticommutators are the corresponding Kronecker deltas.

The exact charge from the supplied [charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex) is

\[
Q_v=B\cdot p_9
+\sum_{i=1}^8 A_i\cdot\bigl(p_i-[x_i,x_9]_{\mathfrak g}\bigr)
-\sum_{i<j\le8}\psi(\Gamma^{ij}v)\cdot[x_i,x_j]_{\mathfrak g}.
\tag{1}
\]

Here \(\Gamma^{i9}v=\Gamma^iv\). Also \(\Gamma^{ij}v\in W_7\) for \(i,j\le8\), because it has positive \(\Gamma^9\) chirality and is orthogonal to \(v\).

Fourier transform \(x_9\mapsto k\), with \(p_9\mapsto k\) and \(x_9\mapsto i\partial_k\). Define

\[
\begin{aligned}
D_i^a&=\partial_{x_i^a}
+\sum_{b,c}f^{abc}x_i^b\partial_{k^c},\\
\mu_A^a(x)&=\sum_{i<j\le8}
(w_A^T\Gamma^{ij}v)[x_i,x_j]_{\mathfrak g}^a.
\end{aligned}
\tag{2}
\]

The transformed charge is exactly

\[
\boxed{\quad
\widehat Q_v=\mathscr D+\mathscr M,
\qquad
\mathscr D=-i\sum_{i,a}A_i^aD_i^a,
\qquad
\mathscr M=B\cdot k-\sum_A C_A\cdot\mu_A(x).
\quad}
\tag{3}
\]

This is a unitary rewriting on the full Cartesian core, with the correspondingly transformed Gauss constraint. Fourier transformation commutes with simultaneous color rotations, so it also gives a unitary rewriting of the physical charge. No oscillator truncation, asymptotic expansion, or removal of a cluster face occurs.

The multiplier square is scalar:

\[
\mathscr M^2
=\frac12\left(|k|^2+\sum_A|\mu_A(x)|^2\right)\mathbf1
=\frac12\left(|k|^2+
\sum_{i<j\le8}|[x_i,x_j]_{\mathfrak g}|^2\right)\mathbf1.
\tag{4}
\]

For the second equality, square the commutator multiplier in (1). Its scalar part is the sum of squared commutators. Its possible Clifford four-form part vanishes by the Jacobi identity and invariance of the color inner product, exactly as in the supplied massless square calculation. Since \(w_A\) is an orthonormal basis of all spinor directions occurring in that multiplier, its other scalar expression is \(\sum_A|\mu_A|^2/2\). In particular, \(\mu=0\) for finite Hermitian matrices if and only if all eight matrices commute.

## Nilpotent derivative structure

The vector fields satisfy

\[
[D_i^a,D_j^b]
=-2\delta_{ij}\sum_c f^{abc}\partial_{k^c},
\qquad
[D_i^a,\partial_{k^c}]=0.
\tag{5}
\]

Because \(\mathfrak{su}(N)\) is perfect, these brackets span every central derivative. The fields are the left-invariant horizontal fields of the group

\[
(x,k)(y,\ell)=
\left(x+y,\ k+\ell-\sum_{i=1}^8[x_i,y_i]_{\mathfrak g}\right),
\tag{6}
\]

whose Lie algebra is

\[
\mathfrak n=(\mathbb R^8\otimes\mathfrak{su}(N))
\oplus\mathfrak{su}(N)_{\rm central},
\qquad
[u,v]_{\mathfrak n}=-2\sum_i[u_i,v_i]_{\mathfrak g}.
\]

The dilation is \((x,k)\mapsto(\rho x,\rho^2k)\). Thus \(\mathscr D\) is a homogeneous first-order horizontal Dirac operator. The bracket-generating scalar sum of squares is not its square: there is a Clifford-valued central derivative,

\[
\mathscr D^2
=-\frac12\sum_{i,a}(D_i^a)^2
-\frac12\sum_{i,a,j,b}A_i^aA_j^b[D_i^a,D_j^b].
\tag{7}
\]

The last term is of the same homogeneous order as the sum of squares. Discarding it would discard the cancellation responsible for the kernel below.

For context, the Rockland injectivity condition tests a homogeneous invariant operator in every nontrivial irreducible unitary representation of its nilpotent group. It requires injectivity on smooth vectors. The scalar theorem and the associated maximal estimates are stated in [Helffer's account of the Helffer–Nourrigat theorem](https://www.imo.universite-paris-saclay.fr/~bernard.helffer/Orsay2024-new.pdf), slide 22. The calculation below directly disproves that injectivity test for \(\mathscr D\); no theorem about the full operator \(\mathscr D+\mathscr M\) is inferred from the scalar theorem.

## Exact representation kernel

Take a nonzero regular central covector \(\zeta\in\mathfrak{su}(N)\). The associated skew form on the horizontal space is

\[
\omega_\zeta(u,v)
=-2\sum_i\langle\zeta,[u_i,v_i]_{\mathfrak g}\rangle.
\tag{8}
\]

Its radical has dimension \(8r\), where \(r=N-1\), and its rank is \(8(d-r)\). Choose the zero character on the radical and the irreducible Schrödinger representation for its symplectic quotient. There are

\[
m=4(d-r)
\]

canonical oscillator pairs. In a suitable orthonormal horizontal frame, the represented Dirac operator is a sum of mutually Clifford-anticommuting terms

\[
\mathscr D_\zeta
=\sum_{\ell=1}^m
\left(c_\ell P_\ell+b_\ell d_\ell s_\ell\right),
\qquad
c_\ell^2=d_\ell^2=\frac12,\quad b_\ell\ne0,
\tag{9}
\]

where \(P_\ell=-i\partial_{s_\ell}\). Its square is

\[
\mathscr D_\zeta^2
=\sum_{\ell=1}^m
\left[
\frac12(P_\ell^2+b_\ell^2s_\ell^2)
-ib_\ell c_\ell d_\ell
\right].
\tag{10}
\]

The ground oscillator energy \(|b_\ell|/2\) is canceled by the spin condition

\[
i\,\operatorname{sgn}(b_\ell)c_\ell d_\ell\,s=\frac12s.
\tag{11}
\]

These \(m\) commuting conditions are independent. Consequently the tensor Gaussian, with any spinor satisfying (11), is a nonzero Schwartz vector in \(\ker\mathscr D_\zeta\). In the original full fermion module, that spinor space has dimension

\[
2^{8d-m}=2^{4d+4r}.
\tag{12}
\]

The large multiplicity includes the seven spinor directions and the \(v\) direction absent from the horizontal kinetic symbol. It is not the dimension of the physical full-BFSS fast vacuum.

There is also a residual-torus-neutral version of this kernel, so the Gauss condition does not simply delete the phenomenon. In the central Fourier model, choose an oriented root plane on which \(\operatorname{ad}\zeta\) is the matrix

\[
\begin{pmatrix}0&-\omega\\\omega&0\end{pmatrix},
\qquad \omega>0.
\]

For each of the eight spatial indices the corresponding fields are

\[
D_x=\partial_x+i\omega y,\qquad
D_y=\partial_y-i\omega x.
\]

The radial Gaussian \(e^{-\omega(x^2+y^2)/2}\), tensored with a spinor killed by \(A_x+iA_y\), is annihilated by \(-i(A_xD_x+A_yD_y)\). Across the eight indices these active root fermions carry vacuum charge \(-4\), in the convention where each complex fermion contributes occupation minus \(1/2\). Fill the eight unused positive-\(\Gamma^9\)-chirality root fermions: their charge is \(+4\), so the total root charge is zero. The Gaussian is orbital-charge neutral. Doing this for every positive root gives a nonzero neutral model kernel; orientation reversal exchanges the corresponding fillings. It can be transported equivariantly over the regular adjoint orbit of \(\zeta\).

This is a kernel of the homogeneous derivative model, not of \(\widehat Q_v\). The multiplier \(\mathscr M\), its derivatives, and variation in the remaining Cartan directions are essential. The exact kernel establishes why a generic bracket-generating estimate cannot replace their analysis. In particular, a representation estimate controlling all horizontal derivatives by \(\mathscr D_\zeta\) is false on the displayed Gaussian.

## Joint charge symbol

Choose complex spinors \(v_1,\ldots,v_8\in\mathbb C^{16}\) satisfying

\[
v_i^Tv_j=0,\qquad v_i^\dagger v_j=\delta_{ij},
\]

and let \(q_i=Q_{v_i}\). On the physical core,

\[
\{q_i,q_j\}=0,\qquad
\{q_i,q_j^\dagger\}=2\delta_{ij}h_N.
\tag{13}
\]

At a real covector \(\xi=(\xi_I^a)\), their principal symbols are

\[
\ell_i(\xi)=\sum_a\psi^a\left(\sum_I\xi_I^a\Gamma^Iv_i\right).
\tag{14}
\]

The CAR and the gamma relations give

\[
\{\ell_i,\ell_j\}=0,\qquad
\{\ell_i,\ell_j^\dagger\}=|\xi|^2\delta_{ij}.
\tag{15}
\]

For \(\xi\ne0\), these are eight normalized fermionic annihilators. Therefore

\[
\dim\bigcap_{i=1}^8\ker\ell_i(\xi)=2^{8d-8}.
\tag{16}
\]

The eigenvalues of \(\sum_i\ell_i^\dagger\ell_i\) are \(j|\xi|^2\), \(0\le j\le8\), with multiplicities \(\binom8j2^{8d-8}\). On a regular gauge slice the physical covectors are the horizontal ones, characterized in Cartesian notation by

\[
\sum_I[x_I,\xi_I]_{\mathfrak g}=0.
\]

A generic gauge orbit has only the center as stabilizer, acting trivially on the fermion module, so the local reduced fiber still has dimension \(2^{8d}\). Formula (16) therefore applies unchanged at every nonzero physical horizontal covector.

In particular, the eight annihilating equations alone have no local first-order coercivity. Choose a gauge-invariant real phase with nonzero differential on a small regular slice and a smooth polarization in the kernel (16). The corresponding compactly supported oscillatory sections \(u_h=e^{i\phi/h}a\) have \(\|\nabla u_h\|\) of order \(h^{-1}\), while every \(\|q_i u_h\|\) remains bounded: the order-\(h^{-1}\) symbol term vanishes. This concerns the exact BFSS equations on a fixed compact chart.

For complex covectors the same conclusion has a characteristic-variety formulation. The coefficient vectors in (14) span a bilinearly isotropic subspace of the complex \(16d\)-dimensional Majorana space. If its rank is \(s(\xi)\le8\), their common kernel has dimension \(2^{8d-s(\xi)}>0\). Thus the mixed-order system

\[
(h_N-E)u=0,\qquad q_1u=\cdots=q_8u=0
\tag{17}
\]

has exactly the same complex principal characteristic variety as \(h_N\) alone:

\[
\sum_{a,I}(\xi_I^a)^2=0.
\tag{18}
\]

The eight charge symbols remove no Hamiltonian characteristic covector. This does not exclude improvements based on subprincipal terms, boundary conditions, or a global weighted estimate.

## Exact local compatibility

The algebra also identifies precisely what imposing all eight equations does at a fixed positive energy. On any regular local gauge slice let

\[
\mathcal S_E=\{u:(h_N-E)u=0\},\qquad
\mathcal K_E=\mathcal S_E\cap\bigcap_i\ker q_i,
\qquad P=q_1\cdots q_8.
\]

All charges preserve \(\mathcal S_E\), and (13) becomes a finite CAR algebra with central value \(2E\). It follows that

\[
\mathcal K_E=P\mathcal S_E,\qquad
PP^\dagger u=(2E)^8u\quad(u\in\mathcal K_E),
\tag{19}
\]

so

\[
\Pi_E=(2E)^{-8}PP^\dagger
\]

is an idempotent onto \(\mathcal K_E\), and

\[
\mathcal S_E\cong\Lambda^\bullet\mathbb C^8\otimes\mathcal K_E.
\tag{20}
\]

These are identities of local solution spaces; the dagger denotes the formal charge adjoint. No local boundary condition or \(L^2\) assertion is included.

The reduced Hamiltonian has analytic elliptic principal part on a regular analytic gauge slice. Local analytic Cauchy existence on a noncharacteristic hypersurface gives infinitely many solution germs in \(\mathcal S_E\) at each \(E>0\). Equation (20) then gives infinitely many germs in \(\mathcal K_E\) as well. Consequently, prolonging only the exact charge algebra cannot give a local vanishing theorem at positive energy. Any argument that uses global square-integrability must retain where and how that condition enters.

## Remaining condition

The transform (3) is an exact alternative formulation for further work: a polynomial Clifford mass coupled to a horizontal Dirac operator with a large representation kernel, subject to Gauss invariance. Its scalar mass vanishes precisely at \(k=0\) and commuting transverse matrices. The kernel of the horizontal operator prevents controlling the full equation by bracket generation alone, while (16)–(20) show that the eight-charge system does not supply missing principal ellipticity.

A successful route must estimate the exact coupling of these kernel directions to \(\mathscr M\), including their variation across central-covector degeneracies, or impose a global interior/exterior matching constraint. The existing [radiation criterion](absence-route.md#radiation-criterion-and-its-unavoidable-kernel) remains a condition on actual coupled solutions. Neither a representation kernel nor local analytic charge multiplets determine whether such solutions are globally square-integrable. No boundedness or unboundedness result for the positive point spectrum at \(N\ge5\) is obtained here.
