# SU(2) frozen stable singlet

Date: 2026-10-25. Batch: 105. The [entry](../ENTRY.md) was read fully, together with the second next step in [status](../STATUS.md). At the first positive neutral fast level, the common sixteen-charge stable space is exactly one Spin(8)-singlet line, and its total fermion parity is even. Thus the frozen stable mode from the preceding batch survives the stabilizer and parity restrictions. Its physical Weyl descent and actual varying-charge transport remain separate questions.

The accepted inputs are the [frozen charge construction](su2-ground-tail-charge-obstruction.md), the oscillator convention in [transverse occupation](su2-transverse-occupation.md), and the supplied [neutral fast oscillator](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). No preceding CAR construction is rerun. The new representation calculation also gives the stabilizer-singlet multiplicity at every positive neutral oscillator level. These deductions await independent review.

## Neutral level

Fix the scalar direction \(e=e_9\), and write the three irreducible real eight-dimensional Spin(8) representations as

\[
V=8_v,\qquad S=8_s,\qquad C=8_c.
\tag{FS1}
\]

The labels \(S,C\) are chosen so that the \(\Gamma^9=+1\) and \(-1\) components of the fast complex creation operator carry \(S\) and \(C\), respectively. Interchanging those labels changes none of the conclusions.

Use the actual oscillator polarization
\(c=(\theta^2+i\Gamma^9\theta^3)/\sqrt2\).
A residual color rotation in the \(2,3\) plane acts on \(c^\dagger\) by \(e^{i\varphi\Gamma^9}\), up to reversal of the common charge convention. Thus the two fermionic creation species have residual charges \(+1,-1\) and Spin(8) types \(S,C\). The two charged bosonic creation species both have type \(V\). The fast vacuum is neutral, even and a stabilizer singlet.

Let \(N=N_b+N_f\) denote the total oscillator excitation number, distinct from the fermionic number \(N_f\). The actual quadratic Hamiltonian is \(H_{\mathrm f}=\omega N\), with \(\omega=\sqrt2r\). Neutrality requires equal numbers of positive and negative charge excitations. Therefore

\[
N=2n,\qquad
\mathscr F_{2n}
\cong\mathscr U_n^{(+)}\widehat\otimes\mathscr U_n^{(-)},
\qquad
\mathscr F_{2n+1}=0,
\tag{FS2}
\]

where the hat keeps the fermion grading and

\[
\begin{aligned}
\mathscr U_n^{(+)}
&=\bigoplus_{k=0}^{\min(8,n)}
\Pi^k\operatorname{Sym}^{n-k}V\otimes\Lambda^kS,\\
\mathscr U_n^{(-)}
&=\bigoplus_{k=0}^{\min(8,n)}
\Pi^k\operatorname{Sym}^{n-k}V\otimes\Lambda^kC.
\end{aligned}
\tag{FS3}
\]

Here \(\Pi\) denotes odd parity and \(\Pi^2=1\). The level spaces include the complete neutral fast Hilbert eigenspace; no angular component or Clifford state has been selected within it.

## First positive level

At \(N=2\), there is one positive and one negative charge excitation. Hence

\[
\mathscr F_2^{\bar0}=(V\otimes V)\oplus(S\otimes C),
\qquad
\mathscr F_2^{\bar1}=(V\otimes C)\oplus(S\otimes V).
\tag{FS4}
\]

The elementary Spin(8) decompositions give

\[
\begin{aligned}
\mathscr F_2^{\bar0}
&=1\oplus28\oplus35_v\oplus8_v\oplus56_v,\\
\mathscr F_2^{\bar1}
&=8_s\oplus56_s\oplus8_c\oplus56_c.
\end{aligned}
\tag{FS5}
\]

In particular, \(\dim\mathscr F_2=256\). These are precisely the graded stabilizer restrictions of the complete slow Clifford module
\(\mathcal W=\mathcal F_{16}=44\oplus84\oplus128\):
\(44\) restricts to \(35_v\oplus8_v\oplus1\), \(84\) to \(56_v\oplus28\), and \(128\) to the second line of (FS5). Thus

\[
\mathscr F_2\cong\mathcal W|_{\operatorname{Spin}(8)}
\quad\text{as a graded representation}.
\tag{FS6}
\]

The accepted normalized fast charges on \(\mathscr F_2\) generate the complex Clifford algebra with sixteen generators. Its irreducible module has dimension \(256\), so this level is one irreducible Clifford copy. The accepted common-annihilator construction on
\(\mathscr F_2\widehat\otimes\mathcal W_{\mathrm s}\)
therefore has a one-dimensional stable kernel, denoted \(\mathscr K_2\).

