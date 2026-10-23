# Positive effective gauge reference

Retaining any fixed set of at most five Yukawa directions gives a nonnegative effective gauge-twisted trace at every coupling and every rank. Using five directions as a reference for the full nine-direction operator improves the existing one-direction comparison quantitatively: the leading Jensen gap is exactly ten times smaller in every fixed gauge representation. The finite-coupling gap also decreases monotonically as more reference directions are retained.

The result does not establish positivity of the full nine-direction twisted trace. It replaces its sufficient charged-trace criterion by a smaller, explicitly defined gap and reduces the gap curvature in any charged sector to a finite representation-theoretic Casimir variance.

The [entry](../ENTRY.md) was reread in full. This note uses the established [five-direction pathwise theorem](charge-neutralization-channel.md#five-direction-extension), the [one-direction effective comparison](effective-charge-edge.md#positive-one-axis-effective-trace), and the flavor-tensor method in [fermion effective variance](fermion-effective-variance.md). The new charged-sector extension and gap calculation are exact finite-dimensional results awaiting independent review.

## Effective five-direction positivity

Fix color rank \(n\ge2\), put \(d=n^2-1\), and use the actual Hermitian BFSS coefficients

\[
B_{Ia}=\frac i2f_{abc}\Gamma^I_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c,\qquad
C_I=\sum_aB_{Ia}^2,\qquad
C^{(p)}=\sum_{I=1}^p C_I,\qquad C=C^{(9)}.
\tag{1}
\]

The normalization is \(\{\psi_\alpha^b,\psi_\beta^c\}=\delta_{\alpha\beta}\delta_{bc}\) and \(f_{abc}f_{ebc}=2n\delta_{ae}\). Any other \(p\)-element set of directions is unitarily equivalent by \(\operatorname{Spin}(9)\).

For independent real standard Gaussian variables \(\xi_{Ia}\), define the finite-dimensional operator

\[
M_\epsilon
=\mathbb E_\xi
\exp\left(\sqrt{2\epsilon}\sum_{I\le p,a}\xi_{Ia}B_{Ia}\right).
\tag{2}
\]

Gaussian parity and the second moment give, in operator norm at fixed rank,

\[
M_\epsilon=1+\epsilon C^{(p)}+O_n(\epsilon^2),
\qquad
M_{a/m}^{\,m}\longrightarrow e^{aC^{(p)}}.
\tag{3}
\]

The norm expansion is justified directly: the linear Gaussian matrix has norm at most a fixed constant times \(|\xi|\), and its exponential has an integrable Gaussian majorant for \(\epsilon\) in a bounded interval. No oscillator approximation or large-mass limit enters (2)–(3).

Expanding the power in (3) as an expectation over independent slices produces a finite time-ordered product of actual quadratic Yukawa exponentials. For \(p\le5\), the four-unused-gamma construction in the cited pathwise theorem makes its gauge-twisted fermion trace nonnegative for every realization. Expectations and the finite-dimensional limit preserve this sign. Consequently

\[
\boxed{
\Theta^{(p)}_a(g):=
\operatorname{Tr}_{\mathcal F}\bigl(U(g)e^{aC^{(p)}}\bigr)\ge0
\quad
(a\ge0,\ g\in SU(n),\ 1\le p\le5).
}
\tag{4}
\]

This is ordinary full-Fock trace positivity at all effective couplings. It is not a claim that the large-mass effective Hamiltonian approximates the original BFSS Hamiltonian at all those couplings.

Write

\[
\mathcal F=\bigoplus_\lambda V_\lambda\otimes A_\lambda,
\qquad d_\lambda=\dim V_\lambda,\qquad m_\lambda=\dim A_\lambda,
\tag{5}
\]

and let \(\mathcal Z_\lambda^{(p)}(a)=\operatorname{Tr}_{A_\lambda}e^{aC^{(p)}}\). Character projection and \(|\chi_\lambda(g)|\le d_\lambda\) turn (4) into

\[
\boxed{
\mathcal Z_\lambda^{(p)}(a)\le
d_\lambda\mathcal Z_0^{(p)}(a)
\qquad(1\le p\le5,\ a\ge0).
}
\tag{6}
\]

## Full-operator gap

For every present gauge representation, define

\[
A_p=\frac9p C^{(p)},\qquad
J_{\lambda,p}(a)=
\log\operatorname{Tr}_{A_\lambda}e^{aA_p}
-\log\operatorname{Tr}_{A_\lambda}e^{aC}.
\tag{7}
\]

The full operator \(C\) is the \(\operatorname{Spin}(9)\) average of \(A_p\). Convexity of the log trace exponential on the multiplicity space gives \(J_{\lambda,p}(a)\ge0\). More strongly,

\[
\boxed{
J_{\lambda,1}(a)\ge J_{\lambda,2}(a)\ge\cdots
\ge J_{\lambda,9}(a)=0
\qquad(a\ge0).
}
\tag{8}
\]

For the proof, \(A_{p+1}\) is the average of the \(p+1\) operators obtained by taking \(9/p\) times each \(p\)-element subset of its \(p+1\) directions. All such subset operators have the same multiplicity trace by spatial rotation. A single application of convexity therefore gives the successive inequality.

Applying the positive comparison (6) to the five-direction reference at coupling \(9a/5\) yields the exact full-operator bound

\[
\boxed{
\log\frac{\mathcal Z_\lambda(a)}
{d_\lambda\mathcal Z_0(a)}
\le J_{0,5}(a)-J_{\lambda,5}(a)
\le J_{0,5}(a),
\qquad
\mathcal Z_\lambda(a)=\operatorname{Tr}_{A_\lambda}e^{aC}.
}
\tag{9}
\]

Thus \(J_{\lambda,5}\ge J_{0,5}\) would suffice for the desired charged comparison. Individual positivity or the monotonicity (8) does not establish that ordering.

There is also an exact entropy interpretation. With normalized effective densities \(\rho_\lambda\propto e^{aC}\) and \(\rho_{\lambda,p}\propto e^{aA_p}\) on \(A_\lambda\), spatial invariance gives \(\operatorname{Tr}\rho_\lambda A_p=\operatorname{Tr}\rho_\lambda C\). Hence

\[
J_{\lambda,p}(a)=D(\rho_\lambda\Vert\rho_{\lambda,p}).
\tag{10}
\]

## Charged covariance geometry

Let \(\langle\cdot\rangle_\lambda\) denote normalized trace on a fixed gauge multiplicity space at \(a=0\). The associated full isotypic density is flavor \(SO(16)\)-invariant. Put \(v_\lambda=\operatorname{Var}_\lambda(C)\). The exact covariance identity is

\[
\boxed{
\operatorname{Var}_\lambda(A_p)
=\frac{3(p+15)}{8p}\,v_\lambda
\qquad(1\le p\le9).
}
\tag{11}
\]

This is not inferred from the first Casimir moment. The extension of the flavor-tensor argument to charged sectors is given next.

Define the symmetric flavor tensor and its gauge-invariant quadratic tensor by

\[
D_{\alpha\beta}^a
=\frac i2 f_{abc}\psi_\alpha^b\psi_\beta^c,
\qquad
K_{\alpha\beta,\gamma\delta}
=\frac12\sum_a\{D_{\alpha\beta}^a,D_{\gamma\delta}^a\}.
\tag{12}
\]

Let \(E=\operatorname{Sym}^2_0(\mathbb R^{16})\), and project \(K\) to \(\operatorname{Sym}^2(E)\). Its representation decomposition is

\[
\operatorname{Sym}^2(E)
=\mathbf1\oplus E\oplus\operatorname{Sym}^4_0(\mathbb R^{16})
\oplus W,
\tag{13}
\]

where \(W\) is the irreducible traceless Young \((2,2)\) representation of dimension \(5304\).

Unlike on singlets, the charged tensor can have a nonzero \(E\) component. This does not affect the observables below. The harmonic fourth-order component still vanishes: the single-real-flavor Clifford/Jacobi identity gives the same scalar completely symmetric part of \(K\) on the whole Fock space. Removing pair traces can introduce only scalar and rank-two trace terms, not a harmonic fourth-order tensor.

Put \(\gamma_I=\Gamma^I/4\) and

\[
P_p=\sum_{I=1}^p\gamma_I\otimes\gamma_I
\in\operatorname{Sym}^2(E).
\tag{14}
\]

Its crossed trace is \(p\,1_{16}/16\), so \(P_p\) has no \(E\) component. Its scalar, symmetrized, and harmonic fourth-order squared norms are

\[
\|(P_p)_0\|^2=\frac{p^2}{135},\qquad
\|(P_p)_{\mathrm{sym}}\|^2=\frac{p(10-p)}{24},
\qquad
\|(P_p)_4\|^2=\frac{5p(9-p)}{108}.
\tag{15}
\]

For the middle formula, the crossed contraction is \(\sum_{I,J\le p}\operatorname{tr}(\Gamma^I\Gamma^J\Gamma^I\Gamma^J)/16^2=(2p-p^2)/16\). The scalar part of the symmetrized tensor has squared norm \(p^2/216\); subtracting it gives the last formula. Since \(\|P_p\|^2=p\), the remaining Weyl component has norm

\[
\boxed{\|(P_p)_W\|^2=\frac{7p(p+15)}{180}.}
\tag{16}
\]

On a fixed gauge sector, the scalar part of \(16P_p:K=C^{(p)}\) is a scalar operator, fixed by the existing [flavor Casimir identity](free-fermion-casimir.md#flavor-covariance). The \(E\) component is annihilated by \(P_p\), and the harmonic fourth-order operator component is zero. All fluctuation therefore comes from the \(W\) component.

The normalized trace covariance on this irreducible flavor space is \(\kappa_\lambda\langle\cdot,\cdot\rangle\), with \(\kappa_\lambda\ge0\), by flavor invariance and Schur's lemma. Thus

\[
\operatorname{Var}_\lambda(C^{(p)})
=256\kappa_\lambda\frac{7p(p+15)}{180}.
\tag{17}
\]

Dividing by the \(p=9\) coefficient and inserting the scale \(9/p\) proves (11), including sectors where all these variances vanish. No singlet Gauss-law identity was imposed on a charged state.

## Tenfold curvature improvement

The first derivatives of the two logarithms in (7) agree at zero, while their second derivatives are their ordinary free variances. Equation (11) therefore gives

\[
\boxed{
J_{\lambda,p}(a)
=\frac{5(9-p)}{16p}\,a^2v_\lambda
+O_{n,\lambda}(a^3).
}
\tag{18}
\]

In particular,

\[
J_{\lambda,1}(a)=\frac52a^2v_\lambda+O_{n,\lambda}(a^3),
\qquad
J_{\lambda,5}(a)=\frac14a^2v_\lambda+O_{n,\lambda}(a^3).
\tag{19}
\]

The five-direction reference is therefore both the smallest gap among the references whose positivity is proved by this method and an exact tenfold reduction of the one-direction gap curvature. The full charged bound (9) begins as

\[
J_{0,5}(a)-J_{\lambda,5}(a)
=\frac{a^2}{4}(v_0-v_\lambda)+O_{n,\lambda}(a^3).
\tag{20}
\]

There is no sign conclusion in (20) without comparing the charged and singlet variances, and it is not a rank-uniform remainder estimate. The [uniform singlet variance result](fermion-global-antipodal-bound.md) gives \(\operatorname{Var}_0(A_{\mathrm{eff}})=\Theta(n^2)\) for \(A_{\mathrm{eff}}=9d-C/(2n)\), hence \(v_0=4n^2\operatorname{Var}_0(A_{\mathrm{eff}})=\Theta(n^4)\). In the natural source scaling \(a=u/n\), the second derivative at zero of \(n^{-2}J_{0,5}(u/n)\) is \(v_0/(2n^4)=\Theta(1)\). This determines the planar scale of the gap curvature, but does not bound the gap at a nonzero source uniformly in rank. The charged-minus-singlet gap remains the relevant comparison.

## Charged intermediate Casimir

The variance in (18) has a concrete representation-theoretic formula at every gauge charge. Diagonalize one \(\Gamma^I\) and split the sixteen real Majorana species into its two groups of eight. Their commuting gauge currents \(J_+\), \(J_-\) satisfy

\[
C_I=2(J_+^2+J_-^2)-G^2.
\tag{21}
\]

Each half is four complex adjoint fermion flavors:

\[
\mathcal R_4=\Lambda(\mathbb C^4\otimes\mathfrak{sl}_n\mathbb C)
=\bigoplus_\mu \mathbb C^{h_\mu}\otimes V_\mu.
\tag{22}
\]

Let \(N_{\mu\nu}^{\lambda}\) be the tensor-product multiplicity of \(V_\lambda\) in \(V_\mu\otimes V_\nu\), and \(c_\mu=C_2(\mu)\) in the convention \(c_{\mathrm{ad}}=2n\). The full multiplicity and a probability distribution are

\[
m_\lambda=\sum_{\mu,\nu}h_\mu h_\nu N_{\mu\nu}^{\lambda},
\qquad
p_\lambda(\mu,\nu)
=\frac{h_\mu h_\nu N_{\mu\nu}^{\lambda}}{m_\lambda}.
\tag{23}
\]

On this decomposition, \(C_I\) has the scalar value \(2(c_\mu+c_\nu)-c_\lambda\). The \(p=1\) case of (11) equivalently says \(\operatorname{Var}_\lambda(C)=\frac{27}{2}\operatorname{Var}_\lambda(C_I)\). Therefore

\[
\boxed{
v_\lambda
=54\,\operatorname{Var}_{p_\lambda}(c_\mu+c_\nu).
}
\tag{24}
\]

For the singlet, \(\nu=\mu^*\) and \(c_\nu=c_\mu\), recovering the established \(v_0=216\operatorname{Var}(c_\mu)\). Equation (24) is the charged extension; it makes the leading missing comparison in (20) explicit without asserting that its sign is favorable.

## Scope

The positive reference (4), the finite-coupling inequality (9), and the curvature reduction (19) are proved for all ranks, including \(n\ge3\). They improve the full effective comparison while respecting the earlier reflection obstruction: the five-direction proof uses a common unused-gamma symmetry, and no nine-direction reflection positivity is assumed.

The remaining sufficient condition is a bound on \(J_{0,5}-J_{\lambda,5}\), ideally vanishing at small charge density. At quadratic order it reduces to the Casimir-variance difference (24); at finite source it requires more information than the free covariance. No positivity of the full effective \(\Theta_a(g)\) at general rank, and no same-rank BFSS charged-trace domination, is claimed here. The separate [adjacent rank comparison](adjacent-rank-charge.md) bounds the actual adjoint trace by a singlet trace with one added color.
