# Retained charge after three normal corrections

The thirty-seventh-batch [square-column reduction](binary-schur-algebra.md) keeps the three normal corrections below and exactly regroups their retained expression. Finite-output adjunction and excitation weights control the new remainder at $O(N^{-7/12})$ on the stated natural data. The complete physical square column still requires an additional estimate; no target selected lift or exact atom is claimed.

The thirty-sixth-batch [effective-charge calculation](binary-effective-charge.md) proves that the actual singleton compression differs from the complete slow selected charge by $O(N^{-5/6})$ on natural child support. With the stated kinetic premise, the sharper odd source removes the odd–odd first response and every second response containing an odd remainder below the target error. The remaining even and mixed responses retain explicit source and moving-coefficient defects; their combined target bound remains open. The three normal corrections and their physical cutoff control below are unchanged.

## Result

Three successive corrections can now suppress the actual binary normal charge below the target scale without assuming that a corrected source remains polynomial-Gaussian. The remaining charge is an explicit retained expression with two correction terms.

Use the singleton split $1+(N-1)$, write $M=N-1$, and let $d\asymp N^{5/6}$. Retain the moving selected fast charge $E$, its vacuum $P$, $Q=1-P$, the complete slow selected charge $s$, and the completed joint inverse

$$
B^{-1}=\bigl(Q(E+s)Q\bigr)^{-1}
\tag{1}
$$

from [Moving selected charge on a binary background](binary-joint-background.md). On the actual tube let $\mathcal Q=E+s+R$ be the exact physical selected charge. Put

$$
A=P\mathcal QP,\qquad G=P\mathcal QQ=T^*+PRQ,
\qquad r_0=Q\mathcal QPu,
\qquad \delta=\frac{\sqrt{NM}}{d^{3/2}}=O(N^{-1/4}).
\tag{2}
$$

Here $u$ is a compact slow coefficient, $Pu$ is residual-gauge-equivariant, and $r_0\in L^2$. Its slow support has a fixed margin inside the physical tube and an internal child ball of radius $O(N^{5/6})$. These are the same geometric and source requirements as the [mixed graph estimate](binary-joint-regularity.md).

In retained formulas, $Au$ means $P\mathcal QPu$, and $S_2u$ is a section in $\operatorname{Ran}P$. The symbols $A$ and $G$ initially denote common-core blocks. The compositions in (3)–(5) have the actual closed graph domains proved below; no bounded $L^2$ extension of $G$ itself is asserted.

Choose three nested slow cutoffs $\chi_1,\chi_2,\chi_3$ as specified below and define

$$
\begin{aligned}
\phi_1&=\chi_1B^{-1}r_0,&r_1&=QR\phi_1,\\
\phi_2&=\chi_2B^{-1}r_1,&r_2&=QR\phi_2,\\
\phi_3&=\chi_3B^{-1}r_2,&r_3&=QR\phi_3,\\
\Psi_3&=Pu-\phi_1+\phi_2-\phi_3.
\end{aligned}
\tag{3}
$$

Every expression in (3) belongs to its stated actual graph domain. The response is not assumed to have finite Gaussian degree. The new weighted estimates instead prove

$$
\boxed{
\|Q\mathcal Q\Psi_3\|\le C\delta^3\|r_0\|,
\qquad
\|\mathcal Q\Psi_3-S_2u\|\le C\delta^3\|r_0\|,
}
\tag{4}
$$

with exponentially small slow-cutoff errors absorbed into the right side, where the complete remaining retained expression is

$$
\boxed{
S_2u
=Au-G\chi_1B^{-1}r_0
 +G\chi_2B^{-1}QR\chi_1B^{-1}r_0.
}
\tag{5}
$$

For a source with the connection-size bound $\|r_0\|=O(N^{1/6})$, the error in (4) is $O(N^{-7/12})$ in charge norm, smaller than the target $N^{-1/2}$. Also

$$
\|\Psi_3\|^2=\|u\|^2+O(d^{-1}\|r_0\|^2),
\tag{6}
$$

