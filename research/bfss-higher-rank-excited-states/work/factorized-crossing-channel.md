# Factorized crossing channel

Date: 2026-10-14. Status: exact finite-cluster algebra for the actual collinear coefficients, with a separately specified frozen model. This note distinguishes conversion into the double-short-pair occupation from output into the long-pair occupation. It does not prove an escaping BFSS amplitude or a point-spectrum statement.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The inputs are the actual [decorated vertex](decorated-yukawa-vertex.md), [internal Clifford algebra](internal-crossing-algebra.md), [all-bend cross Gram](transverse-crossing-observation.md), and [collinear internal generator](collinear-internal-transport.md). No new coefficient fit or large matrix allocation is used. The Cartan Clifford factor is retained.

The continuation resolves [moving-bend observation and its remaining short-sector invariant](moving-bend-channel-algebra.md), [exact aspect variation and its fixed-bend remnant](aspect-ratio-crossing-transport.md), and [a selected actual second-order breaking of the matched classes](second-order-crossing-vertex.md). The model invariants below retain their stated scope; a physical long-pair passage still requires the [combined contact coefficient and endpoint matching](renormalized-dark-passage.md).

## Result

The main resonant cluster factors as

$$
P\oplus T_+\oplus T_-\oplus D
=(U_+\oplus W_+)\widehat\otimes(U_-\oplus W_-),
\qquad \dim U_\pm=16,\quad \dim W_\pm=256.
\tag{1}
$$

Its fast dimension is $272^2=73984$. A factor's two occupations are one long excitation and two short excitations. With $s=a+b$ and $\delta=r_{12}+r_{23}-r_{13}$, the principal energy is $2r_{13}+\delta(n_++n_-)$, where $n_\pm$ is zero on $U_\pm$ and one on $W_\pm$.

Three conclusions follow.

* If the frozen internal Yukawa operator is omitted, the actual first bend derivatives in **all eight directions** reduce to two identical nine-dimensional auxiliary systems. Their antisymmetric tensor subspace is invariant even with a common slow differential operator and arbitrary common bend-dependent coefficients. Every initial decorated derivative-dark triangle stays orthogonal to $P$ for all times in this model. Its observed transverse conversion can go into $D$, but cannot reach $P$ by repeated use of these vertices alone.
* The actual collinear Yukawa term supplies additional algebra. For the same initial and final bend, long-pair observation still vanishes after zero, one, and two internal powers. The third power is nonzero as an operator when $a\ne b$, with an explicit relative-Cartan coefficient. At $a=b$, its first nonzero operator can occur at the fourth power. A different final bend can already give long-pair output after two internal powers.
* At equal spacing and one fixed bend, the complete frozen model **including** the actual Yukawa operator has nonzero invariant subspaces orthogonal to $P$. A scalar cyclic reduction gives them explicitly. Thus internal Yukawa activity alone does not yield a uniform long-pair observation bound on this symmetric frozen model.

All statements about powers identify finite algebraic coefficients, not surviving coefficients of an oscillatory crossing integral. The last invariant subspace is for fixed equal lengths and a fixed bend. Varying geometry and additional coefficient jets are not included in that assertion.

## Auxiliary factor

Freeze a regular collinear base with $a,b>0$, set

$$
\lambda=\frac{s^3}{2a^3b^3},\qquad s=a+b,
$$

and write $K_{\pm,u}$ for the actual even splitting derivative in a real transverse direction $u\in\mathbb R^8$. The already proved common-frame identity is

$$
K_{\pm,u}^*K_{\pm,v}=\lambda(u\cdot v)I_{U_\pm}.
\tag{2}
$$

Choose an orthonormal bend basis $e_1,\ldots,e_8$. The map

$$
\mathcal I_\pm:U_\pm\otimes\mathbb C^8\longrightarrow W_\pm,
\qquad x\otimes e_j\longmapsto\lambda^{-1/2}K_{\pm,e_j}x
\tag{3}
$$

is an isometry. Its image $\mathcal W_\pm$ has dimension $128$. On the invariant subspace $U_\pm\oplus\mathcal W_\pm$, identify

$$
U_\pm\oplus\mathcal W_\pm
\simeq U_\pm\otimes\mathcal A,
\qquad \mathcal A=\mathbb C|0\rangle\oplus\mathbb C^8.
\tag{4}
$$

