# A negative well in the balance-scalar heat reference

Batch 83 continuation: [physical balance uncertainty](core-balance-graph-uncertainty.md) imposes the necessary variance coefficient $8\sqrt6$ on a normalized $q_L=o(h)$ source in the well limit $r^2\to3$, $U\to4$, and supplies a genuine physical penalty gap of order $h$. The [conditional Gaussian defect](core-balance-gaussian-defect.md) proves the energy floor $(7-2\sqrt6+o(1))h$ for arbitrary quasifree conditional sections whose local balance mean-square is $o(h)$. A general low-energy well source must instead retain conditional mean-square or connected fourth-moment contribution at least $(8\sqrt6-8)h+o(h)$. The accepted balance upper coefficient remains unspecified; actual capture and the required conditional-moment control are unproved. These results therefore do not establish actual source avoidance of the scalar well.

## Result

The instantaneous scalar free-energy reference has a negative well even after adding the actual balance penalty. The well lies in a bounded capped annulus with quartic energy near four and strictly negative Yukawa ground offset. A complete finite-Fock level can meet the balance constraint to within one mode spacing at every point of this region. Consequently, a penalty growing more slowly than the square of the color dimension cannot remove this scalar well.

The result concerns the scalar upper comparison. It does not construct a negative-energy BFSS state or a low-energy vector of the genuine penalized matrix Hamiltonian. It identifies a concrete loss in that comparison: independently selecting a favorable fermionic level at each position omits the cost of its spatial and chronological evolution. The exact matrix source bridge remains valid, and the original finite-mass point-spectrum question remains unresolved. These batch-81 results await independent review.

Use the original doubled native normalization

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad n=9d,\qquad
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,\\
\mathscr H_D=-h^2\Delta_D+2U+2\Phi,
\qquad B=\Phi+2U,
\qquad\mathscr H_{\kappa,D}=\mathscr H_D+\kappa B^2.
\end{gathered}
\tag{1}
$$

For every $\beta>0$ define the exact pointwise finite-Fock trace and its scalar comparison by

$$
\begin{aligned}
F_{\beta,\kappa}(y)
&=\log\operatorname{tr}_{\mathcal F}
e^{-\beta(2\Phi(y)+\kappa B(y)^2)},\\
V_{\beta,\kappa}(y)&=2U(y)-\beta^{-1}F_{\beta,\kappa}(y),\\
L_{\beta,\kappa,D}&=-h^2\Delta_D+V_{\beta,\kappa}.
\end{aligned}
\tag{2}
$$

The [joint balance reference](core-balance-penalized-heat.md) proves $\operatorname{Tr}e^{-\beta\mathscr H_{\kappa,D}}\le\operatorname{Tr}e^{-\beta L_{\beta,\kappa,D}}$. This is an upper bound on the complete matrix trace, not an operator comparison or a reverse inequality.

Let $\tau(y)=\|\sum_i y_i^2\|_{\rm op}^{1/2}$ be the original row-operator color cap. Fix sufficiently small $\epsilon>0$ and sufficiently large $M$, independent of rank. There are normalized scalar vectors $u_N\in H_0^1(D_N)$, where

$$
\boxed{
\begin{aligned}
D_N=\{y:\;&\big||y|^2-3\big|<\epsilon,
\quad |U(y)-4|<\epsilon,\\
&G(y)-2U(y)>1/8,
\quad\tau(y)<2M/\sqrt N\},
\end{aligned}
}
\tag{3}
$$

and $G=-\min\sigma(\Phi)$ is the actual complete Yukawa ground magnitude, such that

$$
\boxed{
\langle u_N,L_{\beta,\kappa,D_N}u_N\rangle
\le-\frac54+o(1)+\frac{2\Lambda}{d}
+\frac{\kappa\Lambda^2}{d^2},
\qquad\Lambda=12M.
}
\tag{4}
$$

The $o(1)$ is independent of $\beta>0$ and $\kappa\ge0$. In particular, for any $\kappa_N=o(d^2)$, uniformly over positive times $\beta_N$,

