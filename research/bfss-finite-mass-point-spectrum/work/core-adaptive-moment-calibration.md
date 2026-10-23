# Adaptive covariance calibration with the actual fourth moment

**Batch 86 continuation.** The [balance-regressed calibration](core-balance-regressed-calibration.md) adds actual centered $B/\sqrt h$ and $B^2/h$ observations, exact positive finite-Gram optimization and a physical contracted charge-transport identity, retaining the full scalar Fisher term. The integrated observation bank is controlled; its remaining rank-uniform residual susceptibility is not.

An actual conditional covariance can supply its own quadratic kinetic calibration. The coefficient is obtained from a one-particle Sylvester equation; no thermal comparison density, full trace-distance approximation or many-body modular inverse is needed. Centering on the actual covariance eliminates the covariance-error term and retains the entire scalar Fisher energy. The remaining debit is a signed contraction of the actual fourth moment.

Optimizing one scalar amplitude turns the signed estimate into a positive gain: the same-covariance Gaussian geometry divided by its actual relative susceptibility. A separate sharp susceptibility theorem controls the possible loss by $m/2$ on the full Fock space, while the original physical Gauss covariance gives a rank-uniform geometric floor if that actual relative susceptibility is bounded. No such bound is asserted for the unresolved low-energy source.

These are batch-85 results, pending independent review. The construction below starts from an actual spatial column and its weak derivatives. Pointwise existence of a Gaussian density with a prescribed covariance does not supply those derivatives or a physical spatial realization.

## Actual conditional square

Let $\Psi$ be a finite or Hilbert–Schmidt column in the original full-Fock form domain, with unchanged auxiliary columns. Write

$$
\Gamma=\Psi\Psi^*,\qquad p=\operatorname{Tr}\Gamma,\qquad
V=p^{-1/2}\Psi,\qquad \rho=VV^*
\quad(p>0),
\qquad K_{ab}=\operatorname{Tr}\rho c_ac_b-\delta_{ab}.
\tag{1}
$$

The one-particle matrix $K$ is Hermitian, imaginary antisymmetric and a contraction. All derivatives below are in the original laboratory coordinates. They may be written as $D_\mu$ to allow an actual orthogonal Majorana frame together with its induced Fock connection. Both derivatives must transport the original derivative: no frame connection is discarded. Put $X_\mu=D_\mu K$.

For a measurable imaginary antisymmetric Hermitian one-particle coefficient $a_\mu$, define the centered full-Fock operator

$$
Q(a)=\frac14\sum_{a,b}c_a a_{ab}c_b,\qquad
B_\mu=Q(a_\mu)+\frac14\operatorname{Tr}(a_\mu K)I,
\qquad
\operatorname{Tr}\rho B_\mu=0.
\tag{2}
$$

Let $V_\rho(a,a)=\operatorname{Var}_\rho Q(a)$. Differentiating only the actual covariance, with the coefficient held fixed in the pointwise pairing, gives

$$
\operatorname{Tr}(B_\mu D_\mu\rho)
=-\frac14\operatorname{Tr}(a_\mu X_\mu).
\tag{3}
$$

The exact conditional square is consequently

$$
\boxed{
\begin{aligned}
\|D_\mu V\|_{\rm HS}^2
={}&\|D_\mu V-B_\mu V\|_{\rm HS}^2
-\frac14\operatorname{Tr}(a_\mu X_\mu)
-V_\rho(a_\mu,a_\mu).
\end{aligned}
}
\tag{4}
$$

Indeed the cross term in the square is $\operatorname{Tr}(B_\mu D_\mu\rho)$, and the last norm is the actual variance because (2) is centered. Also $\operatorname{Re}\operatorname{Tr}V^*D_\mu V=0$, so the original kinetic energy decomposes exactly into scalar Fisher and conditional parts. With $h=d^{-1}$,

$$
\boxed{
h^2\int\|D\Psi\|_{\rm HS}^2
\ge h^2\int|\nabla\sqrt p|^2
+h^2\int p\sum_\mu
\left[-\frac14\operatorname{Tr}(a_\mu X_\mu)
-V_\rho(a_\mu,a_\mu)\right].
}
\tag{5}
$$

No derivative of $a_\mu$ is required by (4)–(5). The formula first holds where $p>0$ and all fields are smooth. For an actual form column, $V$ and $K$ have the requisite weak derivatives locally on $p>\eta>0$. Measurable coefficient truncation, followed by $\eta\downarrow0$, gives the form statement whenever the displayed terms are integrable. Positive optimized gains below have their own monotone truncation, so no unproved second derivative of $K$ is needed.

## Same-covariance Gaussian coefficient

