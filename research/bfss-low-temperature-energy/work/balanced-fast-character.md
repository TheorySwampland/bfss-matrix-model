# Balanced fast character

This note proves a rank-uniform estimate for the exact reference fast representation in [the two-block Gauss-preserving heat bound](two-block-gauss-heat.md). Its ordinary character is pointwise nonnegative, and its singlet heat factor has an explicit sharp stable-rank majorant. The positivity used here belongs to the balanced reference Fock representation; no positivity of an internal BFSS fermion path weight is assumed.

All seventeen equations passed the [independent full-source review](balanced-fast-character-review.md).

The internal charged multiplicity traces remain present. In particular, this result alone does not turn the exact residual-invariant trace into a product of internal singlet traces.

## Representation

Let \(n_1,n_2\ge1\), \(N=n_1+n_2\), and

\[
H=S(U(n_1)\times U(n_2)),\qquad
W=\operatorname{Hom}(\mathbb C^{n_2},\mathbb C^{n_1}).
\]

Both the bosonic and fermionic one-particle reference excitation spaces are \(8(W\oplus W^*)\). The balanced filled fermion vacuum is \(H\)-trivial, as established in [the fermion dressing](block-fermion-dressing.md). Thus the complete reference excitation representation is

\[
\mathcal F
=\operatorname{Sym}(8W\oplus8W^*)
\otimes\Lambda(8W\oplus8W^*)
=\mathcal A^+\otimes\mathcal A^-,
\qquad
\mathcal A^+=\operatorname{Sym}(8W)\otimes\Lambda(8W),
\quad
\mathcal A^-=(\mathcal A^+)^*.
\tag{1}
\]

The dual in (1) preserves the nonnegative degree; it does not replace a degree variable by its inverse. Write

\[
\mathcal F_j=\bigoplus_\lambda V_\lambda\otimes\mathbb C^{m_{\lambda,j}},
\qquad
w_\lambda(q)=\sum_{j\ge0}m_{\lambda,j}q^j,
\qquad 0\le q<1.
\tag{2}
\]

This note uses \(q=e^{-s}\); the same function is denoted \(w_\lambda(s)\) in the heat source. The scalar \(w_0(q)\) is the full fast singlet factor, including all positive-degree fast singlets.

The action of \(U(n_1)\times U(n_2)\) on \(W\) has the same image as the action of \(H\). Indeed, multiplying both unitary matrices by a common scalar \(\zeta\) leaves \(W\) unchanged, and \(\zeta\) can be chosen so that \(\zeta^N\det U\det V=1\). Therefore the two normalized Haar integrals agree on every function of this representation.

## Positive character

For \(U\in U(n_1)\), \(V\in U(n_2)\), put \(T=U\otimes\overline V\). The positive-orientation character and the full ordinary character are

\[
\begin{aligned}
f_q(U,V)
&=\frac{\det(1+qT)^8}{\det(1-qT)^8}
=\exp\!\left(
16\sum_{\substack{k\ge1\\k\ {\rm odd}}}
\frac{q^k}{k}\,p_k(U)\overline{p_k(V)}
\right),\\
\Phi_q(U,V)
&=\operatorname{Tr}_{\mathcal F}
\bigl((U,V)q^{Q_{\rm ref}}\bigr)
=f_q(U,V)\overline{f_q(U,V)}
\ge0.
\end{aligned}
\tag{3}
\]

All traces and Haar integrals in (3) are absolutely convergent for fixed ranks and \(q<1\), since the unprojected fast trace is
\(((1+q)/(1-q))^{16n_1n_2}\). Character orthogonality and
\(|\chi_\lambda(h)|\le d_\lambda:=\dim V_\lambda\) give

\[
\boxed{\quad
0\le w_\lambda(q)
=\int_H\overline{\chi_\lambda(h)}\Phi_q(h)\,dh
\le d_\lambda\int_H\Phi_q(h)\,dh
=d_\lambda w_0(q).
\quad}
\tag{4}
\]

The inequality follows by first taking the absolute value of the integral. Nonnegativity of \(w_\lambda\) follows from its multiplicity definition. Equation (4) applies to every fast representation type, including types with nontrivial relative central charge.

## Exact singlet coefficient

For a partition \(\nu\), write \(\ell(\nu)\) for its number of parts and
\(z_\nu=\prod_k k^{m_k(\nu)}m_k(\nu)!\). Let \(\chi^\lambda(\nu)\) be the irreducible character of the symmetric group on the conjugacy class \(\nu\). Define

\[
c_{\lambda\mu}^{(j)}
=\sum_{\substack{\nu\vdash j\\\text{every part of }\nu\text{ odd}}}
\frac{16^{\ell(\nu)}}{z_\nu}
\chi^\lambda(\nu)\chi^\mu(\nu),
\qquad \lambda,\mu\vdash j.
\tag{5}
\]

These coefficients are nonnegative integers. A direct representation proof avoids any assumption about a super invariant-ring presentation. Let \(E=\mathbb C^{8|8}\). On \(E^{\otimes j}\), use the unitary super-permutation action of \(S_j\): exchanging two odd vectors contributes a minus sign. The trace of a cycle of length \(k\) is

