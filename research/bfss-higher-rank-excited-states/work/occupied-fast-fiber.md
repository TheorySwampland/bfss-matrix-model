# Occupied fast fiber

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This is an exact representation calculation for the scalar-center SU(3) $2+1$ oscillator. It uses the neutral scalar-center square from the authorized [fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). No numerical scan is used. The calculation is not an assertion that the actual full superspin projector commutes with fast occupation.

## One-particle module

Fix the relative center direction, with positive center-difference frequency $\rho$. Its spatial stabilizer is $\operatorname{Spin}(8)$. Write its vector and two chiral spinor modules as $8_v,8_s,8_c$. Let $2$ denote the color SU(2) doublet, and normalize the off-block U(1) charge to $\pm1$. Rescaling this U(1) generator to its literal SU(3) embedding does not change neutrality.

The complexified bosonic creation space is

$$
\mathcal B_+=(8_v\otimes2)_{+1},\qquad
\mathcal B_-=(8_v\otimes2)_{-1}.
\tag{1}
$$

There are sixteen modes of each charge, corresponding to eight transverse directions and two complex off-block colors. The fast real fermion space has dimension $64$. In a color-complex polarization it gives $32$ complex fermion modes. The mass matrix splits the Spin(9) spinor $16$ into $8_s\oplus8_c$, and the supersymmetric ground fills one chirality for each of the two colors. Relative to this filled ground, particle and hole creators can be labeled

$$
\mathcal F_+=(8_c\otimes2)_{+1},\qquad
\mathcal F_-=(8_s\otimes2)_{-1}.
\tag{2}
$$

Interchanging the direction or the particle convention swaps $s,c$ and the charge signs; the conclusions below are unchanged.

The filled ground is a Spin(8) and color SU(2) singlet. Its filled determinant has no character under either connected semisimple group. Its normal-ordered U(1) charge is zero: sixteen filled modes cancel the empty polarization's charge. Its fermion parity is even. The bosonic zero-point energy $16\rho$ and fermionic ground energy $-16\rho$ cancel.

Each bosonic, particle, or hole excitation costs $\rho$. Thus, on the neutral fast space,

$$
H_f=\rho\mathcal N,\qquad
\mathcal N=N_{b,+}+N_{b,-}+N_{f,+}+N_{f,-}.
$$

Neutrality says $N_{b,+}+N_{f,+}=N_{b,-}+N_{f,-}$. Consequently only even total levels occur:

$$
\boxed{\mathcal H_{f,2m+1}=0,\qquad \mathcal H_{f,0}=\mathbb C\chi_0,\qquad
\min(\sigma(H_f)\setminus\{0\})=2\rho.}
\tag{3}
$$

The gap $2\rho$ is attained already by one positive-charge and one negative-charge boson. In particular, the source's lower gap bound $\rho$ need not be sharp after the full residual U(1) restriction.

## Exact level formula

Suppress U(1) subscripts once the two charges have been balanced. Set $B=8_v\otimes2$, $F_+=8_c\otimes2$, and $F_-=8_s\otimes2$. Then

$$
\boxed{
\mathcal H_{f,2m}
=\bigoplus_{p,r=0}^{\min(m,16)}
\operatorname{Sym}^{m-p}B\otimes\Lambda^pF_+
\otimes\operatorname{Sym}^{m-r}B\otimes\Lambda^rF_-.
}
\tag{4}
$$

The summand has fermion parity $p+r\pmod2$. Formula (4) is an equality of Spin(8)$\times$SU(2) modules, with no unmentioned singlet projection on the SU(2) factor. The internal coefficient must couple to its color dual to impose residual block equivariance.

An equivalent coefficient character is useful at any level. Let $q$ count occupation, $z$ count U(1) charge, let $a^{\pm1}$ be the doublet weights, and write $x^w$ for a Spin(8) weight monomial. Define

$$
\begin{aligned}
Z(q,z;x,a)
={}&\prod_{\epsilon=\pm1}\prod_{w\in\mathrm{wt}(8_v)}\prod_{\sigma=\pm1}
\frac1{1-qz^\epsilon a^\sigma x^w}\\
&\times\prod_{w\in\mathrm{wt}(8_c)}\prod_{\sigma=\pm1}(1+qza^\sigma x^w)
\prod_{w\in\mathrm{wt}(8_s)}\prod_{\sigma=\pm1}(1+qz^{-1}a^\sigma x^w).
\end{aligned}
$$

Then