$$
\boxed{
\operatorname{Tr}e^{-\beta_N L_{\beta_N,\kappa_N,D_N}}
\ge\exp\left[\beta_N\left(\frac54-o(1)\right)\right].
}
\tag{5}
$$

At native time $\beta_N=td$ this is a positive extensive exponent. It includes every penalty $\kappa_N=o(d)$ allowed by the subexponential source-Gram regime in [the penalized source bridge](core-penalized-source-wave-bridge.md). The domains (3) are gauge and Spin(9) invariant, and their radii are near $\sqrt3$, outside the already excluded inner ball. No capture of an actual physical source in these domains is asserted.

## Exact finite-Fock level near balance

Write the complete one-particle field and its positive frequencies as

$$
\mathcal A_y=\sum_i\gamma_i\otimes\operatorname{ad}_{y_i},
\qquad\mathcal Y_y=\sqrt{d/N}\,\mathcal A_y,
\qquad \lambda_j\ge0,\quad1\le j\le8d.
\tag{6}
$$

All zero slots are retained. The actual finite-Fock diagonalization is

$$
\Phi=-G+\sum_{j=1}^{8d}w_j n_j,
\qquad w_j=\lambda_j/d,
\qquad G=\frac1{2d}\sum_j\lambda_j
=\frac1{4d}\operatorname{Tr}|\mathcal Y_y|.
\tag{7}
$$

Suppose $G\ge2U$ and $\lambda_j\le\Lambda$. The target $a=G-2U$ lies between zero and $\sum_jw_j=2G$. Take the first partial sum of the nonnegative weights that reaches $a$, in any fixed ordering. Its excess is at most one weight. Hence an actual Fock eigenvalue satisfies

$$
\boxed{
0\le B=\Phi+2U\le\Lambda/d,
\qquad
2\Phi+\kappa B^2
\le-4U+2\Lambda/d+\kappa\Lambda^2/d^2.
}
\tag{8}
$$

If $a=0$, the empty occupation suffices. Neither a gap nor a large-deviation approximation is used. Both fermion parities are available, as required by the original operator. This argument asserts existence of a finite-Fock level in a pointwise trace; it does not choose a differentiable fermion section or assign an energy to a projected source.

One term of the positive finite-Fock trace now proves, at every $\beta>0$,

$$
\boxed{
V_{\beta,\kappa}(y)
\le-2U(y)+2\Lambda/d+\kappa\Lambda^2/d^2
\quad\text{on }G\ge2U.
}
\tag{9}
$$

There is also an exact useful completion of the scalar potential. For $\kappa>0$, the identity $2\Phi+\kappa B^2=-4U-\kappa^{-1}+\kappa(B+\kappa^{-1})^2$ gives

$$
\begin{aligned}
V_{\beta,\kappa}
&=-2U-\kappa^{-1}
-\beta^{-1}\log\operatorname{tr}_{\mathcal F}
e^{-\beta\kappa(B+\kappa^{-1})^2},\\
V_{\beta,\kappa}
&\ge-2U-\kappa^{-1}-\frac{8d\log2}{\beta}.
\end{aligned}
\tag{10}
$$

No equality to $-2U$ in a rank/time limit is inferred; the finite-Fock multiplicity may contribute an additional entropy term. Equation (9) already supplies the obstruction. The restriction $\kappa=o(d^2)$ pays the actual mode-spacing error and is not interchanged with an infinite-penalty limit at fixed rank.

## A Gaussian in the negative-offset region

Use the normalized scalar Gaussian with coordinate variance $v/d$,

$$
g_{N,v}(y)=\left(\frac d{2\pi v}\right)^{9d/4}
e^{-d|y|^2/(4v)}.
\tag{11}
$$

The exact identities and the new [Gaussian adjoint-Clifford moment certificate](core-gaussian-dirac-moment.md) give

$$
\begin{gathered}
\mathbb E|y|^2=9v,\qquad
\operatorname{Var}(|y|^2)=18v^2/d,\qquad
h^2\|\nabla g_{N,v}\|^2=9/(4v),\\
\mathbb EU=36v^2,\qquad
\mathbb EG\ge4c_*\sqrt v,
\qquad c_*:=\frac{174589593}{48228544}.
\end{gathered}
\tag{12}
$$