\[
8+(-1)^{k-1}8
=
\begin{cases}
16,&k\text{ odd},\\
0,&k\text{ even}.
\end{cases}
\]

For a general permutation, the trace is the product over its disjoint cycles. Consequently, (5) is the character formula for

\[
c_{\lambda\mu}^{(j)}
=\dim\bigl(
E^{\otimes j}\otimes V_\lambda\otimes V_\mu
\bigr)^{S_j}.
\tag{6}
\]

Ordinary Schur–Weyl decomposition of the two color tensor powers, followed by the diagonal symmetrizer with this super-permutation action on \(E^{\otimes j}\), gives

\[
\mathcal A_j^+
\cong
\bigoplus_{\substack{\lambda,\mu\vdash j\\
\ell(\lambda)\le n_1,\ \ell(\mu)\le n_2}}
c_{\lambda\mu}^{(j)}
\left(S_\lambda\mathbb C^{n_1}
\otimes(S_\mu\mathbb C^{n_2})^*\right).
\tag{7}
\]

Equivalently, (7) follows by expanding the exponential in (3), and then using the symmetric-group character expansion of each power-sum function. The super-permutation argument proves the integrality and positivity of its coefficients directly.

The relative center of \(H\) acts on \(W\) with a nonzero charge. Hence a singlet in \(\mathcal A_j^+\otimes\mathcal A_k^-\) requires \(j=k\). The summands in (7) are pairwise inequivalent as representations of \(H\): equality after restriction could only shift the two \(U(n_i)\) highest weights by a common determinant character; their opposite total degrees force that shift to vanish. Alternatively, one may integrate over \(U(n_1)\times U(n_2)\), whose representation image agrees with that of \(H\). Schur orthogonality therefore gives the exact finite-rank formula

\[
\boxed{\quad
w_0(q)
=\sum_{j\ge0}q^{2j}
\sum_{\substack{\lambda,\mu\vdash j\\
\ell(\lambda)\le n_1,\ \ell(\mu)\le n_2}}
\bigl(c_{\lambda\mu}^{(j)}\bigr)^2.
\quad}
\tag{8}
\]

In particular, the coefficient of \(q^2\) is \(16^2=256\) for every pair of positive ranks. This agrees with the exact degree-two sector \(256(1\oplus{\rm adj}_{n_1})\otimes(1\oplus{\rm adj}_{n_2})\) in the Gauss heat source.

## Uniform invariant factor

Removing the two partition-length restrictions increases each nonnegative coefficient in (8). The column orthogonality relation for symmetric-group characters is

\[
\sum_{\lambda\vdash j}
\chi^\lambda(\nu)\chi^\lambda(\eta)
=\delta_{\nu\eta}z_\nu.
\]

Applying it separately to the two partition labels in the square of (5) proves

\[
\sum_{\lambda,\mu\vdash j}
\bigl(c_{\lambda\mu}^{(j)}\bigr)^2
=
\sum_{\substack{\nu\vdash j\\\text{every part of }\nu\text{ odd}}}
256^{\ell(\nu)}.
\tag{9}
\]

The second inequality below holds coefficientwise as a formal nonnegative series. Both inequalities hold analytically for \(q<1/16\):

\[
\boxed{\qquad
\frac{w_\lambda(q)}{d_\lambda}
\le w_0(q)
\le G(q):=
\prod_{\substack{k\ge1\\k\ {\rm odd}}}
\frac1{1-256q^{2k}},
\qquad 0\le q<\frac1{16}.
\qquad}
\tag{10}
\]

The coefficient of \(q^{2j}\) in \(w_0\) equals that in \(G\) whenever
\(\min(n_1,n_2)\ge j\). Moreover, the finite-rank coefficients increase with either rank, because (8) adds summands without changing any existing coefficient. It follows by monotone convergence that

\[
\sup_{n_1,n_2\ge1}w_0(q)
=G(q)\quad(0\le q<1/16),
\qquad
\sup_{n_1,n_2\ge1}w_0(q)=+\infty
\quad(1/16\le q<1).
\tag{11}
\]

For the second assertion, the stable coefficient in (9) is at least \(256^j\), from the partition \(1^j\). Taking both ranks arbitrarily large exposes arbitrarily long partial sums of \(\sum_j(256q^2)^j\). Thus the uniform threshold in (10) is sharp, even though every fixed-rank fast trace is finite for every \(q<1\).

A convenient elementary estimate is

\[
\log G(q)
=\sum_{\ell\ge1}
\frac{256^\ell q^{2\ell}}{\ell(1-q^{4\ell})}
\le
\frac{256q^2}{(1-256q^2)(1-q^4)}.
\tag{12}
\]

In particular, the rank-uniform fast singlet factor is \(1+256q^2+O(q^4)\) as \(q\downarrow0\). The first stable coefficients at degrees \(0,2,4,6\) are
\(1,256,65536,16777472\).

## Application to the charged trace

Retain the multiplicity-trace convention of the Gauss heat source:

\[
\mathcal Z_M^H(u,s)
=\sum_{\lambda\in\widehat H_0}
Z_\lambda(u)\,w_{\lambda^*}(e^{-s}),
\]