so a normalized $u$ with that source bound gives $\|\Psi_3\|^2=1+O(N^{-1/2})$. An independent fast cutoff at $|z|\asymp d$ preserves (4) with $S_2u$ replaced by its same cutoff and adds a smaller charge error.

The estimate $\|S_2u\|=O(N^{-1/2})$ is not proved. The two explicit retained corrections in (5) have direct bounds $O(N^{-1/12})$ and $O(N^{-1/3})$ for a connection-size source. The retained compression $Au$ has not been combined with them. Thus (4) is a normal-elimination theorem and a quantitative reduction to an actual retained charge, not a complete low-energy lift or a positive point-spectrum result.

This is new thirty-fifth-batch work, pending independent review. [ENTRY.md](../ENTRY.md) was reread in full. The mixed-moment helper developed the excitation hierarchy and finite-band estimate; the finite correction, retained expression, and parity decomposition are developed here. The preceding batch is used as input and was not independently reaudited. Only this research unit and temporary storage were used.

## Excitation space

Let $\mathcal N_B$ be the moving canonical bosonic number and $\mathcal N_F$ the selected fermionic excitation number. Define

$$
\mathscr N=\mathcal N_B+\mathcal N_F,
\qquad W_k=(1+\mathscr N)^k,
\qquad \|f\|_{X_k}=\|W_kf\|.
\tag{7}
$$

The weights are fiber operators, with their actual $b$ dependence. The spaces $X_k$ do not impose slow derivatives. The smooth compact slow core with Schwartz fast dependence is a common initial core. The estimates below extend to its weighted graph closures.

The linear supersymmetric oscillator has the exact properties

$$
[E,\mathscr N]=0,\qquad
P=\mathbf1_{\{0\}}(\mathscr N),\qquad
cd\mathscr N\le E^2\le Cd\mathscr N.
\tag{8}
$$

No frequency eigenbasis needs to be selected. In any instantaneous canonical frame, $E$ exchanges one boson with one fermion. This preserves the total excitation number even when the oscillator frequencies are unequal.

For the actual initial source $r_0$, one has more specifically

$$
\boxed{\ \mathbf1_{\{\mathscr N\le4\}}r_0=r_0,
\qquad \|r_0\|_{X_k}\le5^k\|r_0\|.\ }
\tag{9}
$$

Indeed, a slow derivative of the bosonic vacuum creates at most two bosons, while a derivative of the fermionic vacuum creates at most two fast fermions. The connection, quadratic normal term, and orbit term have total excitation at most two on $P$. In $R_\partial Pu$, the factor $z\theta_f$ adds at most two excitations to that first derivative, so the total is at most four. Applying $Q$ only removes the vacuum component. Equation (9) is used only for $r_0$, never for $r_1,r_2,r_3$.

## Weighted inverse

Write $t=\sqrt{NM}/d$, so that $\|T\|\le Ct$. The key commutator estimate is

$$
\boxed{\ \|[s,W_k]W_k^{-1}\|\le C_k t.\ }
\tag{10}
$$

Here and below $k$ is fixed independently of rank. The same proof applies to the nonnegative half-integer weights used below. To prove (10), differentiate the moving canonical boson and fermion annihilators. Their number-preserving infinitesimal rotations cancel from the derivative of their number operator. Thus $\partial_h\mathscr N$ consists only of boson-pair and fermion-pair creation and annihilation terms. In particular, it changes total occupation by $\pm2$.

The contracted pair coefficient in

$$
[s,\mathscr N]=-i\sum_h a_h^s\partial_h\mathscr N
\tag{11}
$$

