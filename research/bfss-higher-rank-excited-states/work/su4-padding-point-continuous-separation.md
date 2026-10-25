# SU(4) padding point and continuous separation

Date: 2026-10-25. Batch: 097. Status: on the original relative-padding frontier, both ground-current corners have positive compact source placement using only the established moments below \(5/2\). The finite removed positive band has the corresponding stronger placement. A genuine child-energy gap controls every higher point branch together with the high continuous part. The exact remaining spectral corner is a low continuous-to-continuous current with its literal geometric multiplier. This is a separation of the original transition equation, not a replacement of its geometric current. The unit [entry](../ENTRY.md) was reread in full.

## Literal transition and supplied field

Keep the notation and full nonreal reconstruction of [global fine frame deficit](su4-global-fine-frame-deficit.md):

\[
K=H_2+T_{18},\qquad Y=(x,y),\qquad
r=\langle Y\rangle,\qquad
\rho=\langle B,Y\rangle,\qquad q=1-P_2^+,
\]
\[
a=J^*\zeta u,\qquad a_\pi=J^*p^2u,\qquad
(K-z)qa_\pi=\mathcal G_\pi+q\mathcal C a,
\qquad \mathcal C=[K,\Omega],\quad \Omega=\pi^2.
\tag{1}
\]

The fixed positive projection contains every positive \(H_2\) point energy through \(M\), and \(z=E\pm i\eta\), \(E\in I=[E_{\min},E_{\max}]\Subset(0,M)\). For the supplied original coupled norm \(N\),
\[
\|a\|_{\mathcal V_{-1}}+\|a_\pi\|_{\mathcal V_{-1}}
+\|\mathcal G_\pi\|_{\mathcal Y_\sigma}\le CN,
\qquad \tfrac12<\sigma<1,
\]
where \(\mathcal V_s\) and \(\mathcal Y_s=(\mathcal V_{-s})^*\) are the actual total-radius form scales of \(K\).

The current considered here is the original relative-padding transition with

\[
|B|\asymp\varepsilon r,\qquad \rho\asymp r\asymp R,
\qquad |d\Omega|\le CR^{-1},\quad |d^2\Omega|\le CR^{-2}
\tag{2}
\]

on its derivative support. The geometric \(\varepsilon>0\) is fixed; constants may depend on it. The point estimates below require the child-tail support in (2). An additional center-angular padding current whose support includes bounded \(B\) is not assigned these estimates. If the original boundary is decomposed into several pieces, apply the result to its literal piece (2), retaining the other pieces in their existing slots. Original partition companions of order \(R^{-2}\) on this frontier have the same or stronger bounds and remain included.

The source \(\mathcal G_\pi\) and \(N\) retain
\[
(H_4-z)u=Ar_a+I_{\rm phys}r_s,\qquad
r_a=M_d^{-1}(\xi-j^\sharp f),\qquad
r_s=\mathcal S_Af-jM_d^{-1}\xi.
\]
No old residual is identified with either global residual. The original source Gram, finite probe and all physical and spectral caps are unchanged.

## Actual finite point input

Let
\[
G=\mathbf1_{\{0\}}(H_2),\qquad P_+=P_2^+.
\]
The ground rank is finite by [SU(2) zero resolvent](su2-zero-resolvent.md), and may be zero. The accepted [zero-mode moment](zero-mode-moment.md), equation (1), gives

\[
\|\rho_B^m\iota_0\|<\infty,\qquad
Q_{2,\alpha}\iota_0=0,\qquad 0\le m<5/2,
\tag{3}
\]

for the finite ground inclusion \(\iota_0\), where \(\rho_B=\langle B\rangle\). This uses no endpoint moment, asymptotic ground profile, or ground-state existence assumption. The complete original positive inclusion \(\iota_+\), including every charge-related multiplicity, satisfies
\[
\|\rho_B^m\iota_+\|
+\|\rho_B^mQ_{2,\alpha}\iota_+\|<\infty
\]
for every fixed \(m\), by [SU(2) positive eigenfunction decay](su2-positive-eigenfunction-decay.md), equations (1)–(4).