The exact same-covariance quasifree susceptibility is

$$
\mathcal L_K(a)=a-KaK,\qquad
V_{\rm qf}(K,a)=\frac18\operatorname{Tr}(a\mathcal L_K(a)),
\qquad
w_\rho(a)=V_\rho(a,a)-V_{\rm qf}(K,a).
\tag{6}
$$

The last term is precisely the contracted connected four-point tensor in [the nonthermal covariance calculation](core-nonthermal-covariance-metric.md). The positive map $\mathcal L_K$ has eigenvalues $1-k_ak_b\in[0,2]$ on the one-particle matrix space and preserves the imaginary skew subspace.

For a differentiable covariance tangent in its supported range, use

$$
a_\mu=-\mathcal L_K^+(X_\mu),
\qquad
\mathcal G_K=\frac18\sum_\mu
\operatorname{Tr}\bigl(X_\mu\mathcal L_K^+(X_\mu)\bigr),
\qquad
\mathcal W_K^{\rm raw}=\sum_\mu w_\rho(a_\mu).
\tag{7}
$$

The equation $a_\mu-Ka_\mu K=-X_\mu$ is the one-particle Sylvester equation for the centered Gaussian symmetric logarithmic derivative divided by two. In an eigenbasis of $K$, it simply reads $(a_\mu)_{ab}=-(X_\mu)_{ab}/(1-k_ak_b)$. It uses neither $\operatorname{artanh}K$ nor an inverse on the exponentially large Fock space. The quantity $\mathcal G_K$ is the complete Bures geometry of the Gaussian density with covariance $K$, including changing mode probabilities.

For this coefficient,

$$
-\frac14\sum_\mu\operatorname{Tr}(a_\mu X_\mu)=2\mathcal G_K,
\qquad
\sum_\mu V_{\rm qf}(K,a_\mu)=\mathcal G_K,
\qquad
\mathcal S_K:=\sum_\mu V_\rho(a_\mu,a_\mu)
=\mathcal G_K+\mathcal W_K^{\rm raw}\ge0.
\tag{8}
$$

Equation (5) therefore gives the signed Gaussian gain $\mathcal G_K-\mathcal W_K^{\rm raw}$. There is a stronger positive version. Replace every $B_\mu$ by the same scalar multiple $\alpha(y)B_\mu$. It is still exactly centered, and its conditional gain is $2\alpha\mathcal G_K-\alpha^2\mathcal S_K$. Optimization at each point yields

$$
\boxed{
h^2\int\|D\Psi\|_{\rm HS}^2
\ge h^2\int|\nabla\sqrt p|^2
+h^2\int p\,\frac{\mathcal G_K^2}
{\mathcal G_K+\mathcal W_K^{\rm raw}}.
}
\tag{9}
$$

On a finite-energy actual tangent, $\mathcal S_K=0$ forces $\mathcal G_K=0$ by Cauchy–Schwarz in (3); the ratio is then defined to be zero. One can use $\alpha=\min\{M,\mathcal G_K/\mathcal S_K\}$ first and take $M\to\infty$. The resulting nonnegative gains increase to the ratio in (9). Derivatives of $\alpha$ do not enter the conditional square.

This is a source-adapted geometric inequality. It only requires one actual fourth-moment contraction per chosen direction, and does not replace that contraction by its Gaussian value. Optimizing the full coefficient instead would solve $\mathscr V_\rho a_\mu=-X_\mu/8$, where $\mathscr V_\rho$ is the actual quadratic susceptibility operator. That recovers the optimal quadratic-observable metric from the preceding note. Formula (9) needs less state information: it only rescales the covariance-derived Gaussian coefficient.

## Exact divergence and matrix Riccati field

Where the coefficients are differentiable, the same estimate has an exact matrix-square interpretation. Define

$$
\Lambda_\alpha=-h^2\sum_\mu
\left[D_\mu(\alpha B_\mu)+\alpha^2 B_\mu^2\right].
\tag{10}
$$

The derivative on the operator field is the connection induced by the original kinetic operator. Scalar centering gives

$$
\operatorname{Tr}\rho D_\mu B_\mu
=-\operatorname{Tr}((D_\mu\rho)B_\mu)
=\frac14\operatorname{Tr}(a_\mu X_\mu),
\qquad
\operatorname{Tr}\rho\Lambda_\alpha
=h^2(2\alpha\mathcal G_K-\alpha^2\mathcal S_K).
\tag{11}
$$

In particular the derivative of $\alpha$ drops out exactly because $\operatorname{Tr}\rho B_\mu=0$. The coefficient derivatives, which may contain second derivatives of $K$, cancel from the actual expectation in favor of the first covariant derivative and the actual fourth moment. For a smooth zero-trace column, the ordinary completion is