Spin(8) rotates the sixteen annihilators among themselves and hence preserves \(\mathscr K_2\). A connected semisimple group has no nontrivial continuous one-dimensional character. Consequently

\[
\boxed{
\dim\mathscr K_2=1,\qquad
\mathscr K_2\cong\mathbf1
\quad\text{under Spin(8)}.
}
\tag{FS7}
\]

This proves stabilizer invariance without choosing a basis or a phase for the common vacuum.

There is also a direct parity conclusion. The central element \(-1\in\operatorname{Spin}(8)\), lying in the kernel of its vector action, acts by \(-1\) on each fast fermion creator and by \(+1\) on each boson creator. Since the fast vacuum is even and invariant, it acts as fast fermion parity. On the slow Clifford module it acts by \(+1\) on \(44\oplus84\) and by \(-1\) on \(128\), which is slow fermion parity. Thus its action on the full fast/slow product is total fermion parity. Every stabilizer singlet is therefore even, and in particular

\[
\boxed{\mathscr K_2\subset\mathscr H^{\bar0}.}
\tag{FS8}
\]

Residual torus neutrality was imposed in (FS2). Equations (FS7)–(FS8) remove the stabilizer and parity reservations left by the preceding frozen construction. They do not themselves compute the physical Weyl action or solve a radial transport equation.

## Complete stable multiplicity

For \(n\ge1\), the normalized fast charges on \(\mathscr F_{2n}\) again generate the same Clifford algebra. Spin(8) acts on those generators as \(S\oplus C\), exactly as on the slow radial Clifford generators. Its lift is fixed by the actual action and by the reference copy (FS6). The Clifford commutant therefore gives a graded multiplicity representation \(\mathscr M_n\) such that

\[
\mathscr F_{2n}\cong\mathcal W\widehat\otimes\mathscr M_n.
\tag{FS9}
\]

One way to see the group action is to implement the generator rotation on \(\mathcal W\), then remove that implementation from the action on \(\mathscr F_{2n}\). The remainder commutes with the entire Clifford algebra and hence acts on \(\mathscr M_n\). There is no additional continuous scalar character of Spin(8).

After tensoring with the complete slow Clifford module, the common annihilators act on the two \(\mathcal W\) factors. Their reference kernel is the even trivial line (FS7)–(FS8). Thus the actual frozen stable kernel, with its grading and stabilizer action, is

\[
\boxed{\mathscr K_{2n}\cong\mathscr M_n.}
\tag{FS10}
\]

This identifies the required quotient representation, including the spin lift and parity. It does not replace the full fast eigenspace by a singlet before applying the charges.

## Character formula

The following representation-ring calculation gives \(\mathscr M_n\) explicitly. Put

\[
h_j=\operatorname{Sym}^jV,\qquad
\mathcal H_j=h_j-h_{j-2},
\qquad h_j=\mathcal H_j=0\quad(j<0).
\tag{FS11}
\]

For \(j\ge0\), \(\mathcal H_j\) is the traceless symmetric tensor representation. Define

\[
\begin{aligned}
T_n&=\mathcal H_{n-1}+Vh_{n-4}-\mathcal H_{n-5},\\
Z_n^+&=C(h_{n-3}+h_{n-5})-Sh_{n-4},\\
Z_n^-&=S(h_{n-3}+h_{n-5})-Ch_{n-4}.
\end{aligned}
\tag{FS12}
\]

Intermediate differences in this calculation are virtual characters; positivity of each intermediate expression is not assumed. Let
\(D_V(t)=\sum_{j=0}^8(-t)^j\Lambda^jV\).
The exterior-power identities
\(\Lambda^2S=\Lambda^2V=28\),
\(\Lambda^3S=56_s\), and
\(\Lambda^4S=35_v\oplus35_c\),
together with their dual-degree counterparts, give the exact factorization

\[
\begin{aligned}
\sum_{j=0}^8(\Pi t)^j\Lambda^jS-D_V(t)
={}&(V+\Pi S)\bigl[
t+t^3(\Pi C-1)\\
&\hspace{30mm}+t^4(V-\Pi S)
+t^5(\Pi C-1)+t^7\bigr].
\end{aligned}
\tag{FS13}
\]

For example, the coefficient of \(t^3\) uses
\((V+\Pi S)(\Pi C-1)=56_v+\Pi56_s\);
the coefficient of \(t^4\) uses
\((V+\Pi S)(V-\Pi S)=35_v-35_s\).
Multiplication by \(D_V(t)^{-1}=\sum_{j\ge0}h_jt^j\) proves

