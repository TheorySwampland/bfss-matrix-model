# Majorana singlet return

Repeated isotropic Majorana noise followed by singlet detection has an exact quantum return formula. Its mean waiting time is exponentially large not only for a constructed adjoint input, but also for the actual adjoint Gibbs state of the full nine-direction effective operator at every sufficiently small fixed positive source.

The same protocol supplies a positive conditional recovery estimate: full-\(C\) energy loss is bounded by the mean stopping time, while entropy loss needs only the entropy of the hitting time. The exponential waiting result prevents a uniform short-mean implementation of that criterion by this memoryless protocol. It does not exclude polynomial success probability at a bounded stopping horizon, postselection, or a protocol that adapts its channel to previous outcomes.

The [entry](../ENTRY.md) was reread in full. The construction combines the exact return argument and stopping estimate developed with the parent branch. It uses the actual Clifford module, the [CAR comparison](charged-creation-comparison.md), and the operator normalization in [effective charge bound](effective-charge-edge.md). No scalar replacement of \(C\) is made.

## Channel and stopping rule

Fix \(n\ge2\), and put

\[
d=n^2-1,\qquad
L=16d,\qquad
\mathcal F_n=\Lambda(\mathbb C^8\otimes\mathfrak{sl}_n\mathbb C),
\qquad D=\dim\mathcal F_n=2^{8d}.
\tag{1}
\]

Write the normalized Majoranas as \(\gamma_j\), \(1\le j\le L\), so that \(\{\gamma_i,\gamma_j\}=2\delta_{ij}\). Define the trace-preserving, unital, Hilbert–Schmidt self-adjoint channel

\[
\Phi(A)=\frac1L\sum_{j=1}^L\gamma_jA\gamma_j.
\tag{2}
\]

Let \(P\) be the gauge-singlet projector, \(m_0=\operatorname{Tr}P\), and \(Q=I-P\). The surviving and detected operations are

\[
\mathcal E(A)=Q\Phi(A)Q,\qquad
\mathcal R(A)=P\Phi(A)P.
\tag{3}
\]

At every step, apply the same channel \(\Phi\), measure \(\{P,Q\}\), and stop on the first \(P\) outcome. For an initial density \(\rho\), let \(\tau\ge1\) be this first detection time. Then

\[
\sigma_k=\mathcal E^k(\rho),\qquad
p_k=\operatorname{Tr}\sigma_k=\Pr(\tau>k),\qquad
M(\rho):=\mathbb E_\rho\tau=\sum_{k\ge0}p_k.
\tag{4}
\]

When \(M(\rho)<\infty\), the normalized output is

\[
\rho_{\rm out}=\sum_{k\ge0}\mathcal R(\sigma_k).
\tag{5}
\]

The individual random Majorana labels are discarded by the channel. Only the first hitting time is retained in the entropy argument below.

## Full effective energy and entropy

For the full operator \(C=\sum_{I=1}^9\sum_aB_{Ia}^2\), its scalar Clifford component is \(36nd\), and its remaining component has degree four. Therefore

\[
\Phi(C)-C=\frac{36nd\,I-C}{2d},
\qquad
0\le C\le240nd\,I,
\qquad [C,P]=0.
\tag{6}
\]

In particular,

\[
-102n\,I\le\Phi(C)-C\le18n\,I.
\tag{7}
\]

Freeze each detected branch at its detection time. At finite horizon \(K\), the expected stopped \(C\)-value changes at step \(k<K\) by exactly

\[
\operatorname{Tr}\sigma_k[\Phi(C)-C].
\]

Indeed the \(P,Q\) measurement leaves the expectation of \(C\) unchanged, because \(C\) commutes with both projectors. Summing (7) and then letting \(K\to\infty\) gives

\[
\boxed{
\operatorname{Tr}(\rho C)-102nM(\rho)
\le
\operatorname{Tr}(\rho_{\rm out}C)
\le
\operatorname{Tr}(\rho C)+18nM(\rho).
}
\tag{8}
\]

