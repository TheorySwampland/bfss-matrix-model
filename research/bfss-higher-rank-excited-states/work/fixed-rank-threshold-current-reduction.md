# Fixed-rank threshold current reduction

Date: 2026-10-20. Batch: 062. Status: exact finite point-space removal from the actual complete current at every fixed rank, including zero and inherited-threshold atoms, followed by a compact Hölder correction that removes the compact lower-bound error on the continuous complement. The new eigenvector flow regularity supplies the finite-rank correction's regularity under the original geometric flow. No strict positive commutator or limiting absorption estimate at a cluster threshold is assumed or concluded. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full on this continuation; the forum is closed and there is no partner unit.

## Actual setting

Fix a rank and a finite energy range, and write \(H=H_n\), \(G=G_n\), and \(\rho=\langle X\rangle\). The self-adjoint \(G\) generates the accepted actual complete balanced flow. Retain the actual energy-filtered current

$$
A=A_0+D,\qquad
A_0=\overline{F(H)GF(H)},\qquad
D=D^*\in\mathcal B,\qquad
B=i[H,A]\in\mathcal B,\qquad H\in C^1(A).
\tag{1}
$$

Here \(F\) is real, smooth, and compactly supported. The bounded correction \(D\) has compact Hamiltonian-energy support. The [complete-child construction](fixed-rank-complete-child-current.md) supplies these operators and their actual lift regularity. In particular, for some \(0<\gamma\le1\),

$$
\begin{aligned}
\|e^{itG}De^{-itG}-D\|&\le C|t|^\gamma,\\
M_\zeta:=\zeta(H)B\zeta(H),\qquad
\|e^{itG}M_\zeta e^{-itG}-M_\zeta\|
&\le C_\zeta|t|^\gamma,\qquad |t|\le1,
\end{aligned}
\tag{2}
$$

whenever the compact smooth \(\zeta\) is supported inside the plateau \(F=1\). This regularity includes spectral intervals containing cluster thresholds. Threshold exclusion was needed for strict positivity, not for (2).

Let

$$
P=\sum_{\lambda\in\mathcal E}P_\lambda,\qquad q=1-P,
\tag{3}
$$

where \(\mathcal E\) is a finite collection of actual energies and each \(P_\lambda\) is the complete physical eigenspace projection. In the complete-band application, \(P\) includes every point state on a specified larger spectral support, including zero and every inherited-threshold state. Its rank is finite by the [all-rank point-finiteness theorem](fixed-rank-global-current-first-moment.md).

The [inherited-threshold moment theorem](fixed-rank-inherited-threshold-moment.md) already gives \(\operatorname{Ran}P\subset D(G)\). The stronger [threshold flow regularity](fixed-rank-threshold-flow-regularity.md) gives the fractional generator domain used below. The finite-dimensional statements may have constants depending on the chosen full point window; no angular component of its eigenspaces is omitted.

## Exact domain and current

Since \(H\in C^2(G)\), smooth spectral factors preserve \(D(G)\). Consequently
\[
\operatorname{Ran}P\subset D(G)\subset D(A_0)=D(A).
\]
The operator \(AP\) is therefore bounded finite rank. Its adjoint is the bounded extension of \(PA\) from \(D(A)\). Define

$$
\begin{aligned}
K_P&=-PA-AP+PAP,\\
A_\pi&=A+K_P=qAq\quad\text{on }D(A).
\end{aligned}
\tag{4}
$$

The correction \(K_P\) is bounded, self-adjoint, and finite rank. Thus \(A_\pi\) is self-adjoint on exactly \(D(A)\). The projection \(q\) preserves that domain, because \(Pu\in D(A)\) for every \(u\in\mathcal H\). On this domain,

$$
A_\pi P=0,\qquad PA_\pi=0,\qquad
qA_\pi=A_\pi q=A_\pi.
\tag{5}
$$

It follows that \(P\) and \(q\) strongly reduce \(A_\pi\), and \(A_\pi|_{q\mathcal H}\) is self-adjoint on \(D(A)\cap q\mathcal H\). The full operator is its direct sum with the zero generator on \(P\mathcal H\).

Let \(R_z=(H-z)^{-1}\), \(z\notin\mathbb R\). Since \(P\) commutes with \(R_z\), the exact identity on the generator domain is

$$
[R_z,A_\pi]=q[R_z,A]q.
\tag{6}
$$