$$
\boxed{\operatorname{ch}\mathcal H_{f,n}=[q^nz^0]Z.}
\tag{5}
$$

Replacing the plus sign in each fermionic numerator by a minus sign gives the parity supercharacter.

## First occupied level

At $n=2$, one excitation has each charge, so

$$
\mathcal H_{f,2}
\cong[(8_v\oplus8_c)\otimes(8_v\oplus8_s)]\otimes(1\oplus3).
$$

The Spin(8) tensor products are

$$
\begin{aligned}
8_v\otimes8_v&=1\oplus28\oplus35_v,\\
8_c\otimes8_s&=8_v\oplus56_v,\\
8_v\otimes8_s&=8_c\oplus56_c,\\
8_c\otimes8_v&=8_s\oplus56_s.
\end{aligned}
$$

Thus the even part is $1\oplus28\oplus35_v\oplus8_v\oplus56_v$, and the odd part is $8_s\oplus56_s\oplus8_c\oplus56_c$, each tensored with the color module $1\oplus3$.

Let $\mathscr S=44\oplus84\oplus128$ be the usual $256$-dimensional Clifford module under Spin(9), with $44\oplus84$ even and $128$ odd. Its restriction has exactly the displayed Spin(8) decomposition. Therefore

$$
\boxed{\mathcal H_{f,2}\cong\mathscr S|_{\operatorname{Spin}(8)}\otimes(1\oplus3).}
\tag{6}
$$

The dimension is $1024$, with $512$ even and $512$ odd states. The first occupied level already contains both color singlet and color triplet channels.

## Weight and color bound

For any weight $\beta$ at total level $n=n_b+n_f$,

$$
\boxed{|\beta_i|\le n_b+\frac12n_f\le n\qquad(i=1,2,3,4).}
\tag{7}
$$

This follows directly from the vector weights $\pm e_i$ and spinor weights $(\pm\tfrac12,\pm\tfrac12,\pm\tfrac12,\pm\tfrac12)$. The bound $n$ is sharp at every allowed positive level: use only bosons of Spin(8) weight $e_1$, with $n/2$ of each U(1) charge.

Each creation operator is a color doublet. Hence a level-$n$ color spin satisfies

$$
\boxed{j\le n/2,\qquad j\in\mathbb Z.}
\tag{8}
$$

Integrality follows because $n$ is even and a tensor product of an even number of doublets has trivial SU(2) central character. The upper spin is attained by the pure bosonic state above. The same bounds hold for every retained level up to a cutoff, with its corresponding maximum $n$.

One sharper support function will be useful for a rectangular target. At level $n=2m$,

$$
\boxed{\max_{\beta\in\mathrm{wt}(\mathcal H_{f,n})}(\beta_1+\beta_2+\beta_3)
=n+\min(m,2).}
\tag{9}
$$

A vector excitation contributes at most $1$ to this sum. Each charge has exactly two fermion modes with contribution $3/2$: the single spinor weight whose first three coordinates are positive, times the two colors. Every other fermion mode contributes at most $1/2$ and is less favorable than an available boson. For the $m$ excitations of one charge the optimum is therefore $m+\tfrac12\min(m,2)$. Adding the two charges proves (9), including its attainability.

## Positive-level Clifford factor

The scalar-center charge square is independent of the unit spinor on the exactly U(1)-neutral space. Polarizing that identity gives

$$
\{E_\alpha,E_\beta\}=2\delta_{\alpha\beta}H_f.
$$

Each $E_\alpha$ commutes with $H_f$ and hence preserves occupation. At $n>0$, the normalized $E_\alpha/\sqrt{\rho n}$ generate the full complex Clifford algebra with sixteen generators. Spin(8) rotates those generators as $8_s\oplus8_c$, while color SU(2) commutes with them. It follows that there is an honest graded multiplicity module $W_n$ such that

$$
\boxed{\mathcal H_{f,n}\cong\mathscr S|_{\operatorname{Spin}(8)}\otimes W_n\qquad(n>0).}
\tag{10}
$$

The Clifford factor is color trivial. Spin(8) has no continuous character ambiguity, and its simply connected action fixes the implementing Clifford module. Equation (6) gives

$$
W_2=1_{\operatorname{Spin}(8)}\otimes(1\oplus3)_{\rm color}.
$$

If $\gamma$ is a Spin(8) highest weight in $W_n$, then

$$
\boxed{\gamma_1\le n-2.}
\tag{11}
$$

