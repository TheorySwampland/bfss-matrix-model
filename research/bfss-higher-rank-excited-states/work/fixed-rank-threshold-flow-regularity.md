# Fixed-rank threshold flow regularity

Date: 2026-10-20. Batch: 062. Status: actual weighted charge-domain and fractional true-flow regularity for every bounded-energy physical eigenvector, including zero and inherited thresholds. The new input is the accepted all-rank \(s<5/2\) moment theorem; no strict threshold current or threshold resolvent estimate is assumed. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Theorem

Fix \(n<\infty\), \(M<\infty\), and a physical eigenvector
\(H_n\psi=E\psi\), \(0\le E\le M\). Write \(\rho=\langle X\rangle\), let \(\mathcal Q_n\) be the complete physical joint charge domain, and let \(G_n\) be the accepted self-adjoint complete true-flow generator.

For every \(0\le b<1\),

$$
\boxed{
\rho^bG_n\psi\in\mathcal Q_n,\qquad
\|\rho^bG_n\psi\|_{\mathcal Q_n}
\le C_{n,M,b}\|\psi\|.
}
\tag{1}
$$

For every \(0\le c<1/2\), its ordinary Cartesian derivative satisfies

$$
\boxed{
\|\rho^c\nabla(G_n\psi)\|
\le C_{n,M,c}\|\psi\|.
}
\tag{2}
$$

Consequently, for every \(0<\delta<2/3\),

$$
\boxed{
\psi\in D(\langle G_n\rangle^{1+\delta}),\qquad
\|\langle G_n\rangle^{1+\delta}\psi\|
\le C_{n,M,\delta}\|\psi\|.
}
\tag{3}
$$

These constants have no lower positive energy endpoint. The statements concern the actual physical operator and its complete child dynamics. No spectral projection is inserted into the charge graph.

The accepted inputs are the [fixed-rank inherited-threshold moment theorem](fixed-rank-inherited-threshold-moment.md), especially its equations (1) and (22), and the [complete true-flow and charge commutator construction](su5-refinement-flow-compatibility.md). The latter applies at every fixed rank despite its rank-five filename.

## Actual first-order coefficient

Suppress \(n\) for the proof. The true-flow generator is

$$
G=-i\left(V(X)\cdot\nabla+\tfrac12\operatorname{div}V(X)\right),
\qquad
V=X+b_0(X),
\qquad b_0,Db_0,D^2b_0\ \text{bounded}.
\tag{4}
$$

Its flow preserves the physical joint charge graph. For each physical charge,

$$
C_\alpha=i[G,Q_\alpha]:
\mathcal Q\longrightarrow\mathcal H
\quad\text{is bounded}.
\tag{5}
$$

Every \(Q_\alpha\) has constant first-order Clifford coefficients and a multiplication part. Therefore the first-order coefficients of \(C_\alpha\) involve only \(DV\) and are bounded. Its multiplication part need not be bounded, but commutes with every scalar weight. For a scalar smooth \(w\),

$$
[Q_\alpha,w]=\mathsf a_\alpha\cdot\nabla w,\qquad
[C_\alpha,w]=\mathsf c_\alpha(X)\cdot\nabla w,
\qquad
|\mathsf a_\alpha|+|\mathsf c_\alpha(X)|\le C_n.
\tag{6}
$$

Fixed numerical and imaginary factors are included in these matrix coefficients. Equation (6) is a differential identity for the actual charges and field. In particular, it does not infer a weighted bound for an arbitrary operator solely from its unweighted graph bound.

## Weighted eigenvector graph

The accepted moment theorem gives

$$
\|\rho^a\psi\|\le C_{n,M,a}\|\psi\|,
\qquad 0\le a<5/2.
\tag{7}
$$

The same statement applies to \(Q_\alpha\psi\), which is an eigenvector at the same energy and has norm \(\sqrt E\,\|\psi\|\). At zero it vanishes. Hence no division by \(\sqrt E\) is needed below.

Use bounded increasing weights
\(w_R=\rho^a(1+\rho/R)^{-a}\) for \(a>0\), and \(w_R=1\) for \(a=0\). They satisfy \(w_R\le\rho^a\) and
\(|\nabla w_R|\le C_a\rho^{a-1}\). The exact charge product rule gives

$$
Q_\alpha(w_R\psi)
=w_RQ_\alpha\psi+[Q_\alpha,w_R]\psi.
\tag{8}
$$

Both terms converge in \(\mathcal H\) as \(R\to\infty\), by (6)–(7) and the same moment bound on the charge partner. Closedness of the charges therefore proves

