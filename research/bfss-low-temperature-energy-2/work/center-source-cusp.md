# Center source cusp

A fixed two-dimensional center Clifford factor can have zero traced current and an \(O(N)\) Hamiltonian-reset cost while its current-source pressure has a nonzero \(N^2\)-scale cusp. The example below retains a canonical kinetic supercharge, \(C^2=W\), the exact source-square identity, and the internal identities \(\{Q_i,C\}=0\), \([Q_i,G]=0\). Thus those algebraic properties and a subplanar reset cost do not themselves give a uniform current-cumulant modulus.

This is an auxiliary one-coordinate model, not a BFSS Hamiltonian or a counterexample to the proposition. Its center potential deliberately pins the coordinate at distance \(N\). The [entry](../ENTRY.md) was read in full. The point of comparison is the gap retained in [centroid center frame](centroid-center-frame.md#remaining-scope) and the source requirement in [current entropy transfer](current-entropy-transfer.md#tilted-interaction-defect-on-one-hilbert-space).

## Canonical model

Let \(p=-i\partial_x\) on \(L^2(\mathbb R)\), and use four Hermitian Clifford generators satisfying \(\{\gamma_a,\gamma_b\}=2\delta_{ab}\). An explicit representation on \(\mathbb C^2\otimes\mathbb C^2\) is

\[
\gamma_1=\sigma_x\otimes I,
\quad \gamma_2=\sigma_y\otimes I,
\quad \gamma_3=\sigma_z\otimes\sigma_x,
\quad \gamma_4=\sigma_z\otimes\sigma_y.
\tag{1}
\]

The first tensor factor is the center Clifford factor. Define

\[
f_N(x)=\frac{x^2-N^2}{2},
\qquad Q_i=N\gamma_3,
\qquad Q_r=\gamma_1p+\gamma_2f_N(x),
\qquad Q=Q_i+Q_r,
\qquad C=x\gamma_1,
\qquad W=x^2.
\tag{2}
\]

All identities start on the Schwartz core. The polynomial potentials below give the usual self-adjoint, semibounded confining realizations. Direct Clifford multiplication gives

\[
\boxed{
C^2=W,\qquad
\{Q,C\}=px+xp=:G,\qquad
\{Q_i,C\}=0,\qquad
[Q_i,G]=0,\qquad
\{Q_i,Q_r\}=0.
}
\tag{3}
\]

In particular, the full internal source-commutator reduction holds exactly:
\([Q^2+sW,C]=[Q_r^2+sW,C]\).
There is no moving-frame error in this example.

Put

\[
H_{N,s}=Q^2+sW,
\qquad
H_{N,s}^{\rm c}
=p^2+f_N(x)^2+N^2+sx^2,
\qquad s>0.
\]

Since \(f_N'(x)=x\),

\[
\boxed{
H_{N,s}=H_{N,s}^{\rm c}-ix\gamma_1\gamma_2
=H_{N,s}^{\rm c}+x\sigma_z\otimes I.
}
\tag{4}
\]

The normalized partial trace \(\mathbb E_c\) over the first Clifford factor therefore satisfies \(\mathbb E_cH_{N,s}=H_{N,s}^{\rm c}\). Both operators have finite ordinary heat trace at every positive inverse temperature.

The ordinary current is

\[
J=i[Q,C]=1+A_N,
\qquad
A_N=2xf_N(x)T+2NxS,
\quad T=i\gamma_2\gamma_1,
\quad S=i\gamma_3\gamma_1.
\tag{5}
\]

Here \(T^2=S^2=I\), \(\{T,S\}=0\), and \(\mathbb E_cT=\mathbb E_cS=0\). Thus

\[
\boxed{\mathbb E_cJ=1,\qquad \mathbb E_cA_N=0.}
\tag{6}
\]

The exact source-square identity is also present:

\[
H_{N,s}+aJ
=(Q+iaC)^*(Q+iaC)+(s-a^2)W.
\tag{7}
\]

The coordinate reflection is not broken by a shifted potential. If \(R_xu(x)=u(-x)\) and \(U=(\sigma_x\otimes I)R_x\), then \(UQU^*=-Q\), \(UCU^*=-C\), and \(UH_{N,s}U^*=H_{N,s}\). The scalar probe \(x\) is odd. These identities do not identify the model with the BFSS centroid geometry.

## Reset cost

The potential difference in (4) is unbounded, but it has a small form budget at the relevant scale. The pointwise estimates

\[
|x|\le N+\frac{|x^2-N^2|}{N}
=N+\frac{2|f_N(x)|}{N}
\le N+\frac{f_N(x)^2+1}{N}
\]

give

\[
\boxed{
\pm(H_{N,s}-H_{N,s}^{\rm c})
\preceq N+\frac{H_{N,s}^{\rm c}+1}{N}.
}
\tag{8}
\]

Consequently every state with \(\langle H_{N,s}^{\rm c}\rangle=O(N^2)\) has reset-energy cost \(O(N)\). The center Clifford dimension is two, independently of \(N\). There is no growing fermionic dimension hidden in this estimate.

## Exact pressure limit

Fix \(\beta,s>0\), and define

\[
\sigma_N=\frac{e^{-\beta H_{N,s}^{\rm c}}}
{\operatorname{Tr}e^{-\beta H_{N,s}^{\rm c}}},
\qquad
F_N(\theta)=\frac1{N^2}
\log\operatorname{Tr}\exp(\log\sigma_N+\theta A_N).
\tag{9}
\]

All real source values define finite heat traces: the source is at most cubic in \(x\), whereas the leading scalar potential is \(x^4/4\). Equation (6) gives

\[
F_N(0)=0,\qquad F_N'(0)=0.
\tag{10}
\]

Nevertheless,

\[
\boxed{
\lim_{N\to\infty}F_N(\theta)=2|\theta|
\qquad (|\theta|<\beta).
}
\tag{11}
\]

To prove the upper bound, write \(a=|\theta|/\beta\). The two anticommuting matrices in (5) show that the least eigenvalue of the multiplication potential in \(H_{N,s}^{\rm c}-(\theta/\beta)A_N\) is

\[
V_{N,a}(x)
=f_N(x)^2+N^2+sx^2
-2a|x|\sqrt{f_N(x)^2+N^2}.
\tag{12}
\]

For \(a\le a_0<1\), set \(u=f_N(x)/N\); then \(x^2/N^2=1+2u/N\) and \(u\ge-N/2\). Concavity of the square root yields \(|x|/N\le1+u/N\), so

\[
\begin{aligned}
\frac{V_{N,a}(x)}{N^2}
&\ge1+s+u^2-2a\sqrt{1+u^2}
-\frac{2(s+a)|u|+2au^2}{N}\\
&\ge1+s-2a
 +\left(1-a-\frac{2a}{N}\right)u^2
 -\frac{2(s+a)|u|}{N}.
\end{aligned}
\tag{13}
\]

The second line uses \(\sqrt{1+u^2}\le1+u^2/2\). Absorbing the last linear term, for all sufficiently large \(N\), gives constants \(c,C>0\), depending only on \(a_0,s\), such that

\[
V_{N,a}(x)
\ge N^2(1+s-2a)+c f_N(x)^2-C.
\tag{14}
\]

Min–max trace comparison followed by the scalar Golden–Thompson bound gives

\[
\begin{aligned}
\operatorname{Tr}
e^{-\beta H_{N,s}^{\rm c}+\theta A_N}
&\le
4e^{-\beta N^2(1+s-2a)+\beta C}
\operatorname{Tr}_{L^2}e^{-\beta(p^2+cf_N^2)}\\
&\le
\frac{4e^{-\beta N^2(1+s-2a)+\beta C}}
{\sqrt{4\pi\beta}}
\int_{\mathbb R}e^{-\beta c f_N(x)^2}\,dx.
\end{aligned}
\tag{15}
\]

The integral is at most \(C_{\beta,c}/N\): for \(x\ge0\), one has \(|x^2-N^2|\ge N|x-N|\), and the negative half line is identical. Its logarithm is \(o(N^2)\).

For the matching lower bound, use the normalized Gaussian

\[
\phi_N(x)=\left(\frac N\pi\right)^{1/4}
e^{-N(x-N)^2/2}
\]

and a unit Clifford vector with \(S\)-eigenvalue \(\operatorname{sgn}\theta\). Anticommutation implies that its \(T\)-expectation is zero. Direct Gaussian moments give

\[
\begin{aligned}
\langle H_{N,s}^{\rm c}\rangle
&=(1+s)N^2+N+\frac{s}{2N}+\frac{3}{16N^2},\\
\theta\langle A_N\rangle&=2|\theta|N^2.
\end{aligned}
\tag{16}
\]

The scalar Jensen bound for the spectral measure of the exponent therefore proves

\[
\log\operatorname{Tr}
e^{-\beta H_{N,s}^{\rm c}+\theta A_N}
\ge-\beta(1+s)N^2+2|\theta|N^2-O_{\beta,s}(N).
\tag{17}
\]

Taking \(\theta=0\) in the same bounds gives
\(N^{-2}\log\operatorname{Tr}e^{-\beta H_{N,s}^{\rm c}}\to-\beta(1+s)\). Subtracting this limit from (15)–(17) proves (11).

## Free-center comparison

The corresponding free-center source can be solved exactly. This identifies a concrete additional property that changes the conclusion. Let \(Q_i\) be a self-adjoint operator on an internal Hilbert space, and let \(\Gamma\) be a Hermitian involution with \(\{\Gamma,Q_i\}=0\). Suppose the required heat traces of \(Q_i^2\) are finite. On \(L^2(\mathbb R)\) tensored with that space set

\[
Q=\Gamma p+Q_i,\qquad C=\Gamma x,\qquad
H_s=Q^2+sC^2=p^2+sx^2+Q_i^2.
\]

Put \(K=iQ_i\Gamma\), so that \(K^2=Q_i^2\) and \([K,Q_i^2]=0\). The centered current is \(A=i[Q,C]-1=2xK\). For \(a=\theta/\beta\),

\[
\boxed{
H_s-aA
=p^2+s\left(x-\frac a sK\right)^2
+\left(1-\frac{a^2}s\right)Q_i^2.
}
\tag{18}
\]

The operator \(U_a=\exp[-i(a/s)Kp]\) is unitary by the joint spectral calculus for the commuting operators \(K,p\), and \(U_axU_a^*=x-aK/s\). It therefore proves the exact ordinary trace identity, for \(|\theta|<\beta\sqrt s\),

\[
\boxed{
\operatorname{Tr}e^{-\beta H_s+\theta A}
=Z_{\rm osc}(\beta,s)\,
Z_i\!\left(\beta-\frac{\theta^2}{\beta s}\right),
\qquad
Z_i(b)=\operatorname{Tr}e^{-bQ_i^2}.
}
\tag{19}
\]

No boundedness assumption on \(Q_i\) is needed beyond the stated heat traces and the strong anticommutation relation. If \(N^{-2}\langle Q_i^2\rangle_b\le M\) on the displayed inverse-temperature interval, then

\[
0\le\frac1{N^2}
\log\operatorname{Tr}\exp(\log\rho_s+\theta A)
\le \frac{M\theta^2}{\beta s},
\tag{20}
\]

where \(\rho_s\) is the original product Gibbs density. This is a uniform quadratic modulus obtained from a genuine free bosonic center and an internal energy envelope. It is not a consequence of the center Clifford dimension alone, and it does not establish that a BFSS center reference has the product form used in (18).

## Consequence for the transfer argument

There is no \(N\)-uniform bound \(F_N(\theta)\le K\theta^2\) on a fixed neighborhood of zero. More generally, there is no \(N\)-uniform source modulus \(F_N(\theta)\le\omega(|\theta|)\) with \(\omega(h)=o(h)\). Either bound would contradict (11), even though every finite-\(N\) centered derivative in (10) vanishes.

The example retains the exact internal cancellation and needs only one center Clifford factor. Its source instability is carried by the product of an \(O(N)\) internal supercharge and an \(O(N)\) center coordinate. An \(O(N)\) reset-energy budget does not suppress that \(O(N^2)\) observable.

The additional feature introduced here is a center potential with wells at \(\pm N\). This feature is not established for BFSS and must not be imported into it. In a free-center product reference, completing the center oscillator square instead produces a quadratic change in the internal inverse temperature. A successful BFSS transfer can therefore still exploit a controlled center-coordinate pressure, the sign or geometry of its actual interaction, or a direct signed current identity. The present calculation only excludes obtaining the needed modulus from low Clifford dimension, the listed supercharge identities, and reset-energy size alone.
