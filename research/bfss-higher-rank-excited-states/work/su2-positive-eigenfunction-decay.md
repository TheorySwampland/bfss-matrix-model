# SU(2) positive eigenfunction decay

Date: 2026-10-12. Status: a new actual-eigenfunction deduction from the accepted scalar fast-line identities and the unit's established charge-block, complementary reconstruction, and channel-division estimates. No angular restriction is needed. The combined deduction has not been independently reviewed.


Subsequent result: [the continuous-channel theorem](su2-continuous-channel.md) now controls the actual reduced SU(2) resolvent on compact positive-energy intervals after point-spectrum removal. Its operator proof is separate from the eigenfunction argument below.

## Result

Let $H_2$ be the physical relative SU(2) BFSS Hamiltonian on $L^2(\mathbb R^{27};\mathscr F_2)$ and put $\rho(X)=\langle X\rangle$. Then every positive-energy eigenfunction is Schwartz:

$$
\boxed{H_2\psi=E\psi,\quad E>0
\quad\Longrightarrow\quad
\psi\in\mathcal S(\mathbb R^{27};\mathscr F_2).}
\tag{1}
$$

For every compact positive interval $\mathcal I=[e_-,e_+]\subset(0,\infty)$ and every finite $a\ge0$ and multi-index $\alpha$, the estimates are uniform on the entire physical eigenspace family:

$$
\|\rho^a\partial^\alpha\psi\|_2
+\|\rho^a\partial^\alpha\psi\|_\infty
\le C_{a,\alpha,\mathcal I}\|\psi\|_2,
\qquad E\in\mathcal I.
\tag{2}
$$

In particular, the constant is independent of every ordinary rotation label, superspin label, and multiplicity. Eigenvectors with infinitely many angular components are included.

There is also a stronger energy-uniform first-moment statement:

$$
\boxed{
\|\rho^{1/2}\psi\|_2
\le C_{E_{\max}}\|\psi\|_2,
\qquad 0<E\le E_{\max}<\infty.
}
\tag{3}
$$

Consequently the full positive point spectrum is finite below every finite energy ceiling, counting total multiplicity:

$$
\boxed{
\sum_{0<E\le E_{\max}}\dim\ker(H_2-E)<\infty.
}
\tag{4}
$$

After (4) is proved, (2) is also uniform over $0<E\le E_{\max}$: the positive point-spectral subspace below that ceiling is finite-dimensional and is contained in Schwartz space. This last upgrade is a compactness consequence, not an all-order free division estimate uniform through zero.

Combined with the accepted SU(2) positive-eigenvalue existence theorem, this says that the positive eigenvalues form an unbounded, locally finite set of finite multiplicities, with no accumulation at zero. It does not assert a spectral gap above the zero mode: continuous spectrum is not excluded from that interval. Nor does (4) assert finite rank of the full spectral projection onto $(0,E_{\max}]$.

## Source

The authority convention is [input/README.md](../input/README.md). The accepted threshold manuscript, version 2026-09-24, commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, supplies the physical charge algebra and [Section 4](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), specifically `lem:slice`, `lem:fast-line`, and `lem:diagonal-compression`. Its scalar-center statements apply directly to the $1+1$ splitting. The accepted [positive-eigenvalue manuscript](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), version 2026-10-05 at the same commit, supplies existence through `thm:main`; existence is not used in proving (1)–(4).

