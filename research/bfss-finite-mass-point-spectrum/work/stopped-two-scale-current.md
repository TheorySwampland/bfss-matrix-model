# Internal refinement in the old free-center current

## Result and scope

An actual internal refinement can be inserted into the growing current of the already existing free centers without converting its internal-radius error into a total-radius error. The complete new internal connection has zero current against this old free-center test. The remaining refinement-source current is an exact Gram-defect commutator. Testing that defect on the original physical point column controls it with the old total-radius bounds.

There are two useful forms of the result. If the actual normalized packets escape every fixed internal ball, the refinement costs $o(X_L)$ in the old free-center current, weighted mass and positive free virial. Without that escape assumption, a complete scalar stop/split column at internal radius $J$ gives a cost with normalized limsup at most $C/J$. The order of limits is first $L\to\infty$, then $J\to\infty$. All actual inherited kernels and the nonisometric source correction remain.

This settles the old-free-center part of the two-scale insertion even where $\Omega/r$ is unbounded. It does not settle the current of the newly released free directions. Their principal connection current has a different test and does not vanish by internality. The new free virial and its Clifford curl are identified below, together with the exact remaining source. No canonical filtered packet is substituted for the original point-origin column.

This is a sixty-fourth-batch forward derivation, pending independent review. The exact entry was reread in full. The accepted inputs are the [actual compatible escape current](stopped-compatible-escape-current.md), [total-coordinate current reduction](stopped-free-clifford-transport.md), [internal atomic observation and refinement](stopped-internal-tail-current.md), [bounded auxiliary module](stopped-common-refinement.md), and [ordered module transport](stopped-compatible-range-transport.md). Only explicitly selected files in this research unit are used.

## Actual point column and old free weight

Use the inner product linear in its second argument, including the finite right multiplet. Work on the complete finite orthogonal sum of retained canonical patterns. Coordinate formulas are written blockwise, with the corresponding old free dimension on each block. The actual $B_\alpha$ retains its mixed kernels between these blocks. Write

$$
\begin{aligned}
\eta&=F\Psi,\qquad F=HA,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad q>0,\\
T_\alpha&=S_\alpha+D_{z,\alpha},\qquad
T_\alpha\eta+B_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\\
B_\alpha&=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,\qquad
e_\alpha=E_\alpha\Psi .
\end{aligned}
\tag{1}
$$

The internal coordinates are $y$ and the old free coordinates are $z$. The canonical Clifford normalization is $\nu=1/2$, so $D_{z,\alpha}^2=-\nu\Delta_z$. The actual full correction has the accepted two-sided total-radial order one, and $e_\alpha$ has total-radial order five halves. Put

$$
r=(R_0^2+|y|^2)^{1/2},\qquad
\zeta=(R^2+|z|^2)^{1/2},\qquad
 h=h_L(\zeta)=\frac{L\zeta}{L+\zeta},\qquad
w=\sqrt h .
\tag{2}
$$

The actual support cone gives $\zeta\le\Omega\le c\zeta+C$ on $\eta$. Hence divergence of the previously used total-radial mass is equivalent to divergence of

$$
X_L=\|w\eta\|^2,\qquad
\xi_L=\frac{w\eta}{\sqrt{X_L}},\qquad
\|\xi_L\|=1 .
\tag{3}
$$

Indeed $h_L$ is increasing, has derivative at most one, and satisfies $h_L(ct)\le c h_L(t)$ for $c\ge1$. The two masses are comparable up to $C\|\Psi\|^2$, uniformly in $L$.

Equation (1) directly supplies, for all sixteen charges,

$$
\delta_{\alpha,L}:=(T_\alpha-q\Gamma_\alpha^R)\xi_L
=\frac{w(e_\alpha-B_\alpha\eta)+[T_\alpha,w]\eta}{\sqrt{X_L}}
\longrightarrow0 .
\tag{4}
$$

The numerator is bounded by $C\|\Psi\|$. The source and correction use their original total-radius bounds, and $[T_\alpha,w]=-ic_{z,\alpha}(dw)$ is bounded uniformly in $L$. In particular $\|\nabla_z\xi_L\|$ is bounded, since the nonnegative canonical form is $H_s+H_z$.