Its bounded extension proves

$$
\boxed{
H\in C^1(A_\pi),\qquad
B_\pi=i[H,A_\pi]=qBq\in\mathcal B.
}
\tag{7}
$$

Equivalently \(i[R_z,A_\pi]=-R_zqBqR_z\). This resolvent argument does not introduce an unproved expression \(HAP\) to justify the current.

In the present filtered setting the correction also has compact energy support. Choose a real smooth compact \(\vartheta=1\) on \(\operatorname{supp}F\), the two energy supports of \(D\), and the finite set \(\mathcal E\). The three terms of (4) then give

$$
K_P=\vartheta(H)K_P\vartheta(H),\qquad
HK_P,\ K_PH\in\mathcal B,\qquad
i[H,K_P]=qBq-B.
\tag{8}
$$

All these statements apply when \(\lambda\in\mathcal E\) is an inherited threshold. Their proof uses the newly available eigenvector domain, not a positive-speed neighborhood of \(\lambda\).

The physical comparison of the original current is preserved:

$$
\langle A_\pi\rangle^r\rho^{-r}\in\mathcal B,
\qquad 0\le r\le1.
\tag{9}
$$

Indeed the endpoint follows from \(A_\pi\rho^{-1}=A\rho^{-1}+K_P\rho^{-1}\), and the intermediate powers follow by interpolation.

## Projection and correction regularity

For clarity, the finite-rank implication is stated for any available \(0<\delta<1\):

$$
\operatorname{Ran}P\subset D(\langle G\rangle^{1+\delta})
\quad\Longrightarrow\quad
P\in C^{1,\delta}(G).
\tag{10}
$$

Here \(C^{1,\delta}(G)\) means a bounded first commutator and a norm-\(\delta\)-Hölder orbit of that commutator. To prove (10), choose an orthonormal basis \(\psi_j\) of \(\operatorname{Ran}P\). The finite-rank commutator is

$$
[G,P]
=\sum_j\bigl(|G\psi_j\rangle\langle\psi_j|
-|\psi_j\rangle\langle G\psi_j|\bigr).
\tag{11}
$$

Each \(\psi_j\in D(G)\) has a Lipschitz vector orbit, while \(G\psi_j\in D(|G|^\delta)\) has a \(\delta\)-Hölder vector orbit by spectral calculus. Applying these estimates to the two factors of every rank-one term proves (10). In particular \(P\) has a Lipschitz norm orbit under \(G\).

The linked threshold flow theorem proves the left side of (10) for every \(0<\delta<2/3\), including all inherited-threshold atoms and zero. Thus this is the actual available range in (10)--(13), without an additional eigenvector regularity hypothesis.

The same argument gives the regularity of the actual correction in (4). Because \(F(H)\in C^2(G)\) and \(F(H)P\) is a finite linear combination of the same eigenspace vectors,

$$
A_0P=F(H)G F(H)P\in C^{0,\delta}(G).
\tag{12}
$$

No second generator derivative of a point state is used here. The factor \(G F(H)P\) has a \(\delta\)-Hölder finite-rank orbit, and the left spectral factor has a Lipschitz orbit. Also \(DP\in C^{0,\min\{\gamma,1\}}(G)\) by (2) and the Lipschitz orbit of \(P\). Thus, with \(\beta=\min\{\delta,\gamma\}>0\),

$$
\boxed{
AP,\ PA,\ PAP,\ K_P\in C^{0,\beta}(G).
}
\tag{13}
$$

The energy support (8) makes its Hamiltonian current equally regular. Indeed \(H\vartheta(H)\in C^2(G)\), and
\[
HK_P=(H\vartheta(H))K_P,\qquad
K_PH=K_P(\vartheta(H)H).
\]
The product rule proves \(i[H,K_P]\in C^{0,\beta}(G)\).

This is the additional information needed to lift \(D+K_P\) as a complete bounded child correction at the next rank. Bounded finite rank by itself would not have supplied a Hölder orbit under \(G\). The exact domain and current assertions (4)--(9), by contrast, only required \(\operatorname{Ran}P\subset D(G)\).

## Compressed flow

The compressed current retains the original localized Hölder exponent, without losing it to the exponent \(\beta\) of the correction. Since \(P\) commutes with every function of \(H\),

$$
M_{\zeta,\pi}
=\zeta(H)B_\pi\zeta(H)=qM_\zeta q.
\tag{14}
$$