Here $|0\rangle$ denotes the long occupation, and the other eight auxiliary vectors denote short occupations in the splitting range. In this identification,

$$
K_{\pm,u}=\sqrt\lambda\,I_{U_\pm}\otimes|u\rangle\langle0|,
\qquad
n_\pm=I_{U_\pm}\otimes(I-|0\rangle\langle0|).
\tag{5}
$$

The auxiliary factor is even: $K$ preserves physical fast parity. Its interchange therefore has ordinary tensor signs; no unaccounted fermion sign is being removed.

For scalar functions $\delta(q)$ and $z(q)\in\mathbb R^8$, define the auxiliary matrix

$$
B(q)=\delta(q)(I-|0\rangle\langle0|)
+\sqrt\lambda\bigl(|z(q)\rangle\langle0|
+|0\rangle\langle z(q)|\bigr).
\tag{6}
$$

Extra common scalar factors in the off-diagonal term, including its physical power of $h$, can be absorbed into $z$. On the active cluster, the Yukawa-free model is

$$
\mathcal H_0=H_{\mathrm{slow}}I
+I_{U_+\widehat\otimes U_-\widehat\otimes\mathcal F_C}
\otimes\bigl(B(q)\otimes I+I\otimes B(q)\bigr).
\tag{7}
$$

$H_{\mathrm{slow}}$ can be a common slow differential operator on the **same** packet variables $q$; no independent-coordinate product propagation is assumed. Common scalar principal potentials can be included in it. The auxiliary flip $\mathsf S$ commutes pointwise with the second term and commutes with $H_{\mathrm{slow}}$, since the identification (3) is constant at the frozen base. Hence

$$
\mathcal H_0\bigl(\Lambda^2\mathcal A\bigr)
\subseteq\Lambda^2\mathcal A.
\tag{8}
$$

For a unit bend $u$, the full decorated triangle cancellation is

$$
\psi_C^{(u)}=
\bigl((K_{+,u}\otimes I)C,-(I\otimes K_{-,u})C\bigr),
\qquad \|\psi_C^{(u)}\|^2=2\lambda\|C\|^2.
\tag{9}
$$

Under (4), its auxiliary vector is $\sqrt\lambda(|u,0\rangle-|0,u\rangle)$, with arbitrary fast–Cartan coefficient $C$. The long-pair projection is $|0,0\rangle\langle0,0|$, which annihilates $\Lambda^2\mathcal A$. Therefore the exact model evolution obeys

$$
\boxed{P_P\,U_0(t,t_0)\psi_C^{(u)}=0}
\tag{10}
$$

for all times for which that evolution is defined, including time-dependent common coefficients in (6)–(7). This includes arbitrary transverse packet dependence of $z(q)$.

This is stronger than the one-step equality $L_{P,v}\psi_C^{(u)}=0$: repeated bend changes and repeated visits to $D$ do not remove the cancellation in (7). The orthogonal half of each $W_\pm$ is decoupled from (7) and is not reached from (9).

The freezing qualification matters. Equation (10) does not assert that a position-dependent active identification at varying $a,b$ has identical orientation connections, nor that the actual Yukawa term is absent. These are precisely possible mechanisms that (7) omits.

## Cartan factor

There are two Cartan colors and sixteen real Spin(9) spinor components, hence thirty-two real Cartan Clifford generators. At a collinear base their Spin(8) chiralities are orthogonal. Each chirality supplies sixteen real generators, so

$$
\mathcal F_C\simeq\mathcal F_{C,+}\widehat\otimes\mathcal F_{C,-},
\qquad \dim\mathcal F_{C,\pm}=2^8=256.
\tag{11}
$$

The positively oriented chain uses fast chirality $S_-$ and only Cartan chirality $S_+$ in its resonant Yukawa term. The negatively oriented chain uses the opposite pair. Thus, after a graded reordering, the complete main-cluster Yukawa operator factors into two commuting even operators, each on

$$
\mathcal E_+=(U_+\oplus W_+)\widehat\otimes\mathcal F_{C,+},
\qquad
\mathcal E_-=(U_-\oplus W_-)\widehat\otimes\mathcal F_{C,-}.
\tag{12}
$$

The Cartan chirality in (12) is opposite to that factor's fast fermion. In particular, shared Cartan **color** does not couple the two factors at this collinear coefficient. Odd Cartan operators of opposite chirality anticommute, but the complete Yukawa terms are even and commute. Each one-orientation factor has dimension $272\cdot256=69632$; this number need not be allocated.

