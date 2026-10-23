# Gapped triangle cover

Status: an exact simultaneous cover of the pure three-creation channel over every retained triple of spectral bins, with a cubic norm independent of the number of bins. Its odd factor has norm \(C N^{3/2}/\mathsf L\), where \(\mathsf L\) is the bin spacing, rather than the smaller buffer scale \(R\). Combining this estimate with the actual-Gibbs Majorana KMS theorem gives a mass-integrable bound for the retained all-band channel when \(1/4<\alpha<\gamma<1/2\), with \(R=s^{-\alpha}\) and \(\mathsf L=s^{-\gamma}\).

The retained channel is identified exactly below. Triangles touching a buffer or repeating a bin, and the other current components, are not controlled by this result. In particular, the earlier Ward-field buffer estimate is not asserted to bound the omitted quartic triangle multiplier.

The [entry](../ENTRY.md) was read in full. This uses the single-matrix \(F_1\) polarization and the odd-factor convention of [smoothed Majorana coherent current](smoothed-majorana-coherent-current.md). It does not require a full-vector or full-Yukawa polarization, nor any derivative of the cubic odd factor. No forum or partner unit was used.

## Retained bin

Fix \(\mathsf L>4R>0\) and a shift \(\theta\in[0,\mathsf L)\). Let

\[
I_{k,\theta}=[\theta+k\mathsf L,\theta+(k+1)\mathsf L],
\qquad k\in\mathbb Z.
\]

Choose smooth functions \(0\le b_{k,\theta}\le1\), supported inside their respective bins, with supports of consecutive bins separated by at least \(2R\). At each real number at most one \(b_{k,\theta}\) is nonzero. Put

\[
p_{k,\theta}=b_{k,\theta}^2.
\tag{1}
\]

The functions may equal one on the retained plateau of each bin and vanish in its transition buffer. Their derivatives may depend on \(R\). Only their values and supports enter the cubic norm estimate.

In an eigenframe \(x=X_1=\operatorname{diag}(\lambda_1,\ldots,\lambda_N)\), define the symmetric cross-bin edge mask

\[
\eta_{ab}(x,\theta)
=\sum_{k\ne l}b_{k,\theta}(\lambda_a)b_{l,\theta}(\lambda_b),
\qquad \eta_{aa}=0.
\tag{2}
\]

Then \(0\le\eta_{ab}\le1\), and a nonzero edge has
\(|\lambda_a-\lambda_b|\ge2R\).
For an ordered color triangle \(\lambda_a<\lambda_b<\lambda_c\),

\[
\boxed{
\eta_{ab}\eta_{bc}\eta_{ac}
=
\begin{cases}
p_{k,\theta}(\lambda_a)p_{l,\theta}(\lambda_b)p_{m,\theta}(\lambda_c),
&k<l<m,\\
0,&\text{if two retained vertices share a bin or one is outside all supports}.
\end{cases}
}
\tag{3}
\]

The nonzero product has a unique ordered bin triple. It also has

\[
\boxed{\lambda_c-\lambda_a\ge\mathsf L.}
\tag{4}
\]

Indeed \(m-k\ge2\); the largest possible point in bin \(k\) and the smallest possible point in bin \(m\) are already separated by at least \(\mathsf L\). The buffers only increase that separation. This outer-edge bound is stronger than a bound on an individual adjacent cross-bin gap.

## Constant cubic trace

Let \(\Psi_\alpha\) be the original traceless Hermitian matrix fermion. Work in a \(\Gamma^1\) eigenbasis and put \(\varepsilon_\alpha=-\Gamma^1_{\alpha\alpha}\), matching the ascending-root creator convention. For each slow spin label \(\beta\), define the constant exterior cubic operator

\[
\mathcal T_\beta
=\frac18\sum_{\gamma:\,\varepsilon_\gamma=-\varepsilon_\beta}
\varepsilon_\gamma\,
\operatorname{Tr}_{\rm color}(\Psi_\gamma\Psi_\gamma\Psi_\beta).
\tag{5}
\]