$$
h^2\int\|D\Psi\|_{\rm HS}^2
=h^2\sum_\mu\int
\|(D_\mu-\alpha B_\mu)\Psi\|_{\rm HS}^2
+\int p\,\operatorname{Tr}\rho\Lambda_\alpha.
\tag{12}
$$

Because the field is centered on the actual density, the first term in (12) still contains the entire scalar Fisher energy. Equations (10)–(12) are the matrix Riccati/divergence form of (9). For nonsmooth actual covariances, (4)–(5) supply the primary form argument; no bounded operator realization of a distributional $\Lambda_\alpha$ is silently imposed.

## Sharp relative susceptibility for arbitrary states

A general upper bound makes the size of the required fourth-moment control explicit. For every density with covariance $K$, and every $A\in i\mathfrak{so}(m)$,

$$
\boxed{
V_\rho(A,A)
\le\frac m2V_{\rm qf}(K,A)
-\frac m{64}\|[A,K]\|_{\rm HS}^2
\le\frac m2V_{\rm qf}(K,A).
}
\tag{13}
$$

Here $m=16d$ in the BFSS application. This is a relative bound at the actual covariance, including pure and singular covariances. It is stronger than a bound by $m\operatorname{Tr}A^2/16$ that discards the purity weights.

For a direct proof, use the genuine covariance channel and its adjoint:

$$
\mathcal E(\rho)=\frac{I-K}{m},
\qquad
\mathcal E^*(H)=\frac1m\sum_{a,b}H_{ab}c_ac_b,
\qquad
C=\frac12(AK+KA),
\qquad H=\frac m4(A+C).
\tag{14}
$$

The matrix $C$ is real symmetric, whereas $A$ and $K$ are imaginary antisymmetric. Hence $\mathcal E^*(H)=Q(A)+\operatorname{Tr}(AK)I/4$ is the actual centered observable. Kadison's inequality for this channel, proved by its Majorana isometry in the preceding note, gives

$$
\begin{aligned}
V_\rho(A,A)
&\le\operatorname{Tr}\bigl(\mathcal E(\rho)H^2\bigr)\\
&=\frac m{16}\operatorname{Tr}\bigl((I-K)(A+C)^2\bigr)\\
&=\frac m{16}\operatorname{Tr}(A^2-C^2).
\end{aligned}
\tag{15}
$$

The mixed trace $\operatorname{Tr}(AC)$ and the terms $\operatorname{Tr}(KA^2)$, $\operatorname{Tr}(KC^2)$ vanish by transpose parity. The remaining cross term is $\operatorname{Tr}K(AC+CA)=2\operatorname{Tr}C^2$. Finally

$$
\operatorname{Tr}C^2
=\operatorname{Tr}(AKAK)+\frac14\|[A,K]\|_{\rm HS}^2,
\tag{16}
$$

which proves (13). The opposite-sea mixture of the preceding note, with $K=sS$ and $A=aS$, attains the factor $m/2$ for all $-1<s<1$. Thus this factor cannot be improved for arbitrary densities.

Applied to (7), the inequality implies

$$
0\le\mathcal S_K\le\frac m2\mathcal G_K,
\qquad
-\mathcal G_K\le\mathcal W_K^{\rm raw}
\le\left(\frac m2-1\right)\mathcal G_K,
\qquad
\frac{\mathcal G_K^2}{\mathcal S_K}\ge\frac2m\mathcal G_K.
\tag{17}
$$

More generally, the optimal quadratic dual gives $\mathfrak g_\rho(D\rho)\ge(2/m)\mathfrak g_{\rho_K}(D\rho_K)$. This proves in particular that the Gaussian covariance geometry is finite almost everywhere on a finite-metric actual tangent. The stronger gain in (9) retains the actual contracted susceptibility rather than paying this worst-case factor. On the sharp opposite-sea curve it gives the exact two-probability metric, so no hidden rank-independent covariance-only estimate is being asserted.

## Regularization and the pure-covariance boundary

The coefficient can be defined without any spectral cutoff or eigenframe. For $\epsilon>0$ use

$$
R_\epsilon=(\mathcal L_K+\epsilon I)^{-1},
\qquad
a_{\mu,\epsilon}=-R_\epsilon X_\mu,
\qquad
\|a_{\mu,\epsilon}\|_{\rm HS}
\le\epsilon^{-1}\|X_\mu\|_{\rm HS}.
\tag{18}
$$

This map is smooth as a function of $K$ at fixed $\epsilon$, including repeated eigenvalues and pure modes. It acts on one-particle matrices and has a polynomial inverse bound in the chosen regulator. Define