The total critical graph supplies the required outer coefficient graph. For \(T=G\) or \(P_+\), write \(c_T(Y)=\iota_T^*a\). Then

\[
\|c_T\|_{H^1_{-1}(Y)}
\le C_T\|a\|_{\mathcal V_{-1}}.
\tag{4}
\]

For example,
\(\rho/r\le C\rho_B\), so weighted Cauchy–Schwarz uses only the first child moment in extracting \(r^{-1}c_T\). The same argument applies to every center derivative. These derivatives are part of the complete product graph; no ordinary child kinetic estimate is needed. The point projection is applied in its literal order, after any original physical multiplier in \(a\).

## Both point-current corners

Let \(S^2=K\) be one complete physical product charge, with its actual graded child and center factors. In form pairing,
\[
\mathcal C=S[S,\Omega]+[S,\Omega]S.
\]
On (2), \([S,\Omega]\) is a matrix multiplier of size \(R^{-1}\). For a finite point inclusion with moment \(m\), the annular tail of both its vector and its child charge is \(O(R^{-m})\). Therefore

\[
\|\mathcal C\iota_T c\|_{\mathcal V^*;\,R}
\le C_{T,m}R^{-1-m}\|c\|_{H^1(Y;\,R)}.
\tag{5}
\]

The first charge-product term is paired against the full form test; the second contains only the stated child charge image and the actual center derivative of \(c\). This is the finite-point tail mechanism used in [old point difference source](su4-old-point-difference-source.md), equations (7)–(10), now with the actual \(H_2\) point factor and total critical input.

Combining (4)–(5) and summing the bounded-overlap annuli gives

\[
\boxed{
\mathcal C G:\mathcal V_{-1}\longrightarrow\mathcal Y_t
\quad\text{compactly for }0\le t<5/2.
}
\tag{6}
\]

Indeed choose \(t<m<5/2\). The exterior norm on radius \(R\) is \(O(R^{t-m})\). On a bounded region the finite coefficient without its derivative uses local \(H^1_Y\to L^2_Y\) compactness; the differentiated coefficient has local Hilbert output followed by the compact local Hilbert-to-form-dual inclusion. The finite physical profiles and charge images preserve these factorizations.

The output-ground corner is also controlled:

\[
\boxed{
G\mathcal C:\mathcal V_{-1}\longrightarrow\mathcal Y_t
\quad\text{compactly for }0\le t<5/2.
}
\tag{7}
\]

To see the precise weights, take \(v\in\mathcal V_{-t}\). Ground extraction gives
\(\|\iota_0^*v\|_{H^1_{-t}(Y)}\le C_t\|v\|_{\mathcal V_{-t}}\)
using the ground moment of order \(t\). Pairing (5) against \(a\in\mathcal V_{-1}\) costs \(R^tR\), so the remaining factor is \(R^{t-m}\). Reflection uses \(\mathcal C^*=-\mathcal C\). For a literal localized current piece, its reflected zeroth-order partition companion is retained; its \(R^{-2}\) coefficient has the same child-tail support and a stronger estimate. The same local factorizations prove compactness.

Every ground-to-continuous and continuous-to-ground entry of the current is consequently retained in (6)–(7). No bounded weighted map for the entire infinite point projection has been asserted. Replacing \(G\) by the finite \(P_+\) gives both compact maps for every fixed finite \(t\), because those profiles have every fixed spatial and charge moment. The same holds for any fixed spectral multiplier of this finite band.

There is also an exact useful ground diagonal identity:
\[
G[K,\Omega]G=[T_{18},G\Omega G].
\tag{8}
\]
The child-current part vanishes here. If the relative padding is one on the inner cone, then \(G\Omega G-G\) has matrix norm \(O(r^{-2m})\), and its first two center derivatives have sizes \(O(r^{-1-2m})\) and \(O(r^{-2-2m})\), for every \(m<5/2\). Both ground factors lie on the same tail in this matrix pairing. This stronger coefficient estimate is not promoted to a full physical ground moment of order \(5/2\) or higher.

