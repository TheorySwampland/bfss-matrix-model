# Occupied channel label

Date: 2026-10-12. Status: exact fast representation calculation and exact model branching statement, not independently reviewed. The unit entry and batch-008 status were reread for batch 009. This note distinguishes the occupied reference superspin from the actual normalized-charge superspin, because occupation projection does not automatically intertwine them. It establishes no threshold-relative energy estimate for a color-charged internal Hamiltonian.

## Result

Let $N=N_b+N_f$ count all scalar-center fast excitations, with fermions counted relative to the filled supersymmetric ground. Write $\omega>0$ for the center-gap oscillator frequency, so $H_f=\omega N$ on the residual-U(1)-neutral space. The exact level $N=n$ has the following properties.

* Only even $n$ occur. The zero level is one Spin(8) and color-SU(2) scalar, and the first positive energy is $2\omega$.
* Every internal color representation paired with this level has an integer spin $j\le n/2$. At $n=0$ it is exactly the physical color singlet.
* At $n=2$, the neutral fast module is $(F_{16}|_{\operatorname{Spin}(8)})\otimes(\mathbf1\oplus\mathbf3)$, where $F_{16}=44\oplus84\oplus128$ is the irreducible 256-dimensional Clifford module with its Spin(9) rotation action.
* For the occupied reference superspin defined by consuming the positive fast Clifford factor, the internal ordinary Spin(9) label in a four-row rectangle $\kappa=(k,k,k,k)$ obeys

\[
 \boxed{
 \mu_3\ge k-n,\qquad
 \mu_2\ge k-\frac n2,\qquad
 \mu_1\ge k-\frac{n+\min(n/2,2)}3.}
 \tag{1}
\]

In particular $\mu_i\ge k-n$ for $i=1,2,3$, with no constant shift. The individual losses at $n=2$ cannot be improved uniformly. These are exact statements about the specified reference model. For a raw occupation projection of an actual full superspin vector, the unconditional representation estimate established here is instead

\[
 \mu_i\ge k-n-4\quad(i=1,2,3).
 \tag{2}
\]

On occupied levels $n\ge2$, this implies $\mu_i\ge k-3n$ without an additive constant. Applying the sharper reference estimate (1) to the actual full operator requires an additional charge-intertwining estimate. At zero occupation the established exact vacuum channel has its usual superspin recoupling and threshold; a raw vacuum projection is not silently identified with that exact target projection.

## Neutral Fock module

Fix a center direction and let $K=\operatorname{Spin}(8)$ be its stabilizer. Normalize the central color charge so each off-block creation operator has charge $+1$ or $-1$. The bosonic one-particle spaces and the fermionic particle/hole spaces are

\[
 B_+=(8_v\otimes\mathbf2)_{+1},\qquad
 B_-=(8_v\otimes\mathbf2)_{-1},
\]

\[
 F_+=(8_c\otimes\mathbf2)_{+1},\qquad
 F_-=(8_s\otimes\mathbf2)_{-1}.
 \tag{3}
\]

