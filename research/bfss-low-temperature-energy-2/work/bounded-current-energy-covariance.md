# Bounded current and energy covariance

The full radial current and its remaining Gibbs reflection difference admit exact representations by bounded, inverse-temperature-independent observables. The energy insertion is an explicit temperature derivative. At fixed positive mass this derivative disappears in an integrated or distributional rank limit. A bounded observable multiplied by the mean energy remains, so the representation does not yet close the signed two-temperature mass response.

The [entry](../ENTRY.md) was read in full. The inputs are the [actual spectral floor and inverse-energy deficit](inverse-energy-cartan-deficit.md), [inverse-energy radial Clifford estimate](inverse-energy-radial-clifford.md), and [reflected current sum](radial-reflected-current-sum.md). The Markdown style skill is applied. This new deduction has not undergone independent review.

## Bounded current

Fix one spinor index, the original positive-mass physical Hamiltonian, and the ordinary Gibbs state. Write

\[
H=Q^2+sM^2,\qquad M=\sqrt W,\qquad
E=H^{1/2},\qquad H\ge E_*=\frac{33}{40}N^2s,
\]

\[
\rho_\beta=\frac{e^{-\beta H}}{\mathcal Z(\beta)},\qquad
U=\langle H\rangle_\beta,\qquad u=U/N^2.
\tag{1}
\]

Let \(Z=\mathcal G_b(f_RU_{\rm rad})\) be the Hermitian contraction with exact actual energy bandwidth \(b\). Its definition is independent of \(\beta\), and

\[
L_Z:=\|[H,Z]\|\le C_kb.
\tag{2}
\]

Here \(U_{\rm rad}\) denotes the radial Majorana, to distinguish it from the mean energy \(U\). Set

\[
A=\frac12\{M,Z\},\qquad J=i[Q,A],\qquad
S=QE^{-1},\qquad T=AE^{-1}.
\tag{3}
\]

The normalized current is the bounded Hermitian operator

\[
\boxed{C_J=\sqrt s\,E^{-1}JE^{-1}
=i\sqrt s\,(S^\dagger T-T^\dagger S).}
\tag{4}
\]

Indeed, \(\|S\|\le1\) and \(\|ME^{-1}\|\le s^{-1/2}\). The Sylvester integral for the square-root commutator gives

\[
[E,Z]=\int_0^\infty e^{-tE}[H,Z]e^{-tE}\,dt,
\qquad \|[E,Z]\|\le\frac{L_Z}{2\sqrt{E_*}}.
\tag{5}
\]

Consequently,

\[
\|EZE^{-1}\|\le1+\frac{L_Z}{2E_*},
\]

\[
\|MZE^{-1}\|
\le\frac1{\sqrt s}\left(1+\frac{L_Z}{2E_*}\right),
\qquad \|ZME^{-1}\|\le\frac1{\sqrt s}.
\]

This proves the explicit estimate

\[
\boxed{\|C_J\|\le2+\frac{L_Z}{2E_*}.}
\tag{6}
\]

All equalities first hold on the physical form core. Formula (4) defines their bounded extension. No estimate multiplies a small thermal defect by an uncontrolled radius or supercharge.

## Exact energy covariance

For any bounded Hermitian \(\beta\)-independent operator \(C\), put \(c(\beta)=\langle C\rangle_\beta\). The ordinary Gibbs derivative is

\[
c'=-\operatorname{Tr}\rho_\beta(H-U)C.
\tag{7}
\]

The expression on the right is real because \(H\) commutes with \(\rho_\beta\). Hence

\[
\operatorname{Tr}\rho_\beta HC=Uc-c'.
\tag{8}
\]

Applying (8) to (4), with \(a_J=\langle C_J\rangle_\beta\), gives the exact finite-rank identity