## Gapped high child component

The larger original extraction \(a=J^*\zeta u\), not only \(a_\pi\), has a weight-zero equation. Write
\[
\zeta u=Ja+g,\qquad
\Delta=J^*H_4J-K,\qquad
\mathcal M=Q_{\rm f}H_4J.
\]
The exact original equation gives

\[
\boxed{
(K-z)a=S_\zeta,\qquad
S_\zeta=J^*\zeta F-\Delta a-\mathcal M^*g
+J^*[H_4,\zeta]u,\qquad
\|S_\zeta\|_{\mathcal Y_0}\le CN.
}
\tag{9}
\]

Here \(F=Ar_a+I_{\rm phys}r_s\). The bounds are the same original ones used in the global fine-frame note: the bulk defect has gain two, the complete genuine-fast coefficient is in its unweighted form graph, and the slow homogeneous cutoff current has the ordinary weight-zero placement from the critical graph. Its actual fixed-fast, potential-gate and bounded-core companions keep their already established positive placements. Thus (9) uses neither regularity of \(a\) nor a new inverse on a general weight-zero boundary source.

Choose \(\delta>0\) with \(E_{\max}+3\delta<M\), and a real smooth child cutoff
\[
\ell=1\text{ on }[0,E_{\max}+\delta],\qquad
0\le\ell\le1,\qquad
\operatorname{supp}\ell\cap[0,\infty)
\subset[0,E_{\max}+2\delta).
\]
Put \(h=1-\ell(H_2)\). This is an exact proof decomposition of the unchanged field. No original cap is replaced, and these new spectral factors will not be commuted through \(\Omega\).

On the support of \(h\), \(H_2\ge E_{\max}+\delta\). The joint spectral theorem therefore gives

\[
\sup_{\substack{E\in I\\0<|\eta|\le1}}
\|(K-E-i\eta)^{-1}h\|_{\mathcal Y_0\to\mathcal V_0}
\le C_{\delta,I}.
\tag{10}
\]

Its scalar bound is
\[
\sup_{\lambda\in\operatorname{supp}h,\ \tau\ge0}
\frac{\lambda+\tau+1}{|\lambda+\tau-E-i\eta|}
\le C_{\delta,I}.
\]
Every point and continuous branch in this high child subspace is included. In particular no weighted estimate for the sum of all higher point projections is used.

On the original nonreal Hilbert cores, form uniqueness and (9) identify

\[
\boxed{
a_{\rm h}:=ha=(K-z)^{-1}hS_\zeta,\qquad
\|a_{\rm h}\|_{\mathcal V_0}\le CN.
}
\tag{11}
\]

The bound extends this actual range by completion. This is a gapped inverse on its specified spectral slot, not the unpenalized weight-zero boundary inverse excluded in the global fine-frame note. The ordinary charge-current estimate now improves to

\[
\|\mathcal C a_{\rm h}\|_{\mathcal Y_1}\le CN.
\tag{12}
\]

For \(t<1\), the current map \(\mathcal V_0\to\mathcal Y_t\) is compact: its exterior tail has \(R^{t-1}\), and its localized first-order current is compact into the form dual. This assertion concerns the current, not compactness of the whole gapped response in its unweighted form graph.

## Exact low continuous remainder

Define, in their actual child spectral slots,

\[
P_\ell=\ell(H_2)P_+,\qquad
L_{\rm c}=\ell(H_2)-G-P_\ell.
\tag{13}
\]

The support of \(\ell\) is below \(M\), so \(L_{\rm c}\) is exactly the filtered continuous child operator. It need not be an idempotent. The useful identities are

\[
1=G+P_\ell+L_{\rm c}+h,\qquad
q=G+L_{\rm c}+qh.
\tag{14}
\]

The physical charge functional calculus bounds \(\ell(H_2)\) on the fixed form and dual scales of weight at most one; see [SU(2) continuous channel](su2-continuous-channel.md), equations (16)–(17), and reflection and interpolation. The total radius has the same uniform bounded child gradient, and the center derivatives commute with this child multiplier. The finite ground moments and finite positive profiles give the corresponding boundedness for \(G\), \(P_\ell\), and hence \(L_{\rm c}\). This proves the needed weighted maps from the finite formula (13), without requiring weighted boundedness of the entire continuous or infinite point projection.