The Lipschitz orbit of \(P\), the product rule, and (2) give

$$
\|e^{itG}M_{\zeta,\pi}e^{-itG}-M_{\zeta,\pi}\|
\le C_\zeta\bigl(|t|^\gamma+|t|\bigr).
\tag{15}
$$

Choose a slightly larger real smooth \(\chi=1\) on \(\operatorname{supp}\zeta\), supported in the plateau \(F=1\). The actual filtered generator satisfies

$$
A_0\chi(H)-\chi(H)G=F(H)[G,\chi(H)]\in\mathcal B.
\tag{16}
$$

Its domain statement and Duhamel's formula give
\[
\|e^{itA_0}\chi(H)-\chi(H)e^{itG}\|\le C_\chi|t|.
\]
Since \(M_{\zeta,\pi}=\chi(H)M_{\zeta,\pi}\chi(H)\), inserting this intertwiner at both endpoints transfers (15) to the \(A_0\)-flow.

Finally \(A_\pi=A_0+(D+K_P)\) is a bounded perturbation, so
\[
\|e^{itA_\pi}-e^{itA_0}\|\le |t|\,\|D+K_P\|.
\]
Combining these estimates gives

$$
\boxed{
\|e^{itA_\pi}M_{\zeta,\pi}e^{-itA_\pi}-M_{\zeta,\pi}\|
\le C_\zeta|t|^\gamma,\qquad 0<|t|\le1.
}
\tag{17}
$$

In particular its Dini integral with measure \(dt/t\) is finite. Because \(q\) strongly reduces \(A_\pi\), (17) is also the actual Hölder estimate under the restricted self-adjoint flow on \(q\mathcal H\). No formal compression of a unitary group is substituted for that flow.

An alternative proof starts with the original localized Dini estimate under \(A\): the finite projection belongs to \(C^1(A)\), because \(AP\) is bounded, and \(A_\pi-A\) is bounded. This proves preservation of Dini regularity without the stronger fractional-domain input. The geometric proof (10)--(17) additionally records the regularity needed by subsequent physical lifts.

## Canonical compact remainder

There is a further complete-band consequence of this exact threshold removal. Suppose the actual preliminary current on a compact plateau has

$$
B_\eta:=\eta(H)B\eta(H)
\ge\eta(H)^2g(H)+K-\epsilon\,\eta(H)^2,
\qquad K=K^*\in\mathcal K,\qquad g\ge0,
\tag{18}
$$

where \(\eta\) is smooth, compactly supported inside the plateau \(F=1\), and equals one on the admitted band; \(g\) is smooth on a neighborhood of that support. Assume \(P\) contains all complete point spaces on \(\operatorname{supp}\eta\). No regularity of the particular compact remainder \(K\) in (18) is required.

Define the bounded self-adjoint defect and its negative part by

$$
\begin{aligned}
R&=qB_\eta q-\eta(H)^2g(H)q
+\epsilon\,\eta(H)^2q,\\
C&=R_-=\tfrac12(|R|-R)\ge0.
\end{aligned}
\tag{19}
$$

Equation (18) gives \(R\ge qKq\). Consequently \(C\) is compact. For an elementary proof, the spectral projection of \(R\) on \((-\infty,-a]\) must be finite rank for every \(a>0\): an infinite orthonormal family in that subspace would have \(R\)-expectations at most \(-a\), while the compact \(qKq\)-expectations tend to zero, contradicting the lower bound. Approximating \(R_-\) by these finite-rank spectral truncations proves compactness.

The operator \(R\) annihilates \(P\) and has both energy endpoints in the compact support of \(\eta\). Functional calculus therefore gives

$$
C=qCq,\qquad
C=\vartheta_\eta(H)C\vartheta_\eta(H)
\tag{20}
$$

for any smooth \(\vartheta_\eta=1\) on that support.

This choice of compact error has automatic geometric regularity. Equation (14), smooth spectral calculus, and the Lipschitz orbit of \(P\) give \(R\in C^{0,\gamma}(G)\). For two bounded self-adjoint operators \(R_1,R_2\), the positive-square-root estimate gives
\[
\||R_1|-|R_2|\|
\le C\|R_1^2-R_2^2\|^{1/2}
\le C_R\|R_1-R_2\|^{1/2}
\]
on a fixed norm ball. One can obtain the first inequality directly from the resolvent integral for a positive square root, splitting its integration at \(\|R_1^2-R_2^2\|\). It follows that