Indeed $\mathscr S|_{\operatorname{Spin}(8)}$ contains $35_v$ of highest weight $2e_1$, so the Cartan product of highest weight $\gamma+2e_1$ occurs in (10). Equation (7) bounds its first coordinate by $n$. Conversely the pure bosonic module of highest weight $ne_1$ occurs in $\mathcal H_{f,n}$, so some $W_n$ highest weight must have first coordinate $n-2$. At that maximal first coordinate the other coordinates vanish: every weight of $\mathcal H_{f,n}$ with first coordinate $n$ consists entirely of bosons of weight $e_1$.

In particular, the maximum absolute weight coordinate of $W_n$ is exactly $n-2$. This is a finite-level representation statement; it does not assert that $W_n$ is the restriction of one Spin(9) representation.

The relative-center fermion module is another copy of $\mathscr S|_{\operatorname{Spin}(8)}$. Consequently the exact finite-dimensional identity

$$
\boxed{W_n\otimes F_{\rm center}\cong\mathcal H_{f,n}}
\tag{12}
$$

holds as a Spin(8)$\times$SU(2) module for every positive neutral level.

## Model rectangular label

Consider a decoupled model whose active Clifford factor is chosen as the positive fast factor. Removing it leaves the internal ordinary representation, the center fermions, and $W_n$. Equation (12) identifies the resulting angular module with

$$
\operatorname{Ind}_{\operatorname{Spin}(8)}^{\operatorname{Spin}(9)}
\left(V_\mu|_{\operatorname{Spin}(8)}\otimes\mathcal H_{f,n}\right),
\tag{13}
$$

with the appropriate additional color-singlet coupling. The following necessary conditions apply whenever this model contains superspin $\kappa=(k,k,k,k)$.

Its Spin(8) restriction consists of types

$$
\nu=(k,k,k,s),\qquad |s|\le k,
$$

on the matching weight lattice. An internal restricted type $\eta\subset V_\mu|_{\operatorname{Spin}(8)}$ satisfies $\eta_i\le\mu_i$ for $i=1,2,3$.

The modules $8_v,8_s,8_c$ are minuscule for $D_4$. Tensoring a dominant highest weight by one of them adds one of its weights, keeping only dominant sums. This rule can be seen directly from the Weyl numerator: every simple-coroot coordinate of $\eta+\rho+w$ is nonnegative; a zero coordinate makes its alternant vanish, and every remaining term is already dominant. There is therefore no additional Weyl-vector shift. Applying this rule successively in the tensor space containing each summand of (4) gives

$$
\nu_i\le\eta_i+n_b+\frac12n_f\le\eta_i+n.
$$

Hence the exact model bounds include

$$
\boxed{\mu_i\ge k-n\qquad(i=1,2,3).}
\tag{14}
$$

The coefficient $1$ is unavoidable as a uniform third-coordinate tensor bound, since the pure bosonic level contains highest weight $(n,0,0,0)$ and its Weyl-extremal weight $ne_3$.

There are stronger first- and second-coordinate consequences. Each minuscule step contributes at most $1$ to coordinates two plus three. Therefore

$$
2k=\nu_2+\nu_3\le\eta_2+\eta_3+n\le2\mu_2+n.
$$

For the first three coordinates, the linear functional $e_1+e_2+e_3$ is dominant. The highest weight in a tensor product cannot exceed the sum of the two factors' maxima for this functional. Equation (9) consequently gives

$$
3k\le\eta_1+\eta_2+\eta_3+n+\min(n/2,2)
\le3\mu_1+n+\min(n/2,2).
$$

Thus

$$
\boxed{
\mu_1\ge k-\frac{n+\min(n/2,2)}3,
\qquad
\mu_2\ge k-\frac n2,
\qquad
\mu_3\ge k-n.
}
\tag{15}
$$

The inequalities are interpreted on the actual integral or half-integral weight lattice. At $n=2$ they read $(\mu_1,\mu_2,\mu_3)\ge(k-1,k-1,k-2)$ coordinatewise. For the vacuum, no positive-energy fast Clifford factor exists; the established vacuum channel instead has its usual direct model bound $\mu_i\ge k$.

Equations (12)–(15) distinguish two issues. The finite-dimensional factorization and the stated model tensor bounds are exact. Applying the no-shift bound to the actual full BFSS superspin after an occupation cutoff additionally requires a suitable intertwining or recoupling result: the actual normalized full charges, and hence their superspin projector, need not commute with scalar fast occupation. The algebra here does not supply that operator estimate, an occupied-channel energy comparison, or a threshold-relative exterior barrier.
