# SU(3) positive reference reduced derivative resolvent

Date: 2026-10-20. Batch: 070. Status: a reduced first spectral-derivative LAP across the positive atoms of the same fixed whole-band reference used in Batch 069. The exact eigenprojections and their pole terms are retained. The only new eigenvector input is conjugate-operator regularity obtained from the actual reference's compact Mourre estimate and its established third regularity. No spatial moments of the original \(H_3\) eigenvectors are substituted for properties of the modified eigenvectors. These deductions await independent review.

The unit [entry](../ENTRY.md) was reread in full. The fixed reference and the third-regularity input are those of [positive reference derivative resolvent](su3-positive-reference-derivative-resolvent.md). This note changes only the conjugate used on the exact reduced spectral space.

## Statement

Fix once and for all

$$
h=H_3+\mathcal J_3\mathcal J_3^*
=H_3+\gamma\sum_b I_b\pi_2^+I_b^*+W_3,
\tag{1}
$$

with the original whole positive SU(2) band, original physical cutoffs, and original finite probe. Let \(M_{\rm ref}\) be its previously chosen broad ceiling. For

$$
J_0\Subset I\Subset(0,M_{\rm ref}),
\qquad
P=\sum_{e_j\in\sigma_{\rm p}(h)\cap I}P_j,
\qquad Q=1-P,
\tag{2}
$$

each \(P_j\) is the exact full orthogonal eigenspace projection of \(h\) at \(e_j\). The sum is finite by the established compact Mourre estimate. Intervals and endpoint cutoffs can be chosen with fixed positive margins.

For every \(0<\epsilon<1/4\), put \(a=5/2-\epsilon\). Then

$$
\boxed{
\sup_{\lambda\in J_0,\ 0<|\mu|\le1}
\|Q(h-\lambda-i\mu)^{-2}Q\|_{\mathcal Y_{5/2}\to\mathcal D_{-a}}
<\infty .
}
\tag{3}
$$

The two selected boundaries exist in this norm and are locally Hölder continuous, including at every \(e_j\in J_0\). Here \(\mathcal V=D((h+1)^{1/2})\), \(\mathcal D_b=\{u:\rho^bu\in\mathcal V\}\), and \(\mathcal Y_b=(\mathcal D_{-b})^*\), with \(\rho=\langle X_3\rangle\).

The exact full resolvent derivative is

$$
\boxed{
(h-z)^{-2}
=\sum_j(e_j-z)^{-2}P_j+Q(h-z)^{-2}Q .
}
\tag{4}
$$

Every term in (4) is a bounded map \(\mathcal Y_{5/2}\to\mathcal D_{-a}\) for nonreal \(z\). Formula (3) concerns the reduced term; it does not assert that the displayed poles disappear.

## Actual input

The whole-band construction in [inherited threshold reference](su4-inherited-threshold-reference.md), equations (1)–(4) and (6)–(12), supplies compact Mourre and local Dini estimates for this fixed \(h\) on every compact subinterval of \((0,M_{\rm ref})\). Its finite probe removes only the specified atom at the original construction energy. The present argument removes no further atom from \(h\).

The Batch 069 [positive reference derivative resolvent](su3-positive-reference-derivative-resolvent.md) supplies

$$
(h-i)^{-1}\in C^3(G),
\qquad
G^2\eta(h)\rho^{-3}\in\mathcal B
\tag{5}
$$

for actual compact smooth spectral factors \(\eta\). Its proof includes the actual third geometric charge derivative, the original positive-opening kernels, and the weighted elliptic conversion. The same note's smoothing construction starts with the actual bounded correction \(d\), norm-continuous under \(G\), and sets

$$
d_\delta=\int\varphi_\delta(t)e^{itG}d\,e^{-itG}\,dt,
\qquad A=G+d_\delta .
\tag{6}
$$

Here \(d_\delta\in C^\infty(G)\), \(d_\delta=d_\delta^*\), and \(\|d_\delta-d\|\to0\). On the fixed broad band this changes the current by an arbitrarily small bounded error. It therefore preserves a compact Mourre estimate even when that band contains atoms:

$$
E_I(h)i[h,A]E_I(h)\ge cE_I(h)+K_I,
\qquad c>0,\quad K_I\in\mathcal K .
\tag{7}
$$

The current in (7) is a localized form. To use bounded operator regularity, choose a real bounded smooth function \(k\), equal to the identity on a neighborhood of \(\overline I\), with no other preimage of \(I\) in the nonnegative spectrum, and constant at sufficiently large energy. Put

