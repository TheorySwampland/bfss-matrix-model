# Half-module fusion recovery

There is a deterministic channel from the full fermion adjoint sector to its singlet sector which loses at most \(\log(2d^2)\) entropy and changes the expectation of the half-module gauge Casimir by at most \(18n\), where \(d=n^2-1\). On adjoint multiplicity spaces, the channel needs at most \(2d\) Kraus operators and loses at most \(\log(2d)\) entropy. Its Casimir-weighted Kraus frame has rank-independent upper and lower bounds at sources of order \(1/n\).

This is an actual finite-dimensional channel, uniform over input states. It preserves the half-module Casimir up to the stated error. It does not establish preservation of the full nine-direction effective energy; that operator defect remains explicit below.

The [entry](../ENTRY.md) was read in full. The half-module character is the exact one in [fermion Casimir character](fermion-casimir-character.md). The representation, routing, entropy, and operator estimates below are complete derivations, pending independent review.

## Representation

Let \(G=SU(n)\), \(n\ge2\), and normalize roots to have squared length two. Thus

\[
C_2(\mathrm{ad})=2n,
\qquad
\rho_i=\frac{n+1-2i}{2}.
\tag{1}
\]

The eight-real-flavor half-module is

\[
R=\mathcal R_4
\cong 2^{4(n-1)}V_\rho^{\otimes8}
=\bigoplus_{\mu\in\Lambda}V_\mu\otimes M_\mu,
\qquad m_\mu=\dim M_\mu>0.
\tag{2}
\]

It is self-dual, so choose a unitary gauge intertwiner identifying the sixteen-real-flavor Fock space with

\[
\mathcal F=R\otimes R^*.
\tag{3}
\]

Let \(C_+\) be the gauge Casimir on the first factor. Put \(c_\mu=C_2(\mu)\). The singlet space and adjoint multiplicity space are

\[
\begin{aligned}
\mathcal H_0
&\cong\bigoplus_{\mu\in\Lambda}M_\mu\otimes M_\mu^*,\\
\mathcal H_{\mathrm{ad}}
&\cong V_{\mathrm{ad}}\otimes\mathcal K_{\mathrm{ad}},\\
\mathcal K_{\mathrm{ad}}
&\cong
\bigoplus_{\mu,\nu\in\Lambda}
\left(M_\mu\otimes M_\nu^*\right)\otimes\mathbb C^{N_{\mu\nu}},
\end{aligned}
\tag{4}
\]

where

\[
N_{\mu\nu}
=\dim\operatorname{Hom}_G(V_{\mathrm{ad}},V_\mu\otimes V_\nu^*)
=\dim\operatorname{Hom}_G(V_\nu,V_\mu\otimes V_{\mathrm{ad}}).
\tag{5}
\]

Since the adjoint is self-dual, reciprocity gives \(N_{\mu\nu}=N_{\nu\mu}\). Write

\[
A=C_+\big|_{\mathcal K_{\mathrm{ad}}},
\qquad
B=C_+\big|_{\mathcal H_0}.
\tag{6}
\]

The operator \(A\) is \(c_\mu\) on the ordered block \((\mu,\nu)\), while \(B\) is \(c_\lambda\) on the singlet block \(\lambda\).

## Fusion degree

The adjoint fusion graph has uniformly bounded degree, including multiplicity:

\[
\boxed{\sum_\nu N_{\mu\nu}\le n^2-1=d.}
\tag{7}
\]

The sum may range over every irreducible representation; restricting it to \(\Lambda\) preserves the bound.

For a direct proof, use \(\mathbb C^n\otimes(\mathbb C^n)^*=\mathbf1\oplus\mathrm{ad}\). The two fundamental Pieri steps first add one box and then remove one box. Off the diagonal, their possible final highest weights are precisely

\[
\nu=\mu+e_i-e_j,
\qquad i\ne j,
\tag{8}
\]

when the displayed weight is dominant. Each such weight has multiplicity one: the ordered pair \((i,j)\) is determined by its nonzero shift. If the final weight is dominant, adding to row \(i\) first is allowed; otherwise an equal row immediately above it would still violate dominance in the final weight. Removing from row \(j\) is allowed exactly when the final weight is dominant. A common shift of all row lengths avoids any boundary issue for the partition representative of an \(SU(n)\) weight.