where \(Z_\lambda\) has no factor \(d_\lambda\). Let \(p_\lambda\) be any lower bound on the reference degree in which \(V_{\lambda^*}\) can occur; the explicit Casimir and highest-weight bound in that source is available. For \(0<\alpha<1\) and \(\alpha s>\log16\), splitting the degree weight and using (10) gives

\[
w_{\lambda^*}(e^{-s})
\le
d_\lambda G(e^{-\alpha s})
e^{-(1-\alpha)s p_\lambda}.
\tag{13}
\]

Combining this with the existing inverse-dimension estimate yields the simultaneously valid refinement

\[
\boxed{\quad
w_{\lambda^*}(e^{-s})
\le e^{-(1-\alpha)s p_\lambda}
\min\!\left\{
d_\lambda G(e^{-\alpha s}),
\frac{\coth(\alpha s/2)^{16n_1n_2}}{d_\lambda}
\right\}.
\quad}
\tag{14}
\]

Equation (13) supplies a rank-uniform fast prefactor for a dimension-weighted charged internal trace. Equation (14) retains the inverse-dimension benefit for large representations. Neither estimate eliminates the need to control the internal representation sum. For example, an internal estimate
\(Z_\lambda(u)/d_\lambda\le C Z_0(u)\) alone would give
\(\mathcal Z_M^H\le C Z_0\sum_\lambda d_\lambda w_{\lambda^*}\), whose unrestricted fast sum is the full unprojected factor, not \(w_0\).

The new established mechanism is the exact stable fast invariant factor and its positive-character domination. Any use of this mechanism to remove internal charged sectors must supply an additional internal estimate and must preserve the multiplicity convention.

### Summability with inverse dimension

There is also a rank-uniform summability statement for the fast multiplicities divided by their representation dimensions. Let \(\Lambda_{\rm rt,0}\) be the set of \(H\)-types that have trivial relative central action and whose two \(SU(n_i)\) highest weights lie in the respective root lattices. Both requirements are part of this definition. This set includes every actual internal type and every relative-central-neutral type of the fast representation. The trivial central action fixes the otherwise independent relative \(U(1)\) label.

A dominant root-lattice weight of \(SU(n)\) has integer coordinates of sum zero. Its positive entries and the absolute values of its negative entries are two partitions of the same integer \(h\). Conversely, such a pair determines at most one weight at any fixed rank, by inserting zeros between the positive and negative entries. If \(P(h)\) is the partition number, with \(P(0)=1\), there are therefore at most \(P(h)^2\) types with positive weight sum \(h\), uniformly in the rank.

For this subsection, take \(p_\lambda\) to be the explicit Casimir/highest-weight bound of the Gauss heat source. It therefore satisfies \(p_\lambda\ge2\max(h_1,h_2)\). Define

\[
\mathcal R(t)
:=\sum_{a,b\ge0}
P(a)^2P(b)^2 e^{-2t\max(a,b)}.
\qquad
\sum_{\lambda\in\Lambda_{\rm rt,0}}
e^{-t p_\lambda}\le\mathcal R(t).
\tag{15}
\]

This is finite for every \(t>0\). Indeed, \(2\max(a,b)\ge a+b\), and a diagonal sum of nonnegative terms is bounded by the product of their sums. Consequently,

\[
\mathcal R(t)
\le\left(\sum_{a\ge0}P(a)^2e^{-ta}\right)^2
\le\left(\sum_{a\ge0}P(a)e^{-ta/2}\right)^4
=\prod_{k\ge1}(1-e^{-tk/2})^{-4}.
\tag{16}
\]

Divide (13) by \(d_\lambda\) and sum. For \(0<\alpha<1\) with \(\alpha s>\log16\),

\[
\boxed{\quad
\sum_{\lambda\in\Lambda_{\rm rt,0}}
\frac{w_\lambda(e^{-s})}{d_\lambda}
\le
G(e^{-\alpha s})\,\mathcal R((1-\alpha)s),
\quad}
\tag{17}
\]

where types absent from the fast representation contribute zero. This bound is uniform in both ranks. Such an \(\alpha\) exists exactly when \(s>\log16\). For \(0<s\le\log16\), the supremum over both ranks of the left side is infinite, because its trivial-representation term is \(w_0(e^{-s})\). Thus the strict threshold is sharp for this dimension-normalized sum as well. Equation (17) does not change which internal multiplicity trace is paired with \(w_\lambda\) in the exact Gauss trace.

## Verification

The proof is self-contained in finite-degree symmetric-group characters and compact-group orthogonality. The first stable coefficients were checked by direct expansion of the odd-part product; the rank-one coefficients were checked from \(((1+q)/(1-q))^8\). The [independent full-source review](balanced-fast-character-review.md) passed all seventeen equations, including the distinction between analytic and coefficientwise domination and the neutral root-lattice scope of the summability statement. Equation order, local links, math delimiters, whitespace, and raw control bytes were checked. No canonical file is changed by this note, and no claim about the prescribed rank-first BFSS mass-removal limit follows from it alone.