All operators are bounded at fixed rank. The surviving branch has weight \(p_K\to0\), so it contributes no terminal-energy remainder.

There is a smaller entropy allowance than recording every noise label. At each step the unital channel increases the entropy of the normalized active branch. Projective detection with its outcome recorded also increases entropy; previous detected branches are left unchanged. Hence the joint state consisting of the system and the finite hitting-time flag has entropy at least \(S(\rho)\) at every finite horizon.

Finite mean implies finite hitting-time entropy. Passing to the full flag, and then discarding that flag, gives

\[
\boxed{
S(\rho_{\rm out})\ge S(\rho)-H(\tau).
}
\tag{9}
\]

For completeness, the entropy of the finite-horizon joint state is the Shannon entropy of its branch weights plus the weighted branch entropies. The surviving branch contributes at most \(p_K\log D\), apart from its Shannon term. Both vanish in the limit. The detected conditional entropies are bounded by \(\log m_0\), and finite \(H(\tau)\) controls the remaining Shannon tail. Thus the finite-horizon monotonicity passes to (9).

Among laws on the positive integers of mean \(M\ge1\), the geometric law maximizes entropy. This follows by nonnegativity of relative entropy against that geometric law. Consequently

\[
H(\tau)
\le M\log M-(M-1)\log(M-1)
\le\log(eM),
\tag{10}
\]

with \(0\log0=0\).

Let \(m_{\rm ad}\) be the adjoint multiplicity in \(\mathcal F_n\), and use multiplicity traces

\[
z_{\rm ad}(a)=\operatorname{Tr}_{A_{\rm ad}}e^{aC},
\qquad
z_0(a)=\operatorname{Tr}_{P\mathcal F_n}e^{aC}.
\]

Take the invariant full-isotypic adjoint Gibbs input

\[
\rho_{\rm ad}(a)=
\frac{P_{\rm ad}e^{aC}}{d\,z_{\rm ad}(a)}.
\tag{11}
\]

Its entropy includes the adjoint carrier term \(\log d\). Applying the singlet Gibbs variational principle to (8)–(9) proves, for \(a\ge0\),

\[
\boxed{
\log\frac{z_{\rm ad}(a)}{z_0(a)}
\le
102an\,M(\rho_{\rm ad}(a))
+H(\tau)-\log d.
}
\tag{12}
\]

At \(a=u/n\), a bound \(M(\rho_{\rm ad}(u/n))=o(n^2)\) would therefore give a subplanar upper comparison, using (10). This is a concrete sufficient recovery criterion for the full operator. The following results show that this particular memoryless channel does not satisfy it uniformly, even at small positive \(u\).

## Exact return formula

First,

\[
\mathcal E(I)=Q,\qquad (I-\mathcal E)I=P.
\tag{13}
\]

There is no nonzero surviving fixed operator. To see this directly, \(\mathcal E^k(I)\) decreases to a positive limit \(A\), with \(\mathcal E(A)=A\) and \(A=QAQ\). Taking traces in that fixed-point equation gives

\[
\operatorname{Tr}[P\Phi(A)]=0.
\]

Positivity then implies that \(\Phi(A)\) is supported in \(Q\), so \(\Phi(A)=A\). The Hilbert–Schmidt identity

\[
\frac1L\sum_j\|[\gamma_j,A]\|_{\rm HS}^2
=2\left(\operatorname{Tr}A^2-\operatorname{Tr}[A\Phi(A)]\right)
\tag{14}
\]

forces \(A\) to commute with every Majorana. They generate the full matrix algebra on the irreducible Clifford module, so \(A\) is scalar. Its support in \(Q\) forces \(A=0\).

Telescoping (13) consequently proves the operator identity

\[
\boxed{\sum_{k\ge0}\mathcal E^k(P)=I.}
\tag{15}
\]