$$
\rho^a\psi\in\mathcal Q,\qquad
\|\rho^a\psi\|_{\mathcal Q}
\le C_{n,M,a}\|\psi\|,
\qquad 0\le a<5/2.
\tag{9}
$$

The estimate is for the complete charge graph. It makes no assertion that an arbitrary vector in that graph has a separate unweighted kinetic expectation.

For eigenvectors, the separate weighted kinetic estimate follows from their equation. Write
\(H=-\Delta/2+\mathcal U+\mathcal Y\), where
\(\mathcal U\ge0\) and \(\mathcal Y\ge-C_n\rho\).
The exact eigenvector IMS identity is

$$
q[w_R\psi]
=E\|w_R\psi\|^2+
\tfrac12\||\nabla w_R|\psi\|^2.
\tag{10}
$$

If \(0\le a<2\), the moment \(a+1/2<5/2\) pays the Yukawa lower bound. Applying the physical form decomposition first with compact cutoffs, and then taking their limit, yields

$$
\|\rho^a\nabla\psi\|
+\|\mathcal U^{1/2}\rho^a\psi\|
\le C_{n,M,a}\|\psi\|,
\qquad 0\le a<2.
\tag{11}
$$

All these estimates apply to any unnormalized charge partner, with its own Hilbert norm on the right.

## Weighted commutator source

Applying (5) to \(\rho^a\psi\), and using (6), gives the actual weighted source bound

$$
\begin{aligned}
\rho^a C_\alpha\psi
&=C_\alpha(\rho^a\psi)
-[C_\alpha,\rho^a]\psi,\\
\|\rho^a C_\alpha\psi\|
&\le C_{n,M,a}\|\psi\|,
\qquad 0\le a<5/2.
\end{aligned}
\tag{12}
$$

For rigor, use \(w_R\) in the first line. Equation (9) gives convergence of \(w_R\psi\) in \(\mathcal Q\); the second commutator in (6) converges in \(\mathcal H\). The resulting Hilbert limit equals \(\rho^aC_\alpha\psi\) as a local distribution. Thus (12) does not assume that multiplication by an unbounded weight preserves the range of an unspecified graph operator.

The accepted moment theorem already gives \(\psi\in D(G)\). It also gives \(Q_\alpha\psi\in D(G)\), since that vector is a same-energy eigenvector. Let \(U_t=e^{itG}\). The actual charge-flow differentiability on \(\mathcal Q\) implies

$$
U_{-t}Q_\alpha U_t\psi
=Q_\alpha\psi-tC_\alpha\psi+o(t)
\quad\text{in }\mathcal H.
\tag{13}
$$

Consequently,

$$
Q_\alpha\frac{U_t-1}{t}\psi
\longrightarrow iGQ_\alpha\psi-C_\alpha\psi.
\tag{14}
$$

The difference quotient itself converges to \(iG\psi\) in \(\mathcal H\). Closedness of every physical charge proves

$$
\boxed{
G\psi\in\mathcal Q,\qquad
Q_\alpha G\psi
=GQ_\alpha\psi+iC_\alpha\psi.
}
\tag{15}
$$

This is an actual complete-charge source identity at every inherited threshold. At zero energy it reads \(Q_\alpha G\psi=iC_\alpha\psi\). It does not identify \(G\psi\) as an eigenvector or assert that it lies in \(D(H)\).

## Weighted flow derivative

For \(0\le b<1\), (4) and (11), with \(a=b+1<2\), give

$$
\|\rho^bG\psi\|
\le C_n\bigl(\|\rho^{b+1}\nabla\psi\|
+\|\rho^b\psi\|\bigr)
\le C_{n,M,b}\|\psi\|.
\tag{16}
$$

The same estimate holds for \(GQ_\alpha\psi\), with an extra factor \(\sqrt E\) in the right side. Equations (12) and (15) therefore give

$$
\|\rho^b Q_\alpha G\psi\|
\le C_{n,M,b}\|\psi\|,
\qquad 0\le b<1.
\tag{17}
$$

Apply the bounded weight product rule to \(g=G\psi\in\mathcal Q\), and remove the truncation using (16)–(17). The extra term
\([Q_\alpha,\rho^b]g\) is bounded by \(C_b\rho^{b-1}|g|\), which is square integrable. This proves (1).

To obtain an ordinary derivative, one must still pay the negative Yukawa term. For any physical \(u\) with \(\rho^c u\in\mathcal Q\) and \(\rho^{c+1/2}u\in\mathcal H\), compact cutoff approximation and the form lower bound give

