# Full radial reference graph estimate

The positive angular-square reference has the same subplanar radial kinetic bound as the actual BFSS Gibbs state. This controls the radial commutator in the reference current response: on each compact positive temperature–mass rectangle, its normalized contribution is \(O(N^{-2/3})\). The leading reference response therefore equals its actual radial mass expectation up to a rank-vanishing error, with the full radial kinetic operator retained.

This is a full-half-line statement. An artificial Dirichlet wall requires either the interior cutoff construction and a separate transfer, or its boundary-pressure term. The result does not prove an infrared temperature-difference bound or permit replacing the reference partition normalization by the actual one.

The [entry](../ENTRY.md) was read in full. Inputs are [global angular-square pressure comparison](global-angular-square-pressure.md), [subplanar radial kinetic energy](radial-kinetic-pressure.md), and the exact [reference current response](radial-reference-current-response.md). The Markdown style skill is applied. This deduction has not undergone independent review.

## Reference and interpolation

Fix one original supercharge index and use

\[
\eta=\frac1{2N},\qquad
T_{\rm rad}=\eta^2p^2,\qquad p=-i\partial_y,
\qquad S=iUA,\qquad \Lambda=iUL.
\]

These Hermitian angular operators satisfy

\[
S^2=A^2,\qquad \Lambda^2=V,\qquad
S'=\frac{-S+3\Lambda}{y},\qquad
S''=\frac{2S}{y^2},\qquad \Lambda'=\frac{2\Lambda}{y}.
\tag{1}
\]

Here primes denote \(y\) derivatives. Write

\[
H_{a,t}=aT_{\rm rad}+S^2+sN^2y^2+tV_{\rm rad},
\qquad V_{\rm rad}=-\eta S',
\]

\[
\frac12\le a\le2,\qquad |t|\le1.
\tag{2}
\]

All operators act on the original physical radial half-line and singlet angular space. The actual Hamiltonian is \(H_{1,1}=H_s\); the reference is

\[
H_{\rm ref}=H_{1,0}=T_{\rm rad}+S^2+sN^2y^2.
\tag{3}
\]

At \(a=1\), the whole interpolation is positive:

\[
H_{1,t}=\frac{1+t}{2}H_s
+\frac{1-t}{2}UH_sU\succeq E_*,
\qquad E_*=\frac{33}{40}N^2s.
\tag{4}
\]

The scalar regulator and radial kinetic operator commute with \(U\).

## Uniform radial kinetic bound

The established global curvature form estimate is

\[
-\frac C{N^2}S^2-C
\preceq V_{\rm rad}\preceq
\frac C{N^2}S^2+C.
\tag{5}
\]

It holds independently of \(a,t,s\). Since \(S^2\preceq H_{a,0}\), equations (2) and (5) imply a relative \(O(N^{-2})\) plus scalar \(O(1)\) comparison between \(H_{a,t}\) and \(H_{a,1}\), uniformly in the displayed parameter ranges. Their forms have the same domain for sufficiently large rank.

Let

\[
p_{a,t}=N^{-2}\log\operatorname{Tr}e^{-\beta H_{a,t}}.
\]

On a compact positive rectangle \(\mathcal C\) in \((\beta,s)\), the actual kinetic-coefficient deformation already obeys

\[
p_{a,1}=m_N(\beta,s)+O_{\mathcal C}(N^{-4/3}),
\tag{6}
\]

uniformly in \(a\in[1/2,2]\), where \(m_N\) is independent of \(a\). Its normalized energy is bounded uniformly on a slightly expanded rectangle, by inverse-temperature secants. Applying min–max to (5) and integrating that energy bound over the resulting \(O(N^{-2})\) inverse-temperature shift gives

\[
\boxed{p_{a,t}-p_{a,1}=O_{\mathcal C}(N^{-2}).}
\tag{7}
\]

Thus (6) holds uniformly also in \(t\), with the same \(m_N\). Convexity in \(a\) and a left secant at \(a=1\) now prove

\[
\boxed{
\sup_{|t|\le1}\frac{\langle T_{\rm rad}\rangle_{1,t}}{N^2}
\le C_{\mathcal C}N^{-4/3}.}
\tag{8}
\]

This argument does not differentiate a pressure error.

For every fixed \(q\ge0\), the same warming argument as in the actual kinetic note gives

\[
\boxed{
\sup_{|t|\le1}
\frac1{N^2}\operatorname{Tr}
\left(\rho_{1,t}\left(\frac{H_{1,t}}{N^2}\right)^q
T_{\rm rad}\right)
\le C_{q,\mathcal C}N^{-4/3}.}
\tag{9}
\]