The last bound is a globally valid polynomial minorant, using exact finite-rank second, fourth, sixth and eighth moments. It includes every color and fermionic zero mode. In particular,

$$
v=\frac13:\qquad
\mathbb E|y|^2=3,\quad\mathbb EU=4,\quad
h^2\|\nabla g_{N,1/3}\|^2=\frac{27}4,
\quad \mathbb EG\ge\frac{4c_*}{\sqrt3}>\frac{25}3.
\tag{13}
$$

Thus the Gaussian is quantitatively inside the negative-offset region in mean. The following estimates pass this fact to a genuine bounded domain.

For each fixed $p>0$, an elementary Gaussian net bound gives

$$
\mathbb E\tau(y)^p\le C_{p,v}N^{-p/2},
\qquad
\mathbb P\{\tau(y)>M/\sqrt N\}\le C e^{-cN}
\quad(M\text{ sufficiently large}).
\tag{14}
$$

Here is a direct derivation, with no random-matrix spectral limit. Choose a $1/4$ net in the complex color unit sphere, of cardinality at most $9^{2N}$. The Hermitian quadratic-form net costs two, and $\tau\le3\max_i\|y_i\|_{\rm op}$. Consequently $\tau\le6\max_{i,u}|u^*y_iu|$ over the nine matrices and the net. Each displayed real Gaussian has variance at most $v/d$, since the trace-free covariance gives $(v/d)(1-1/N)$. The Gaussian tail and union bound imply

$$
\mathbb P\{\tau>s\}
\le\min\left\{1,
2\,9^{2N+1}\exp[-ds^2/(72v)]\right\}.
\tag{15}
$$

Taking $s=M/\sqrt N$ proves the tail in (14), and integration of (15) proves its moment estimate. In particular, the cap is a proved high-probability event for this specific scalar trial, not a premise about an actual BFSS state.

Gaussian Poincare, at variance $v/d$, gives concentration of both $G$ and $U$:

$$
\boxed{\operatorname{Var}G\le32v/d,
\qquad\operatorname{Var}U\le C_v/d.}
\tag{16}
$$

For completeness, the Poincare estimate follows by interpolating a Gaussian function with its Ornstein--Uhlenbeck averages: differentiating the squared average and integrating from time zero to infinity gives $\operatorname{Var}f=2(v/d)\int_0^\infty\mathbb E|\nabla P_sf|^2ds\le(v/d)\mathbb E|\nabla f|^2$, using $\nabla P_sf=e^{-s}P_s\nabla f$. Polynomial approximation or Lipschitz closure covers the two functions here.

The accepted complete trace-norm estimate makes $G$ globally $4\sqrt2$-Lipschitz, proving its bound in (16). To check the rank dependence for $U$, put $S_{\rm op}^2=\sum_i\|y_i\|_{\rm op}^2\le9\tau^2$. Differentiating the actual commutator polynomial and applying Cauchy--Schwarz gives

$$
|\nabla U|^2\le16(d/N)U S_{\rm op}^2,
\qquad
U\le2(d/N)S_{\rm op}^2|y|^2.
\tag{17}
$$

For the first inequality, $\sum_{i<j}\|[z_i,y_j]+[y_i,z_j]\|^2\le8S_{\rm op}^2|z|^2$, and $\sum_{i<j}\|[y_i,y_j]\|^2=2NU/d$. Equations (14), (17), and Cauchy--Schwarz therefore imply $\mathbb E|\nabla U|^2\le C_v$: the factor $(d/N)^2$ is paid by $\mathbb E(\tau^4|y|^2)=O(N^{-2})$. This proves the second estimate in (16). All constants are independent of rank.

At $v=1/3$, Chebyshev's inequality, (13), and (16) show

$$
\mathbb P\{G-2U\ge1/4,\ \big||y|^2-3\big|<\epsilon/2,
\ |U-4|<\epsilon/2,\ \tau<M/\sqrt N\}\longrightarrow1
\tag{18}
$$