The names $s,c$ can be interchanged by the gamma-matrix chirality convention. Each displayed space has complex dimension 16. The fermionic spaces are excitations above the filled/empty polarization that cancels the bosonic zero-point energy. The ground is neutral and has no nontrivial Spin(8) or SU(2) character. The [principal square identity](principal-slow-fast-square.md#residual-neutrality) fixes the energy normalization and the inclusion of all 32 fermionic modes in $N$.

Every quantum contributes central charge $\pm1$, while internal block variables and the center fermions are central-charge neutral. Exact residual neutrality therefore forces equal positive and negative excitation counts. In particular $n=2m$ is even. After suppressing the balanced charge subscripts, the complete neutral level is

\[
 \begin{split}
 \mathscr F_{2m}
 =\bigoplus_{p,q=0}^{\min(m,16)}
 &\operatorname{Sym}^{m-p}(8_v\otimes\mathbf2)
 \otimes\Lambda^p(8_c\otimes\mathbf2)\\
 &\otimes\operatorname{Sym}^{m-q}(8_v\otimes\mathbf2)
 \otimes\Lambda^q(8_s\otimes\mathbf2),
 \qquad \mathscr F_{2m+1}=0.
 \end{split}
 \tag{4}
\]

This is an exact finite representation formula, not merely a dimension bound. It gives every multiplicity by symmetric and exterior power operations. It also embeds each level into the $n$th tensor power of the fixed direct sum of the four modules in (3), followed by central-charge-zero selection. A term with $p+q$ fermions has Spin-cover central character $(-1)^{p+q}$, so the integral or half-integral nature of an internal label is retained automatically in the branching criterion below.

All factors are color doublets. Consequently a level has $j\le n/2$; since $n$ is even, only integer color spins occur. Residual block invariance pairs the internal total color spin with the dual fast spin, which for SU(2) is the same spin. This statement concerns total internal color, including its fermionic generator.

The first occupied level follows directly from (4):

\[
 \mathscr F_2=
 [(8_v\oplus8_c)\otimes(8_v\oplus8_s)]
 \otimes(\mathbf1\oplus\mathbf3).
 \tag{5}
\]

The even Spin(8) part of the square bracket is

\[
 \mathbf1\oplus28\oplus35_v\oplus8_v\oplus56_v,
\]

and its odd part is $8_s\oplus56_s\oplus8_c\oplus56_c$. These are exactly the restrictions of $44\oplus84$ and $128$, respectively. Thus $\dim\mathscr F_2=1024$ and (5) is $F_{16}|_K\otimes(\mathbf1\oplus\mathbf3)$.

The companion [occupied fast fiber derivation](occupied-fast-fiber.md) records the particle/hole construction and weight bounds in detail.

## Positive fast Clifford factor

On a neutral positive level the sixteen fast charges satisfy

\[
 \{E_\alpha,E_\beta\}=2\omega n\,\delta_{\alpha\beta},
\]

and preserve $n$. Their normalized Clifford generators transform as the Spin(9) spinor restricted to $K$ and commute with color SU(2). Therefore there is an exact finite module decomposition

\[
 \mathscr F_n\simeq F_{16}|_K\otimes\mathscr W_n,
 \qquad n>0,
 \tag{6}
\]

with color acting only on the multiplicity $\mathscr W_n$. In particular $\mathscr W_2=\mathbf1\oplus\mathbf3$ is a Spin(8) scalar. Every weight of $\mathscr F_n$ has coordinate magnitude at most $n$. Since $F_{16}|_K$ contains the highest weight $(2,0,0,0)$, the Cartan product with any highest weight $\gamma$ in $\mathscr W_n$ gives

\[
 \gamma_1+2\le n.
 \tag{7}
\]

Hence every weight of $\mathscr W_n$ has coordinate magnitude at most $n-2$.

The center fermion module is another copy of $F_{16}|_K$. Consuming the positive fast Clifford factor leaves the fiber $F_{16}|_K\otimes\mathscr W_n$, which by (6) is isomorphic to $\mathscr F_n$ as a $K\times\mathrm{SU}(2)$ representation. This is an exact cancellation of the center Clifford weight shift in this reference choice. No asymptotic estimate is involved in the finite module identity.

Globally over the center sphere, this construction defines a fast-reference superspin action: ordinary rotations are divided by their implementation on the normalized fast Clifford generators. The action preserves $n$ and commutes with the internal ungauged Hamiltonian. It is a reference action on the occupied bundle, not an assertion that the actual full normalized supercharges preserve that bundle.

## Exact model branching

Decompose $\mathscr F_n$ into its color-spin components as

\[
 \mathscr F_n=\bigoplus_j\mathscr F_{n,j}\otimes R_j,
\]

where $R_j$ is the color spin-$j$ module and $\mathscr F_{n,j}$ is a finite $K$ module. An internal ordinary Spin(9) type $\mu$ with total color spin $j$ contributes to the reference superspin $\kappa$ precisely when

\[
 \boxed{
 \operatorname{Hom}_K
 \left(V_\kappa|_K,
       V_\mu|_K\otimes\mathscr F_{n,j}\right)\ne0.}
 \tag{8}
\]

The internal $(\mu,j)$ type must of course occur in the internal Hilbert space. Formula (8), together with the finite symmetric/exterior formula (4), is an exact angular and color criterion at every occupation. A prescribed conjugation sign further selects its eigenspace in the induced bundle; it can only remove constituents. All bounds here therefore hold for either sign. No new closed formula for that occupied antipodal eigenspace is needed or asserted.

For the four-row rectangle, restriction to $K$ consists of

\[
 \nu=(k,k,k,t),\qquad -k\le t\le k,
 \tag{9}
\]

with the usual integral steps. A restricted internal type $\sigma$ satisfies $\sigma_i\le\mu_i$ for $i=1,2,3$. We use the standard tensor-constituent lemma: if $V_\nu$ occurs in $V_\sigma\otimes A$, then $\nu-\sigma$ is a weight of $A$. This holds for every finite-dimensional $A$, not just a minuscule module; see [Huang–Pandžić, *Dirac Operators in Representation Theory*, §1.5.5](https://www.math.utah.edu/~ptrapa/math-library/pandzic/HPbook2.pdf). Applying it to the actual symmetric/exterior summand in (4) gives

\[
 \nu-\sigma=\beta
\]

for a weight $\beta$ of one of the actual summands in (4). This retains the fermionic exclusion constraint in the support function below; embedding into an unrestricted tensor power alone would lose it. In particular

\[
 \beta_3\le n,\qquad
 \beta_2+\beta_3\le n.
 \tag{10}
\]

The first inequality uses the bounds 1 for a vector weight and $1/2$ for a spinor weight. For the second, both kinds of weights have the indicated two-coordinate sum at most 1. Equations (9)–(10), $\sigma_3\le\mu_3$, and $\sigma_2+\sigma_3\le2\mu_2$ give the third- and second-row bounds in (1).

For the first row there is a slightly sharper exact support function. Each charge sector has $m=n/2$ quanta. A boson has first-three-coordinate sum at most 1. In either chirality there is precisely one Spin(8) weight with this sum equal to $3/2$, hence only two such fermionic modes after the color doublet is included. The other fermion weights have smaller sum than the best boson. Filling at most those two favorable fermionic modes in each charge sector gives

\[
 \max_{\beta\in\operatorname{wt}\mathscr F_n}
   (\beta_1+\beta_2+\beta_3)
 =n+\min(n/2,2).
 \tag{11}
\]

It is attained by the indicated fermion modes and highest-score bosons. Since $\sigma_1+\sigma_2+\sigma_3\le3\mu_1$, (11) proves the first-row bound in (1).

At $n=2$, the losses in (1) are $1,1,2$. The $56_v$ inside the color-singlet part of $\mathscr F_2$ has highest weight $(1,1,1,0)$, so internal $\mu=(k-1,k-1,k-1,0)$ reaches the restricted rectangle by its Cartan product; the scalar determinant polynomial realizes this physical internal type. This attains the first- and second-row loss. The color-singlet pure-boson $35_v$ permits internal $\mu=(k,k,k-2,0)$ and attains the third-row loss for $k\ge2$. The latter occurrence is also obtained from the degree-two case of the [exact harmonic tensor rule](minimal-channel-orbit.md). Thus the stated small-occupation losses are not artifacts of bounding a fixed Clifford module.

## Zero level and threshold

At $n=0$ the fast fiber is a single gauge and Spin(8) scalar. Residual SU(2) invariance then makes the retained internal coefficient a physical SU(2) singlet. The appropriate active Clifford factor is the exact combined internal-plus-center slow factor, since the fast charge vanishes on this level. The established slow recoupling gives ordinary internal $V_\mu$ tensored with scalar center harmonics:

\[
 V_\kappa\subset V_\mu\otimes\mathcal H_\ell,
 \qquad (-1)^\ell=\chi.
 \tag{12}
\]

For $\kappa=(k,k,k,k)$, (12) in particular forces $\mu_i\ge k$ for $i=1,2,3$. If $e^{\rm ref}_{k,0,\chi}$ denotes the infimum of the internal physical energies over this exact zero-level channel set, then by the established channel definition

\[
 \boxed{e^{\rm ref}_{k,0,\chi}=\tau^W_{(k,k,k,k),\chi}.}
 \tag{13}
\]

For $k>2$ this is the actual exact positive-superspin essential threshold by the [exterior theorem](superspin-exterior-threshold.md). Equation (13) is an equality of model spectral infima, not a statement that the full Hamiltonian preserves its scalar-center vacuum subspace.

Counting only bosons would invalidate the physical-singlet conclusion. Already at $N_b=0$, the two-fermion particle/hole space

\[
 F_+\otimes F_-
 =(8_c\otimes8_s)\otimes(\mathbf1\oplus\mathbf3)
 =(8_v\oplus56_v)\otimes(\mathbf1\oplus\mathbf3)
 \tag{14}
\]

is residual-U(1)-neutral. Its triplet component pairs with an internally color-charged coefficient. It lies at total supersymmetric occupation $N=2$, while a boson-only number cutoff would incorrectly retain it at its apparent zero level.

## Actual projection and remaining estimate

The scalar-center $N$ is covariant under ordinary rotations, gauge transformations, and conjugation. It generally does not commute with the actual full Hamiltonian or with its normalized-charge Clifford generators. Therefore it is not established that projecting an actual superspin-$\kappa$ vector to $N=n$ gives the reference superspin in (8).

There is an independent exact ordinary-representation bound that survives this issue. An actual superspin-$\kappa$ multiplet has ordinary rotation content in $V_\kappa\otimes F_{16}$. All coordinate weights of $F_{16}$ have magnitude at most 2. The tensor-constituent lemma therefore gives $\lambda_i\ge\kappa_i-2$ for every occurring ordinary type $\lambda$, without a Weyl-vector error.

Since occupation projection commutes with ordinary rotations, an occupied projected coefficient still satisfies the ordinary branching criterion with fiber $F_{16}^{\rm center}|_K\otimes\mathscr F_n$. That fiber has coordinate weights of magnitude at most $n+2$. The same tensor-constituent lemma for $D_4$, followed by $\mu_i\ge\sigma_i$, gives

\[
 \mu_i\ge\lambda_{i+1}-(n+2)
       \ge k-n-4,\qquad i=1,2,3,
\]

which is (2). At $n\ge2$, $n+4\le3n$. At $n=0$ the raw projection only has the bound $k-4$ from this argument; recovering (12) uses the separately established vacuum charge transfer and exact slow projection.

There is a second obstruction to treating the bare occupied slow expression as a physical supersymmetric channel: on internal color spin $j>0$, a single internal charge square includes its Gauss term. The [sixteen-charge average](principal-slow-fast-square.md#slow-positivity-before-internal-gauss-law) recovers the nonnegative ungauged Hamiltonian, but does not turn its individual charges into the physical Clifford algebra. The fast-reference factorization (6) is exact despite this fact because it uses only the neutral fast charges.

These representation results reduce the desired occupied comparison to a concrete remaining question: control the internal charged energies for the admitted $(\mu,j)$ relative to the exact physical threshold, at a scale such as $Ck^{1/3}(n+1)$, and connect the chosen reference action to the actual full superspin when its sharper labels are used. The existing charged semiclassical lower bound supplies the common leading coefficient for $n=o(k)$, but it does not imply that finite-scale comparison. Neither the zero-level equality (13) nor the sharp label loss (1) fills that analytic gap.

Current status: the [threshold-relative occupation comparison](threshold-relative-occupation.md) now proves $e_{k,N}^{\rm enl}\ge\tau_{k,\chi}-18C_*k^{1/3}N$, with $C_*=9\,2^{-4/3}$, for positive even $N$ through the actual ordinary-action support bounds. The sharper full-superspin transfer and the full Schur comparison remain separate open steps.