has operator norm at most $C\sqrt N/d$ on the coordinate index tensored with the complete slow Clifford module. Here is the rank estimate behind this assertion. Each derivative of the dimensionless fast coefficient matrix inserts one $T_q/d$, with only a fixed number of spatial and spin slots. Contracting its slow Clifford factor produces a binary color-Dirac matrix $\sum_qT_q\otimes\theta_{s,\mu}^q$, whose norm is $O(\sqrt N)$ by [the color-Dirac estimate](binary-collective-band.md#color-dirac-estimate). The canonical covariance and fermionic polarization are analytic matrix functions on the fixed tube. Their derivative formulas are integrals of bounded left and right matrix multipliers around this same insertion. The multipliers have numerical fast entries and commute with slow Clifford operators, so the contracted operator norm is preserved under these formulas. This is the contracted version of the covariance derivative argument in [the excitation graph](binary-joint-regularity.md#excitation-graph). It does not introduce the number of slow coordinates.

Let $\Pi_n=\mathbf1_{\{n\}}(\mathscr N)$. Boson pair creation on occupation $n_B$ has row bound proportional to $\sqrt{(n_B+2)(n_B+16M)}$; fermion pair creation has the analogous bound with the available fermion occupation. The adjoint and number bounds give

$$
\|[s,\mathscr N]\Pi_n\|
\le Ct(n+1).
\tag{12}
$$

For the only off-diagonal occupations $m=n\pm2$, use

$$
\Pi_m[s,W_k]\Pi_n
=\frac{(n+1)^k-(m+1)^k}{n-m}
      \Pi_m[s,\mathscr N]\Pi_n.
\tag{13}
$$

The ratio of the coefficient in (13) to $(n+1)^k$ is at most $C_k/(n+1)$. Equation (12) and the finite number of shifts prove (10). The same proof applies to bounded monotone truncations of $W_k$ with uniform constants, which supplies the graph-domain approximation below.

Let $\eta=B^{-1}r$ with $r\in QX_k$. Since $W_k$ commutes with $P$ and $E$,

$$
BW_k\eta=W_kr+Q[s,W_k]Q\eta.
\tag{14}
$$

Apply the unweighted inverse and absorb $C_kt/\sqrt d=C_k\delta$. For every fixed finite range of $k$, this is permitted once $d^3\ge C_kNM$, as holds at the natural singleton separation for sufficiently large $N$. The unweighted graph estimate, followed by (8), then proves

$$
\boxed{
\begin{aligned}
\|W_{k+1/2}B^{-1}r\|&\le C_kd^{-1/2}\|r\|_{X_k},\\
\|EW_kB^{-1}r\|+\|sW_kB^{-1}r\|
   &\le C_k\|r\|_{X_k}.
\end{aligned}}
\tag{15}
$$

The full $s$ graph includes its $P$ component $T^*W_k\eta$, whose norm is bounded by $t\|W_k\eta\|$ and is absorbed by the same parameter. No child-singlet restriction is made on the inverse output. Bounded weight truncations, (10), and closedness give (15) on the weighted source space. In particular, (15) is an actual smoothing estimate for nonpolynomial sources.

## Local physical map

Let $\chi$ be a slow gauge-invariant cutoff supported in the actual tube and natural child ball, with $\|\nabla\chi\|\le C/d$. In this section the source $r\in QX_{k+1}$ is residual-gauge-equivariant, as are all the iterated actual sources. The physical map needed for iteration is

$$
K_\chi=QR\chi B^{-1}.
\tag{16}
$$

The new source-space statement is

$$
\boxed{\ \|K_\chi r\|_{X_k}
\le C_k\delta\,\|r\|_{X_{k+1}}.\ }
\tag{17}
$$

It loses one integer excitation weight and no slow derivative of the source. It is not asserted to be a contraction on unweighted $L^2$ or on a fixed polynomial degree.

First observe that the actual remainder has finite excitation bandwidth. The quadratic normal and orbit-density terms change total occupation by at most two. A slow derivative changes the instantaneous occupation by $0$ or $\pm2$, since the differentiated moving frame has only pair terms. The factor $z\theta_f$ in $R_\partial$ changes it by at most two more. Therefore

$$
\Pi_mR\Pi_n=0\quad\text{if }|m-n|>4.
\tag{18}
$$

This is a statement about the differential operator in the moving bundle, not about a frozen frame.

Put $U_\theta=e^{i\theta\mathscr N}$ for $0\le\theta\le2\pi$. For any operator with the bandwidth (18), decomposition into its finitely many occupation shifts gives

$$
\|W_kR\psi\|
\le C_k\sup_\theta\|R U_\theta W_k\psi\|.
\tag{19}
$$

For example, its shift-$\ell$ component is the Fourier coefficient of $U_\theta R U_\theta^*$; on that component the ratio $(n+\ell+1)^k/(n+1)^k$ is uniformly bounded. This proves (19) on the core and then on the graph domain supplied below.

The changing phase $U_\theta(b)$ must be differentiated. Equations (11)–(12) and the integral commutator formula give, uniformly in $\theta$,

$$
\|[s,U_\theta]\psi\|
\le Ct\|W_1\psi\|.
\tag{20}
$$

Let $\eta_\chi=\chi B^{-1}r$ and $\psi_\theta=U_\theta W_k\eta_\chi$. The cutoff commutes with all excitation weights, and its $s$ commutator is bounded by $C/d$. Equations (15), (20), and the canonical annihilator commutators from the preceding note consequently give

$$
\begin{aligned}
\|\psi_\theta\|+\|a\psi_\theta\|_{\ell^2}
   &\le C_kd^{-1/2}\|r\|_{X_{k+1}},\\
\|E\psi_\theta\|+\|s\psi_\theta\|
 +\|Ea\psi_\theta\|_{\ell^2}+\|sa\psi_\theta\|_{\ell^2}
   &\le C_k\|r\|_{X_{k+1}}.
\end{aligned}
\tag{21}
$$

For clarity, the largest phase commutator in the last line is bounded by $Ct\|W_{k+3/2}\eta_\chi\|$. The half-weight gain in (15) bounds it by $C_k\delta\|r\|_{X_{k+1}}$. This is why one additional integer weight suffices. The other annihilator commutator is $[s,a]$, already controlled by the Casimir coefficient bound. Equivalently, commute a half number weight through $s$ using (10) and then use the $sW_{k+1/2}$ graph in (15). Thus (21) neither differentiates $r$ in slow coordinates nor assumes that $U_\theta$ is slow-constant.

Each $\psi_\theta$ is still residual-gauge-equivariant. The local slow-square calculation therefore applies with the intermediate identity $G_s(h_v)=-G_f(h_v)$ and, for $a\psi_\theta$, its additional coordinate-representation term. On the natural child support its explicit allowances are

$$
\beta=O(d),\qquad \Lambda=O(N^{7/3}).
\tag{22}
$$

The relative-center derivative is bounded directly by the exact positive decomposition $s^2=s_{\rm child}^2+p_c^2/2$. Combining (21), the Gauss-preserving local square, and the coefficient derivative of $a$ proves

$$
\|(\mathcal N_B+1)^{1/2}p_*\psi_\theta\|
\le C_kN^{3/4}\|r\|_{X_{k+1}},
\tag{23}
$$

where $p_*$ has singleton child weight one and relative-center weight $N$. This is the same complete slow-charge argument as in the preceding note, now on a genuinely nonpolynomial weighted response.

The actual reconstructed estimate, including its moving-coefficient error, is

$$
\|R_\partial\psi\|
\le Cd^{-3/2}\|(\mathcal N_B+1)^{1/2}p_*\psi\|
 +CNd^{-5/2}(\|a\psi\|+\sqrt M\|\psi\|).
\tag{24}
$$

Its proof removes fast Clifford matrices by the exact commuting scalar reconstructed momenta before applying the scalar trace Gram. No Fourier transform is commuted through a moving frame. Applying (24) to (21)–(23) gives

$$
\sup_\theta\|R_\partial\psi_\theta\|
\le C_kN^{-1/2}\|r\|_{X_{k+1}}.
\tag{25}
$$

For the two multiplier terms, the all-occupation estimates give directly

$$
\begin{aligned}
\|\mathcal B_2\psi\|&\le Cd^{-1}\|(\mathcal N_B+M)\psi\|,\\
\|\mathcal C_3\psi\|&\le C\frac{\sqrt{NM}}d
                   \|W_{1/2}\psi\|.
\end{aligned}
\tag{26}
$$

On $\psi_\theta$, (15) bounds both right sides by $C_k\delta\|r\|_{X_{k+1}}$, since $M\le N$ for the singleton. Equations (19), (25), and (26), together with $[Q,W_k]=0$, prove (17).

The retained map satisfies the companion estimate

$$
\boxed{\ \|G\chi B^{-1}r\|
\le C\delta\|r\|_{X_1}.\ }
\tag{27}
$$

Indeed $G=T^*+PRQ$, the first term costs $t/\sqrt d\le C\delta$, and the second is bounded by (17) before applying $P$. All physical derivative terms of the cutoff are included in $R\chi B^{-1}$.

## Localization and finite correction

Choose nested compact slow sets $S_0\subset S_1\subset S_2\subset S_3$ inside the common physical region. The coefficient $u$ and its initial source are supported in $S_0$. For $j=1,2,3$, choose $\chi_j=1$ on a neighborhood of $S_{j-1}$, supported in $S_j$, with transition distance at least $c d$ from $S_{j-1}$ and gradient $O(d^{-1})$. A fixed number of such margins fits inside a slightly larger fixed tube and natural-radius ball; the initial-support margin in the result is required for this choice.

The weighted inverse has the same slow exponential localization as its unweighted version. A scalar slow weight $e^f$ commutes with $W_k$, $P$, and $E$. Conjugation adds $iQ\sum_h a_h^s\partial_h fQ$, which also commutes with $W_k$. For $\|\nabla f\|\le c\sqrt d$, the same Neumann and absorption arguments proving (15) yield

$$
\|W_ke^fB^{-1}r\|
\le C_kd^{-1/2}\|r\|_{X_k}
\tag{28}
$$

when $f=0$ on the source support. Bounded approximations to the distance function prove (28) without assuming compact support of the inverse output.

Define $r_j,\phi_j$ by (3). Their slow supports satisfy $\operatorname{supp}r_j\subset S_j$. Applying (17) successively gives the finite hierarchy

$$
\boxed{
\|r_j\|_{X_{3-j}}
\le C\delta^j\|r_0\|_{X_3},
\qquad j=0,1,2,3.
}
\tag{29}
$$

Every application consumes one weight. There is no assertion that one can iterate indefinitely on $X_0$, and no assertion that $r_j$ has bounded occupation.

For $j=1,2,3$, the exact normal equation is

$$
Q\mathcal Q\phi_j=r_{j-1}+r_j+\varepsilon_j,
\qquad
\varepsilon_j=Q[s,\chi_j]B^{-1}r_{j-1}.
\tag{30}
$$

The reconstructed cutoff derivative belongs to $r_j=QR\chi_jB^{-1}r_{j-1}$, so it has not been omitted from (30). Equation (28) gives

$$
\|\varepsilon_j\|
\le Cd^{-3/2}e^{-c d^{3/2}}\|r_{j-1}\|.
\tag{31}
$$

The alternating sum in (3) therefore has

$$
Q\mathcal Q\Psi_3=-r_3-\varepsilon_1+\varepsilon_2-\varepsilon_3.
\tag{32}
$$

This proves the first assertion of (4) using (9) and (29).

For the retained component, no approximation is made:

$$
P\mathcal Q\Psi_3
=Au-G\phi_1+G\phi_2-G\phi_3
=S_2u-G\phi_3.
\tag{33}
$$

The companion bound (27) and (29) give $\|G\phi_3\|\le C\delta^3\|r_0\|_{X_3}$. Equations (9), (31)–(33) prove the second assertion of (4). Each $\phi_j$ lies in $Q$, while $Pu$ lies in $P$, so the exact orthogonality and (15), (29) prove (6).

## Fast cutoff

One fast cutoff is sufficient after forming $\Psi_3$. Let $\chi_f$ be a radial cutoff at $|z|\asymp d$. The exact binary formula gives $[\mathcal Q,\chi_f]=[E,\chi_f]$. The weighted oscillator estimate implies

$$
\||z|^2\phi_j\|
\le C\frac M{d^{3/2}}\|r_{j-1}\|_{X_1},
\qquad
\|[\mathcal Q,\chi_f]\phi_j\|
\le C M d^{-9/2}\|r_{j-1}\|_{X_1}.
\tag{34}
$$

For $j\le3$, the source norm on the right is controlled by (29). The original $Pu$ has exponentially small Gaussian cutoff error since $d^3\gg M$. Consequently

$$
\|\mathcal Q(\chi_f\Psi_3)-\chi_fS_2u\|
\le C\delta^3\|r_0\|
 +CMd^{-9/2}\|r_0\|_{X_3}
 +Ce^{-c d^3}\|u\|.
\tag{35}
$$

Thus the fast cutoff does not change the $O(N^{-7/12})$ comparison for a connection-size source. It also has a smaller effect on the norm in (6). The vectors in (35) are localized in the actual chart and belong to the physical charge graph.

## Retained parity

The constant fast fermion parity $\Gamma_f$ commutes with $s$, $P$, and all slow cutoffs, while it anticommutes with $E$. Write

$$
R=R_0+R_1,
\qquad R_0=\mathcal B_2+\mathcal C_3,
\qquad R_1=R_\partial.
\tag{36}
$$

The first is fast-even and the second fast-odd. Correspondingly,

$$
C_0=T+QR_0P,\qquad C_1=QR_1P,
\qquad r_0=(C_0+C_1)Pu,
\tag{37}
$$

with retained rows $G_0=T^*+PR_0Q$ and $G_1=PR_1Q$.

These parity rules survive the moving oscillator. They do not make $B^{-1}$ fast-odd. Set $S=QsQ$, $B'=\Gamma_fB\Gamma_f=-E+S$, and define its even and odd inverse parts

$$
J_+=\tfrac12(B^{-1}+B'^{-1}),
\qquad J_-=\tfrac12(B^{-1}-B'^{-1}).
\tag{38}
$$

The inverse graph gives the exact bounded factorizations

$$
\boxed{
J_+=B^{-1}SB'^{-1},\qquad
J_-=-B^{-1}EB'^{-1}.
}
\tag{39}
$$

In a constant anticommuting model these reduce to $s(E^2+s^2)^{-1}$ and $E(E^2+s^2)^{-1}$. Formula (39) is the actual moving statement and retains the full slow selected square on intermediate non-singlets.

The first retained correction in (5) is the sum of the four allowed terms

$$
\begin{aligned}
G\chi_1B^{-1}(C_0+C_1)Pu
={}&G_0\chi_1J_+C_0Pu+G_1\chi_1J_+C_1Pu\\
 &+G_0\chi_1J_-C_1Pu+G_1\chi_1J_-C_0Pu.
\end{aligned}
\tag{40}
$$

Thus the exact rule $T^*E^{-1}T=0$ removes only a frozen-fast even–even contraction. The same-parity part in (40) instead contains $S$ through (39), and the mixed source terms remain. The second retained correction also has allowed terms already when both inverse factors are fast-odd, for example $G_0\chi_2J_-QR_0\chi_1J_-C_0Pu$. Fast parity alone does not eliminate that term.

The direct estimates for the two corrections in (5) are respectively

$$
C\delta\|r_0\|_{X_1},\qquad
C\delta^2\|r_0\|_{X_2}.
\tag{41}
$$

For a connection-size source these are $O(N^{-1/12})$ and $O(N^{-1/3})$. Their cancellation with the complete $Au$, including the moving compression, is the precise remaining problem. Positivity of the full charge square or the normal gap does not bound this retained expression by itself.

The established advance is that later normal and retained corrections, as well as slow and fast localization, are now below the target scale. A bound $\|S_2u\|=O(N^{-1/2})$ would complete this particular physical lift, subject to the separate availability of suitable compact child data. No such bound, no common-sixteen compatibility statement, and no exact positive spectral atom is inferred here.