for sufficiently small fixed $\epsilon$ and sufficiently large fixed $M$. Indeed, $4c_*/\sqrt3>25/3$ leaves a strict margin above $8+1/4$. No convergence or limiting distribution of the mean of $G$ is needed.

## Compact native localization

Take a scalar Lipschitz cutoff $\chi_N$ that equals one on the event in (18), vanishes outside $D_N$, and is formed as the product of fixed smooth cutoff profiles of $|y|^2$, $U$, $G-2U$, and $\sqrt N\tau/M$. The profiles have buffers between their one and zero sets. On the cap and bounded-radius support, (17) and the Lipschitz bounds for $G$ and $\tau$ give

$$
0\le\chi_N\le1,\qquad
\mathbb E\chi_N^2\longrightarrow1,
\qquad |\nabla\chi_N|\le C\sqrt N,
\qquad h^2\mathbb E|\nabla\chi_N|^2=o(1).
\tag{19}
$$

The constants may depend on the fixed buffers, $v$ and $M$, which is harmless. Trace-norm and operator-norm cutoffs need only be Lipschitz; their compactly supported products lie in the Dirichlet form domain and are approximated there by smooth functions. Gauge and rotation averaging preserve that approximation if desired.

Define $u_N=\chi_Ng_{N,1/3}/\|\chi_Ng_{N,1/3}\|$. The exact scalar product rule and Gaussian Laplacian give

$$
\begin{aligned}
h^2\|\nabla(\chi_Ng_{N,v})\|^2
&=\mathbb E\left[\chi_N^2
\left(\frac9{2v}-\frac{|y|^2}{4v^2}\right)\right]
+h^2\mathbb E|\nabla\chi_N|^2,\\
h^2\|\nabla u_N\|^2&\longrightarrow27/4,
\qquad\langle u_N,Uu_N\rangle\longrightarrow4.
\end{aligned}
\tag{20}
$$

Uniform integrability follows either from the bounded support of the first term or from (12), (16); the potential term uses its bounded cutoff and $U\to4$ in $L^2$. Thus this is a paid localization of the actual scalar trial, not an assertion that the Gaussian belongs to a local Dirichlet domain.

The row-operator norm $\tau$ is globally one-Lipschitz in the original Hilbert--Schmidt coordinates. Also $\sum_i\operatorname{ad}_{y_i}^2\le4\tau(y)^2I$, by bounding each left and right multiplication in its quadratic form. Cauchy--Schwarz across the nine Clifford summands gives $\|\mathcal A_y\|\le6\tau(y)$. Hence on $D_N$,

$$
\lambda_j\le\|\mathcal Y_y\|
\le12M\frac{\sqrt d}{N}\le\Lambda=12M.
\tag{21}
$$

The domain also satisfies $G\ge2U$. Applying (9) to (20) proves (4). The domain is bounded and its scalar potential is bounded at each fixed rank and parameter, so $L_{\beta,\kappa,D_N}$ is a semibounded Dirichlet operator with compact resolvent and trace-class heat. Its lowest eigenvalue is at most the trial value. Keeping that single scalar eigenvalue in the heat trace proves (5). No whole-space scalar semigroup is used.

## Finite scalar partition cannot remove this well

The obstruction also applies to a finite scalar partition with different heat times. Let $\sum_{i=1}^m\chi_{i,N}^2=1$ on $D_N$, with each $\chi_{i,N}u_N\in H_0^1(D_{i,N})$, and assume its paid scalar IMS budget satisfies

$$
h^2\sum_i\|\,|\nabla\chi_{i,N}|u_N\|^2=o(1).
\tag{22}
$$

Choose arbitrary $\beta_{i,N}>0$ and $0\le\kappa_{i,N}\le\kappa_N=o(d^2)$. Each local scalar potential satisfies the same pointwise estimate (9) on the trial support. The exact scalar IMS identity gives

$$
\boxed{
\sum_i
\langle\chi_{i,N}u_N,
L_{\beta_{i,N},\kappa_{i,N},D_{i,N}}\chi_{i,N}u_N\rangle
\le-\frac54+o(1),
\qquad\sum_i\|\chi_{i,N}u_N\|^2=1.
}
\tag{23}
$$