The diagonal weight occurs once for every addable row, by removing the box that was added. The number of addable rows is

\[
1+\#\{i: \mu_i>\mu_{i+1}\}.
\]

Subtracting the trivial summand of \(\mathbb C^n\otimes(\mathbb C^n)^*\) therefore gives

\[
N_{\mu\mu}
=\#\{i: \mu_i>\mu_{i+1}\}\le n-1.
\tag{9}
\]

There are at most \(n(n-1)\) off-diagonal shifts in (8), proving (7).

## Casimir band

Every weight of \(R\) lies in \(\operatorname{conv}(W\cdot8\rho)\), because every weight of \(V_\rho\) lies in \(\operatorname{conv}(W\cdot\rho)\) and (2) is its eighth tensor power. In particular, every \(\mu\in\Lambda\) obeys

\[
-4(n-1)\le\mu_i\le4(n-1).
\tag{10}
\]

If \(N_{\mu\nu}>0\), then either \(\mu=\nu\), or (8) gives

\[
\begin{aligned}
c_\nu-c_\mu
&=2(\mu+\rho,e_i-e_j)+2\\
&=2(\mu_i-\mu_j+j-i)+2.
\end{aligned}
\tag{11}
\]

Equations (10) and (11) imply the convenient uniform estimate

\[
\boxed{|c_\nu-c_\mu|\le18n.}
\tag{12}
\]

The bound \(18n-16\) follows from the same calculation, but the looser constant in (12) will suffice.

## Isometric routing

For each ordered pair with \(N_{\mu\nu}>0\), choose an endpoint

\[
r(\mu,\nu)\in\{\mu,\nu\},
\qquad
m_{r(\mu,\nu)}=\max(m_\mu,m_\nu).
\tag{13}
\]

Ties may be resolved arbitrarily. For each fusion label \(s=1,\ldots,N_{\mu\nu}\), let \(e=(\mu,\nu,s)\) and \(\lambda=r(\mu,\nu)\). The dimension inequality

\[
m_\mu m_\nu\le m_\lambda^2
\tag{14}
\]

allows an isometry

\[
J_e:M_\mu\otimes M_\nu^*
\longrightarrow M_\lambda\otimes M_\lambda^*.
\tag{15}
\]

For a fixed output endpoint \(\lambda\), the number of incoming ordered blocks, including their fusion labels, is at most

\[
2\sum_{\nu\ne\lambda}N_{\lambda\nu}+N_{\lambda\lambda}
\le2d.
\tag{16}
\]

Assign distinct labels \(\ell(e)\in\{1,\ldots,2d\}\) to those blocks. Labels may be reused for different output endpoints because their singlet blocks are orthogonal. Define

\[
V:\mathcal K_{\mathrm{ad}}
\longrightarrow\mathcal H_0\otimes\mathbb C^{2d},
\qquad
V\big|_e=J_e\otimes|\ell(e)\rangle.
\tag{17}
\]

Different source blocks have orthogonal images: either their output endpoints differ, or their ancillary labels differ. Consequently

\[
V^\dagger V=I.
\tag{18}
\]

The number of irreducible summands of \(R\) does not enter the ancillary dimension.

## Recovery channel

Set

\[
K_\ell=(I\otimes\langle\ell|)V,
\qquad
\mathcal R(\sigma)=\sum_{\ell=1}^{2d}K_\ell\sigma K_\ell^\dagger.
\tag{19}
\]

This is a completely positive, trace-preserving map from \(\mathcal K_{\mathrm{ad}}\) to \(\mathcal H_0\), because

\[
\sum_\ell K_\ell^\dagger K_\ell=I.
\tag{20}
\]

For any density matrix \(\sigma\), the isometric joint output has entropy \(S(\sigma)\), and its ancillary entropy is at most \(\log(2d)\). Subadditivity gives

\[
\boxed{S(\mathcal R(\sigma))\ge S(\sigma)-\log(2d).}
\tag{21}
\]