The internal matrices inside a factor are $Y_U$ and $Y_W$. The factorized frozen cluster, with fixed splitting bend, therefore has the block form

$$
\mathcal B_\pm(t)=
\begin{pmatrix}
Y_{U,\pm}&g(t)K_\pm^*\\
g(t)K_\pm&Y_{W,\pm}+\delta(t)I
\end{pmatrix},
\qquad
\mathcal H_Y=H_{\mathrm{slow}}+
\mathcal B_+\otimes I+I\otimes\mathcal B_-.
\tag{13}
$$

Here $g$ is real for definiteness. All frozen internal powers below refer to these actual $Y$ coefficients. The [internal transport calculation](collinear-internal-transport.md) identifies them with the complete resonant internal generator at the event in a rootwise parallel frame. It does not make their frozen continuation the exact generator along a finite physical ray.

## Long-pair moment

Work first in one orientation and fix a real unit bend $u$. Adopt the previously established collective and relative fast Clifford generators $Q_A,R_A$, the source generators $q_A$, and the Cartan differences $\eta_{0,A},\zeta_A$. Set

$$
k=(2s)^{-1/2},\qquad
c=\frac ab+\frac ba+1,\qquad
d=\frac{b-a}{\sqrt{ab}},
$$

$$
A=ik\sum_AQ_A\eta_{0,A},\qquad
Z=ik\sum_AR_A\zeta_A,\qquad
H=Y_U=ik\sum_Aq_A\eta_{0,A},\qquad
H_\zeta=ik\sum_Aq_A\zeta_A.
\tag{14}
$$

Then $Y_W=A+Z$, $AK=KH$, and

$$
\{\eta_{0,A},\zeta_B\}=d\delta_{AB},\qquad
\{\zeta_A,\zeta_B\}=2c\delta_{AB},\qquad
[A,Z]=k^2d\sum_AQ_AR_A.
\tag{15}
$$

For example, the first identity uses $\eta_0=\eta_1+\eta_2$ and $\zeta=\sqrt{b/a}\eta_1-\sqrt{a/b}\eta_2$ together with the adjacent-root anticommutator $\{\eta_1,\eta_2\}=-I$ componentwise. The last identity follows by moving the odd Cartan generators through the odd fast generators. Keeping that grading is essential to its sign.

Let

$$
M_n=K^*Y_W^nK,\qquad
\beta^2=\frac{4\lambda c}{s}=8\lambda k^2c.
$$

The fast compressions $K^*R_AK=0$ and $K^*R_AR_BK=\lambda\delta_{AB}$ give

$$
\begin{aligned}
M_0&=\lambda I,\\
M_1&=\lambda H,\\
M_2&=\lambda H^2+\beta^2I,\\
M_3&=\lambda H^3+3\beta^2H-\lambda k^2dH_\zeta.
\end{aligned}
\tag{16}
$$

For the last line, the terms with an odd number of $R$ generators have zero compression: they anticommute with every source $q_A$, while their compression is odd and a scalar multiple of the even source parity would be the only possible anticommutant. The terms $AZ^2$ and $Z^2A$ each give $\beta^2H$. The remaining term satisfies

$$
\begin{aligned}
K^*ZAZK
&=K^*Z^2AK+K^*Z[A,Z]K\\
&=\beta^2H-\lambda k^2dH_\zeta,
\end{aligned}
\tag{17}
$$

where $K^*R_BR_AK=\lambda\delta_{AB}$ fixes the coefficient and sign.

Since the two orientation Yukawa terms commute, the long-pair moment of (9) is exactly

$$
L_{P,u}Y_T^n\psi_C^{(u)}
=\sum_{j=0}^n\binom nj
\bigl(M_{j,+}\otimes H_-^{n-j}
-H_+^j\otimes M_{n-j,-}\bigr)C.
\tag{18}
$$

Equations (16)–(18) give

$$
\boxed{L_{P,u}Y_T^n\psi_C^{(u)}=0,\qquad n=0,1,2,}
\tag{19}
$$

and

$$
\boxed{
L_{P,u}Y_T^3\psi_C^{(u)}
=-\frac{\lambda d}{2s}
\bigl(H_{\zeta,+}\otimes I-I\otimes H_{\zeta,-}\bigr)C.
}
\tag{20}
$$

