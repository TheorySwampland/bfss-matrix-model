# Kinetic control at small configuration frequency

## Result

The actual scalar color-active kinetic estimate improves when the one-particle Yukawa coefficient has its smallest natural size. The same observation gives a finer joint potential–Yukawa resolution of the actual radial mean. Both conclusions retain the complete physical form and every outgoing angular component.

Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},
\qquad \delta=(Nd)^{-1/2}=hs,
\qquad A(y)=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i.
\tag{1}
$$

For a compact physical form vector $z$, let $n=\|z\|$, $e=q_L[z]$, and

$$
\mathcal K[z]
=h^2\sum_{a,k,i}\|[y_k,\partial_i]_{\mathfrak g}^a z\|^2.
\tag{2}
$$

Suppose $z$ is supported where $|y|\le\rho$ and $\|A(y)\|\le a$, with $0<a\le a_0$ for a fixed $a_0$. The new estimate is

$$
\boxed{
\begin{aligned}
e\le E_0n^2\quad\Longrightarrow\quad
\mathcal K[z]+\sum_\alpha\|\mathscr P_{A,\alpha}z\|^2
\le C_{\rho,a_0,E_0}\left[
(s^{-2}+a/s+a^2)n^2+a\sqrt{Ne}\,n
\right].
\end{aligned}
}
\tag{3}
$$

Here $\mathscr P_{A,\alpha}$ is the actual Clifford-valued first-order operator from the [potential-frame theorem](core-potential-frame-frequency.md). In particular,

$$
\boxed{
\|A(y)\|\le M/s,\quad q_L[z]\le C_0h\|z\|^2
\quad\Longrightarrow\quad
\mathcal K[z]^{1/2}
+\left(\sum_\alpha\|\mathscr P_{A,\alpha}z\|^2\right)^{1/2}
\le C_{M,\rho,C_0}s^{-1}\|z\|.
}
\tag{4}
$$

The norm order is $N^{-1/2}$, improving the unrestricted $N^{-1/4}$ estimate. Color frequencies of order $N^{-1/2}$ and common commutants remain, so (4) does not imply small ordinary kinetic energy.

For the actual mass packet and the small-frequency observation from [the constraint theorem](core-configuration-frequency.md), the mean image $m_G=G\chi h\partial_xu$ has an exact joint Fourier frame with

$$
\boxed{
\begin{aligned}
\left|\sum_{j,k}q_L[F_{jk}m_G]-q_L[m_G]\right|
&\le C_M(K_f^2+K_V^2)h^3,\\
\sum_{j,k}\|[Q_\alpha,F_{jk}]m_G\|^2
&\le C_M(K_f^2+K_V^2)h^3
\qquad(K_f\le h^{-1}).
\end{aligned}
}
\tag{5}
$$

Thus $K_f,K_V=o(h^{-1/2})=o(N)$ give total energy error $o(h^2)$ and charge-commutator norm $o(h)$. This is finer than the unrestricted mean-image range $o(N^{3/4})$. Under nonvanishing original observation, these channels have relative spectral capture at energy scale $h$. Neither observation probability nor a coupled dimension bound is obtained.

The same observed packet has a further necessary property: nonvanishing norm forces ordinary gauge-orbit kinetic energy of order one and a fermion color Casimir of order $Nd$. This follows by integrating the actual fiber inequality from the endpoint kinetic calculation, without assuming a potential endpoint. Thus the improved active derivative bound does not imply small ordinary kinetic energy even on the actual packet.

These are forty-sixth-batch direct derivations, pending independent review. The accepted full scalarization, Fierz identity and force calculation are used at their existing scope. The changes are the retained configuration frequency, a smaller curvature bound, and their application to the actual mean image and its physical orbit.

## Frequency-dependent double commutator