The convergence is in norm at fixed finite rank. It also implies that every input eventually hits the singlet sector. Indeed a positive map has operator norm \(\|\mathcal E^k(I)\|\), which tends to zero; some power is a strict contraction, giving geometric convergence thereafter.

A Majorana transforms in the adjoint, so \(\gamma_jP\) has adjoint range and \(P\gamma_jP=0\). Thus

\[
\rho_1=\Phi(P/m_0)=\mathcal E(P/m_0)
\tag{16}
\]

is a normalized, gauge-invariant adjoint density. From (15),

\[
\boxed{
\mathbb E_{P/m_0}\tau=\frac D{m_0},
\qquad
M(\rho_1)=\frac D{m_0}-1,
\qquad
\sum_{k\ge0}\mathcal E^k(\rho_1)=\frac Q{m_0}.
}
\tag{17}
\]

The first expectation is a first return: the starting state is singlet, while the first noise step always leaves that sector.

The entire first-hit output can also be evaluated:

\[
\sum_{k\ge0}\mathcal R\mathcal E^k(\rho_1)
=\mathcal R(Q/m_0)=P/m_0.
\tag{18}
\]

Here \(\mathcal R(I)=P\) and \(\mathcal R(P)=0\). Thus this excursion returns exactly to the maximally mixed singlet density.

It begins at a controlled full-\(C\) mean. The known singlet value \(\mu_0=(192/5)nd\), together with (6), gives

\[
\operatorname{Tr}(\rho_1C)
=\left(1-\frac1{2d}\right)\mu_0+18n
=\mu_0-\frac65n.
\tag{19}
\]

This equals the established free adjoint mean. The exponential time below is therefore an obstruction for an actual adjoint state with the natural first effective moment.

## Exponentially small singlet fraction

The free Fock character is nonnegative. After division by \(D\), its Haar integral is

\[
\frac{m_0}{D}
=
\mathbb E_{U(n)}
\prod_{i<j}
\cos^{16}\frac{\theta_i-\theta_j}{2}.
\tag{20}
\]

The use of \(U(n)\) instead of \(SU(n)\) is valid because the integrand is unchanged by a common phase. Put \(Y(U)=|\operatorname{Tr}U|^2\). On \(Y\le n^2/2\),

\[
\frac1{\binom n2}\sum_{i<j}
\cos^2\frac{\theta_i-\theta_j}{2}
=
\frac{n^2-2n+Y}{2n(n-1)}
\le\frac34.
\]

Arithmetic–geometric mean therefore bounds the integrand in (20) by \((3/4)^{4n(n-1)}\).

For the complementary event, the Haar trace moments obey

\[
\mathbb E_{U(n)}Y^k
=\sum_{\substack{\lambda\vdash k\\\ell(\lambda)\le n}}
(f^\lambda)^2
\le k!.
\tag{21}
\]

This is the Schur–Weyl decomposition of \((\mathbb C^n)^{\otimes k}\), followed by character orthogonality; \(f^\lambda\) is the corresponding symmetric-group multiplicity, and the unrestricted sum of its squares is \(k!\).

Choose \(k=\lfloor n^2/4\rfloor\ge1\). Markov's inequality and \(k!\le k^k\) give

\[
\Pr(Y>n^2/2)\le2^{-\lfloor n^2/4\rfloor}.
\]

Consequently

\[
\boxed{
\frac{m_0}{D}
\le
\left(\frac34\right)^{4n(n-1)}
+2^{-\lfloor n^2/4\rfloor}
\le2^{\,1-d/4},
\qquad
\frac D{m_0}\ge2^{\,d/4-1}.
}
\tag{22}
\]

For the last inequality, \((3/4)^4<1/2\), \(n(n-1)\ge d/4\), and \(\lfloor n^2/4\rfloor\ge d/4\). The estimate is deliberately unoptimized.

## Actual adjoint Gibbs input