The color trace in (5) is its degree-three Clifford part. For the displayed traceless colors and distinct spin labels it is already of that grade: the possible contraction of the two \(\gamma\) fermions is proportional to \(\operatorname{Tr}\Psi_\beta=0\).

The full cubic CAR estimate, with three-copy exterior decoupling for overlapping legs, gives

\[
\boxed{\|\mathcal T_\beta\|\le C_T N^{3/2}.}
\tag{6}
\]

Here and below \(C_T\) is a numerical constant depending only on the sixteen-spin convention. One way to obtain (6) is to decouple the three leg positions, apply the equal-dimension cubic bound with all three dimensions \(N\), and return by the norm-contractive exterior CAR map. This estimates one global trace; it does not sum separate estimates over color or bin triples.

At each \(x\), polarize the nonzero-frequency root fermions by \(F_1(x)\). Let \(\mathcal N_x\) count the corresponding fast quasiparticles and define the norm-contractive charge-three projection

\[
\mathscr P_{3,x}(B)
=\frac1{2\pi}\int_0^{2\pi}
e^{-3it}e^{it\mathcal N_x}B e^{-it\mathcal N_x}\,dt.
\tag{7}
\]

Because (5) has Clifford degree three, (7) retains exactly its all-creation part. Zero-frequency Cartan directions cannot contribute to charge three.

The sign in (5) fixes the color-trace orientation. For an ordered triangle and an opposite-sign pair \((\beta,\gamma)\), the raw trace has all-creation coefficient
\(\varepsilon_\gamma q_{abc;\beta\gamma}^\dagger\), where

\[
q_{abc;\beta\gamma}^\dagger
=d_{ab,\gamma}^\dagger d_{bc,\gamma}^\dagger
d_{ac,\beta}^\dagger.
\]

For one polarization the two \(\gamma\) entries are the short upper roots; for the opposite polarization their reversed order supplies the minus sign. Thus the \(\beta\) creator is always the outer root, and (5) gives coefficient \(q^\dagger/8\) in both cases.

## Simultaneous edge attenuation

On the fast one-particle space, multiply every root mode by \(\eta_{ab}\). This is a contraction. Its unital CAR attenuation acts on an all-creation polynomial by the corresponding exterior power, and is norm contractive. Denote this map by \(\Phi_{\eta,x}\), and put

\[
B_{\beta,\theta}(x)
=\Phi_{\eta,x}\bigl(\mathscr P_{3,x}(\mathcal T_\beta)\bigr).
\tag{8}
\]

Equivalently,

\[
B_{\beta,\theta}
=\frac18
\sum_{\substack{\lambda_a<\lambda_b<\lambda_c\\
\varepsilon_\gamma=-\varepsilon_\beta}}
\eta_{ab}\eta_{bc}\eta_{ac}\,
q_{abc;\beta\gamma}^\dagger.
\tag{9}
\]

Equations (6)–(8) give
\(\|B_{\beta,\theta}\|\le C_TN^{3/2}\), with no dependence on the number of active bins or the shift. A positive-definite Schur kernel on color matrices is not required: the contraction acts on the fermionic one-particle root space.

These definitions are intrinsic. The root attenuation is a function of the left and right spectral actions of \(x\); it is scalar on the corresponding degenerate root spaces. The positive-frequency projection changes discontinuously only at zero frequency, while the mask vanishes throughout \(|\lambda_a-\lambda_b|<2R\). Their product therefore has the smooth functional-calculus realization supplied by the smooth bin functions. No global eigenbasis is selected.

## Outer-edge inverse

Define the odd anti-Hermitian factor by the explicit retained-triangle formula

\[
\boxed{
K_{\theta,\beta}(x)
=\frac18
\sum_{\substack{\lambda_a<\lambda_b<\lambda_c\\
\varepsilon_\gamma=-\varepsilon_\beta}}
\frac{\eta_{ab}\eta_{bc}\eta_{ac}}{\lambda_c-\lambda_a}
\left(q_{abc;\beta\gamma}^\dagger-q_{abc;\beta\gamma}\right).
}
\tag{10}
\]