\[
[\mathscr U_n^{(+)}]=(V+\Pi S)(T_n+\Pi Z_n^+),
\qquad
[\mathscr U_n^{(-)}]=(V+\Pi C)(T_n+\Pi Z_n^-).
\tag{FS14}
\]

Since
\([\mathcal W]=(V+\Pi S)(V+\Pi C)\),
equations (FS2), (FS9) and (FS14) imply

\[
\boxed{
[\mathscr K_{2n}]
=(T_n+\Pi Z_n^+)(T_n+\Pi Z_n^-).
}
\tag{FS15}
\]

The cancellation can be justified separately for ordinary characters and supercharacters. In each case the nonzero character of the corresponding reference Clifford module is a Laurent polynomial on a maximal torus, where the character ring has no zero divisors. Thus no cancellation in a ring with an unchecked parity zero divisor is being used.

## Singlet count

The four central characters of Spin(8) form a Klein four group; write the three nontrivial ones as \(v,s,c\), with \(sc=v\). All terms in \(T_n\) have central character \(v^{n-1}\). The two \(Z\) expressions have characters \(s v^n\) and \(c v^n\). Therefore \(Z_n^+Z_n^-\) has character \(v\), and the odd terms in (FS15) have spinorial central characters. None can contain the trivial representation. It follows that

\[
\boxed{
m_n:=\dim\mathscr K_{2n}^{\operatorname{Spin}(8)}
=\langle T_n,T_n\rangle_{\operatorname{Spin}(8)},
\qquad
\mathscr K_{2n}^{\operatorname{Spin}(8)}
\text{ is entirely even}.
}
\tag{FS16}
\]

Here the tensor representations in \(T_n\) are self-dual. The inner product is the sum of the squares of their irreducible multiplicities.

For completeness, set
\(\mathcal L_\ell=V_{(\ell,1,0,0)}\) for \(\ell\ge1\), so that
\(V\mathcal H_\ell=\mathcal H_{\ell+1}\oplus\mathcal H_{\ell-1}\oplus\mathcal L_\ell\).
The first five \(T_n\) are

\[
T_1=\mathbf1,\quad
T_2=\mathcal H_1,\quad
T_3=\mathcal H_2,\quad
T_4=\mathcal H_3\oplus\mathcal H_1,\quad
T_5=\mathcal H_4\oplus\mathcal H_2\oplus\mathcal L_1.
\tag{FS17}
\]

For the remaining levels, harmonic decomposition of the single symmetric power in (FS12) gives, with empty sums omitted,

\[
\begin{aligned}
T_{2k+4}
={}&\mathcal H_{2k+3}\oplus\mathcal H_{2k+1}
\oplus\mathcal H_{2k-1}
\oplus2\!\bigoplus_{j=0}^{k-2}\mathcal H_{2j+1}
\oplus\bigoplus_{j=1}^{k}\mathcal L_{2j},
&&k\ge1,\\
T_{2k+5}
={}&\mathcal H_{2k+4}\oplus\mathcal H_{2k+2}
\oplus\mathcal H_{2k}
\oplus2\!\bigoplus_{j=1}^{k-1}\mathcal H_{2j}
\oplus\mathcal H_0
\oplus\bigoplus_{j=0}^{k}\mathcal L_{2j+1},
&&k\ge1.
\end{aligned}
\tag{FS18}
\]

Every summand displayed with a distinct highest weight is inequivalent. Equations (FS16)–(FS18) yield the closed count

\[
\boxed{
m_1=m_2=m_3=1,\qquad
m_4=2,\qquad m_5=3,\qquad
m_n=\left\lfloor\frac{5n}{2}\right\rfloor-11
\quad(n\ge6).
}
\tag{FS19}
\]

For orientation:

| Total neutral level \(N=2n\) | \(2\) | \(4\) | \(6\) | \(8\) | \(10\) | \(12\) | \(14\) | \(16\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Stable Spin(8)-singlet multiplicity | \(1\) | \(1\) | \(1\) | \(2\) | \(3\) | \(4\) | \(6\) | \(9\) |
| Total fermion parity | even | even | even | even | even | even | even | even |

These are exact frozen stabilizer multiplicities. No numerical character enumeration or finite occupation truncation is used.

## Scope

The first positive neutral level has a unique even stabilizer-singlet stable line. Higher positive neutral levels also contain even stable stabilizer singlets, with (FS19) giving their multiplicity. This removes an algebraic stabilizer obstruction to the frozen stable branch. Physical Weyl compatibility, the varying fast-section connection, the actual first-order transport equation and matching through the compact core are not inferred from these representation statements. They remain necessary before obtaining any actual rapidly decreasing ground vector or a counterexample to ground-tail injectivity.