The long mean in (17) transfers to the actual maximally mixed adjoint state. Separate the Majorana index as \((\alpha,a)\), with \(1\le\alpha\le16\), \(1\le a\le d\). Gauge invariance and the uniqueness of the invariant bilinear form on the adjoint give

\[
P\gamma_{\alpha a}\gamma_{\alpha b}P=\delta_{ab}P.
\tag{23}
\]

The coefficient is fixed by \(\gamma_{\alpha a}^2=I\). Hence, for each fixed \(\alpha\),

\[
Q_\alpha=\sum_a\gamma_{\alpha a}P\gamma_{\alpha a}
\]

is the orthogonal projection onto \(d\) mutually orthogonal copies of the singlet space, all inside the adjoint isotypic space. In particular,

\[
\Phi(P)=\frac1{16d}\sum_\alpha Q_\alpha
\le\frac1dP_{\rm ad}.
\tag{24}
\]

The free character comparison gives \(m_{\rm ad}\le d\,m_0\). Therefore, with \(\rho_{\rm ad}(0)=P_{\rm ad}/(d\,m_{\rm ad})\),

\[
\rho_1\le\frac{m_{\rm ad}}{m_0}\rho_{\rm ad}(0)
\le d\,\rho_{\rm ad}(0).
\]

The hitting-time functional \(M\) is positive and linear on unnormalized positive inputs. Equations (17) and (22) prove

\[
\boxed{
M(\rho_{\rm ad}(0))
\ge\frac{D-m_0}{m_{\rm ad}}
\ge\frac{D/m_0-1}{d}
\ge\frac{2^{d/4-1}-1}{d}.
}
\tag{25}
\]

For a positive source \(a=u/n\), equation (6) gives the operator comparison

\[
\rho_{\rm ad}(u/n)\ge e^{-240ud}\rho_{\rm ad}(0).
\tag{26}
\]

Indeed \(e^{aC}\ge I\), while \(z_{\rm ad}(a)\le m_{\rm ad}e^{240and}\). Positivity of \(M\) then yields

\[
\boxed{
M(\rho_{\rm ad}(u/n))
\ge
e^{-240ud}\frac{2^{d/4-1}-1}{d}.
}
\tag{27}
\]

For every fixed

\[
0\le u\le u_*<\frac{\log2}{960},
\tag{28}
\]

the lower bound grows exponentially in \(d=n^2-1\), uniformly over that interval. Thus the short-mean criterion following (12) fails on the actual full-\(C\) adjoint Gibbs input throughout a nonzero positive-source interval.

## Scope of the obstruction

The mean-time conclusion does not exclude polynomial bounded-horizon success. In fact the input (16) has an immediate return probability

\[
\Pr_{\rho_1}(\tau=1)
=\frac{\operatorname{Tr}[\Phi(P)^2]}{m_0}
\ge\frac1L.
\tag{29}
\]

In the expansion of the square, every cross trace is nonnegative, and its \(L\) diagonal terms each equal \(m_0\). Equivalently, repeating the preceding Majorana reverses the first noise step.

The inputs in (16) and (11) are gauge invariant, and their averaged surviving states remain gauge invariant. Refining the detector to all gauge irreducible sectors, while continuing to use the same \(\Phi\) on every nonzero branch, therefore leaves the hitting probabilities unchanged: the additional nonselective irrep dephasing acts trivially. Feedback that changes the channel according to a recorded outcome is outside this argument.

The proved limitation concerns expected-cost recovery by this fixed isotropic noise followed by detection. It does not rule out a different completely positive recovery map, controlled Majorana choices, quantum amplitude amplification, bounded-time postselection with a separate conditioning estimate, or a finite-carrier construction. The complementary [Majorana frame calculation](majorana-frame-control.md) analyzes fixed discrete and Poisson horizons; its logarithmic Poisson window remains open. No same-source upper comparison for the full effective trace follows from the present protocol.