It satisfies the global bound

\[
\boxed{
\|K_{\theta,\beta}(x)\|
\le \frac{2C_TN^{3/2}}{\mathsf L}.
}
\tag{11}
\]

To prove (11), use the fact established after (7): each monomial has exactly one \(\beta\) creator, on the outer edge, and that creator has frequency \(\omega_\beta=\lambda_c-\lambda_a\ge\mathsf L\). On the \(\beta\)-spin modes apply another CAR attenuation with multiplier
\[
m_{\mathsf L}(\omega)=\min\{1,\mathsf L/\omega\},\qquad \omega>0.
\]
Its value at zero is immaterial for (8). It is a one-particle contraction. On every monomial of (9), its multiplier is exactly \(\mathsf L/(\lambda_c-\lambda_a)\). Thus

\[
K_{\theta,\beta}
=\frac1{\mathsf L}
\left[
\Phi_{\beta,m_{\mathsf L}}(B_{\beta,\theta})
-\Phi_{\beta,m_{\mathsf L}}(B_{\beta,\theta})^\dagger
\right],
\]

which proves (11).

The same inverse has a frequency-integral interpretation. The three-creation energy is
\(\omega_{ab}+\omega_{bc}+\omega_{ac}=2(\lambda_c-\lambda_a)\).
Therefore twice its positive-frequency Laplace inverse gives exactly the coefficient \(1/(\lambda_c-\lambda_a)\) in (10). An auxiliary smooth cutoff on the distinguished \(\beta\) leg, equal to one above \(\mathsf L\) and zero below \(\mathsf L/2\), leaves the retained operator unchanged and gives an integrable decay independent of the number of bins. The attenuation proof above gives the same bound directly.

The multiplier \(m_{\mathsf L}\) is used only to prove a norm estimate. The explicit expression (10), whose denominator stays away from zero on its support, defines the smooth physical operator. No derivative of \(m_{\mathsf L}\) or \(K_{\theta,\beta}\) is required in the thermal argument.

## Exact retained source

Let \(g_\theta\) be the smooth staircase probe used in the spectral-center construction and set

\[
v_\theta(x)=[g_\theta(x)]_0,\qquad
\zeta_{\theta,\beta}=v_\theta\cdot\psi_\beta,\qquad
\operatorname{Lip}(g_\theta)\le C_g\frac{\mathsf L}{R}.
\tag{12}
\]

It has at most linear growth. The same probe is used for every retained triangle. It is not replaced by a different trace-free projection for each triple of bands.

Since \(v_\theta\) commutes with \(x\), its Majorana is orthogonal to every off-diagonal root factor in (10). Define

\[
\boxed{
\mathcal A_\theta^{\rm ret}
=\sum_{\beta=1}^{16}K_{\theta,\beta}\zeta_{\theta,\beta}
=-\frac12\sum_{\beta=1}^{16}
[\zeta_{\theta,\beta},K_{\theta,\beta}].
}
\tag{13}
\]

This is Hermitian and uses the ordinary commutator. Expanding (10) and applying (3) proves the exact algebraic cover

\[
\boxed{
\mathcal A_\theta^{\rm ret}
=\frac18\sum_{k<l<m}\sum_{a,b,c}
\sum_{\substack{\beta,\gamma\\
\varepsilon_\gamma=-\varepsilon_\beta}}
\frac{
p_{k,\theta}(\lambda_a)
p_{l,\theta}(\lambda_b)
p_{m,\theta}(\lambda_c)
}{r_{ac}}
\left(q_{abc;\beta\gamma}^\dagger-q_{abc;\beta\gamma}\right)
\zeta_{\theta,\beta}.
}
\tag{14}
\]

Each fixed ordered bin triple in (14) is exactly the corresponding three-filter source with vertex filters \(p_{k,\theta},p_{l,\theta},p_{m,\theta}\), original coefficient \(1/(8r_{ac})\), its adjoint, and the same slow Majorana (12). Nonzero products automatically have \(\lambda_a<\lambda_b<\lambda_c\); zero products contribute zero.