Keep the Cartesian notation of [the potential-frame calculation](core-potential-frame-frequency.md#convention):

$$
\Phi=\delta\mathcal J(A),\qquad
R_\alpha=[Q_\alpha,\Phi],\qquad
S_\alpha=[\Phi,R_\alpha],
\qquad C_\alpha^{(3)}=\sum_jc(E_je_\alpha)F_j.
\tag{6}
$$

The superscript distinguishes the cubic color Dirac operator from the radial Clifford multiplier used later. On the support of $z$, the actual quadratic-column frequency argument gives

$$
\left\|([\Phi,\partial_j\Phi])_j\right\|
\le Ca\delta,
\qquad
\left\|((\partial_j\Phi))_j\right\|\le C.
\tag{7}
$$

The exact positive double-commutator identity is unchanged:

$$
2\|R_\alpha z\|^2
=\langle z,[\Phi,[L,\Phi]]z\rangle
-2\operatorname{Re}\langle Q_\alpha z,S_\alpha z\rangle.
\tag{8}
$$

Its first term therefore satisfies

$$
\left|\langle z,[\Phi,[L,\Phi]]z\rangle\right|
\le C\left(h^2n^2+ha\delta\,n\|h\nabla z\|\right).
\tag{9}
$$

The full second charge commutator, including its differentiated coefficient, is

$$
\delta^{-2}S_\alpha
=-i\mathscr P_{A^2,\alpha}
-hC_{A,\alpha}
-ih[\mathcal J(A),C_\alpha^{(3)}]
+c(A^2Be_\alpha),
\quad
C_{A,\alpha}=\sum_jc(AE_je_\alpha)F_j.
\tag{10}
$$

The following bounds retain $a$:

$$
\begin{aligned}
\|\mathscr P_{A^2,\alpha}z\|
&\le C_\rho a\sqrt N\,\|h\nabla z\|,\\
h\|C_{A,\alpha}\|
&\le Ca\sqrt N,\\
h\|[\mathcal J(A),C_\alpha^{(3)}]\|
&\le Ca/s,\\
\|c(A^2Be_\alpha)z\|
&\le Ca^2(\sqrt e+n).
\end{aligned}
\tag{11}
$$

For the first line, $\|A^2\|_{\rm HS}\le a\|A\|_{\rm HS}\le C_\rho a\sqrt N$ controls the complete coefficient row. For the second line one may use $\sum_j|AE_je_\alpha|^2\le Cda^2$, the exact Clifford row norm, and the full $F_j$ column bound $C\sqrt{Nd}$. The third line is the accepted degree-three conjugation-frequency estimate with bandwidth $3a$, followed by $\|C_\alpha^{(3)}\|\le C\sqrt{Nd}$. The last line uses physical positivity of the scalar potential and boundedness of $\Phi$ on the compact ball.

Since $\|h\nabla z\|\le C_\rho(n+\sqrt e)$, (10)–(11) imply

$$
\|S_\alpha z\|
\le C_{\rho,a_0}\delta^2a\sqrt N(n+\sqrt e).
\tag{12}
$$

Equations (8)–(12), after division by $\delta^2$, give the unnormalized bound

$$
\boxed{
\|\delta^{-1}R_\alpha z\|^2
\le C\left[
s^{-2}n^2+(a/s)n(n+\sqrt e)
+a\sqrt N\sqrt e(n+\sqrt e)
\right].
}
\tag{13}
$$

There is no derivative of the norm function $\|A(y)\|$ in this calculation. Its upper bound is used only on the support of the actual input.

## Potential remainder and scalarization

The exact first charge commutator remains

$$
\delta^{-1}R_\alpha
=\mathscr P_{A,\alpha}
-ihC_\alpha^{(3)}+ic(ABe_\alpha).
\tag{14}
$$

The cubic anomaly has squared norm at most $Cs^{-2}n^2$. The [configuration-dependent force bound](core-balanced-force.md) applies because

$$
m(y)=\left(\sum_i\|y_i\|_{\rm op}^2\right)^{1/2}
\le3\|A(y)\|\le3a.
\tag{15}
$$

The exact coefficient identity $Ab=\mathcal G_v$, together with that force estimate, gives

$$
\|c(ABe_\alpha)z\|^2
\le C_\rho\left[a^2e+(a/s+s^{-2})n^2\right].
\tag{16}
$$

Combining (13)–(16) bounds the full potential-frame row by

$$
C\left[
(s^{-2}+a/s)n(n+\sqrt e)
+a\sqrt N\sqrt e(n+\sqrt e)+a^2e
\right].
\tag{17}
$$

The exact [scalarization identity](core-curl-coercivity.md#exact-scalarization) retains the fermion correction:

$$
\sum_\alpha\|\mathscr P_{A,\alpha}z\|^2
=16\mathcal Q[z]
-14h^2\sum_j
\langle z,[\mathcal J(A),F_j]\partial_jz\rangle,
\tag{18}
$$

where $\mathcal Q$ is the scalar curl-plus-Gauss form. Its last term is at most

$$
C(a/s)n\|h\nabla z\|
\le C(a/s)n(n+\sqrt e)
\tag{19}
$$

by the same frequency-dependent column. Thus $\mathcal Q$ obeys (17).

The further exact curvature identity is

$$
\mathcal Q[z]=\mathcal K[z]
-h^2\sum_{i,k}
\langle\partial_i z,
\operatorname{ad}_{[y_i,y_k]_{\mathfrak g}}\partial_kz\rangle.
\tag{20}
$$

This time no scalar-potential cutoff is needed. The coefficient in the last term has operator norm at most $Cm(y)^2\le Ca^2$, since

$$
\|\operatorname{ad}_{[y_i,y_k]}\|
\le2\|\operatorname{ad}_{y_i}\|
       \|\operatorname{ad}_{y_k}\|,
\qquad
\sum_i\|\operatorname{ad}_{y_i}\|^2\le4m(y)^2.
\tag{21}
$$

Consequently the curvature form is at most $Ca^2(e+n^2)$. This proves the full unnormalized estimate

$$
\boxed{
\mathcal K[z]+\sum_\alpha\|\mathscr P_{A,\alpha}z\|^2
\le C\left[
(s^{-2}+a/s)n(n+\sqrt e)
+a\sqrt N\sqrt e(n+\sqrt e)
+a^2(e+n^2)
\right].
}
\tag{22}
$$

For $e\le E_0n^2$, it implies (3). At $a=M/s$ and $e\le C_0hn^2$, the relation $\sqrt{Nh}=s^{-1}$ gives (4).

## Actual observed mean

Let $u\in\operatorname{Ran}\Pi_\varepsilon$, $\|u\|=1$, for the actual global physical Hamiltonian or native full Dirichlet realization. Fix a compact interior annular cutoff $\chi$. Put

$$
\mu(\omega)=\|A(\omega)\|,\qquad
G=\beta(s\mu/M),\qquad
m_G=G\chi h\partial_xu,\qquad
z_{G,\alpha}=xG\chi t_\alpha u,
\qquad A_G=\|x\sqrt V G\chi u\|^2.
\tag{23}
$$

Here $M\ge2$ is fixed and $\beta$ is the fixed cutoff from the preceding configuration-frequency theorem. On this support $\|A(y)\|\le C_\chi M/s$. That theorem supplies

$$
\begin{gathered}
\|m_G\|\le C\sqrt h,\qquad
Q_\alpha m_G=-3hz_{G,\alpha}+O_M(h^{5/4}),\\
q_L[m_G]=18h^2A_G+O_M(h^{9/4}),
\qquad \|h\nabla m_G\|\le C_M\sqrt h.
\end{gathered}
\tag{24}
$$

Use (22) with these absolute bounds. There is no division by a potentially small observed norm:

$$
\boxed{
\mathcal K[m_G]
+\sum_\alpha\|\mathscr P_{A,\alpha}m_G\|^2
\le C_Mhs^{-2}=O_M(h^{3/2}),
\qquad
\|[Q_\alpha,\Phi]m_G\|\le C_Mh^{3/2}.
}
\tag{25}
$$

The compact ordinary kinetic bound in (24) follows from $q_L[m_G]=O(h^2)$ and the bounded negative potential. The result therefore applies before any normalization.

There is a useful pointwise bound on this same support. The elementary matrix commutator estimate gives $v(\omega)\le Cm(\omega)^2$, while $m(\omega)\le3\mu(\omega)$. Hence

$$
0\le V(\omega)=s^2v(\omega)\le C_M.
\tag{26}
$$

All fixed potential powers are consequently bounded there, without a growing truncation of $V$. The refined force estimate applied to $m_G$ also yields

$$
\|x^{-1}|\nabla_SV|m_G\|^2
\le C_M\left(q_L[m_G]+\|m_G\|^2\right)
\le C_Mh.
\tag{27}
$$

## Fine joint frame

Let $F_j^K$ be the exact real trigonometric frame used in [the mean-image calculation](core-centered-curvature.md#result), with odd $K$. Choose fixed real phases and bounded scales and set

$$
Z=z_0+\theta f,\qquad W=w_0+\kappa V,\qquad
F_{jk}=F_j^{K_f}(Z)F_k^{K_V}(W).
\tag{28}
$$

Its exact identity $\sum_{j,k}F_{jk}^2=I$ gives

$$
\sum_{j,k}\|F_{jk}m_G\|^2=\|m_G\|^2.
\tag{29}
$$

The same full matrix multiplier identity and Fourier cancellation as in the accepted calculation give three energy errors:

$$
\begin{aligned}
\text{Yukawa derivative:}&\quad CK_f^2h^2\|m_G\|^2,\\
\text{scalar derivative:}&\quad
 CK_V^2h^2\|x^{-1}|\nabla_SV|m_G\|^2,\\
\text{matrix commutator:}&\quad
 CK_f^2h\delta(M/s)\|m_G\|\|h\nabla m_G\|.
\end{aligned}
\tag{30}
$$

The angular radial correction in $\partial f$ commutes with $f$ and does not enlarge its commutator row. Each line of (30) is bounded by $C_MK_*^2h^3$, where $K_*^2=K_f^2+K_V^2$. This proves the first line of (5).

For the complete charge commutator, define

$$
\mathcal B_Q=\sum_{j,k}F_{jk}Q_\alpha F_{jk}-Q_\alpha.
\tag{31}
$$

The scalar $V$ frame cancels exactly. Fourier orthogonality gives

$$
\mathcal B_Q
=\frac1{K_f}\sum_{\ell=-(K_f-1)/2}^{(K_f-1)/2}
e^{-i\ell Z}Q_\alpha e^{i\ell Z}-Q_\alpha.
\tag{32}
$$

The first conjugation derivative cancels by symmetry in $\ell$. To control the second, put $z_t=e^{itZ}m_G$. Its configuration support is unchanged, and the full Yukawa derivative column gives

$$
\|z_t\|+\|V^{1/2}z_t\|\le C_M\sqrt h,\qquad
\|h\nabla z_t\|\le C_M\sqrt h(1+h|t|).
\tag{33}
$$

Use the explicit coefficient bounds (10)–(11), without substituting a form bound for this new vector. Since $a\sqrt N=O_M(1)$ on the support,

$$
\|S_\alpha z_t\|
\le C_M\delta^2\sqrt h(1+h|t|)
\le C_Mh^2
\quad (|t|\le K_f\le h^{-1}).
\tag{34}
$$

Passing from $\Phi$ to $f=x^{-1}\Phi$ retains the exact extra scalar term

$$
[f,[Q_\alpha,f]]
=x^{-2}[\Phi,[Q_\alpha,\Phi]]
+2x^{-1}[\Phi,[Q_\alpha,x^{-1}]]\Phi.
\tag{35}
$$

The second term is at most $C_Mh^2\|z_t\|$: the radial identity $[f,C_\alpha]=2ih t_\alpha$ and (26) bound the actual potential Clifford multiplier. It is therefore smaller than (34). Twice integrating (32) proves

$$
\|\mathcal B_Qm_G\|\le C_MK_f^2h^2.
\tag{36}
$$

Finally use the exact identity

$$
\sum_{j,k}\|[Q_\alpha,F_{jk}]m_G\|^2
=\sum_{j,k}q_L[F_{jk}m_G]-q_L[m_G]
-2\operatorname{Re}\langle Q_\alpha m_G,\mathcal B_Qm_G\rangle.
\tag{37}
$$

The energy difference is bounded by (30), and $\|Q_\alpha m_G\|\le C_Mh$. Equations (36)–(37) prove the second line of (5). No angular Hessian of $G$ or derivative of a source is used.

## Transport, capture and label width

The exact norm frame preserves the squared source norm in (24). Combining it with (5) gives

$$
\boxed{
\sum_{j,k}
\|h^{-1}Q_\alpha F_{jk}m_G+3F_{jk}z_{G,\alpha}\|^2
\le C_M\left(h^{1/2}+K_*^2h\right).
}
\tag{38}
$$

The radial Clifford conversion uses the accepted full commutator row

$$
\sum_{j,k}\|[C_\alpha,F_{jk}]z\|^2
\le CK_f^2h^2\|V^{1/2}z\|^2.
\tag{39}
$$

Applied to $z_{G,\alpha}$, (26) makes its weighted norm bounded. Thus (38) also holds with $Q_\alpha,z_{G,\alpha}$ replaced by $q_\alpha,-xG\chi b_\alpha u$, in the corresponding sign convention. Subtracting the sixteen-label average gives

$$
\boxed{
\sum_{j,k}
\|h^{-1}(K_\alpha-\overline K)F_{jk}m_G
  +3xG\chi F_{jk}(b_\alpha-\overline b)u\|^2
\le C_M(h^{1/2}+K_*^2h).
}
\tag{40}
$$

For $K_f,K_V=o(h^{-1/2})$, the complete centered potential variance is therefore transported to the mean channels with an error tending to zero. Its possible nonzero value is retained.

Nonnegativity of the actual output Hamiltonian gives, for fixed $A>0$,

$$
\sum_{j,k}\|\mathbf1_{(Ah,\infty)}(L)F_{jk}m_G\|^2
\le\frac{h}{A}
\left[18A_G+O_M(h^{1/4}+K_*^2h)\right].
\tag{41}
$$

If $\|G\chi u\|\ge b_0>0$, the preceding uncertainty theorem gives $\|m_G\|^2\ge c_{M,b_0}h$. Hence (41) is a relative capture bound for the whole normalized mean row. It is at scale $h$, not the original mass scale $h^{5/3}$.

Choose the fixed scales in (28) so that the bounded spectra of $f$ and $V$ on this support each lie strictly inside one period. For the corresponding ordinary joint label widths $b_f,b_V$, the exact scalar frame tail satisfies

$$
\sum_{j,k}\|\mathbf1_{\text{outside the label widths}}F_{jk}m_G\|^2
\le C_M\left((K_fb_f)^{-1}+(K_Vb_V)^{-1}\right)\|m_G\|^2.
\tag{42}
$$

No growing potential period is necessary because of (26). For example, odd $K_f,K_V\asymp h^{-3/8}$ and widths $b_f,b_V=h^{1/4}$ give total energy error $O(h^{9/4})$, the transport bound $O(h^{1/4})$ in (38)–(40), and relative label-tail bound $O(h^{1/8})$.

## Orbital cost of the actual observed packet

The [fiber inequality](core-endpoint-kinetic.md#yukawa-expectation-forces-orbital-energy) also applies to $w=G\chi u$ from (23). Put $n=\|w\|$, and let $\rho_a$ be the actual fermion color generators. The color inertia and its largest eigenvalue are

$$
\Lambda_y=\sum_i\operatorname{ad}_{y_i}^{*}\operatorname{ad}_{y_i},
\qquad \lambda_*(y)=\|\Lambda_y\|
\le\|A(y)\|^2
\le\Lambda_M:=4\rho^2M^2/s^2.
\tag{43}
$$

Here $x\le\rho$ on the cutoff support. At almost every principal-orbit configuration, physical equivariance makes $w(y)$ invariant under its stabilizer and fixes its orbit derivative. The corresponding ordinary kinetic contribution is

$$
\mathcal E_{\rm orb}[w]
=h^2\int\langle\rho w(y),\Lambda_y^+\rho w(y)\rangle\,dy
\le\|h\nabla w\|^2.
\tag{44}
$$

The pseudoinverse is used on the orbit range. The formula follows first for smooth physical sections and then by physical form approximation; singular orbit strata have ambient measure zero. It imposes no pointwise assertion on a singular stratum.

Write $\mathcal C_F[w]=\sum_a\|\rho_aw\|^2$ and $Y_w=\langle w,\Phi w\rangle$. Integrating the fiber inequality and applying Cauchy--Schwarz to $Y_w$ gives, when $n>0$,

$$
\boxed{
\mathcal C_F[w]\ge
\frac{N^2|Y_w|^2}{240\Lambda_M n^2},
\qquad
\mathcal E_{\rm orb}[w]\ge
\frac{h^2N^2|Y_w|^2}{240\Lambda_M^2 n^2}.
}
\tag{45}
$$

This step needs no common sign for the pointwise Yukawa expectations: the integrated absolute square bounds the square of their signed integral.

The multiplier relation $\Phi=x\mathcal C-2x^4V$, the small-frequency estimate $\|\mathcal Cw\|\le C_M\sqrt h$, and the actual exponential lower-potential observation imply

$$
-Y_w\ge c_\chi n^2-C_M\sqrt h\,n-Ce^{-c\sqrt{Nd}}.
\tag{46}
$$

For the potential term, choose a fixed positive threshold below $81/8$ for $x^6V$. Its bad observation has exponentially small norm on the original packet; the scalar multiplier $G\chi$ commutes with that observation. On its complement, $x^4V$ is bounded below by a positive cutoff-dependent constant. Hence (46) concerns the actual observed vector, without dividing by its norm.

Separate $n^2\le h$ from $n^2>h$, use the positive part of (46), and absorb the exponential remainder. Equations (43)–(45) then prove

$$
\boxed{
\begin{aligned}
\mathcal E_{\rm orb}[w]&\ge c_{M,\chi}n^2-C_{M,\chi}h,\\
h^2\mathcal C_F[w]&\ge
c_{M,\chi}s^{-2}n^2-C_{M,\chi}hs^{-2}.
\end{aligned}
}
\tag{47}
$$

The finite fermion module has $0\le\mathcal C_F\le24NdI$. Thus for a sufficiently small fixed $\kappa_{M,\chi}>0$, its genuine spectral projection $E_F=\mathbf1_{[\kappa_{M,\chi}Nd,24Nd]}(\mathcal C_F)$ satisfies

$$
\boxed{\qquad
\|E_Fw\|^2\ge c'_{M,\chi}\|w\|^2-C'_{M,\chi}h.
\qquad}
\tag{48}
$$

Indeed (47) is $\mathcal C_F[w]\ge cNd\|w\|^2-CNdh$, whereas splitting its spectral integral at $\kappa Nd$ bounds it above by $\kappa Nd\|w\|^2+24Nd\|E_Fw\|^2$.

If $\|G\chi u\|\ge b_0>0$, the ordinary orbit energy is bounded below uniformly, and the compact physical form estimate bounds it above uniformly. The fermion Casimir has order $Nd$ with a nonzero fraction above a fixed multiple of that scale. These are conditional properties of an actual low packet, stronger than a restriction on a chosen endpoint fiber. They prove neither that the small-frequency observation has nonzero probability nor that its full energy has a gap: the negative Yukawa contribution remains of order one and must be retained.

## Domain and limitation

The exact commutator and scalarization identities begin on compact smooth physical vectors and extend to the physical form space using the established compact $H^1$ approximation. A support condition $\|A\|\le a$ can be retained by approximation inside slightly enlarged sublevel sets; the estimates are stable as the enlargement decreases. The frequency cutoff $G$ is Lipschitz. Its actual mean image is a physical form vector by the first-derivative charge product rule from the preceding theorem. All uses of (10), (30) and (35) require only that form regularity and first weak derivatives.

The fine frame acts on the same global or native full Dirichlet Hamiltonian as the original packet. No charge is assumed to preserve a Dirichlet spectral interval, and no differentiated vector receives an additional boundary condition.

The improved active norm reaches the natural color-frequency scale. It does not remove the ordinary kinetic cost of physical gauge-orbit motion or the centralizer normal directions; the [endpoint kinetic calculation](core-endpoint-kinetic.md) makes those limitations explicit. The new relative capture still requires nonvanishing small-frequency observation. Neither the number of surviving coupled channels nor the original positive point-spectrum question is decided.

## Diffuse uncertainty continuation

The fiftieth-batch [diffuse horizontal estimate](core-diffuse-algebra.md) combines an exact curl divergence with completion of squares to bound the inverse-potential moment $\int r^4U^{-1}|z|^2$ by $s^2\mathcal H[z]$, with a uniform leading coefficient. A frequency-sensitive version applies on $s\mu\le M$. The actual scalarization above then supplies inverse-potential and joint-region observation bounds. The curl cost cannot be assigned entirely to the Gauss divergence, but it is not proved orthogonal to the orbital cost; the complete fermion correction still prevents a full-gap conclusion.