Indeed, move \(\beta\) to \(\beta-\varepsilon/N^2\), use \(h^q\le C_{q,\varepsilon}e^{\varepsilon h}\), and bound the short heat ratio by the uniform normalized energy. All positive energy moments needed below are bounded on \(\mathcal C\). The constants in this section are not asserted to have an integrable zero-mass dependence.

## Inverse-radius moment

The following reference estimates justify the radial graph products at the origin. Put

\[
S_{\rm kin}=iUA_{\rm kin},\qquad K_0=S_{\rm kin}^2.
\]

The physical kinetic angular term obeys

\[
K_{\rm ang}=K_0+\frac{ic}{r}UA_{\rm kin},
\qquad
K_{\rm ang}\succeq\frac{39}{16}\frac{N^2}{y^2}
\quad(N\ge2).
\]

Young's inequality therefore gives

\[
K_0\succeq\frac12K_{\rm ang}-\frac1{32N^2y^2}
\succeq\frac65\frac{N^2}{y^2}.
\tag{10}
\]

The unaveraged angular square is

\[
S^2=K_0+V+\mathcal F+\frac{\Lambda}{Ny},
\qquad \|\mathcal F\|\le8N^2y.
\]

Since \(\Lambda^2=V\),

\[
V+\frac{\Lambda}{Ny}
\succeq\frac12V-\frac1{2N^2y^2}.
\]

Consequently, for numerical constants \(c,C>0\),

\[
\boxed{
H_{\rm ref}\succeq\frac{N^2}{y^2}-8N^2y,
\qquad
K_0+V\preceq C(H_{\rm ref}+N^2y).}
\tag{11}
\]

The first inequality uses \(6/5-1/(2N^4)\ge1\). The second follows by absorbing \(1/(2N^2y^2)\) into a fixed fraction of (10).

In this section expectations are in \(\rho_{\rm ref}\), and \(h=H_{\rm ref}/N^2\). The scalar IMS identity with \(g=y^{-1}\) gives

\[
\langle y^{-1}H_{\rm ref}y^{-1}\rangle
=\langle H_{\rm ref}y^{-2}\rangle
+\eta^2\langle y^{-4}\rangle.
\tag{12}
\]

Combine (11)–(12), divide by \(N^2\), and use thermal Cauchy–Schwarz. With \(x=\langle y^{-4}\rangle^{1/2}\),

\[
\left(1-\frac1{4N^4}\right)x^2
\le\langle h^2\rangle^{1/2}x+8x^{1/2}.
\]

Solving this scalar inequality proves

\[
\boxed{
\langle y^{-4}\rangle
+\langle h y^{-2}\rangle
\le C\left(1+\langle h^2\rangle\right).}
\tag{13}
\]

The mixed trace is real and nonnegative in the energy basis. It is bounded by Cauchy–Schwarz once the inverse fourth moment has been estimated. The cutoff proof of (12)–(13) uses the large physical centrifugal coefficient and then removes the origin cutoff; no artificial Dirichlet wall is introduced.

## Weighted radial graph

The reference satisfies \(H_{\rm ref}\succeq sN^2y^2\) and the floor (4). Thus

\[
N^2y\preceq C_sH_{\rm ref}.
\]

Equation (11) implies

\[
\boxed{V+K_0\preceq C_sH_{\rm ref}.}
\tag{14}
\]

The second radial derivative of the operator-valued potential is positive:

\[
\begin{aligned}
\mathcal V''_{\rm ref}
&:=(S^2+sN^2y^2)''\\
&=2(S')^2+\frac{4S^2}{y^2}+2sN^2\\
&=\frac{6K_0+12V}{y^2}+2sN^2\succeq0.
\end{aligned}
\tag{15}
\]

Here the linear Yukawa and radial partner terms have zero second derivative. Conjugating the second inequality in (11) by \(y^{-1}\), using (12)–(13), gives

\[
\boxed{\langle\mathcal V''_{\rm ref}\rangle
\le C_{\mathcal C}N^2.}
\tag{16}
\]

The required momentum insertion is controlled by an exact form identity:

\[
pH_{\rm ref}p
=\frac12\{H_{\rm ref},p^2\}
+\frac12\mathcal V''_{\rm ref}.
\tag{17}
\]

Taking the Gibbs trace and using the \(q=1\) case of (9) yields

\[
\begin{aligned}
\langle pH_{\rm ref}p\rangle
&=\langle H_{\rm ref}p^2\rangle
+\frac12\langle\mathcal V''_{\rm ref}\rangle\\
&\le C_{\mathcal C}N^{14/3}.
\end{aligned}
\tag{18}
\]

In particular, (14) gives

\[
\boxed{
\|\Lambda p\|_{\rho_{\rm ref}}^2
=\langle pVp\rangle
\le C_{\mathcal C}N^{14/3}.}
\tag{19}
\]

This is a product graph estimate. It is not obtained by multiplying the separate means of \(V\) and \(p^2\).

## Cutoff commutator

Let \(f_R(y)=\chi(y/R)\), \(R\ge1\), where \(\chi\) is smooth, vanishes on a neighborhood of the inner region, and equals one beyond a fixed larger radius. Put \(h=yf_R\), and assume the fixed profile has bounded derivatives through order three. Then

\[
\|h'\|_\infty\le C_\chi,
\qquad \|h'''\|_\infty\le C_\chi R^{-2}.
\]

The exact reference commutator from the response note is

\[
\boxed{
C_h=[H_{\rm ref},hS]
=-i\eta^2\{D_f,p\},
\qquad D_f=yf_R'S+3f_R\Lambda.}
\tag{20}
\]

The profile bounds and (14) imply

\[
D_f^2\preceq C_{\chi,s}H_{\rm ref}.
\]

Moreover,

\[
D_f'=yf_R''S+6f_R'\Lambda+\frac{6f_R\Lambda}{y},
\]

so (12)–(14) give \(\|D_f'\|_{\rho_{\rm ref}}\le C_{\chi,\mathcal C}N\). Applying (18) to \(D_fp\), and then using \(pD_f=D_fp-iD_f'\), proves

\[
\boxed{
\|C_h\|_{\rho_{\rm ref}}
\le C_{\chi,\mathcal C}N^{1/3},
\qquad
\|S'\|_{\rho_{\rm ref}}
\le C_{\mathcal C}N.}
\tag{21}
\]

The second bound follows from \(S'=(-S+3\Lambda)/y\), (14), and (12)–(13). Constants in (21) are uniform over \(R\ge1\) for the chosen cutoff profile.

## Leading full reference response

The odd current of the source \(C_f=Nyf_RU\) is

\[
\widehat J_f=-\frac{hS}{\eta N^2},
\qquad
\frac{J_f}{N^2}=\frac{h'}{2N^2}+\widehat J_f.
\]

Its derivative at \(t=0\) in the full family (2) with \(a=1\) is

\[
\mathcal L_f
=-\frac\beta{N^2}\mathscr D_{\rm ref}(hS,S').
\]

The one-commutator spectral estimate proved in the response note, together with (21), gives

\[
\boxed{
\left|\mathcal L_f
+\frac\beta{2N^2}\langle h(S^2)'\rangle_{\rm ref}\right|
\le C_{\chi,\mathcal C}N^{-2/3}.}
\tag{22}
\]

The full radial virial identity is

\[
-\frac\beta{2N^2}\langle h(S^2)'\rangle_{\rm ref}
=\beta s\langle y^2f_R\rangle_{\rm ref}
-\frac{\beta\eta^2}{N^2}\langle p h'p\rangle_{\rm ref}
+\frac{\beta\eta^2}{4N^2}\langle h'''\rangle_{\rm ref}.
\tag{23}
\]

The second term is \(O_{\chi,\mathcal C}(N^{-4/3})\) by (8), and the third is \(O_{\chi,\mathcal C}(N^{-4}R^{-2})\). Hence

\[
\boxed{
\mathcal L_f
=\beta s\langle y^2f_R\rangle_{\rm ref}
+O_{\chi,\mathcal C}(N^{-2/3}),
\qquad R\ge1.}
\tag{24}
\]

The full-current contact \(\langle h'\rangle/(2N^2)\) remains separate and is rank suppressed. The state in (24) is the full reference Gibbs state, with its actual radial kinetic operator and angular interaction.

## Domain and limit

All graph identities are first applied to smooth physical vectors with radial cutoffs. The original high-dimensional regularity and centrifugal estimate control the origin cutoff; positive mass and the energy hierarchy control infinity. In particular, (17) is used on the full inherited physical domain. Applying it on an artificial Dirichlet interval to a momentum derivative that does not satisfy that boundary condition would require an additional boundary term and is not part of this proof.

The [buffered heat boundary transfer](radial-heat-boundary-transfer.md) separately compares localized current and kinetic form traces on the full and exterior domains. It retains the actual partition denominator. Neither that transfer nor (24) asserts pointwise convergence of \(Z_{\rm ref}/Z\) to one.

The estimates above are uniform on positive temperature–mass compact rectangles. They justify taking rank first at fixed positive mass, including removal of the radial commutator in the leading reference response. They do not supply a mass-integrable bound for its constants, control the remaining temperature difference of \(\beta\langle y^2\rangle_{\rm ref}\), or resolve the actual angular heat-counting problem.