$$
K=k(h).
\tag{8}
$$

The 069 bounded-functional-calculus argument gives \(K\in C^3(A)\). The localized current and spectral projections of \(K\) in \(I\) agree with those in (7). No unfiltered mixed operator commutator \([h,d_\delta]\) is required.

## Actual eigenprojection regularity

The needed theorem is Møller–Westrich, *Regularity of Eigenstates in Regular Mourre Theory*, Theorem 1.6, with Condition 1.4; Section 6 converts the usual compact Mourre estimate to their smooth formulation. Applied with regularity order two to bounded \(K\in C^3(A)\), it gives \(D(A^2)\) regularity for every eigenvector in the admitted interval. This is the strong \(C^3(A)\) class defined in their Definition 1.1. The result and hypotheses were checked in the [primary paper](https://arxiv.org/pdf/1006.0410).

In the present application \(K\) is bounded, so the scalar regularizing function in their condition can equal \(x\) throughout the compact range of \(K-e_j\), and can be smoothly made constant outside a larger interval. It belongs to their regularizing class, is analytic near zero, and yields the same bounded operator \(K-e_j\). Equation (7) supplies the required compact Mourre input. Consequently,

$$
\operatorname{Ran}P_j\subset D(A^2),
\qquad A^2P_j\in\mathcal B.
\tag{9}
$$

The estimate is for eigenvectors of the actual \(h\), since \(k^{-1}(e_j)\cap\sigma(h)=\{e_j\}\). Finiteness of the sum gives

$$
A^2P\in\mathcal B,
\qquad P\in C^2(A).
\tag{10}
$$

No \(D(A^3)\) conclusion is used. No positive spatial weight for these eigenvectors is inferred from (9).

## Reduced conjugate and third regularity

Define on \(D(A)\)

$$
\widehat A=QAQ
=A+B,\qquad B=-PA-AP+PAP.
\tag{11}
$$

Equation (10) makes \(AP\) and \(PA=(AP)^*\) bounded. Thus \(B\) is a bounded self-adjoint operator and \(\widehat A\) is self-adjoint on \(D(A)\). The same equation bounds its first commutator with \(A\): every term involves \(A^2P\), \(PA^2=(A^2P)^*\), or \(APA=(AP)(PA)\). Hence

$$
B\in C^1(A),
\qquad D(\widehat A^2)=D(A^2)
\tag{12}
$$

with equivalent graph norms. The subspaces \(P\mathcal H\) and \(Q\mathcal H\) reduce \(\widehat A\); its restriction to \(Q\mathcal H\) will be used below.

Although (10) only gives two commutators of \(P\), that is sufficient for the reduced Hamiltonian's third regularity. Put \(B_1=i[K,A]\). Since \(K\in C^3(A)\),

$$
B_1\in C^2(A),\qquad
i[K,\widehat A]=QB_1Q\in C^2(A).
\tag{13}
$$

The first identity for the reduced current is exact because \(K\) commutes with \(P\). If a bounded \(T\) is in \(C^2(A)\) and \(B\in C^1(A)\), expanding its two weak commutators with \(A+B\) shows \(T\in C^2(A+B)\): the new second-order terms use only \([A,B]\), \([A,T]\), and bounded products. Apply this to \(T=QB_1Q\). Then

$$
QB_1Q\in C^2(\widehat A),
\qquad K\in C^3(\widehat A).
\tag{14}
$$

Thus no \(P\in C^3(A)\) assertion, and no shifted Hamiltonian \(h+tP\), enters the proof.

## Strict reduced chart

Let \(\lambda_0\in J_0\). Compress (7) to \(Q\mathcal H\) and shrink an interval \(U\) about \(\lambda_0\). Since \(P\) contains all atoms of \(h\) in \(I\),

$$
E_U(h)Q\longrightarrow0
\quad\text{strongly as }U\downarrow\{\lambda_0\}.
\tag{15}
$$

Its two-sided compression of the compact remainder therefore tends to zero in norm. By (13), the reduced current is precisely the compressed current in (7). On a sufficiently small \(U\),

$$
E_U(K|_{Q\mathcal H})\,
i[K|_{Q\mathcal H},\widehat A|_{Q\mathcal H}]\,
E_U(K|_{Q\mathcal H})
\ge(c/2)E_U(K|_{Q\mathcal H}).
\tag{16}
$$

The higher resolvent theorem used in 069 now applies on \(Q\mathcal H\), with (14). It gives, for \(s>3/2\) and compact \(U_0\Subset U\),

$$
\sup_{\lambda\in U_0,\ \mu\ne0}
\|\langle\widehat A\rangle^{-s}
Q(K-\lambda-i\mu)^{-2}Q
\langle\widehat A\rangle^{-s}\|<\infty,
\tag{17}
$$

with norm boundaries and local Hölder regularity. This uses Definition 2.1 and Theorem 2.2, \(n=2\), of [Jensen–Mourre–Perry](https://www.numdam.org/item/AIHPA_1984__41_2_207_0.pdf). A finite cover of \(J_0\) combines these bounds. The fixed \(h\), all \(P_j\), and \(Q\) remain unchanged throughout that cover.

## Physical endpoint placement

The 069 estimate (5), the bounded \(C^1(G)\) perturbation in (6), and (12) give

$$
\langle\widehat A\rangle^2\eta(h)\rho^{-3}\in\mathcal B.
\tag{18}
$$

Interpolating as in 069, and using that \(Q\) commutes with \(\widehat A\) and with \(\eta(h)\), yields

$$
\boxed{
\langle\widehat A\rangle^s
Q\eta(h)\rho^{-3s/2}\in\mathcal B,
\qquad 0\le s\le2 .
}
\tag{19}
$$

No spatial weight has been commuted through \(Q\). For \(a=5/2-\epsilon>9/4\), choose \(s=2a/3>3/2\). Equations (17) and (19) give

$$
Q\eta(h)(h-z)^{-2}\eta(h)Q:
L_a^2\longrightarrow L_{-a}^2
\tag{20}
$$

uniformly on the corresponding compact chart. The equality with the localized \(K\) resolvent is exact because \(k(h)=h\) on the spectral endpoints.

To upgrade (20), keep wider actual spectral factors in the following order:

$$
\eta_1(h)\,
\bigl[Q\eta(h)(h-z)^{-2}\eta(h)Q\bigr]\,
\eta_1(h).
\tag{21}
$$

Choose \(\eta_1=1\) on the support of \(\eta\). The scalar-weight calculus for the actual \(h\) gives

$$
\eta_1(h):\mathcal Y_a\to L_a^2,
\qquad
\eta_1(h):L_{-a}^2\to\mathcal D_{-a}.
\tag{22}
$$

Equation (21) is exactly the original localized reduced operator on \(L^2\), and (22) gives its bounded extension. It never requires \(Q:\mathcal Y_a\to\mathcal Y_a\) or \(Q:L_a^2\to L_a^2\).

The off-energy part is uniformly bounded \(\mathcal V^*\to\mathcal V\). Here \(Q\) is an exact spectral projection of \(h\), so it acts boundedly on these unweighted form spaces. The inclusions \(\mathcal Y_{5/2}\subset\mathcal Y_a\subset\mathcal V^*\) and \(\mathcal V\subset\mathcal D_{-a}\), followed by the finite chart cover, prove (3).

## Retained pole

An \(h\)-eigenvector belongs to \(D(h)\subset\mathcal V\). For every \(b\ge0\), multiplication by \(\rho^{-b}\) preserves \(\mathcal V\), so that vector also lies in \(\mathcal D_{-b}\). Consequently a finite exact eigenspace projection satisfies

$$
P_j:\mathcal Y_{5/2}\longrightarrow\mathcal D_{-a}
\quad\text{boundedly}.
\tag{23}
$$

This uses only the unweighted form membership of the actual eigenvectors. Their testing against a source in \(\mathcal Y_{5/2}\) takes place through \(\mathcal D_{-5/2}\); positive spatial moments are unnecessary. Thus the exact spectral identity (4), first valid on \(L^2\), extends to the required positive-source/negative-output spaces.

The corresponding first resolvent retains \(\sum_j(e_j-z)^{-1}P_j\). On a product with a complete spectator, the retained branch is \(P_j\otimes(T_y+e_j-z)^{-1}\), and its spectral derivative is \(P_j\otimes(T_y+e_j-z)^{-2}\). This observation identifies the branches; it does not supply the weighted total-space estimate for every later propagated source involving them.

The new result closes the reduced child derivative input on a fixed compact positive band of the same \(h\). The low-zero estimate, exact atomic free-center branches, and actual coherent source/extraction maps still have to be assembled in the complete SU(4) return.