The new specialization below uses the explicitly derived local estimates in [positive-energy projection](positive-energy-projection.md), [weighted covariant charge defect](weighted-covariant-charge-defect.md), [covariant channel diagonal form](covariant-channel-diagonal-form.md), and [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md). The actual-eigenfunction step is the localized complementary equation of [threshold complement reconstruction](threshold-complement-reconstruction.md). The free division input is [all-order channel division](all-order-channel-division.md) and the estimate (U1) of [threshold channel decay](threshold-channel-decay.md#division-uniform-through-every-threshold). The point of the proof is to verify that every hypothesis of these calculations has an unconditional SU(2) replacement, rather than to assume an SU(3) angular theorem with its cutoff removed.

## Geometry

In an orthonormal color basis, view $X$ as a real $9$-by-$3$ matrix. The commuting locus is exactly $\operatorname{rank}X\le1$. Its intersection with the unit sphere has only the regular $1+1$ cluster type. There is no internal matrix coordinate and no internal cluster face.

Near that compact normalized rank-one locus, the top eigenline of $X^tX$ is simple. Choose locally a unit vector $n$ on that line and write

$$
y=Xn,\qquad Y=X(I-nn^t),\qquad y^tY=0.
\tag{5}
$$

A gauge rotation identifies $n$ with a fixed Cartan color. The fast variable is in $y^\perp\otimes\mathbb R^2$, of dimension sixteen. The ambiguity $n\mapsto-n$ is the usual Weyl identification. After exact orbit integration and the positive square root of its density, the retained coefficient is a Weyl-equivariant subspace of $L^2(\mathbb R^9_y;F_{16})$. Its free Hamiltonian and one fixed slow charge are

$$
K=-\frac12\Delta_y,\qquad S^2=K.
\tag{6}
$$

All estimates below hold on the whole finite-fiber space and hence on that subspace. No angular decomposition or nonlocal superspin projection is used.

Fix a sufficiently small conic tube $|Y|<\delta|y|$, a smooth invariant cutoff $\tau$ supported there, and an inner radial cutoff. Let $\tau=1$ on a smaller tube outside a larger ball. There is no outer radial cutoff in $\tau$. On the tube, $\rho\asymp r:=\langle y\rangle$. Compactness of the normalized commuting set implies

$$
V_4(X)\ge c_\delta\rho^4
\tag{7}
$$

outside the smaller tube and outside a fixed ball. The same estimate holds on the fast conic boundary where $\nabla\tau\ne0$. Thus there is no analogue of the difficult SU(3) internal tube boundary.

Let $\chi_y(Y)$ be the accepted common scalar fast vacuum, with its exact dilation normalization. It is even, is annihilated by every frozen fast charge, and has zero Berry form in the accepted equivariant phase. Multiply it by a fixed invariant fast cutoff $\beta(Y/|y|)$ supported strictly inside the tube and normalize fiberwise. The resulting section defines one isometric physical embedding $J$ on the whole exterior slow base. Include the exact coordinate density in $J$. Set

$$
P=JJ^*,\qquad L=J^*\tau,\qquad
u=\tau\zeta=Jf+g,\quad f=L\zeta,\quad g=(1-P)\tau\zeta.
\tag{8}
$$

All equations involving $u$ include the unitary coordinate pullback when expressed in a flat fast fiber. The fast cutoff tail begins at oscillator radius of order $r^{3/2}$, so its section, parameter derivative, and charge errors are $O(r^{-M})$ for every prescribed finite $M$. In SU(2) the scalar Gaussian can be kept fixed throughout the argument; no shrinking internal neighborhood is needed at higher orders.

At each fixed slow annulus the smooth compact fast kernel preserves the minimal physical charge domain. This is the fixed-radius domain-preservation argument of the intrinsic kinetic note, with the internal coordinate absent. It ensures that the projection in (8), the complementary form, and every annular inverse below concern actual physical domain vectors.

## Local estimate

Fix one physical charge $Q$, so $Q^2=H_2$ on the physical space. On a slow-center annulus $r\asymp R$, use the minimal annular charge and write its blocks as

$$
D_R=\begin{pmatrix}A_R&U_R\\ B_R&C_R\end{pmatrix}
\tag{9}
$$

for the retained and complementary input/output splitting. Here $A_R=J^*QJ$ and $U_R=J^*Q(1-P)$ on their form domains. No self-adjointness of the compressed minimal block $C_R$ is required.

The scalar specialization of the fast concentration and raw defect estimates gives

$$
\begin{aligned}
\|(1-P)v\|^2&\le CR^{-1}\bigl(q_2[v]+\|v\|^2\bigr),\\
\|U_Rw\|&\le C\bigl(R^{-3/2}q_2[w]^{1/2}+R^{-1}\|w\|\bigr),\\
\|(A_R-S)f\|&\le CR^{-3}\|\nabla_yf\|+CR^{-5/2}\|f\|,\\
\|B_Rf\|^2&\le C\bigl(R^{-3}q_K[f]+R^{-2}\|f\|^2\bigr),\\
\|A_Rf\|^2&\le C\bigl(q_K[f]+\|f\|^2\bigr).
\end{aligned}
\tag{10}
$$

The first estimate has no covariant-kernel correction: before the compact fast cutoff the common scalar line is exactly every one-charge fast kernel. The cutoff changes it by an arbitrarily small inverse power of $R$.

For clarity, the third estimate does not merely discard a geometric term of size $R^{-1}$. The accepted scalar diagonal cancellation cancels that term after grouping the orbit-spin, density, and Berry contributions. In the moving slice take $e=y/|y|$. At the scalar base, the off-longitudinal orbit differential $D=\Pi_{e^\perp}[w,b]$ is zero; a local normal frame eliminates the skew connection at the point. Thus no new leading diagonal survives. The original $h^{-1/2}t\,p_b$ term has odd fast fermion degree and zero diagonal. The exact inverse differential leaves $h^{-1}t^2p_b$, whose physical coefficient is $R^{-3}$ multiplying $\partial_y$, and the remaining bra terms have size at most $R^{-5/2}$. This is precisely the scalar specialization of the diagonal calculation, with $\mathcal C(B)=0$ and $h=R^3$.

The second estimate follows by transferring fast derivatives to the smooth bra in the exact charge defect. The leading frozen-fast contribution is zero. The raw bound on the remaining slow derivative is $R^{-3/2}q_2[w]^{1/2}+R^{-1}\|w\|$. It therefore requires neither an angular estimate nor a separate unweighted kinetic expectation. The fourth estimate applies the same exact charge to $Jf$; fast moments then concern the known vacuum only. Since $\|\nabla_yf\|^2=2q_K[f]$, no internal kinetic or quartic coercivity is missing in (10).

For $Pw=0$, the first line of (10) gives the actual complementary form gap

$$
q_2[w]\ge cR\|w\|^2
\tag{11}
$$

after increasing the fixed inner radius. If $0<E\le E_{\max}$, increase that radius using only $E_{\max}$ to arrange

$$
L_{0,R}-E\ge c_gR,\qquad
\mathcal R_{E,R}=(L_{0,R}-E)^{-1},
\tag{12}
$$

where $L_{0,R}$ is the closed physical complementary form operator. All constants in (10)–(12) are independent of angular labels and of any positive lower bound for $E$.

## Actual complementary component

For a positive eigenvector choose the two-element charge orbit

$$
\zeta_0=\psi,\qquad \zeta_1=E^{-1/2}Q\psi,
\qquad Q\zeta_j=\sqrt E\,\zeta_{1-j},
\qquad \|\zeta_j\|=\|\psi\|.
\tag{13}
$$

One charge suffices because its square is the Hamiltonian and no angular transfer is being performed. Define

$$
M_a^2=\sum_{j=0}^1\|\rho^a\zeta_j\|^2.
\tag{14}
$$

Assume $M_a<\infty$ for a finite $a\ge0$. Smooth bounded weights and the exact eigenfunction localization identity give

$$
q_2[w\zeta_j]=E\|w\zeta_j\|^2
+\frac12\||\nabla w|\zeta_j\|^2.
\tag{15}
$$

The global unprojected extraction is bounded from the physical charge form to the free slow form. To commute a center weight through it, extend $r$ from the slightly enlarged tube to a smooth positive invariant ambient function $\widetilde r\asymp\rho$ with bounded gradient. On the extraction support it is constant along each fast fiber. Therefore $L(w(\widetilde r)\zeta_j)=w(r)f_j$ exactly. Applying the form bound and (15), then removing the bounded weight truncations, gives for a compatible dyadic slow partition $\sum_R\beta_R^2=1$,

$$
\sum_RR^{2a}\bigl(q_K[\beta_Rf_j]+\|\beta_Rf_j\|^2\bigr)
\le C_{a,E_{\max}}M_a^2.
\tag{16}
$$

Let $\chi_R=\beta_R\tau$, $u_{j,R}=\chi_R\zeta_j$, $f_{j,R}=\beta_Rf_j$, and $g_{j,R}=\beta_Rg_j$. These equalities use the same global projection. If $n_{j,R}^+$ and $d_{j,R}^+$ denote the norms of $\zeta_j$ and $Q\zeta_j$ in a bounded-overlap enlargement of the cutoff support, then

$$
\sum_RR^{2a}\bigl((n_{j,R}^+)^2+(d_{j,R}^+)^2\bigr)
\le C(1+E_{\max})M_a^2.
\tag{17}
$$

The exact localized eigenfunction equation, tested on an annular complementary form vector $z$, is

$$
q_2(u_{j,R},z)-E\langle u_{j,R},z\rangle
=\langle[Q,\chi_R]\zeta_j,Qz\rangle
-\langle Q\zeta_j,[Q,\chi_R]z\rangle.
\tag{18}
$$

Thus the actual complement differs from the Schur minimizer by a controlled source. Indeed, if $g_{*,j,R}$ solves the homogeneous complementary equation at retained input $f_{j,R}$, then

$$
g_{j,R}-g_{*,j,R}=\mathcal R_{E,R}^{1/2}b_{j,R},\qquad
\|b_{j,R}\|\le C\bigl(R^{-1}n_{j,R}^++R^{-3/2}d_{j,R}^+\bigr).
\tag{19}
$$

To verify this, put $z=\mathcal R_{E,R}^{1/2}v$ in (18). Equation (12) gives $\|z\|\le CR^{-1/2}\|v\|$ and $q_2[z]^{1/2}\le C\|v\|$, while $[Q,\chi_R]$ is bounded by $C/R$. Riesz representation proves (19) in the complementary form dual. In particular it imposes no artificial homogeneous boundary condition on the actual eigenfunction.

The minimizer itself is

$$
g_{*,j,R}=-\mathcal R_{E,R}^{1/2}
\left[(U_R\mathcal R_{E,R}^{1/2})^*A_Rf_{j,R}
+(C_R\mathcal R_{E,R}^{1/2})^*B_Rf_{j,R}\right].
\tag{20}
$$

By (10)–(12), the two bounded adjoints in brackets have norms at most $CR^{-3/2}$ and $C$, respectively. Combining (19), (20), and the retained estimates gives

$$
\boxed{
R^3\|g_{j,R}\|^2+R^2q_2[g_{j,R}]
\le C\left(R^{-1}q_K[f_{j,R}]+\|f_{j,R}\|^2
+(n_{j,R}^+)^2+R^{-1}(d_{j,R}^+)^2\right).
}
\tag{21}
$$

After multiplication by $R^{2a}$ and summation, (16)–(17) prove the actual global bounds

$$
\|r^{a+3/2}g_j\|^2+
\|r^{a+1}g_j\|_{D(H_2^{1/2})}^2
\le C_{a,E_{\max}}M_a^2.
\tag{22}
$$

The graph statement follows first for bounded smooth weights and an outer cutoff. Its charge commutator costs $Cr^ag_j$, already controlled by (21), and closedness removes the cutoff.

## Actual global residual

The complete physical charge defect is

$$
F\zeta_j=SL\zeta_j-LQ\zeta_j
=(S-A)f_j-Ug_j+J^*[Q,\tau]\zeta_j.
\tag{23}
$$

The first term has weight $a+5/2$ by (10) and (16). Commuting the annular partition through $S-A$ contributes only $O(R^{-4})f_j$, since its first-order coefficient is $O(R^{-3})$. The second term has that same weight by (10) and (21):

$$
\sum_RR^{2a+5}\|U_Rg_{j,R}\|^2
\le C\sum_R\left(R^{2a+2}q_2[g_{j,R}]
+R^{2a+3}\|g_{j,R}\|^2\right).
\tag{24}
$$

The commutator $J^*[Q,\beta_R]g_j$ is $O(R^{-1})g_j$ and is controlled by the same sum.

The cutoff term in (23) is also actual and has not been suppressed. The inner radial boundary is compact. Its only exterior boundary is the fast conic boundary (7). The [transverse eigenfunction localization estimate](transverse-eigenfunction-localization.md), valid for every fixed rank, gives

$$
\int(1+V_4/\rho)e^{2cV_4/\rho}|\zeta_j|^2
\le C_{E_{\max}}\|\zeta_j\|^2.
\tag{25}
$$

On that boundary $V_4/\rho\ge c_\delta\rho^3$. Its charge commutator is bounded by $C/r$, so $r^bJ^*[Q,\tau]\zeta_j$ is bounded by $C_{b,E_{\max}}\|\zeta_j\|$ for every finite $b$. This also controls the entire exterior piece outside the smaller tube. No radial decay of the retained coefficient was used to pay for the cutoff source.

Equations (22)–(25) give the unconditional SU(2) bootstrap input

$$
\boxed{
\|r^{a+5/2}F\zeta_j\|
+\|r^{a+3/2}g_j\|
\le C_{a,E_{\max}}M_a.
}
\tag{26}
$$

The two-charge identity is, in the slow distributional sense,

$$
(K-E)f_j=SF\zeta_j+FQ\zeta_j.
\tag{27}
$$

Both $(1+K)^{-1}$ and $S(1+K)^{-1}$ have momentum symbols with bounded derivatives of every finite order. They preserve all finite center-weight spaces, without an internal gap and without any angular projector. Define the bounded residual on all of $L^2$ by

$$
G_j=\bigl[I-(1+E)(1+K)^{-1}\bigr]f_j.
\tag{28}
$$

Since $Q\zeta_j=\sqrt E\,\zeta_{1-j}$, equations (26)–(28) prove

$$
\boxed{\|r^{a+5/2}G_j\|\le C_{a,E_{\max}}M_a.}
\tag{29}
$$

Every term in this bound has been estimated on the actual eigenfunction. There is no sign-mismatch estimate, no normalization by a target free charge at zero momentum, and no sector-dependent projection error.

## Free division

For $f\in L^2(\mathbb R^9;F_{16})$ and $G$ as in (28), the two needed inequalities are

$$
\begin{aligned}
\|r^sf\|&\le C_{s,e_-,e_+}\|r^{s+1}G\|,
&&s\ge0,\quad e_-\le E\le e_+,\\
\|r^{1/2}f\|&\le C_9(1+E)\|r^{5/2}G\|,
&&E\ge0.
\end{aligned}
\tag{30}
$$

The first is the nonzero-shell part of all-order channel division with the internal operator $A=0$. Its only shell has radius $\sqrt{2E}$; for $E\in[e_-,e_+]$ the collar charts and their finite derivatives have uniform bounds. The $L^2$ quotient forces the residual trace on the shell to vanish. Division in its normal coordinate loses exactly one Sobolev order, uniformly on that interval. The argument is Hilbert-valued and uses no bound on angular momentum.

The second is (U1) of threshold channel decay with $A=0$. To see the energy dependence directly, in momentum variables put

$$
v=\frac{\widehat f-\widehat G}{2(1+E)},
\qquad (|p|^2-2E)v=\widehat G.
\tag{31}
$$

In dimension nine the uniform scalar division estimate is

$$
\|v\|_{\dot H^t}\le C_9\|\widehat G\|_{\dot H^{t+2}},
\qquad t=0,\tfrac12,
\tag{32}
$$

independently of $2E\ge0$. At a unit positive shell this combines the forced zero trace and one-dimensional normal division with Hardy estimates away from the shell; dilation makes the constant independent of the shell radius. At radius zero, the same statement is the weighted Hardy estimate for $|p|^{-2}$. The derivatives needed away from the shell use Hardy orders at most three, allowed by $9>6$. The detailed proof is in (U2)–(U4) of the cited note. Combining the $t=0$ and $t=1/2$ bounds proves the second line of (30).

## Moment bootstrap

On a compact positive energy interval, insert $s=a+3/2$ into the first line of (30) and use (29):

$$
\|r^{a+3/2}f_j\|\le C_{a,\mathcal I}M_a.
\tag{33}
$$

The orthogonal split (8), the complementary bound (22), and $\rho\asymp r$ on the actual compactly cut embedding reconstruct the tube. The remaining exterior part has all polynomial moments by (25), and the inner part is compact. Thus

$$
M_{a+3/2}\le C_{a,\mathcal I}M_a.
\tag{34}
$$

Starting with $M_0=\sqrt2\|\psi\|$ and iterating proves every finite weighted $L^2$ norm uniformly on $\mathcal I$. Keeping the pair (13) together avoids any need to divide a weighted estimate by $\sqrt E$.

For the estimate down to zero, use only $a=0$ in (29) and the second line of (30). The complementary component has the stronger weight $3/2$, and the same physical reconstruction gives (3), with a constant depending only on $E_{\max}$. All annular inverses were chosen using the upper energy bound, the unnormalized charge image costs $\sqrt E$, and $M_0$ is fixed. Hence there is no hidden lower-energy constant.

To pass from polynomial moments to Schwartz regularity, compact gauge averaging turns the physical weak eigen-equation into the ambient equation

$$
\Delta\psi=2(V_4I+V_F-EI)\psi
\tag{35}
$$

on $\mathbb R^{27}$. The coefficient matrix has polynomial entries of degree at most four. Translation-uniform interior elliptic estimates on nested unit balls bound any fixed derivative order by a fixed polynomial in the ball center times the $L^2$ norm on a slightly larger ball. Equations (33)–(34) pay for every such polynomial. A bounded-overlap ball cover and local Sobolev embedding give all the weighted $L^2$ and supremum derivative bounds in (2). This proves (1), including the ambient coordinates before imposing the gauge constraint.

## Point-spectrum compactness

Equation (3) gives uniform spatial tightness of all normalized positive eigenvectors with $E\le E_{\max}$:

$$
\int_{|X|>R}|\psi|^2\le C_{E_{\max}}^2\langle R\rangle^{-1}.
\tag{36}
$$

On each fixed ball, (35) gives a uniform local $H^2$ bound, since its matrix coefficient is bounded there uniformly for $E\le E_{\max}$. Local Rellich compactness and (36) make this entire normalized eigenvector family relatively compact in $L^2$. An infinite orthonormal family, either at one energy or at different energies below the ceiling, would contradict that compactness. This proves (4) with full physical multiplicity and rules out positive eigenvalue accumulation at zero.

## Scope

The sole internal operator in the SU(2) exterior channel is zero. Every $E>0$ is therefore a nonthreshold energy for that channel, which is why the polynomial bootstrap has no exceptional positive energy. The first-moment estimate additionally survives the collapsing shell as $E\downarrow0$ in dimension nine.

The five-half source weight in the energy-uniform free estimate is substantive. For a nonzero Schwartz function $\phi$, put $f_R(y)=R^{-9/2}\phi(y/R)$ and $E_R=eR^{-2}$ with $e>0$. Its residual satisfies $\|r^qG_R\|=O(R^{q-2})$, whereas $\|r^{1/2}f_R\|\asymp R^{1/2}$. No source weight $q<5/2$ can control the first moment uniformly through zero, even if one adds a bounded multiple of $\|f_R\|$. This example concerns arbitrary free channel coefficients; it is not a family of BFSS eigenfunctions. The finite-dimensional consequence of (4) still gives all seminorms uniformly on the actual positive point spectrum below a fixed ceiling.

The argument does not claim exponential radial decay or absence of embedded eigenvalues. For use as a proper-cluster input, every positive SU(2) eigenspace below a fixed finite ceiling is finite-dimensional and consists of Schwartz functions, and only finitely many such eigenspaces occur. The zero eigenspace retains its separately established threshold decay properties. These facts alone do not establish the requested higher-rank eigenvalue existence statement, nor do they supply a coercive estimate on the SU(2) continuous spectral subspace.