$$
\boxed{
C\in\mathcal K\cap C^{0,\gamma/2}(G),\qquad
qB_\eta q\ge\eta(H)^2g(H)q
-\epsilon\,\eta(H)^2q-C.
}
\tag{21}
$$

Thus the construction does not silently assign regularity to an arbitrary compact Mourre remainder.

## Compact time correction

Average this canonical compact operator under the actual Hamiltonian:

$$
\begin{aligned}
C_T&=\frac1T\int_0^T e^{itH}Ce^{-itH}\,dt,\\
d_T&=-\int_0^T\left(1-\frac tT\right)e^{itH}Ce^{-itH}\,dt,\\
i[H,d_T]&=C-C_T.
\end{aligned}
\tag{22}
$$

These are compact self-adjoint operators with the same compact energy support, and they annihilate \(P\). The compact support makes the displayed current identity bounded. Since every atom on that support has been removed,

$$
\|C_T\|\longrightarrow0.
\tag{23}
$$

To see the norm convergence, approximate \(C\) by finite-rank operators on the continuous spectral subspace. For a rank-one term the squared Hilbert--Schmidt norm of its average is the integral of
\(\left|T^{-1}\int_0^T e^{it(\lambda-\mu)}dt\right|^2\)
against a product of nonatomic finite spectral measures. The diagonal has zero measure, so dominated convergence applies. Uniform boundedness of the averaging map then passes to \(C\).

Both \(d_T\) and \(i[H,d_T]\) have norm-\(\gamma/2\)-Hölder orbits under \(G\) for every fixed finite \(T\). Insert a slightly larger smooth energy factor at the endpoints of \(e^{itH}C e^{-itH}\). The factors \(e^{itH}\vartheta_\eta(H)\) belong to \(C^1(G)\), uniformly for \(0\le t\le T\), and (21) applies to the middle factor. This proves the assertion by the product rule and the finite integral. Its constants may depend on \(T\).

For any prescribed \(\varepsilon>0\), choose \(T<\infty\) with \(\|C_T\|\le\varepsilon\), and set

$$
\boxed{
A_*=A_\pi+d_T=A_0+(D+K_P+d_T),\qquad
A_*P=PA_*=0.
}
\tag{24}
$$

The operator is self-adjoint on \(D(A)\). On the admitted \(\eta=1\) band, (21)--(23) give

$$
\boxed{
i[H,A_*]\ge g(H)q-(\epsilon+\varepsilon)q.
}
\tag{25}
$$

The projection \(q\) still strongly reduces \(A_*\), and the physical comparison (9) still holds. All continuous spectral fibers remain, including those at inherited thresholds. The new correction \(K_P+d_T\) is compact, energy supported, and Hölder under the original geometric flow; the full bounded correction \(D+K_P+d_T\) has every exponent \(\min\{\delta,\gamma/2\}\), \(0<\delta<2/3\), and therefore remains eligible for the direct physical lift mechanism. Its localized Hamiltonian current is \(\gamma/2\)-Hölder under \(G\); repeating (16)--(17) transfers that modulus to the actual \(A_*\)-flow and supplies the required Dini condition.

Previously, threshold point states lacked a proved generator domain, and averaging the entire bounded current avoided an unjustified expression \(qAq\). Equations (4) and (24) now justify exact removal at those same atoms and permit averaging only a canonical compact remainder. The original geometric principal part is unchanged.

## Spectral scope

The exact reduced resolvent is
\[
q(H-z)^{-1}q
=(H-z)^{-1}
-\sum_{\lambda\in\mathcal E}\frac{P_\lambda}{\lambda-z}.
\]
The inherited-threshold moments also make each \(P_\lambda\) a bounded map from the physical weight space \(\mathcal H_{-s}\) to \(\mathcal H_s\) for \(s<5/2\). Thus this pole subtraction and the projection's behavior on those weighted spaces are genuine at inherited-threshold atoms.

Neither exact pole removal nor (25) makes \(g\) positive at a cluster threshold. A continuous child opening with zero center kinetic energy still has zero speed there. Consequently the present theorem establishes a realized reduced conjugate operator and its actual regularity at threshold, but supplies no reduced threshold LAP, threshold radiation injectivity, or positive-point-spectrum exclusion.