At least one nonzero branch consequently has normalized scalar Rayleigh quotient at most $-5/4+o(1)$, and its scalar heat trace is at least $\exp[\beta_{i,N}(5/4-o(1))]$. If the chosen native times belong to a fixed finite positive set, at least one branch has a strictly positive extensive heat exponent. This does not invalidate the actual matrix heat/source comparison for such a partition; it prevents proving that every branch's scalarized trace is exponentially small on a cover of (3).

The condition that the spatial domains cover this well matters. A source-specific observation may avoid it, and a partition with a nonvanishing IMS debit has a different numerical budget. Neither possibility is excluded by (23). The result supplies no lower bound on actual physical source capture in any branch.

## A second unpenalized scalar well

The same compact localization argument at $v=4/9$, without the negative-offset gate, proves a narrower but separate fact about the unpenalized scalar reference. Its exact Gaussian calculation in the moment note is

$$
\frac9{4v}+72v^2-8c_*\sqrt v
=-c_0<0,
\qquad v=4/9,
\qquad c_0=\frac{2408449}{108514224}.
\tag{24}
$$

Cut to a fixed narrow annulus about $|y|^2=4$, a fixed narrow potential cell about $U=64/9$, and a sufficiently large fixed color cap. Equations (14), (16), and (19)--(20) make the cutoff error $o(1)$, while $G$ is uniformly integrable by $G\le4\sqrt2|y|$. Since $F_{\beta,0}/\beta\ge2G$, the resulting actual bounded-domain scalar trial has Rayleigh quotient at most $-c_0+o(1)$ uniformly in $\beta>0$.

This second well has a different quartic value from the often-studied radius-two/$U=4$ packet. It is not evidence of capture by that packet, and its sign need not survive the balance penalty. The stronger theorem (4) uses $v=1/3$ and the genuine negative-offset gate precisely to retain the penalty conclusion.

## Implication and provenance

The complete finite-Fock penalty can be useful in the genuine matrix operator while its instantaneous scalarization remains too large. The mode-spacing argument is exact, and the negative scalar well survives all source-compatible penalties $\kappa=o(d)$. Improving only a scalar free-energy barrier, changing among finitely many fixed heat times, or taking a larger such penalty cannot close the scalar trace on a covered copy of (3). The actual fermionic transport, its temporal entropy or polar loss, or a proved physical source observation avoiding this region must supply additional information.

The explicit conservative entropy threshold in [the all-time path theorem](core-thermal-entropy-anti-concentration.md) does not yet pay for this well, even without a penalty. On (3) take $r_0^2=3-\epsilon$ and $M_0=2M$. Its threshold satisfies

$$
\boxed{
\epsilon_*(t)\le\frac{q(t)}{64}
\le\frac{t r_0^2}{2592M_0^4}
\le\frac{t}{2592r_0^2}
<\frac54t.
}
\tag{25}
$$

The second last inequality uses $M_0\ge r_0$, as required by a nonempty cap: $|y|^2=\operatorname{Tr}\sum_i y_i^2\le N\tau(y)^2\le M_0^2$. Equations (5) and (25), with $\kappa=0$, make the scalar term $e^{-d\epsilon_*}Z_{\rm scalar}$ exponentially large at every fixed $t>0$. This is a limitation of that displayed sufficient upper estimate, not of the true temporal entropy or the exact chronological identity. The nonperturbative hard-band mismatch, additional polar cancellation and actual source geometry retain information outside this certificate.

The exact entry was reread in full. The accepted inputs are the native normalization, finite-Fock occupation identity, trace-norm Lipschitz estimate and genuine matrix-to-scalar comparison. The new ingredient from a focused helper is the exact eighth-moment polynomial certificate; its reproducible integer calculation was checked once in that note. The greedy finite-Fock level, Gaussian concentration with rank-explicit cap, native cutoff, penalized scalar trial and finite-partition consequence are derived here. No independent broad audit, unchanged certificate rerun, new external premise, other research unit, forum or AGENTS2.md was used. New mathematical conclusions remain pending independent review.