For $a\ne b$, (20) is a nonzero operator. Indeed, each $H_\zeta$ is $\sqrt{c/(2s)}$ times the sum of eight commuting Hermitian Clifford involutions. Its levels are $(8-2j)\sqrt{c/(2s)}$, $j=0,\ldots,8$, with multiplicity $16\binom8j$ on $U\widehat\otimes\mathcal F_{C,\mathrm{opposite}}$. The difference in (20) is nonzero but has a large kernel consisting of matched levels. There is no positive lower bound on all $C$.

The double-pair observation $L_DY_T\psi\ne0$ established earlier is compatible with (19). It occurs two internal powers earlier than (20), and observes a different destination.

## Equal spacing

Suppose $a=b=\ell$. Then $d=0$, $c=3$, and $[A,Z]=0$. Fix the bend $u$ throughout this subsection.

The two commuting fast Clifford systems admit a multiplicity decomposition

$$
W\simeq U\otimes V,\qquad
\dim V=16,\qquad
Q_A=q_A\otimes I,\qquad
R_A=P_U\otimes r_A,
\tag{21}
$$

where $r_A$ is a Clifford system on $V$. The Ward identity and Schur's lemma identify

$$
K=\sqrt\lambda\,I_U\otimes v,\qquad \|v\|=1.
\tag{22}
$$

The even parity of $K$ places $v$ in one relative chiral subspace, of dimension eight. If $r_1\cdots r_8v=\chi v$, then $\chi=\pm1$.

Define the scalar four-form coefficients and their Cartan realization by

$$
K^*R_AR_BR_CR_DK=\lambda\phi_{ABCD}I,
\qquad A<B<C<D,
$$

$$
\xi_A=\zeta_A/\sqrt c,\qquad
\Phi=\sum_{A<B<C<D}\phi_{ABCD}\xi_A\xi_B\xi_C\xi_D,
\qquad \Xi=\xi_1\cdots\xi_8.
\tag{23}
$$

These four-form coefficients are the real chiral spinor's Cayley form, but no explicit component list is needed. The following elementary Clifford expansion proves all properties needed here.

Odd relative products have zero expectation by chirality. Products of two or six distinct $R$ generators are real skew-symmetric in the real coefficient basis, so their scalar compressions are zero. Clifford trace orthogonality therefore gives the rank-one identity on $V$

$$
16|v\rangle\langle v|
=I+\chi r_1\cdots r_8
+\sum_{A<B<C<D}\phi_{ABCD}r_Ar_Br_Cr_D.
\tag{24}
$$

It follows directly that the four-form operator has eigenvalues $14,-2,0$, with multiplicities $1,7,8$: on $v$ it is $16-1-1$, on the other seven vectors of the same chirality it is $-1-1$, and on the opposite chirality it is $-1+1$. Transferring the Clifford generators $r_A$ to $\xi_A$ gives the same spectrum for $\Phi$, with the appropriate spectator multiplicity. In particular,

$$
\sum_{A<B<C<D}\phi_{ABCD}^2=14,
\qquad
\operatorname{spec}\Phi=\{14,-2,0\}.
\tag{25}
$$

Let $\Gamma_j$ be its three source spectral projections. Their dimensions on the $4096$ dimensional one-orientation long source are $256$, $1792$, and $2048$. The remaining factor of $256$ is the collective fast–Cartan module. Since $\eta_0$ anticommutes with every $\zeta_A$ at equal spacing, $H$ commutes with every $\Gamma_j$.

Put $\omega=\sqrt{c/(2s)}$. The eight Hermitian involutions $iR_A\xi_A$ commute with one another, so their exponential factors. Only relative degrees zero, four, and eight survive compression. Consequently

$$
\boxed{
\lambda^{-1}K^*e^{-itZ}K
=\cos^8(\omega t)I
+\cos^4(\omega t)\sin^4(\omega t)\Phi
+\sin^8(\omega t)\chi\Xi.
}
\tag{26}
$$

The operator $\chi\Xi$ is $+1$ on the $14$ and $-2$ sectors and $-1$ on the $0$ sector. Thus (26) is scalar on each $\Gamma_j$:

| $j$ | Scalar compressed characteristic function $f_j(t)$ | Relative spectral measure $\mu_j$ |
| --- | --- | --- |
| $14$ | $(7+\cos(8\omega t))/8$ | Weight $7/8$ at $0$, weight $1/16$ at each of $\pm8\omega$ |
| $-2$ | $(1+\cos(4\omega t))/2$ | Weight $1/2$ at $0$, weight $1/4$ at each of $\pm4\omega$ |
| $0$ | $(7\cos(2\omega t)+\cos(6\omega t))/8$ | Weight $7/16$ at each of $\pm2\omega$, weight $1/16$ at each of $\pm6\omega$ |