$$
\|\rho^c\nabla u\|^2
\le C_{n,c}\left(
\|\rho^c u\|_{\mathcal Q}^2
+\|\rho^{c+1/2}u\|^2
+\|\rho^{c-1}u\|^2
\right).
\tag{18}
$$

Indeed the form first controls \(\nabla(\rho^c u)\); the last term pays the derivative of the scalar weight. No eigenvalue equation for \(u\) is needed in this step.

Take \(u=g\). If \(0\le c<1/2\), (1) pays the first term, and (16) with \(b=c+1/2<1\) pays the second. This proves (2). The strict inequality \(c<1/2\) is the precise loss in this separate kinetic estimate.

## Fractional true-flow derivative

Let \(\chi\) be a smooth radial cutoff equal to one near the origin, and put \(g_R=\chi(\rho/R)g\), \(R\ge2\). Since \(g\) has the ordinary local \(H^1\) regularity just proved, compact smooth approximation places \(g_R\) in the actual core closure \(D(G)\).

Fix \(0<b<1\) and \(0\le c<1/2\). Equations (16), (2), and \(|V|\le C_n\rho\) imply

$$
\begin{aligned}
\|g-g_R\|&\le C R^{-b}\|\rho^b g\|,\\
\|Gg_R\|&\le C_{n,c}
\bigl(R^{1-c}\|\rho^c\nabla g\|+\|g\|\bigr).
\end{aligned}
\tag{19}
$$

The derivative of the cutoff costs only \(C_n|g|\), because it is supported where \(|V|/R\) is bounded. Unitarity and the generator theorem now give

$$
\begin{aligned}
\|(U_t-1)g\|
&\le2\|g-g_R\|+|t|\|Gg_R\|\\
&\le C_{n,M,b,c}
\left(R^{-b}+|t|R^{1-c}\right)\|\psi\|.
\end{aligned}
\tag{20}
$$

For \(0<|t|\le1/2\), choose \(R\) comparable with
\(|t|^{-1/(b+1-c)}\). Then

$$
\|(U_t-1)G\psi\|
\le C_{n,M,b,c}|t|^\beta\|\psi\|,
\qquad
\beta=\frac{b}{b+1-c}.
\tag{21}
$$

Letting \(b\) approach one and \(c\) approach \(1/2\) from below makes \(\beta\) approach \(2/3\). For any fixed \(\delta<2/3\), choose admissible \(b,c\) with \(\delta<\beta\).

The spectral theorem and Tonelli's theorem give, for \(0<\delta<1\),

$$
\||G|^\delta g\|^2
=c_\delta
\int_0^\infty
t^{-1-2\delta}\|(U_t-1)g\|^2\,dt,
\tag{22}
$$

where \(c_\delta>0\) is the reciprocal of
\(\int_0^\infty t^{-1-2\delta}|e^{it}-1|^2dt\).
Equation (21) makes the integral finite near zero; unitarity controls its tail. Since \(\psi\in D(G)\) and \(g=G\psi\), this proves (3).

The proof establishes every exponent strictly below \(2/3\), rather than an endpoint Besov or fractional-domain assertion at \(\delta=2/3\).

## Complete atom projection

Let \(P\) be the complete physical point projection on any fixed bounded energy band, including every threshold atom in that band. It is finite rank by the accepted all-rank first-moment theorem. Applying (3) to its finitely many eigenspaces gives

$$
\langle G\rangle^{1+\delta}P\in\mathcal B(\mathcal H),
\qquad 0<\delta<2/3.
\tag{23}
$$

The bound for a single eigenspace is uniform as its energy varies in \([0,M]\). For a band containing several distinct eigenspaces, a finite sum suffices; no quantitative point-count dependence is claimed here.

It follows that \(P\in C^1(G)\) and
\([G,P]=GP-(GP)^*\) is bounded and finite rank. More precisely,

$$
\boxed{
P\in C^{1,\delta}(G),\qquad
\|U_t[G,P]U_{-t}-[G,P]\|
\le C_{P,\delta}|t|^\delta,
\quad 0<\delta<2/3.
}
\tag{24}
$$

To see the norm bound directly, apply
\(\|(U_t-1)v\|\le C_\delta|t|^\delta\||G|^\delta v\|\)
to the finite-rank ranges of \(P\) and \(GP\), using (23), and take adjoints for the other terms. This proves a modulus for the commutator itself; mere membership of the atom vectors in \(D(G)\) would not give that conclusion.

Equations (1), (15), and (24) are available for actual inherited-threshold eigenvectors and their full projections. They supply the weighted source and projection regularity used by exact threshold-current compression. They do not assert a positive current constant at a threshold, a threshold LAP, or an increasing-energy bound.