As in the preceding batch, choose a smooth compactly supported internal filter $f=f(H_s)$ equal to one on $[0,E]$, where $E>q^2$. The spectral inequality for $\sqrt{H_s+H_z}-q$ gives

$$
\|(1-f)\xi_L\|
+\|T_\alpha(1-f)\xi_L\|
+\|\nabla_z(1-f)\xi_L\|\longrightarrow0 .
\tag{5}
$$

This is used only to estimate a bounded Gram defect. The actual column in every current remains $\eta=F\Psi$.

## An internal analysis and its exact source

Let $G$ be the actual internal auxiliary analysis of the preceding batch. All old free coordinates remain spectators. Write

$$
\begin{aligned}
M&=G^*G,\qquad D=I-M,\qquad 0\le D\le I,\\
E_{G,\alpha}&=(T'_\alpha+U_\alpha)G-GT_\alpha,\\
D'_{z,\alpha}G&=GD_{z,\alpha}.
\end{aligned}
\tag{6}
$$

The new canonical charge $T'$ includes both the surviving stopped factors and all newly released free coordinates. The complete new connection $U_\alpha$ is Hermitian and internal. In particular $G,M,D,U_\alpha,E_{G,\alpha}$ are independent of $z$, with the old free Clifford grading correctly transported. The last assertion about $E_G$ means that the old free derivative cancels in its definition.

For the unfiltered physical composition keep exactly

$$
\boxed{
\begin{aligned}
F'&=GF,\qquad \eta'=G\eta,\qquad
\Pi'=G\Pi G^*,\\
B'_\alpha&=U_\alpha+GB_\alpha G^*,\\
e'_\alpha&=E_{G,\alpha}\eta+Ge_\alpha-GB_\alpha D\eta .
\end{aligned}}
\tag{7}
$$

Thus $(T'_\alpha+B'_\alpha)\eta'=q\eta'\Gamma_\alpha+e'_\alpha$. The formula is an exact charge-form identity wherever a term is not yet known to have the desired weighted norm. In particular $GBG^*$ retains $GHB_0H^*G^*$ with all mixed kernels. The final term of (7) is essential to the current cancellation.

## The old free-center test

Let $d_z$ denote the old free dimension. The self-adjoint radial test and its ordinary dilation factor are

$$
\begin{aligned}
A_L&=-i\left(hz\cdot\nabla_z+\tfrac12\operatorname{div}_z(hz)\right),\\
A_0&=-i\left(z\cdot\nabla_z+\frac{d_z}{2}\right),\qquad
A_L=wA_0w .
\end{aligned}
\tag{8}
$$

The identity in the last line is exact. Start every identity with an additional smooth outer cutoff in $z$, denoting the resulting symmetric differential operator by $A_{L,R}$. Such a cutoff remains independent of the internal coordinates. Remove it only after the displayed weighted estimates, or use the specified weak extension.

Use $\operatorname{av}_\alpha=16^{-1}\sum_{\alpha=1}^{16}$. For a bounded internal self-adjoint operator $K$ commuting with the old free charge, define

$$
\begin{aligned}
\mathcal C_L^K
&=q\,\operatorname{av}_\alpha
  \operatorname{Re}\langle\eta\Gamma_\alpha,
   K\,i[D_{z,\alpha},A_L]\eta\rangle,\\
\mathcal J_{B,L}^K
&=-2q\,\operatorname{av}_\alpha
  \operatorname{Im}\langle B_\alpha\eta\Gamma_\alpha,
   K A_L\eta\rangle,\\
\mathcal J_{e,L}^K
&=-2q\,\operatorname{av}_\alpha
  \operatorname{Im}\langle e_\alpha\Gamma_\alpha,
   K A_L\eta\rangle .
\end{aligned}
\tag{9}
$$

The cases needed below are $K=I,M,D$. Their limits are well-defined by the estimates below. For $K=I$, the actual forced equation gives
$\mathcal C_L^I+\mathcal J_{B,L}^I=\mathcal J_{e,L}^I$.

## Exact cancellation of the new internal connection

Since $U_\alpha$ commutes with $A_{L,R}$ and with the right multiplet,

$$
\boxed{
-2q\,\operatorname{av}_\alpha
\operatorname{Im}
\langle U_\alpha G\eta\Gamma_\alpha,A_{L,R}G\eta\rangle=0 .
}
\tag{10}
$$

The product $U_\alpha A_{L,R}$ is symmetric in this pairing. Thus the new connection contributes zero in the outer-cutoff limit as well. This assertion concerns its weak current; it does not assert absolute convergence of an untruncated pairing with coefficients growing quadratically in $z$.

The canonical old-free commutator passes through $G$, giving $\mathcal C_L^M$. The inherited connection current initially contains
$\langle B_\alpha M\eta\Gamma_\alpha,M A_L\eta\rangle$.
The source term $-GB_\alpha D\eta$ in (7), moved to the connection side, contributes the missing input $D\eta$. Because $M+D=I$, the sum is exactly $\mathcal J_{B,L}^M$. Consequently the new current identity is

$$
\boxed{
\mathcal C_L^M+\mathcal J_{B,L}^M
=\mathcal J_{G,L}+\mathcal J_{e,L}^M,
\qquad
\mathcal J_{G,L}
 :=-2q\,\operatorname{av}_\alpha\operatorname{Im}
 \langle E_{G,\alpha}\eta\Gamma_\alpha,G A_L\eta\rangle_{\rm weak}.
}
\tag{11}
$$

Dropping $-GBD\eta$ would leave $BM\eta$ in place of $B\eta$ and destroy this identity.

## The refinement source as a Gram commutator

Put $R_\alpha=G^*E_{G,\alpha}$. Hermiticity of the complete corrected output charge gives the exact form identity

$$
\boxed{
R_\alpha-R_\alpha^*
=T_\alpha M-MT_\alpha=[S_\alpha,M].
}
\tag{12}
$$

All these operators commute with the old free differential test when interpreted on the common charge core. With

$$
\mathcal I_{M,L}
=q\,\operatorname{av}_\alpha
\operatorname{Re}
\langle\eta\Gamma_\alpha,i[S_\alpha,M]A_L\eta\rangle_{\rm weak},
\tag{13}
$$

the anti-Hermitian part in (12) gives
$\mathcal J_{G,L}=-\mathcal I_{M,L}$.
The sign follows from the convention that the inner product is linear in its second argument.

At finite outer cutoff, the form in (13) is explicitly
$q\operatorname{av}_\alpha\operatorname{Re}i\bigl(
\langle S_\alpha\eta\Gamma_\alpha,M A_{L,R}\eta\rangle
-\langle M A_{L,R}\eta\Gamma_\alpha,S_\alpha\eta\rangle
\bigr)$.
It involves only $S_\alpha\eta$ and the old free derivative of $\eta$. This specifies the antisymmetrized source current without imposing an additional internal graph on $M\eta$.

The useful estimate for (13) comes from the original physical point column. For a smooth physical energy cutoff $b_{\rm ph}$ with $b_{\rm ph}\Psi=\Psi$, use the bounded symmetric physical test

$$
b_{\rm ph}F^*D A_{L,R}F b_{\rm ph}.
\tag{14}
$$

The old free derivative of $F b_{\rm ph}$ is bounded in the accepted canonical graph module, and $A_{L,R}$ has bounded coefficients. Since $D$ commutes with $A_{L,R}$, this test is bounded and symmetric. The physical charge commutator has zero expectation on the point column. Expanding it with the exact $E$ and $B$ from (1), and then removing the outer cutoff, yields

$$
\boxed{
\mathcal I_{M,L}
=\mathcal C_L^D+\mathcal J_{B,L}^D-\mathcal J_{e,L}^D,
\qquad
\mathcal J_{G,L}
=-\mathcal C_L^D-\mathcal J_{B,L}^D+\mathcal J_{e,L}^D .
}
\tag{15}
$$

Equivalently this is the forced current identity for $D A_L$, using
$[S_\alpha,D]=-[S_\alpha,M]$.
Equation (14) is also a definition of the weak extension in (13). It does not require $D\eta$ to have an independently established internal charge graph, nor a total-radius norm estimate for $E_G\eta$.

Equations (10)--(15) are identities for the actual unfiltered physical column. The apparent internal-radius source has been replaced by a defect test against the old total-radius source and correction.

## A quantitative defect-current bound

For a bounded internal $D$ as above, set

$$
\varepsilon_L(D)
=\|D\xi_L\|+\|D\nabla_z\xi_L\|.
\tag{16}
$$

The first-order operators
$w^{-1}i[D_{z,\alpha},A_L]w^{-1}$
have uniformly bounded coefficients relative to $1+|\nabla_z|$. Indeed
$|\nabla_z(hz)|\le2h$, while the normalized zero-order coefficient is $O(\zeta^{-1})$. They commute with $D$. Therefore

$$
\frac{|\mathcal C_L^D|}{X_L}
\le C\,\varepsilon_L(D).
\tag{17}
$$

The correction term has a similar bound, but uses the actual support cone:

$$
\left\|\zeta\,wB_\alpha w^{-1}\xi_L\right\|\le C,\qquad
\left\|\zeta^{-1}D A_0\xi_L\right\|
\le C\,\varepsilon_L(D).
\tag{18}
$$

For the first estimate, on the input support $h_L(\Omega)\le C h_L(\zeta)$, whereas on the output $h_L(\zeta)\le h_L(\Omega)$ and $\zeta\le\Omega$. The accepted two-sided order-one bound for $B_\alpha$ and its radial locality permit the uniformly regular truncated radial conjugation by $\sqrt{h_L(\Omega)}$. Only the input column is restricted to the actual cone; no cone support for $B_\alpha\eta$ is assumed. The second estimate follows from (8) and commutation of $D$ with $z,\nabla_z$.

Using $A_L=wA_0w$ in (9), (18) gives

$$
\begin{aligned}
\frac{|\mathcal J_{B,L}^D|}{X_L}
&\le C\,\varepsilon_L(D),\\
\frac{|\mathcal J_{e,L}^D|}{X_L}
&\le
C\frac{\|\Psi\|}{\sqrt{X_L}}\,
\varepsilon_L(D).
\end{aligned}
\tag{19}
$$

For the source, $\|\zeta w e_\alpha\|\le C\|\Psi\|$ follows already from its total five-halves bound, since $\zeta w\le\Omega^{3/2}$. These bounds justify the outer-cutoff limit in (15). Combining them proves

$$
\boxed{
\frac{|\mathcal I_{M,L}|+|\mathcal J_{G,L}|}{X_L}
\le C\left(1+\frac{\|\Psi\|}{\sqrt{X_L}}\right)
\varepsilon_L(D).
}
\tag{20}
$$

No factor $\Omega/r$ occurs. In particular the old-free current of $E_G$ is controlled without asserting $\Omega^{5/2}E_GF$ bounded.

## Internal escape gives a vanishing insertion cost

Suppose the actual packets escape every fixed internal ball:

$$
\|\mathbf1_{\{r\le J\}}\xi_L\|\longrightarrow0
\qquad\text{for every fixed }J.
\tag{21}
$$

Their old free gradient has the same local escape. For a fixed compact internal cutoff $\rho_J$,

$$
T_\alpha(\rho_J\xi_L)
=q\rho_J\xi_L\Gamma_\alpha
+\rho_J\delta_{\alpha,L}
+[S_\alpha,\rho_J]\xi_L\longrightarrow0 .
\tag{22}
$$

The commutator is bounded and supported in a fixed internal ball. The canonical inequality
$\nu\|\nabla_z v\|^2\le\|T_\alpha v\|^2$
therefore proves $\|\rho_J\nabla_z\xi_L\|\to0$.

Use the accepted right-weighted internal module
$D_G f(H_s)\in\mathcal R_{3/2}^{(r)}$.
Splitting its input at $r=A$ shows that it tends to zero on both $\xi_L$ and $\nabla_z\xi_L$, by (21)--(22). The part with $1-f$ tends to zero by (5), and $\|D_G\|\le1$. Hence

$$
\boxed{
\varepsilon_L(D_G)\longrightarrow0,\qquad
\mathcal J_{G,L}=o(X_L).
}
\tag{23}
$$

This controls the actual unfiltered $G\eta$ in norm and in the old free derivative. It does not infer a full new internal charge-graph estimate for that column from (5).

## A complete adjustable internal stop column

The insertion can also be made uniformly small without (21). Choose real smooth internal functions $a_J,b_J$ with
$a_J^2+b_J^2=1$,
$b_J=0$ on $r\le J$,
$b_J=1$ on $r\ge2J$,
and $|\nabla a_J|+|\nabla b_J|\le C/J$.
The proof floor $R_0$ and all original local frames stay fixed. Define the actual complete column

$$
V_J=\binom{a_J}{b_J},\qquad
\widetilde G=\operatorname{diag}(I,G),\qquad
G_J=\widetilde G V_J=\binom{a_J I}{G b_J},\qquad
D_J=I-G_J^*G_J=b_JD_Gb_J .
\tag{24}
$$

The first row retains the unsplit internal product. This is an actual scalar completion, not a deletion of the core.

For completeness, let $S_{\rm copy}$ be the two-copy internal charge and put
$L_{J,\alpha}=S_{{\rm copy},\alpha}V_J-V_JS_\alpha$.
The partition identity gives $V_J^*L_{J,\alpha}=0$. Thus

$$
\begin{aligned}
C_{J,\alpha}
&=-L_{J,\alpha}V_J^*-V_JL_{J,\alpha}^*,
&C_{J,\alpha}V_J&=-L_{J,\alpha},\\
U_{J,\alpha}
&=\operatorname{diag}(0,U_\alpha)
  +\widetilde G C_{J,\alpha}\widetilde G^*,\\
E_{J,\alpha}
&=\binom{0}{E_{G,\alpha}b_J}
 -\widetilde G C_{J,\alpha}
     \operatorname{diag}(0,D_G)V_J .
\end{aligned}
\tag{25}
$$

Here $C_{J,\alpha}$ and $U_{J,\alpha}$ are Hermitian. Direct multiplication proves
$(T'_{J,\alpha}+U_{J,\alpha})G_J-G_JT_\alpha=E_{J,\alpha}$.
Everything in (25) is internal, so the old free charge still passes through exactly and (10)--(20) apply with $G_J,D_J$.

The uniform capture estimate needed here follows from the already available smooth-filter module. Take another smooth internal energy filter $d(H_s)$ equal to one on the support of $f$. The exact identity

$$
D_Jf
=b_JD_Gd\,b_Jf
 +b_JD_G[b_J,d]f
\tag{26}
$$

gives

$$
\boxed{
\|D_Jf\|
\le C J^{-3/2}+C J^{-1}\le C/J .
}
\tag{27}
$$

For the first term use the left-weighted bound
$r^{3/2}D_Gd$ and the support of the leftmost $b_J$.
For the second, $D_G$ is a contraction and
$\|[b_J,d(H_s)]\|\le C/J$.
The latter follows by writing the smooth function of $H_s=S_\alpha^2$ as a Schwartz function of $S_\alpha$, using its Fourier representation and
$\|[S_\alpha,b_J]\|\le C/J$.
The constants are independent of $J$ above a fixed floor.

The proven rate is $J^{-1}$; no stronger exponent is needed or claimed. Applying (27) to $\xi_L$ and to its old free derivative, with (5), yields

$$
\boxed{
\limsup_{L\to\infty}\varepsilon_L(D_J)\le C/J,\qquad
\limsup_{L\to\infty}
\frac{|\mathcal J_{J,L}|}{X_L}\le C/J .
}
\tag{28}
$$

Here $\mathcal J_{J,L}$ is the weak current of $E_{J,\alpha}\eta$ against $G_JA_L\eta$. Its full actual source remains
$E_{J,\alpha}\eta+G_Je_\alpha-G_JB_\alpha D_J\eta$.
Neither a growing-$J$ interchange of limits nor a claim that the last term is a total five-halves source is used.

## Preservation of weighted mass and old free virial

Because $G$ commutes with $w$ and the old free derivatives,

$$
\frac{\|wG\eta\|^2}{X_L}
=1-\langle\xi_L,D_G\xi_L\rangle .
\tag{29}
$$

The same identity holds for $G_J,D_J$. Thus the normalized mass loss tends to zero under (21), and its limsup is at most $C/J$ for the adjustable column.

The positive part of the old free virial is

$$
\mathcal V_{z,L}^+[\eta]
=2\nu\int
\left(
h|\nabla_z\eta|^2
+\frac{h'}{\zeta}|z\cdot\nabla_z\eta|^2
\right).
\tag{30}
$$

Its matrix divided by $h$ lies between $I$ and $2I$. The remaining scalar term in the full virial is
$-\frac{\nu}{2}\int\Delta_z\operatorname{div}_z(hz)|\eta|^2$;
its magnitude is bounded by $C\|\Psi\|^2$, uniformly in $L$.

Put $p_{j,L}=w\partial_{z_j}\eta/\sqrt{X_L}
=\partial_{z_j}\xi_L-(\partial_{z_j}\log w)\xi_L$.
These vectors are bounded, $|\nabla_z\log w|\le C/\zeta$, and
$\|D p_L\|\le C\varepsilon_L(D)$.
The defect commutes with the positive matrix in (30). Consequently

$$
\boxed{
0\le
\frac{\mathcal V_{z,L}^+[\eta]
      -\mathcal V_{z,L}^+[G\eta]}{X_L}
\le C\varepsilon_L(D_G).
}
\tag{31}
$$

Replace $G,D_G$ by $G_J,D_J$ for the adjustable version. This gives the same $o(1)$ or $C/J$ loss as the current. It requires only old free derivative control, not a new stopped charge graph.

Under internal escape, a fixed $J$ leaves no normalized mass in the identity row of (24). The bounded no-split rows of the accepted internal forest likewise vanish. Therefore this old-free current insertion is compatible with the strict rank descent from the preceding batch. The newly released positive free form still has to be estimated before that descent can become a complete current descent.

## The new free direction and its curl

Let $u$ collect the newly released relative centers. In this section $r$ on the output denotes the full radius of the refined internal ancestor, including $u$ and the remaining stopped coordinates; the accepted radial locality transports the input and output internal weights. In particular $|u|\le r$. Retain the same old weight $h=h_L(\zeta)$ and define the symmetric new-coordinate test

$$
A_{u,L}=hA_{u,0},\qquad
A_{u,0}=-i\left(u\cdot\nabla_u+\frac{d_u}{2}\right).
\tag{32}
$$

On compact smooth output vectors $\phi$, the canonical free virial is exactly

$$
\begin{aligned}
\langle\phi,i[H_z+H_u,A_{u,L}]\phi\rangle
={}&2\nu\int h|\nabla_u\phi|^2\\
&+2\nu\int\frac{h'}{\zeta}
 \operatorname{Re}
 \bigl((z\cdot\nabla_z\phi)^*(u\cdot\nabla_u\phi)\bigr)\\
&-\frac{\nu d_u}{2}\int(\Delta_z h)|\phi|^2 .
\end{aligned}
\tag{33}
$$

Since $\zeta h'/h\le1$ and $\Delta_z h$ is bounded uniformly in $L$,

$$
\langle\phi,i[H_z+H_u,A_{u,L}]\phi\rangle
\ge
\nu\int h|\nabla_u\phi|^2
-\nu\int h\frac{|u|^2}{\zeta^2}|\nabla_z\phi|^2
-C\|\phi\|^2 .
\tag{34}
$$

The cross-density loss is small where $|u|\ll\zeta$. Equation (34) is a global form statement; inserting a further partition into it creates its own commutators and has not been silently done.

The corresponding Clifford marking is not an exact radial anticommutator:

$$
\boxed{
\{T'_\alpha,h\,c_{u,\alpha}(u)\}
=2\nu A_{u,L}+\mathcal R_{\alpha,L},
\qquad
\mathcal R_{\alpha,L}
=-i\,c_{z,\alpha}(dh)c_{u,\alpha}(u).
}
\tag{35}
$$

The additional term is Hermitian and has size
$|\mathcal R_{\alpha,L}|\le C|u|\le Cr$.
Thus its combination with an admitted internal order-one correction has internal order zero; it does not itself introduce $\Omega/r$. This algebraic improvement does not remove the principal $U_\alpha A_{u,L}$ current.

One can also quantify a separate change of radial weight. If
$\zeta'=(\zeta^2+|u|^2)^{1/2}$ and
$\delta h=h_L(\zeta')-h_L(\zeta)$, then

$$
0\le\frac{\delta h}{h_L(\zeta)}
=\frac{L(\zeta'-\zeta)}{\zeta(L+\zeta')}
\le\frac{|u|^2}{2\zeta^2}.
\tag{36}
$$

For a smooth cutoff $\chi(r/(\epsilon\zeta))$, the free vector field
$\chi\,\delta h\,(z,u)$ has size at most $C\epsilon r h$ on its support. Its symmetric first-order test $A_\delta$ therefore satisfies

$$
\|(r\sqrt h)^{-1}A_\delta\phi\|
\le C\epsilon
\left(
\|\sqrt h\,\nabla_{z,u}\phi\|
+\|\sqrt h\,\zeta^{-1}\phi\|
\right).
\tag{37}
$$

Here the divergence differentiates only the free coordinates, including the cutoff; $|\nabla_{\rm free}r|\le1$ is sufficient. This estimate applies to the radial-weight difference field and gives an $\epsilon$ factor when paired with a controlled $rU$ module. It does not supply that factor for the main field $hu$, and no cutoff has been commuted through the nonlocal correction.

## The exact remaining current

The old-free cancellation relies on $[U_\alpha,A_L]=0$. For the new marking, $U_\alpha$ is internal with respect to the old product and can depend on or act across $u$. In general

$$
[U_\alpha,A_{u,L}]\ne0 .
\tag{38}
$$

The construction also supplies no intertwining $A_{u,L}G=GA_{\rm in}$ with a prescribed old-product test $A_{\rm in}$. Thus the Gram identity (15) does not apply to that principal new current.

There is a useful but limited low-internal-energy estimate. For
$v_L=f(H_s)\xi_L$ under internal escape,
the accepted $E_Gf\in\mathcal R_{5/2}^{(r)}$ implies
$\|rE_Gv_L\|\to0$.
If a test family $\phi_L$ has bounded new canonical free graph, then
$\|r^{-1}A_{u,0}\phi_L\|\le C$
and hence

$$
|\langle E_Gv_L\Gamma_\alpha,A_{u,0}\phi_L\rangle|
\longrightarrow0 .
\tag{39}
$$

Because the old weight commutes with the internal operators, this controls the corresponding low-internal-energy part of the $h$-weighted source pairing. It does not control $E_G(1-f)\xi_L$: the norm and original charge-graph approximation (5) do not bound that unbounded source after applying $E_G$.

The outstanding new-coordinate current therefore retains
$U_\alpha G\eta$ and the full source in (7), including both the high-internal-energy part of $E_G\eta$ and $-GB_\alpha D_G\eta$ with the new test. Equations (33)--(37) identify positive and lower-order pieces but do not prove that this full principal current is $o(X_L)$.

The original source
$M_I^{1/2}P(s-B_0\chi)+[T_I,M_I^{1/2}]P\chi$,
with the full $\chi$, remains unchanged. The original angular operator orders
$P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$
are unchanged. No new internal filter is commuted through them.

The established advance is the actual old-free current bridge (15)--(20), its vanishing escape cost (23), the unconditional adjustable margin (24)--(28), and preservation of the corresponding weighted mass and positive virial (29)--(31). The remaining task is the principal newly released free current, or a different argument that closes the original stopped-tail pairing and supplies positive compact internal retention. The finite-mass accumulation question remains open.

## Sixty-fifth-batch continuation

The sixty-fifth-batch continuation controls the actual combined principal kinetic form and full refinement/copied-discard source currents for the newly released center. The main internal and inherited connection currents remain open. See the [new derivation](stopped-new-free-current.md).