Differentiating (26) four times gives

$$
K^*Z^4K=\lambda\omega^4(176I+24\Phi).
\tag{27}
$$

Since $A$ and $Z$ commute, (18) now yields

$$
\boxed{
L_{P,u}Y_T^4\psi_C^{(u)}
=24\lambda\omega^4
\bigl(\Phi_+\otimes I-I\otimes\Phi_-\bigr)C.
}
\tag{28}
$$

At $a=b=1$, the coefficient $24\lambda\omega^4$ is $54$. This is nonzero on mismatched four-form sectors and zero on matched ones. It is the first nonzero same-bend internal moment as an operator at equal spacing, because (19) holds and (20) vanishes.

### Cyclic reduction

The matched-sector cancellation persists beyond a finite list of moments in the full frozen model (13). Here is a complete finite-dimensional reason.

Normalize $J=K/\sqrt\lambda$. For each $j\in\{14,-2,0\}$ define the short cyclic subspace

$$
\mathcal C_j=\operatorname{span}\{Z^nJx:n\ge0,\ x\in\operatorname{Ran}\Gamma_j\}.
\tag{29}
$$

Equation (26) gives every compressed moment $J^*Z^nJ=\sum_jm_{n,j}\Gamma_j$. Therefore distinct $\mathcal C_j$ are orthogonal: the inner product of $Z^pJx$ and $Z^qJy$ is $\langle x,(J^*Z^{p+q}J)y\rangle$. Each $\mathcal C_j$ is invariant under the Hermitian matrix $Z$, hence reducing. The finite spectral theorem provides the exact isometry

$$
\mathcal C_j\simeq\operatorname{Ran}\Gamma_j\otimes L^2(\mu_j),
\qquad Z=I\otimes M_x,\qquad Jx=x\otimes1.
\tag{30}
$$

This does **not** assume that the literal Cartan operator $\Phi$ commutes with $Z$ on all of $W$. The projections on $\mathcal C_j$ are its cyclic extensions, defined by $Z^nJx\mapsto Z^nJ\Gamma_jx$; the moment identity makes these well-defined.

Add the corresponding long source $\operatorname{Ran}\Gamma_j$. In (30), one orientation of (13) becomes

$$
H_j\otimes I+I\otimes B_j(t),
\tag{31}
$$

where $H_j$ is the restriction of the collective $H$ and $B_j$ is a scalar chain on

$$
\mathcal A_j=\mathbb C|0\rangle\oplus L^2(\mu_j),
\qquad \dim\mathcal A_{14}=4,\quad
\dim\mathcal A_{-2}=4,\quad
\dim\mathcal A_0=5.
\tag{32}
$$

The short block of $B_j$ is $M_x+\delta(t)$, and its long-to-short vector is $g(t)\sqrt\lambda\,1$. To obtain (31), use $[A,Z]=0$ and $AJ=JH$, which imply that $A$ acts as $H_j$ on the source multiplicity and as identity on the scalar chain. The two orientations have the **same** scalar $B_j$ for each $j$, because their three measures in the table coincide. An orientation identification of the complete spectator module is not required.

Now take

$$
C\in\operatorname{Ran}(\Gamma_{j,+}\otimes\Gamma_{j,-}).
\tag{33}
$$

The initial vector (9) has scalar-chain component

$$
\sqrt\lambda\bigl(|1_j,0\rangle-|0,1_j\rangle\bigr)
\in\Lambda^2\mathcal A_j,
\tag{34}
$$

where $1_j$ is the constant function in $L^2(\mu_j)$. The generator on the two chain factors is $B_j\otimes I+I\otimes B_j$. It preserves $\Lambda^2\mathcal A_j$, while the two collective generators act only on spectator factors. A common slow scalar differential operator also preserves this constant subspace. Since the long-pair chain vector is $|0,0\rangle$, the full frozen evolution satisfies

$$
\boxed{
P_PU_Y(t,t_0)\psi_C^{(u)}=0
\quad\text{for every }C\in
\bigoplus_{j\in\{14,-2,0\}}
\operatorname{Ran}(\Gamma_{j,+}\otimes\Gamma_{j,-}).
}
\tag{35}
$$