\[
\boxed{
j_J(\beta,s):=\frac{\langle J\rangle_\beta}{N^2}
=\frac{u(\beta,s)a_J(\beta,s)-a_J'(\beta,s)/N^2}{\sqrt s}.}
\tag{9}
\]

Equivalently, the normalized energy insertion is the thermal covariance of \(H\) with a bounded observable. Formula (9) does not factorize the energy insertion.

Let \(I=[\beta_0,\beta_1]\subset(0,\infty)\) and define

\[
\Delta_Iu=u(\beta_0,s)-u(\beta_1,s)\ge0.
\]

Thermal Cauchy–Schwarz and \(U'=-\operatorname{Var}_\beta(H)\) imply

\[
|c'|^2\le\operatorname{Var}_\beta(H)
\operatorname{Var}_\beta(C)
\le\|C\|^2\operatorname{Var}_\beta(H),
\]

\[
\boxed{
\left\|\frac{c'}{N^2}\right\|_{L^2(I)}
\le\frac{\|C\|}{N}\sqrt{\Delta_Iu}.}
\tag{10}
\]

The signed integral has the stronger exact endpoint form

\[
\left|\int_I\frac{c'}{N^2}\,d\beta\right|
=\frac{|c(\beta_1)-c(\beta_0)|}{N^2}
\le\frac{2\|C\|}{N^2}.
\tag{11}
\]

For example,

\[
\boxed{
\int_I j_J\,d\beta
=\frac1{\sqrt s}\int_Iu a_J\,d\beta
-\frac{a_J(\beta_1)-a_J(\beta_0)}{N^2\sqrt s}.}
\tag{12}
\]

At every fixed \(s>0\), the available uniform mean-energy bound makes the derivative term in (9) tend to zero in \(L^2(I)\). Equations (10)–(12) give no pointwise estimate for \(a_J'/N^2\) at a prescribed temperature. In particular, they do not license removing this derivative from a prescribed pair of temperature endpoints without an additional regularity argument. Even when such a pointwise passage is available, the term \(\Delta_\beta(u a_J)/\sqrt s\) remains.

## Entire Gibbs reflection residual

The [reflected-current identity](radial-reflected-current-sum.md#exact-remaining-gibbs-difference) uses \(D_Z=1-Z^2\) and gives

\[
\mathcal R_N
=\frac1{N^2}\operatorname{Re}\left[
\langle JD_Z\rangle
+\beta\mathscr D_\beta([H,Z],JZ)\right]
=\frac{\langle J-ZJZ\rangle}{N^2}.
\tag{13}
\]

Both terms on the first line are retained in what follows. Define

\[
Z_E=EZE^{-1},\qquad
C_{\mathcal R}=C_J-Z_E^\dagger C_JZ_E.
\tag{14}
\]

The bounded operator \(Z_E\) need not be Hermitian, while \(C_{\mathcal R}\) is Hermitian and independent of \(\beta\). Direct substitution gives

\[
\boxed{
C_{\mathcal R}=\sqrt s\,E^{-1}(J-ZJZ)E^{-1}.}
\tag{15}
\]

Writing \(q_Z=L_Z/(2E_*)\), its norm obeys

\[
\|C_{\mathcal R}\|
\le\bigl[1+(1+q_Z)^2\bigr]\|C_J\|,
\tag{16}
\]

and the difference from the simpler bounded reflection satisfies

\[
\|C_{\mathcal R}-(C_J-ZC_JZ)\|
\le(2q_Z+q_Z^2)\|C_J\|.
\tag{17}
\]

In particular, at fixed mass and bandwidth the norm in (16) stays bounded as rank grows, and (17) tends to zero. If \(r=\langle C_{\mathcal R}\rangle_\beta\), the exact residual becomes

\[
\boxed{
\mathcal R_N(\beta,s)
=\frac{u(\beta,s)r(\beta,s)-r'(\beta,s)/N^2}{\sqrt s},
\qquad
r'=-\operatorname{Tr}\rho_\beta(H-U)C_{\mathcal R}.}
\tag{18}
\]

The estimates (10) and (11) apply with \(C=C_{\mathcal R}\). Thus the whole contraction-defect plus KMS remainder, including their relative sign, has a bounded energy-covariance representation. This is stronger than estimating their absolute values separately. It does not imply a small or temperature-independent value of \(ur\).

The reflected sum is already bounded by a mass-integrable envelope after rank is taken first. Combining its exact identity with (18) leaves the signed temperature behavior of \(ur\), together with the endpoint qualification following (12), as the remaining issue. No rank–mass interchange is inferred from the fixed-mass derivative estimate.

## Inverse-energy supercharge reflection

There is a second exact bounded reflection that records the mass-energy deficit. Let

\[
F=\frac12(S+S^\dagger),\qquad D_F=1-F^2.
\]

The established estimates give

\[
\|F\|\le1,\qquad
\|[H,F]\|\le\sqrt s,\qquad
\|S-S^\dagger\|\le\frac{C}{N^2\sqrt s}.
\tag{19}
\]

For any bounded Hermitian \(C\), direct expansion and trace cyclicity yield

\[
\boxed{
2\langle C\rangle
=\langle\{D_F,C\}\rangle
+\operatorname{Re}\langle F\{F,C\}\rangle
-\operatorname{Re}\operatorname{Tr}([F,\rho_\beta]FC).}
\tag{20}
\]

The Gibbs Duhamel formula, Schatten Hölder inequality, and (19) give

\[
\|[F,\rho_\beta]\|_1\le\beta\sqrt s.
\]

Therefore

\[
\boxed{
\left|\langle C\rangle-\operatorname{Re}\langle D_FC\rangle\right|
\le\frac12\|\{F,C\}\|_\beta
+\frac{\beta\sqrt s}{2}\|C\|.}
\tag{21}
\]

This formula applies to both \(C_J\) and \(C_{\mathcal R}\). It is an exact reduction with a displayed anticommutator term. The next section proves that term tends to zero for \(C_J\) at fixed mass in the first rank limit, using a bounded-radius band approximation.

The positive mass-energy contraction is

\[
D_0=1-S^\dagger S=E^{-1}sM^2E^{-1}.
\]

Since \(\|F^2-S^\dagger S\|\le\|S-S^\dagger\|\), the retained insertion in (21) differs from \(\operatorname{Re}\langle D_0C\rangle\) by a rank-suppressed operator-norm error. Write it as the expectation of a bounded Hermitian operator:

\[
g_C=\operatorname{Re}\langle D_FC\rangle
=\left\langle\frac12\{D_F,C\}\right\rangle.
\]

Its exact derivative is

\[
\boxed{
g_C'=-\operatorname{Re}\langle(H-U)D_FC\rangle
=-\operatorname{Cov}_\beta\left(H,\frac12\{D_F,C\}\right).}
\tag{22}
\]

The covariance here is the ordinary trace covariance; the displayed expression is real. The scalar relation

\[
d_0'=Ud_0-s\langle M^2\rangle,
\qquad d_0=\langle D_0\rangle,
\]

controls the insertion \(C=1\). It does not bound the centered insertion (22) for \(C=C_J\) or \(C_{\mathcal R}\), nor its signed temperature difference. The same derivative estimate (10) applies to \(g_C\), but it again removes only a derivative term after temperature integration, leaving the corresponding product with \(u\).

## Anticommutator of the bounded current

Introduce the bounded radius contractions

\[
G_0=\sqrt s\,ME^{-1},\qquad
G=\frac12(G_0+G_0^\dagger),\qquad
B_G=\frac12\{G,Z\},
\]

\[
\epsilon_N=C_0(N^2-1)^{1/3},\qquad
\alpha_*=(1+\epsilon_N/E_*)^{1/2}.
\tag{23}
\]

The radial resolvent estimates give

\[
\|[M,E^{-1}]\|\le\frac{2\alpha_*}{\pi E_*},
\qquad
\|M[Z,E^{-1}]\|\le\frac{2L_Z}{\pi\sqrt s\,E_*}.
\tag{24}
\]

For example, use the inverse-square-root resolvent formula, the radial form inequality \(\|[H,M]\psi\|^2\le\langle\psi,(H+\epsilon_N)\psi\rangle\), and

\[
\int_0^\infty t^{-1/2}(E_*+t)^{-3/2}\,dt=2/E_*.
\]

Put \(\delta_S=\|S-F\|\), \(\delta_G=\|G_0-G\|\), and \(B_0=\sqrt s\,T\). The exact identity

\[
B_0-B_G=\frac12\{G_0-G,Z\}
+\frac{\sqrt s}{2}M[Z,E^{-1}]
\]

implies

\[
\|B_0-B_G\|\le\delta_G+\frac{L_Z}{\pi E_*},
\qquad
\delta_G\le\frac{\sqrt s\,\alpha_*}{\pi E_*}.
\]

Consequently

\[
C_J=i[F,B_G]+R_J,
\]

\[
\|R_J\|\le
2\delta_S\left(1+\frac{L_Z}{4E_*}\right)
+2\delta_G+\frac{2L_Z}{\pi E_*}.
\tag{25}
\]

Every term on the right tends to zero as \(N\to\infty\) at fixed \(s,b\). Also \(S^\dagger S+G_0^\dagger G_0=1\), so the operator

\[
E_{\rm iso}=F^2+G^2-1
\]

satisfies \(\|E_{\rm iso}\|\le2\delta_S+2\delta_G\to0\). Let \(K_G=[G,Z]\). The rank-free radius transport bound and (24) give

\[
\boxed{
\|K_G\|_\beta
\le\frac{\sqrt s}{\sqrt{E_*}}\|[M,Z]\|_\beta
+\frac{2L_Z}{\pi E_*}
\le\frac{C}{Nb\sqrt\beta}+\frac{C_kb}{N^2s}.}
\tag{26}
\]

Controlling a right factor \(G\) requires a further argument. Apply the same positive time filter to the bounded Hermitian contraction \(G\):

\[
G_b=\mathcal G_b(G).
\]

This is a bounded Hermitian contraction of actual energy bandwidth \(b\). Since the filter commutes with left and right multiplication by \(E^{-1}\), the [radial displacement estimate](band-limited-radius-transport.md) implies, for \(\beta b\le1\),

\[
\boxed{
\|G-G_b\|_\beta
\le\frac{\sqrt s}{\sqrt{E_*}}
\|M-\mathcal G_b(M)\|_\beta
\le\frac{C_k}{Nb\sqrt\beta}.}
\tag{27}
\]

One may define the intermediate unbounded filter through energy compressions; the left side is the difference of two bounded operators. The displacement bound \(\|M(t)-M\|_\beta^2\le t^2/(2\beta)+|t|/2\), followed by the time average, supplies the last inequality.

The thermal multiplication estimate for bounded banded operators therefore yields, for every bounded \(O\),

\[
\boxed{
\|OG\|_\beta
\le C_k\|O\|_\beta
+\frac{C_k\|O\|}{Nb\sqrt\beta},
\qquad \beta b\le1.}
\tag{28}
\]

In particular, right factors of \(G\) can be controlled without assuming that arbitrary right multiplication is bounded in the Gibbs norm.

The remaining algebra is exact:

\[
\{F,i[F,B_G]\}
=i[F^2,B_G]
=-\frac i2\{G,\{G,K_G\}\}
+i[E_{\rm iso},B_G].
\tag{29}
\]

Apply (28) at most twice to the first term. All other multipliers have operator norm at most a fixed constant. Equations (25)–(29) prove

\[
\|\{F,C_J\}\|_\beta
\le C_k\left[
\|K_G\|_\beta+\frac1{Nb\sqrt\beta}
+\|E_{\rm iso}\|+\|R_J\|\right].
\]

Thus, at every fixed positive \(s,b\), uniformly on a compact positive temperature interval with \(\beta b\le1\),

\[
\boxed{\lim_{N\to\infty}\sup_{\beta\in I}
\|\{F,C_J\}\|_\beta=0.}
\tag{30}
\]

This result does not use a mean-defect substitution. Inserting it into (21) leaves the bounded deficit insertion \(g_{C_J}\) and the thermal commutator term. The latter has the displayed \(O_I(\sqrt s)\) bound. After multiplying by \(u/\sqrt s\) in (9), this is only \(O_I(u)\), which is insufficient by itself for a mass-integrable quotient by \(s\).

## Scope

The bounded primitive, the exact energy-covariance identities, and the fixed-mass temperature-norm estimates above require no closure assumption. They remove an unbounded-insertion ambiguity from the current reflection calculation and specify the remaining signed observable.

They do not prove the required integrable two-temperature mass envelope. A bound on the signed difference of \(ur\), or a relation that cancels it in the physical temperature comparison, is still needed. Small mean defects and the scalar inverse-energy deficit equation do not supply that bound by themselves.