At each fixed matrix there are at most \(N\) active bins, so the expansion is finite. The proof of (11) did not estimate this sum term by term; its constant is independent of that number.

## Actual Gibbs estimate and shift average

The general theorem (22c) in [smoothed Majorana coherent current](smoothed-majorana-coherent-current.md) uses the odd factor only through its physical boundedness, its norm scale, and the ordinary-commutator representation. Equations (11)–(13) verify those hypotheses with cubic scale \(G=\mathsf L\), uniformly in every shift and every bin count. With
\[
t_N=\frac{\langle T\rangle}{N^2},\quad
v_N=\frac{\langle V\rangle}{N^2},\quad
w_{\perp,N}=\frac{\langle W_\perp\rangle}{N^2},
\]
the actual original singlet Gibbs state therefore satisfies, for \(a>0\),

\[
\boxed{
\frac{|\langle\mathcal A_\theta^{\rm ret}\rangle|}{N^2}
\le\frac{C}{R}
\left\{
\beta\left[
\sqrt{t_N+\frac1{4a}}
+\sqrt{v_N+a w_{\perp,N}}
\right]+\sqrt a
\right\}.
}
\tag{15}
\]

No derivative of the bin mask or of the cubic factor enters (15). The factor \(\mathsf L/R\) from the staircase Lipschitz constant cancels the \(1/\mathsf L\) from (11).

Let \(\ell(s)=1+\log(1/s)\). The established moments and the choice \(a=\sqrt{s/\ell(s)}\) yield, uniformly on a compact positive temperature interval,

\[
\boxed{
\frac{|\langle\mathcal A_\theta^{\rm ret}\rangle|}{N^2s}
\le \frac{C_I}{R}s^{-5/4}\ell(s)^{1/4}.
}
\tag{16}
\]

The same bound applies to the normalized shift average:

\[
\frac1{\mathsf L}\int_0^{\mathsf L}
\frac{|\langle\mathcal A_\theta^{\rm ret}\rangle|}{N^2s}\,d\theta
\le \frac{C_I}{R}s^{-5/4}\ell(s)^{1/4}.
\tag{17}
\]

There is no extra factor of \(\mathsf L\), no triangle overlap multiplicity, and no assumption that the expectation factorizes in the shift. One may also put the absolute value outside the normalized average by the triangle inequality.

## Compatible scale and remaining source

Set \(R=s^{-\alpha}\) and \(\mathsf L=s^{-\gamma}\). Equation (16) is integrable at zero for \(\alpha>1/4\). The previously proved rounded-probe and smooth-band Ward-field errors have envelopes

\[
C\mathsf L s^{-1/2}\ell(s)^{1/2},
\qquad
C\sqrt{R/\mathsf L}\,s^{-1}\ell(s)
+CR^{-1}s^{-3/4}\ell(s)^{3/4},
\tag{18}
\]

in the scope specified in [spectral center probe](spectral-center-probe.md). Their scale conditions are compatible with (16):

\[
\boxed{\frac14<\alpha<\gamma<\frac12.}
\tag{19}
\]

For example, \(\alpha=3/8,\gamma=7/16\) gives the retained-current envelope \(Cs^{-7/8}\ell(s)^{1/4}\), with all the displayed errors in (18) integrable and \(s\mathsf L^2\to0\).

Equation (18) controls its stated Ward-field replacement. It does not, by itself, bound
\(\mathcal A_\theta^{\rm full}-\mathcal A_\theta^{\rm ret}\).
The mask acts on the three fermionic color-loop vertices, while the slow probe factor may involve other color directions. Small average buffer width does not establish a bound for that separate quartic multiplier. Triangles with repeated bins and the other pair, mixed, orbital and potential components also remain.

Thus (14) and (16) prove an exact all-band retained-channel reconstruction and its actual-state bound. They remove the number-of-bands cost and the former scale incompatibility for this channel. They do not claim a complete cover of the full mass-response current or determine the low-temperature coefficient.