The ground-output equation and (7) give, for every \(1/2<t<1\),
\[
Ga_\pi=(K-z)^{-1}G(\mathcal G_\pi+\mathcal C a),
\qquad
\|Ga_\pi\|_{\mathcal V_{-t}}\le C_tN.
\]
For the positive source exponents, use the smaller of the supplied \(\sigma\) and \(t\), still greater than one half, in the complete product LAP. The ground branch is the actual positive-energy free center response, including its full multiplicity; it is not deleted.

The high output is also controlled:
\[
qha_\pi=(K-z)^{-1}qh(\mathcal G_\pi+\mathcal C a),
\qquad
\|qha_\pi\|_{\mathcal V_0}\le CN.
\]
Here \(\mathcal C a\in\mathcal Y_0\) is precisely the established ordinary current bound, and (10) applies directly.

For the only remaining component, (1) and (14) give exactly

\[
\boxed{
(K-z)L_{\rm c}a_\pi
=\mathcal F_{\rm c}
+L_{\rm c}\mathcal C L_{\rm c}a,
}
\]
\[
\mathcal F_{\rm c}
=L_{\rm c}\mathcal G_\pi
+L_{\rm c}\mathcal C(G+P_\ell)a
+L_{\rm c}\mathcal C a_{\rm h},
\qquad
\boxed{\|\mathcal F_{\rm c}\|_{\mathcal Y_\sigma}\le CN.}
\tag{15}
\]

Equations (6), (12), and the finite positive-band estimate supply the second and third terms. The ground-output equation already retained all reverse cross terms, including \(G\mathcal C L_{\rm c}a\). The high output contains all higher point-to-low and low-to-higher-point returns, with their actual continuous companions. Thus (15) omits no point/continuous matrix entry.

On the original nonreal cores, the complete selected reconstruction is

\[
\boxed{
qa_\pi
=Ga_\pi+qha_\pi
+(K-z)^{-1}\mathcal F_{\rm c}
+(K-z)^{-1}L_{\rm c}\mathcal C L_{\rm c}a.
}
\tag{16}
\]

The first three terms have the regular bounds just proved. All uses of the complete product LAP are in their positive-source domain. The last term denotes only the actual inherited nonreal family and remains the unresolved spectral corner. Strong same-side convergence of a varying source is still required in its stated source norm before asserting strong convergence of its propagated term. Compact point-current sources converge strongly along weakly convergent bounded critical fields, but this does not supply convergence of an unrelated part of \(\mathcal G_\pi\).

## Literal scattering-conjugated corner

Let \(\mathbb W_\pm=W_\pm\otimes1_Y\) be the accepted complete continuous child wave operator, and put
\(\ell_b=\ell(T_b)\) in its free child coefficient space. Then
\(L_{\rm c}=\mathbb W_\pm\ell_b\mathbb W_\pm^*\), and the remaining ordered current satisfies

\[
\boxed{
\mathbb W_\pm^*L_{\rm c}[K,\Omega]L_{\rm c}\mathbb W_\pm
=\ell_b
[T_b+T_{18},\,\mathbb W_\pm^*\Omega\mathbb W_\pm]
\ell_b.
}
\tag{17}
\]

The multiplier is still the conjugate of the original physical padding. It has not become a scalar function of free child position. Formula (17) isolates a bounded low child-energy region in the actual continuous sector while retaining that geometric operator and its differentiated current.

This spectral separation is independent of the direct \(211\)-to-\(1111\) geometric comparison. It supplies actual positive estimates for every finite-point corner and a genuine gap estimate for all higher points, rather than assuming their absence or extra ground decay. It leaves the low continuous corner in (15)–(17) to the literal common-refinement or conjugated-geometric-current analysis. The full original residual/source system and every spectral branch remain in the displayed equations.