$$
\begin{aligned}
\mathcal C_\epsilon&=\frac18\sum_\mu
\operatorname{Tr}(X_\mu R_\epsilon X_\mu),\\
\mathcal Q_\epsilon&=\frac18\sum_\mu
\operatorname{Tr}\bigl((R_\epsilon X_\mu)
\mathcal L_K(R_\epsilon X_\mu)\bigr),\\
\mathcal S_\epsilon&=\sum_\mu
V_\rho(a_{\mu,\epsilon},a_{\mu,\epsilon})
=\mathcal Q_\epsilon+\sum_\mu w_\rho(a_{\mu,\epsilon}).
\end{aligned}
\tag{19}
$$

The same centered scalar optimization gives the rigorous regulated gain $\mathcal C_\epsilon^2/\mathcal S_\epsilon$. Moreover $0\le\mathcal Q_\epsilon\le\mathcal C_\epsilon$, $\mathcal C_\epsilon\uparrow\mathcal G_K$ as $\epsilon\downarrow0$ on the supported tangent, and (13) bounds $\mathcal S_\epsilon\le(m/2)\mathcal Q_\epsilon$. Pointwise convergence followed by Fatou's lemma proves (9). This passage does not require an exponentially small lower eigenvalue bound for a full-Fock density.

At a genuinely pure covariance $K^2=I$, all canonical mode occupations are fixed at zero or one. Positivity forces the actual density to be the unique corresponding pure quasifree line; hence every Wick defect vanishes. A differentiable pure-covariance tangent obeys $KX_\mu+X_\mu K=0$. Thus

$$
\boxed{
a_\mu=-\frac12X_\mu,\qquad
\mathcal W_K^{\rm raw}=0,\qquad
\mathcal G_K=\frac1{16}\sum_\mu\|X_\mu\|_{\rm HS}^2.
}
\tag{20}
$$

There is no singular inverse on these physical tangent directions. Partial pure blocks are covered by the supported construction: positivity of $I\pm K$ forces the same-sign pure block of $X_\mu$ to vanish. A merely small normalized purity defect does not imply a small relative fourth-moment debit; the non-Gaussian susceptibility examples remain relevant.

## Native normalization and moment criterion

Set

$$
\mathcal E_K=h^2\mathcal G_K,\qquad
\mathcal W_K=h^2\mathcal W_K^{\rm raw}.
\tag{21}
$$

Equation (9) becomes

$$
\boxed{
h^2\int\|D\Psi\|_{\rm HS}^2
\ge h^2\int|\nabla\sqrt p|^2
+\int p\,\frac{\mathcal E_K^2}{\mathcal E_K+\mathcal W_K}.
}
\tag{22}
$$

For a fixed $c\ge0$, the actual condition $\mathcal W_K\le c\mathcal E_K$ therefore retains at least $\mathcal E_K/(1+c)$ of the Gaussian geometry. The constant is independent of rank. An integrated condition also suffices: when the integrals are finite, Cauchy–Schwarz gives

$$
\int p\,\frac{\mathcal E_K^2}{\mathcal E_K+\mathcal W_K}
\ge
\frac{\left(\int p\,\mathcal E_K\right)^2}
{\int p(\mathcal E_K+\mathcal W_K)}
\ge\frac1{1+c}\int p\,\mathcal E_K
\quad\text{if }\int p\,\mathcal W_K\le c\int p\,\mathcal E_K.
\tag{23}
$$

This is a concrete second- and fourth-moment criterion, not a trace-proximity requirement. The generic estimate (17) would instead have $c=m/2-1=8d-1$, which loses the desired native scale.

The full native potential is also determined by the actual covariance. Here $d=N^2-1$, $m=16d$, and $r^2=\sum_i\operatorname{Tr}y_i^2$. With $\delta=(Nd)^{-1/2}$ and $\mathcal A_y=\sum_i\gamma_i\otimes\operatorname{ad}_{y_i}$, one has $\Phi=Q(\delta\mathcal A_y)$ and

$$
\varphi(y):=\operatorname{Tr}(\rho_y\Phi_y)
=-\frac\delta4\operatorname{Tr}(\mathcal A_yK_y).
\tag{24}
$$

Consequently the complete physical form satisfies

$$
\boxed{
\langle\Psi,\mathscr H\Psi\rangle
\ge h^2\int|\nabla\sqrt p|^2
+\int p\left[
2U+2\varphi+
\frac{\mathcal E_K^2}{\mathcal E_K+\mathcal W_K}
\right].
}
\tag{25}
$$