The source coefficient space in (35) has dimension $256^2(1^2+7^2+8^2)=7471104$ before imposing a chosen physical rotation/parity sector. This dimension records that the algebraic subspace is nonzero; it does not claim that an arbitrary global physical sector admits every such coefficient.

Equation (35) is antisymmetry of the **scalar chains**, not merely antisymmetry under exchanging the two full fast–Cartan factors. The latter would allow antisymmetric vectors in $P$ itself and would not prove invisibility. Also, (35) is compatible with nonzero double-pair output: its invariant antisymmetric chain space contains short–short states.

## Mixed bend

The fixed-bend restriction in (35) has algebraic content. Internal evolution followed by observation in a different bend has an earlier possible long-pair coefficient.

For real bends $u,v$, the common Ward identity implies

$$
K_v^*R_AK_u=0,
\qquad
K_v^*R_AR_BK_u
=\lambda\bigl[(v\cdot u)\delta_{AB}
+\phi_{AB}(v,u)\bigr]I.
\tag{36}
$$

For $A\ne B$, $\phi_{AB}$ is real, antisymmetric in $A,B$, and antisymmetric in $v,u$. These statements follow from Schur's lemma and the real skew-symmetry of $R_AR_B$. Define the even Cartan operator

$$
\Omega(v,u)=\sum_{A<B}\phi_{AB}(v,u)\zeta_A\zeta_B.
\tag{37}
$$

Its dependence on the orientation is understood. Expanding $(A+Z)^2$ and using (36) gives the exact cross moment

$$
K_v^*Y_W^2K_u
=\lambda(v\cdot u)H^2
+\beta^2(v\cdot u)I
+\frac\lambda s\Omega(v,u).
\tag{38}
$$

Consequently, for all $a,b>0$,

$$
\boxed{
L_{P,v}Y_T^2\psi_C^{(u)}
=\frac\lambda s
\bigl(\Omega_+(v,u)\otimes I
-I\otimes\Omega_-(v,u)\bigr)C.
}
\tag{39}
$$

Both lower mixed moments vanish. For $v=u$, the two-form in (37) is zero, recovering (19). For orthogonal unit $u,v$, it is nonzero. One way to see this without components is to use (21)–(22) for all bends: $K_u/\sqrt\lambda$ selects orthonormal relative vectors $v_u$ filling one real chiral eight-space. The operators $r_Ar_B$ span its real skew-symmetric endomorphisms. For two orthogonal vectors, some $\langle v_v,r_Ar_Bv_u\rangle$ is therefore nonzero. The corresponding independent Cartan Clifford bivectors cannot cancel identically. Thus the operator difference in (39) is nonzero, because it acts on independent Cartan chiral factors and neither summand is scalar.

Equation (39) shows where mixed bend and internal evolution can first defeat the all-bend cancellation of the Yukawa-free model. It does not give an injective observation on all $C$, and does not assign a nonzero oscillatory passage coefficient to this moment. In particular, powers producing a quadratic time amplitude can again encounter the centered cubic-phase total-derivative cancellation.

## Destination

The principal potentials distinguish the two observed occupations:

$$
W_D=2r_{12}+2r_{23},\qquad
W_P=2r_{13}.
\tag{40}
$$

The support graph of $D$ connects all three centers. Its potential is proper on center-of-mass-free configurations: $r_{13}\le r_{12}+r_{23}$, so bounded $W_D$ bounds every center separation. The long-pair graph disconnects the middle center, allowing that center to move away while $r_{13}$ stays bounded. Thus $P$ is a candidate route toward a cluster escape channel, whereas a positive local $T\to D$ coefficient alone is conversion between connected, confining graph potentials.

This distinction is exact at the principal graph level. It does not prove that a produced $P$ coefficient reaches the actual asymptotic radiation channel, nor exclude escape through other occupations after further evolution.

The most immediate obstruction is (10): transverse packet observation of a dark triangle into $D$ cannot be promoted to long-pair output by repeated first-derivative vertices alone. The actual Yukawa coefficient supplies the nonzero operator moments (20), (28), and (39), but also admits the protected frozen subspace (35). A global argument must resolve moving geometry, its covariant coefficient jets, the physical rotation/parity restriction, and the subsequent channel propagation. None of these finite identities proves unbounded positive point spectrum or its absence.