Thus the recovery is deterministic and its entropy loss is logarithmic in rank, without a restriction on the input multiplicity state.

There is also a channel on the entire adjoint sector. Under (4), define

\[
\widehat{\mathcal R}(\varrho)
=\mathcal R\!\left(\operatorname{Tr}_{V_{\mathrm{ad}}}\varrho\right).
\tag{22}
\]

It has at most \(2d^2\) Kraus operators, obtained by adjoining a color basis index to (19), and

\[
\boxed{S(\widehat{\mathcal R}(\varrho))
\ge S(\varrho)-\log(2d^2).}
\tag{23}
\]

The channel is gauge covariant: its output is a singlet, while its Stinespring environment carries the discarded adjoint representation. This construction is an existence result for a finite-dimensional channel; it does not assert that its arbitrary multiplicity isometries have bounded Clifford degree.

## Energy transport

On a source block \(e=(\mu,\nu,s)\) routed to \(\lambda\),

\[
\bigl((B\otimes I)V-VA\bigr)\big|_e
=(c_\lambda-c_\mu)V\big|_e.
\tag{24}
\]

The orthogonality used in (18), together with (12), gives

\[
\boxed{
\sum_{\ell=1}^{2d}
(BK_\ell-K_\ell A)^\dagger(BK_\ell-K_\ell A)
\le(18n)^2I.
}
\tag{25}
\]

Moreover, \(\mathcal R^*(B)-A\) is block diagonal, with scalar \(c_\lambda-c_\mu\) on block \(e\). Hence

\[
-18nI\le\mathcal R^*(B)-A\le18nI,
\tag{26}
\]

and, for every input density,

\[
\boxed{
\left|\operatorname{Tr}\bigl(B\mathcal R(\sigma)\bigr)
-\operatorname{Tr}(A\sigma)\right|\le18n.
}
\tag{27}
\]

The same estimate holds for (22), with input Casimir \(I_{V_{\mathrm{ad}}}\otimes A\).

## Weighted frame

The construction also controls finite Casimir sources at the operator level. For every real \(b\), the scalar action on each source block gives

\[
\boxed{
e^{-18|b|n}e^{bA}
\le\mathcal R^*(e^{bB})
\le e^{18|b|n}e^{bA}.
}
\tag{28}
\]

Equivalently, define

\[
L_\ell(b)=e^{bB/2}K_\ell e^{-bA/2}.
\tag{29}
\]

Then

\[
\boxed{
e^{-18|b|n}I
\le\sum_\ell L_\ell(b)^\dagger L_\ell(b)
\le e^{18|b|n}I.
}
\tag{30}
\]

At \(b=u/n\), both frame bounds depend only on \(|u|\), not on rank. Rescaling all \(L_\ell(b)\) by \(e^{-9|b|n}\) produces a trace-nonincreasing success operation with success probability at least \(e^{-36|b|n}\) for every input state. This weighted operation still has at most \(2d\) success Kraus operators on multiplicity spaces. The unweighted channel (19) already has success probability one.

## Full-energy defect

Let \(C_9\) denote the full nine-direction effective square, and write \(C_{9,\mathrm{ad}}\) and \(C_{9,0}\) for its restrictions. The unresolved full-energy defect for (22) is

\[
\mathfrak D_9
=\widehat{\mathcal R}^{\,*}(C_{9,0})-C_{9,\mathrm{ad}}.
\tag{31}
\]

The routing argument does not bound this operator from below by \(-o(n^3)\), and does not control a \(C_9\)-weighted analogue of (30). Its chosen isometries preserve the endpoint Casimir bands, but can act arbitrarily within their multiplicity spaces. The full effective square has additional matrix elements there and between these blocks.

Spin(9) averaging of the channel does not supply the missing bound. Since \(C_9\) is Spin(9) invariant, the averaged full-energy defect is the input Spin(9) average of (31). Equations (25)–(30), which concern one half-module Casimir, do not bound that average. Thus the established output is a deterministic Casimir-preserving recovery frame with logarithmic entropy cost; control of the full effective energy remains a separate requirement.
