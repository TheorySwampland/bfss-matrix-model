# Formal completion of the common-charge evanescent branch

The subsequent [exact boundary matching result](binary-exact-boundary-matching.md) constructs the actual exterior Poisson continuation and its exact common-charge defect, and identifies the full zero kernel through a boundary operator with positive matching gap at least $c_nR^{-5/2}$ at fixed rank. This branch has flat exterior boundary cost; vanishing of the exact defect, interior matching and the corrected continuation's open-channel asymptotic remain unresolved.

## Result

The physical evanescent branch constructed in [the first transport note](binary-evanescent-common-charge.md) has no obstruction at any finite order of the full sixteen-charge expansion. Each new compatibility condition is one scalar on the same common vacuum line. Its coefficient is nonzero after the first transport step, so the next radial coefficient cancels it. No logarithmic term is required.

The resulting formal series can be realized by an actual smooth, even, Weyl-compatible and Spin(9)-invariant exterior section $\Phi_\infty$. It obeys all sixteen original equations to an error smaller than every inverse power relative to its decaying exponential:

$$
\boxed{
\|Q_{2,\alpha}\Phi_\infty(R,e)\|_{\rm fast}
\le C_M e^{-S(R)}R^{-M}
\quad(M<\infty,\ \alpha=1,\ldots,16).
}
\tag{1}
$$

This is a flat-residual section, not an exact common zero mode. The physical inner-cutoff source remains. In fact the normalized energy cost of any radial cutoff of this section has a definite asymptotic:

$$
\boxed{
\lim_{R_0\to\infty}\frac1{R_0}
\inf_{0\ne\eta\in C_c^\infty((R_0,\infty))}
\frac{q_2[\eta\Phi_\infty]}{\|\eta\Phi_\infty\|^2}
=2\sqrt2.
}
\tag{2}
$$

Thus an arbitrarily accurate exterior charge expansion does not make a low-energy normalized trial state. The actual evanescent branch survives every finite compatibility calculation, while its exact exterior existence and matching to a global zero mode remain open. The result closes the proposed search for a finite-order incompatibility in this branch; it does not establish amplitude injectivity.

## Fixed physical phase and coefficient class

Keep the actual normalization from the first transport note:

$$
R=|C|,\qquad
\lambda=2\sqrt2,\qquad
k=\sqrt{2\lambda},\qquad
S(R)=\frac{2k}{3}R^{3/2},\qquad
b=-\frac14,\qquad \varepsilon=R^{-3/2}.
\tag{3}
$$

The physical density unitary and normalized fast scaling are unchanged. In this scaled representation let

$$
\Delta=\widehat H_{\rm f}-\lambda,
\qquad L_\alpha=\widehat E_\alpha+i k c_\alpha,
\qquad \Pi=\mathbf1_{\{\lambda\}}(\widehat H_{\rm f}).
\tag{4}
$$

On the actual residual-neutral space,

$$
L_\alpha^2=\Delta,\qquad
\{L_\alpha,L_\beta\}=2\delta_{\alpha\beta}\Delta,
\qquad [L_\alpha,\Delta]=0.
\tag{5}
$$

On $\Pi$, $L_\alpha=2\sqrt\lambda\,d_\alpha$, where the $d_\alpha$ are the sixteen actual CAR annihilators. Their common kernel is the even, honest-Weyl line spanned by the fixed unit section $v_0(e)$. It is intrinsic on the transverse bundle. All these facts, including the actual positive neutral level and its symmetry character, were proved in the preceding note and are not re-audited here.