The covariance and its fourth moment are those of the same actual column. Positivity of the right side on the remaining scalar-well source is not assumed.

## Geometric floor from actual Gauss covariance

Suppose now that the actual conditional density is gauge covariant under the original color action. This holds for a physical full-Fock column and also whenever covariance of an auxiliary column family gives that same conditional-density transformation. It is an explicit premise here, not an independently imposed singlet condition on a charged child.

In laboratory coordinates let

$$
v_a(y)=(i[t_a,y_i])_{i=1}^9,\qquad
\widehat D_a=I_{16}\otimes\operatorname{ad}_{t_a},
\qquad
\Lambda_y=\sum_i\operatorname{ad}_{y_i}^2,
\qquad \lambda_*(y)=\|\Lambda_y\|.
\tag{26}
$$

Gauge covariance and the norm of the color-orbit derivative frame give

$$
\partial_{v_a}K=i[\widehat D_a,K],
\qquad
\sum_a\|[\widehat D_a,K]\|_{\rm HS}^2
\le\lambda_*(y)\sum_\mu\|\partial_\mu K\|_{\rm HS}^2.
\tag{27}
$$

Indeed the Gram matrix of $a\mapsto v_a(y)$ is $\Lambda_y$. The actual field $\mathcal A_y$ is a color-Casimir eigenvector with eigenvalue $2N$, and $\|\mathcal A_y\|_{\rm HS}^2=32Nr^2$. Cauchy–Schwarz in the color Casimir form therefore implies

$$
\sum_a\|[\widehat D_a,K]\|_{\rm HS}^2
\ge\frac{[\operatorname{Tr}(\mathcal A_yK)]^2}{16r^2}.
\tag{28}
$$

For example, (28) follows by writing $\operatorname{Tr}(\mathcal A_yK)=(2N)^{-1}\langle\mathcal C_{\rm col}^{1/2}\mathcal A_y,\mathcal C_{\rm col}^{1/2}K\rangle$. Scalar color components are retained; they simply have zero pairing with $\mathcal A_y$.

Since $1-k_ak_b\le2$, the Gaussian geometry obeys $\mathcal G_K\ge\frac1{16}\sum_\mu\|\partial_\mu K\|_{\rm HS}^2$. Combining (24), (27) and (28) gives the exact native floor, on $r>0$,

$$
\boxed{
\mathcal E_K(y)
\ge\frac{N\,\varphi(y)^2}{16d\,r^2\lambda_*(y)}.
}
\tag{29}
$$

There is no division by zero on a nonzero traceless configuration: $\lambda_*=0$ would imply all $y_i=0$. On the usual aggregate color cap, put $\tau(y)=\|\sum_i y_i^2\|^{1/2}\le M_0/\sqrt N$. The elementary commutator estimate gives $\lambda_*\le4\tau(y)^2\le4M_0^2/N$. Thus a pointwise actual relative-susceptibility bound $\mathcal W_K\le c\mathcal E_K$ yields

$$
\boxed{
\frac{\mathcal E_K^2}{\mathcal E_K+\mathcal W_K}
\ge
\frac{N^2}{d}\,
\frac{\varphi(y)^2}{64(1+c)M_0^2r^2}.
}
\tag{30}
$$

This is a rank-uniform geometric cost driven by the actual Yukawa expectation, conditional only on the stated fourth-moment ratio and actual Gauss covariance. It does not require thermal covariance matching or a one-particle spectral gap. The integrated condition (23) gives the corresponding integrated version using (29). A useful bound for the actual fourth-moment contraction remains unproved. The complementary [actual-density gauge-orbit calculation](core-gauge-orbit-fisher.md) obtains a different estimate directly from the full conditional density and retains its fourth-force denominator; the present covariance-derived calibration does not identify these two denominators.

## Scope and provenance

The exact own-unit entry was read in full. The actual density and covariance conventions are those of [the nonthermal metric](core-nonthermal-covariance-metric.md), and the comparison motivation is [the preceding thermal moment calibration](core-thermal-moment-calibration.md). The new work derives the centered adaptive square, its Riccati expectation, the positive susceptibility-rescaled gain, the sharp relative susceptibility theorem, the gap-free regularization and the conditional native Gauss-covariance floor.

Choosing a pointwise Gaussian state with covariance $K$ supplies neither a spatial derivative nor a physical state. Here every derivative comes from the actual source, and the one-particle coefficients are covariant algebraic functions of that covariance and derivative. No new smoothness, branch capture, small fourth cumulant, heat rate or point-spectrum conclusion is inferred from the construction. No other research unit, forum or AGENTS2.md was used; no earlier file, shared metadata or commit was changed.