The original intrinsic operator has complete coefficients $A_{\alpha,\ell}(b')$ defined by

$$
Q_{2,\alpha}(e^{-S}R^{b'}v)
\sim e^{-S}R^{b'+1/2}
\sum_{\ell\ge0}\varepsilon^\ell
A_{\alpha,\ell}(b')v,
\qquad A_{\alpha,0}=L_\alpha.
\tag{6}
$$

For each finite truncation and each fixed finite oscillator section, the remainder is estimated in every prescribed finite oscillator graph and angular norm. These are coefficients of the actual coordinate, metric, gauge, density, fermion and potential terms together. The angular derivative and radial fast-scaling derivative are included. The parameter $b'$ accounts for the derivative of its full radial monomial; replacing it by the original $b$ at every order would give the wrong recursion.

The coefficient class follows from the same intrinsic analyticity used in the first transport construction. Its small coordinate variable is $z/R$, which becomes a fixed multiple of $\varepsilon x$ in normalized fast coordinates. At any finite order, Taylor coefficients are polynomial in the fast coordinate and momentum and involve finitely many angular derivatives. Thus they preserve finite oscillator sections. The actual operator remains first order in the radial derivative. The physical fast gate is imposed after taking the coefficients; its error is retained in the realization below.

## Coefficient equation and compatibility

Seek a formal section

$$
\Phi_{\rm for}=e^{-S}R^b\sum_{j\ge0}\varepsilon^jv_j(e).
\tag{7}
$$

The complete charge coefficient at order $n$ is

$$
L_\alpha v_n+r_{\alpha,n},
\qquad
r_{\alpha,n}=
\sum_{\ell=1}^{n}
A_{\alpha,\ell}\!\left(b-\frac32(n-\ell)\right)
v_{n-\ell}.
\tag{8}
$$

Suppose every lower charge coefficient has vanished. Applying the exact physical identities $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}H_2$ and $[Q_\alpha,H_2]=0$ to the partial series then gives one common Hamiltonian source $h_n$ satisfying

$$
\boxed{
L_\alpha r_{\beta,n}+L_\beta r_{\alpha,n}
=2\delta_{\alpha\beta}h_n,
\qquad
L_\alpha h_n=\Delta r_{\alpha,n}.
}
\tag{9}
$$

For example $h_n=L_\alpha r_{\alpha,n}$, independently of $\alpha$. In extracting (9), any derivative of an earlier residual multiplies a coefficient already equal to zero. Derivatives acting on the current radial monomial are exactly those in (8). The residual Gauss law is part of the physical coefficient class before the algebra is applied.

Since $\Pi\Delta=0$, the second identity in (9) implies

$$
\Pi h_n=\sigma_n v_0
\tag{10}
$$

for a scalar $\sigma_n$. This is a consequence of the complete sixteen-charge algebra, not a restriction to one chosen resonant component. It reduces the full resonant obstruction to the common one-dimensional line.

## Nonresonant scalar transport

At order one the previously proved calculation fixes $b=-1/4$ and supplies a solution $v_1$ modulo its $v_0$ component. More generally, at the end of each stage leave the new common-vacuum coefficient free for the following stage.

For $n\ge2$, changing $v_{n-1}$ to $v_{n-1}+t v_0$ changes no charge equation through order $n-1$, because $L_\alpha v_0=0$. Its effect on the resonant source at the next order is the complete first transport operator at the shifted radial power. The first transport identity is

$$
\Pi K_{b'}v_0=k(b'+1/4)v_0.
\tag{11}
$$

With $b'=b-3(n-1)/2$, the variation in (10) is therefore

$$
\delta(\Pi h_n)
=-\frac32 k(n-1)t\,v_0.
\tag{12}
$$

This coefficient never vanishes for $n\ge2$. Choose

$$
\boxed{t=\frac{2\sigma_n}{3k(n-1)}.}
\tag{13}
$$

The new source has $\Pi h_n=0$. This proves that there is no further scalar indicial obstruction and no need for a logarithmic term. The argument uses the already computed first transport slope; it does not require evaluating another growing list of scalar matrix elements.

## Complete solution of every row

After (13), the complementary fast coefficient is

$$
v_{n,\perp}=-\Delta^{-1}(1-\Pi)h_n.
\tag{14}
$$

The inverse here acts only on the finitely many actual frozen oscillator levels generated at this order. Their distance from $\lambda$ is positive. It is not the nonlocal physical normal Schur inverse. The second equation in (9) gives directly

$$
L_\alpha v_{n,\perp}=-(1-\Pi)r_{\alpha,n}
\quad\text{for every }\alpha.
\tag{15}
$$

For the resonant part set

$$
f_{\alpha,n}=-\frac{\Pi r_{\alpha,n}}{2\sqrt\lambda},
\qquad \mathcal N_d=\sum_\alpha d_\alpha^*d_\alpha.
\tag{16}
$$

Equation (9), with its scalar obstruction removed, says $d_\alpha f_{\beta,n}+d_\beta f_{\alpha,n}=0$, including the diagonal. The same finite CAR homotopy as in the first transport note gives

$$
v_{n,\parallel}=
\sum_\alpha d_\alpha^*(\mathcal N_d+1)^{-1}f_{\alpha,n},
\qquad d_\beta v_{n,\parallel}=f_{\beta,n}.
\tag{17}
$$

The number inverse is bounded; there is no inverse at a zero number eigenvalue. Thus $v_n=v_{n,\perp}+v_{n,\parallel}+c_n v_0$ solves all sixteen equations at order $n$, with $c_n$ reserved for the next step.

Every coefficient is a finite oscillator section and has the original even parity, residual neutrality, Spin(9) equivariance and honest Weyl law. These properties are preserved by (13)–(17). Once the leading normalization is fixed, every $c_n$ is fixed at the next stage, so this phase has one formal solution line. Other exponential phases associated with higher fast levels are outside this statement.

For a truncation after order $J$, the actual charge residual is

$$
\|Q_{2,\alpha}\Phi_J(R,e)\|_{\rm fast}
\le C_J e^{-S(R)}R^{b+1/2-3(J+1)/2}.
\tag{18}
$$

The constants may grow with $J$. No convergence or Gevrey bound for the formal series is asserted. The first open-fast coefficient from the previous note is unchanged, since the newly fixed vacuum part of $v_1$ lies in the positive fast level:

$$
P_{\rm f0}v_1=-\frac7{8\sqrt\lambda}\chi_e\otimes y_e.
\tag{19}
$$

## Physical flat-residual realization

A constructive diagonal summation gives a genuine smooth section with this asymptotic series. Let $\chi\in C^\infty([0,\infty))$ equal one near zero and vanish for arguments at least two. Choose $\varepsilon_j\downarrow0$ sufficiently rapidly, and put

$$
a(\varepsilon)=v_0+
\sum_{j\ge1}\chi(\varepsilon/\varepsilon_j)
\varepsilon^jv_j.
\tag{20}
$$

For each fixed positive $\varepsilon$, only finitely many terms are nonzero. Choose the thresholds diagonally in all oscillator-Schwartz, angular and $\varepsilon$-derivative seminorms. Concretely, for the first $\lfloor j/4\rfloor$ oscillator/angular seminorms, make $\varepsilon^{-m}\partial_\varepsilon^a$ of the $j$th switched term at most $2^{-j}$ whenever $m+a\le j/2$. Its remaining power is at least $j/2$, so a sufficiently small threshold achieves these finitely many bounds. Finitely many initial terms cause no restriction. The resulting sum satisfies

$$
\partial_\varepsilon^a\left(a(\varepsilon)-\sum_{j=0}^{J}\varepsilon^jv_j\right)
=O(\varepsilon^{J+1-a})
\tag{21}
$$

for every fixed derivative order $a$ in every prescribed finite collection of oscillator/angular seminorms. This elementary construction supplies the needed smooth realization without a convergence claim.

Apply the actual physical density and fast-scaling unitary to $e^{-S}R^b a(R^{-3/2})$. Insert an invariant fast gate with support strictly inside the physical tube, for example a smooth function of $|z|/(\delta R)$ with fixed admissible $\delta$. In scaled variables its transition is at $|x|\asymp\varepsilon^{-1}$. The uniform Schwartz seminorms in (21) make its tail and every fixed physical charge commutator smaller than every power of $\varepsilon$. The intrinsic analytic Taylor remainder has the same property after an arbitrarily long finite coefficient expansion. All gauge, density and moving-frame terms are retained in that expansion.

This produces the actual section $\Phi_\infty$ in (1). It is smooth on the exterior tube, extends by zero across the gated fast boundary, and has the full physical symmetries. Its normalized fast norm obeys

$$
\|\Phi_\infty(R,e)\|_{\rm fast}^2
=e^{-2S(R)}R^{-1/2}
\left(1+O(R^{-3/2})\right),
\tag{22}
$$

with differentiated asymptotics and uniformly in $e$. The fast-ground coefficient still begins with the nonzero expression in (19), multiplied by $e^{-S}R^{-7/4}$. It has zero algebraic binary amplitude.

The construction controls the original charge residual, not only a formal truncated operator. However, a flat residual is still a residual. The choices of thresholds in (20) can change the section by terms invisible to its formal series. No right inverse for the complete sixteen-charge system on this exponential weight has been supplied.

## Exact cost of the inner cutoff

The inner source has a quantitative effect that cannot be inferred from (1) alone. Let

$$
w(R)=R^8\int_{S^8}
\|\Phi_\infty(R,e)\|_{\rm fast}^2\,de.
\tag{23}
$$

It is positive for large $R$. Equations (22) and its differentiated version give, for a fixed positive constant $c_0$,

$$
\begin{aligned}
w(R)&=c_0R^{15/2}e^{-2S(R)}
\left(1+O(R^{-3/2})\right),\\
a_w(R):=\frac{w'(R)}{2w(R)}
&=-kR^{1/2}+\frac{15}{4R}+O(R^{-5/2}).
\end{aligned}
\tag{24}
$$

For a radial compact cutoff $\eta$ set $g=\eta\sqrt w$. The exact one-dimensional integration-by-parts identity is

$$
\frac12\int w|\eta'|^2\,dR
=\frac12\int\left(|g'|^2+
(a_w^2+a_w')|g|^2\right)dR.
\tag{25}
$$

No boundary term remains because $\eta$ is compactly supported in the exterior. The effective scalar potential in this identity is

$$
\boxed{
\frac12(a_w^2+a_w')
=\lambda R-4kR^{-1/2}+O(R^{-2}).
}
\tag{26}
$$

It follows that, for support in $R>R_0$,

$$
\frac12\int w|\eta'|^2\,dR
\ge\left(\lambda R_0-C R_0^{-1/2}\right)
\int w|\eta|^2\,dR.
\tag{27}
$$

The exact physical charge product rule is

$$
Q_{2,\alpha}(\eta\Phi_\infty)
=[Q_{2,\alpha},\eta]\Phi_\infty
+\eta Q_{2,\alpha}\Phi_\infty.
\tag{28}
$$

The canonical radius $R$ has unit native radial gradient in this intrinsic rank-two coordinate: its direction is orthogonal to both the transverse normal coordinate and the reconstructed gauge orbit. The scalar symbol identity therefore gives $\|[Q_{2,\alpha},\eta]\Phi_\infty\|^2=\tfrac12\int w|\eta'|^2$. Taking the sixteen-row Hilbert norm and using (1), (22) yields, for every preselected $M$,

$$
\left|q_2[\eta\Phi_\infty]^{1/2}
-\left(\frac12\int w|\eta'|^2\right)^{1/2}\right|
\le C_M R_0^{-M}\|\eta\Phi_\infty\|.
\tag{29}
$$

Equations (27) and (29) give the lower limit in (2). For the upper limit choose a fixed smooth unit $g$ supported in $(R_0+1,R_0+2)$ and put $\eta=g/\sqrt w$. This is a legitimate smooth compact radial multiplier for each $R_0$. Its scalar quotient in (25) is at most $\lambda R_0+O(1)$ by (26); (29) preserves that upper limit. This proves (2).

The quotient concerns the actual original form and every such radial cutoff. The cutoff can grow rapidly before it vanishes; the lower bound is not an artifact of restricting to slowly varying cutoffs. The result is consistent with the positive normal fast energy and shows why the flat exterior residual is not an eigenstate construction.

## Remaining exact matching

The full normal Schur equation for an actual zero state still contains its inner source and all normal/open feedback. The finite oscillator inverse in (14) has never replaced that physical inverse. The common formal line and the flat realization above supply neither exact exterior Cauchy data nor a bound on global boundary data in terms of the amplitude map $A_2$.

The new conclusion is structural: all finite coefficient compatibility conditions in this phase can be solved, including the induced open component. An exclusion of an actual invisible zero mode must therefore use information beyond those coefficient conditions alone, such as an exact weighted exterior inverse, control of terms invisible to the formal series, or a global boundary observation. No such result is proved here. Conversely, (2) prevents treating the completed expansion as a positive or zero-energy state by a simple exterior cutoff.

For historical context, the theorem in [Fröhlich–Graf–Hasler–Hoppe–Yau, hep-th/9904182v2, §3](https://arxiv.org/html/hep-th/9904182v2#S3) classifies a power-law formal series and identifies an irregular singularity at infinity. Its stated ansatz does not include the exponential phase used here, and it is not an exact existence theorem for this branch. That source is context, not a premise of the new recurrence or cutoff estimate.

Amplitude injectivity, exact exterior matching and the original increasing-rank finite-mass point-spectrum question remain unresolved.

## Provenance

The own-unit entry was reread in full for batch 81. A focused helper derived the all-order compatibility recursion, its nonzero transport slope and the smooth diagonal realization. The route lead derived the exact scalar-cutoff energy asymptotic and integrated the result with the complete physical coefficient class. The preceding actual first transport is used unchanged; no higher coefficient was independently computed merely as a check. The primary historical source was read at the scope stated above. Only this research unit and temporary resources were used; no forum, partner, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new exploration pending independent review; no shared metadata or commit is changed by this route.
