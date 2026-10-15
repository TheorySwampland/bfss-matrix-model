# Stationary full contact higher-pair coefficient

Date: 2026-10-16. Batch: 045. Status: a nonzero contraction of the complete central stationary contact symbol, including its previously unselected Cartan-zero and Cartan-one components, through the actual planar internal transport and the complete selected higher-pair tensor. The new finite contractions were executed with integer arithmetic. This note establishes the local coefficient; the complete stationary Cauchy-family comparison is treated separately. The unit [ENTRY](../ENTRY.md) was read in full. No unchanged certificate was rerun.

## Result

Use the physical source \(\Lambda=(6,6,6,0)\), \(C=-1\), the unit highest column \(C_0\), and the full Cartan module of [the contact angular symbol](stationary-contact-clifford-angular-symbol.md). Let \(a>0\) be the initial equal short spacing, \(w=\dot z(0)>0\) the physical middle-bend speed, and

$$
\kappa=\frac{w^2}{a},\qquad
c_0=3^{-1/6}\Gamma(1/3),\qquad \lambda=\frac4{a^3}.
\tag{1}
$$

The radial speed used in that note is \(\nu=w/\sqrt\chi\), with \(\chi=3/2\). Let \(\mathcal K_D\) be the complete coefficient of \(h^{4/3}\) in the central stationary contact output in occupation \(D=(2,2,0)\). Thus the cubic moment \(c_0\kappa^{-1/3}\) is included in \(\mathcal K_D\).

Let \(U_w\) be the exact full-Clifford internal transport on the actual symmetric \(D\) ray to its equilateral event, with root length \(s_*=2a+O(w^{-2})\). Let \(M\) be the sum of the two canonical quartic-transfer products defined in [the stationary higher-pair tensor](stationary-higher-pair-transfer.md). Use the unit target

$$
p_{\mathrm{col}}=p_d\otimes c_{\mathrm{col}},
\qquad
p_d=\frac{p_A-p_B}{\sqrt2},\qquad
c_{\mathrm{col}}=
\frac{c_{\mathrm{col},+}+c_{\mathrm{col},-}}{\sqrt2}.
\tag{2}
$$

All definitions and physical negative-root Pin phases agree with that earlier note. Then, for \(a\) in a fixed positive compact interval,

$$
\boxed{
\left\langle p_{\mathrm{col}},
M(s_*)U_w\mathcal K_DC_0\right\rangle
=
\frac{c_0\kappa^{-1/3}}{a^{3/2}w\,s_*^4}
\left(40\sqrt6-48+O(w^{-2})\right).
}
\tag{3}
$$

In particular the complete coefficient is nonzero at sufficiently large fixed speed. The earlier selected Cartan-type-three coefficient alone gave \(48\) in the bracket. It was insufficient to prove (3): the other internal contact components contribute at exactly the same inverse-speed power.

Equation (3) uses a unit ordinary multiplicity column. The normalized Hilbert–Schmidt angular lift of the \(714\)-dimensional source \(H=\operatorname{Spin}(7)\) type contributes its prescribed factor \(714^{-1/2}\) to each column. Summing the \(714\) orthogonal columns restores the corresponding invariant norm. The target and its Weyl image stay in the same physical ordinary type and conjugation sector.

## Cartan-zero source

First set \(a=1\); the final section restores homogeneity. Write

$$
S_\pm z=u\otimes z+z\otimes u,\qquad
F_\pm z=-\tfrac12\gamma^{u,z},\qquad
K_\pm=S_\pm+F_\pm,\qquad K_\pm^*K_\pm=4I .
$$

The complete raw splitting of [the cubic contact calculation](long-pair-dark-contact-coefficient.md), on this transverse bosonic source, is

$$
V_\pm(z_b)z
=z_b\left[
\frac{1+r^{-1}}2S_\pm z+r^{-1}F_\pm z
\right],\qquad r=(1+z_b^2)^{1/2}.
\tag{4}
$$

Here \(z_b\) is the real bend coordinate; \(z\) remains the complex null polarization. Define the unit fast vector, with the unchanged Cartan highest coefficient understood,

$$
D_0=
\frac{K_+z\otimes S_-z-S_+z\otimes K_-z}{\sqrt8}
=
\frac{F_+z\otimes S_-z-S_+z\otimes F_-z}{\sqrt8}.
\tag{5}
$$

The two terms in the last expression are orthogonal and each numerator term has squared norm four. Thus \(\|D_0\|=1\). Applying the raw \(T\)-to-\(D\) vertex to the normalized dark source gives

$$
C_{DT}(z_b)JC_0=\frac{z_b^3}{4}D_0+O(z_b^5).
\tag{6}
$$

The outgoing gap is \(2(r-1)=z_b^2+O(z_b^4)\). The raw divided derivative is consequently \(wD_0/4\).

The complete Cartan-free, momentum-linear splitting coefficient from [the canonical second-order vertex](second-order-crossing-vertex.md) is

$$
Q_{\mathrm{mom}}z=iw\left(\tfrac34S+\tfrac12F\right)z.
$$

Its \(D\) action is \(B_{DT,\mathrm{mom}}JC_0=iwD_0/4\). The endpoint-renormalized contact combination is \(F'(0)-iB(0)J\), so these terms add:

$$
\boxed{\mathcal R_{D,0}C_0=\frac w2D_0.}
\tag{7}
$$

This has the opposite gap sign from the previously canceled long-pair output. Each opposite-charge short-root pair in \(D_0\) has odd fermion parity. A Cartan-independent quartic pair transfer into an all-bosonic target preserves that pair parity, so \(MD_0=0\), at every regular shape where this selected tensor is defined. Two internal Yukawa insertions can change this conclusion.

## Cartan-one source

At the contact, the complete Cartan-one component of the divided coefficient is

$$
\boxed{
N_1=-iB_{DT,\mathrm{const}}JC_0
-\frac{i}{2w}L_{D,u}G_{1,T}JC_0 .
}
\tag{8}
$$

Here \(G_{1,T}=\dot G_T(0)\), and \(L_{D,u}\) is the geometric splitting derivative with the speed removed. Equation (8) follows from the complete cubic transported jet

$$
q'''(0)J=C_3J+6Y_DL\,Y_TJ-3L\,Y_T^2J-3iLG_{1,T}J,
\qquad L=wL_{D,u},
\tag{9}
$$

divided by \(6\kappa\). The term quadratic in the event Yukawa generator belongs to the Cartan-two component already computed in the contact angular note.

For the constant canonical vertex, the complete bosonic-source splitting tensor is [equation (37) of the next-coefficient calculation](next-dark-passage-coefficient.md#cartan-linear-tensor). Its collective-Cartan part is

$$
(Q_{+,BF}z)_i=\frac1{\sqrt2}A_i(z)E_s,\qquad
(Q_{+,FB}z)_j=-\frac1{\sqrt2}A_j(z)E_s,
\qquad
A_i(z)=\frac34z_iI+\frac14\gamma^{z,i}.
\tag{10}
$$

The relative-Cartan terms in that full tensor are retained in \(N_1\); they cannot reach the target (2) after a single Yukawa action. The reversed orientation has the same displayed tensor sign with the same global Cartan differences, on the opposite chirality. This is the synchronized physical symmetry used in [the symmetric next-passage calculation](symmetric-next-passage.md), not a replacement of the root Cartan difference alone.

The tensor lifts with the actual short-root spectators in \(JC_0\). Indeed, at the contact the off-energy homological inverse divides each normally ordered monomial by its harmonic energy shift. For a three-root Yukawa vertex and a Cartan-root vertex the highest fast-degree-five, Cartan-degree-one part of their even commutator cancels. The retained term has fast degree at most three and one Cartan generator. Its coefficient is therefore the same cubic-fast tensor with arbitrary spectators; occupied fermion modes are accounted for by the same normally ordered CAR action. The first Weyl correction of the off-energy normal form has zero retained block. The direct orbital-spin coefficient has this same fast degree. Hence

$$
B_{DT,\mathrm{const}}JC_0=
\frac{K_+z\otimes Q_-z-Q_+z\otimes K_-z}{\sqrt8},
\tag{11}
$$

with the graded Cartan action and full \(K_\pm\), including their fermionic components.

For the second term of (8), write \(B=B_++B_-\), separating the positive- and negative-orientation fast edges of the planar bend generator. Let \(K_{\mathrm{base}}=P(v_+)P(v_-)\) in the unified exterior convention. The physical negative-root phase gives \(K_+z\otimes K_-z=-4K_{\mathrm{base}}\), and \(G_{1,\pm}=wB_\pm/2\). Thus

$$
N_{1,G_1}=\frac{i}{2\sqrt2}(B_+-B_-)K_{\mathrm{base}}.
\tag{12}
$$

This form fixes the sign of the internal-derivative contribution independently of its later contraction.

## New finite contraction

At \(s=1\), the complete selected bosonic row from the earlier transfer calculation simplifies to

$$
p_d^*M=8\left[
(a_{12}-b_{12})q_{23}+q_{12}(a_{23}-b_{23})
\right]^*.
\tag{13}
$$

The fermionic columns cancel in this difference of the two target rows. The remaining row is complete, not a bosonic input truncation.

The new focused certificate [stationary_full_contact_higher_pair_coefficient.py](stationary_full_contact_higher_pair_coefficient.py) imports only definitions from the two preceding algebra files. Its [captured output](stationary_full_contact_higher_pair_coefficient_output.txt) records the following exact moments:

$$
\begin{aligned}
\langle p_{\mathrm{col}},MA^2D_0\rangle
&=\langle p_{\mathrm{col}},MB^2D_0\rangle=16,\\
\langle p_{\mathrm{col}},MAB D_0\rangle
&=\langle p_{\mathrm{col}},MBA D_0\rangle=0,\\
\langle p_{\mathrm{col}},MA N_{1,G_1}\rangle&=0,\qquad
\langle p_{\mathrm{col}},MB N_{1,G_1}\rangle=-8i.
\end{aligned}
\tag{14}
$$

For transparency, if \(\operatorname{pair}_j\) denotes the unnormalized symplectic two-form and \(\operatorname{cross}_{ij}=\operatorname{pair}(e_i+e_j)-\operatorname{pair}_i-\operatorname{pair}_j\), the first new source is

$$
\begin{aligned}
W={}&\operatorname{cross}_{01}
(\operatorname{pair}_2+\operatorname{pair}_3)
-(\operatorname{pair}_0+\operatorname{pair}_1)
\operatorname{cross}_{23},\\
D_0&=W/(4\sqrt2),\qquad \|W\|^2=32 .
\end{aligned}
$$

The physical row (13), including \(c_{\mathrm{col}}\), is \(-2\sqrt2\) times
\((\sum_{j=0}^3\operatorname{pair}_j)
(\operatorname{pair}_4-\operatorname{pair}_6)\).
The signs use the same physical Pin map for both the negative fast and negative Cartan vector factors.

The canonical \(Q\) contribution can be evaluated in only three \(16\)-dimensional half-modules. In each orientation,

$$
\left\langle z\otimes z\otimes u,\,
B_{\pm,\mathrm{col}}Q_{\pm,\mathrm{col}}(z)
\,z\right\rangle=4.
\tag{15}
$$

The \(B\) factor is \(i(q_1-q_2)E/(2\sqrt2)\). Its Cartan action carries both preceding fast parities, and \(q_2\) carries the first fast parity. Both are included. Choosing \(z=(e_1+ie_2)/\sqrt2\), the contraction has Gaussian-integer numerator \(256\) and denominator \(64\), on each chirality. All arithmetic before that division is exact.

In (13), write the fast row as
\(8[Z_+\otimes S_- -S_+\otimes Z_-]^*\), with \(Z_\pm=z\otimes z\).
Since \(\langle S_\pm,K_\pm z\rangle=2\) and
\(\langle Z_\pm,K_\pm z\rangle=0\), (11) and the normalized Cartan sum in (2) give

$$
\boxed{
\langle p_{\mathrm{col}},MB B_{DT,\mathrm{const}}JC_0\rangle
=-4(4+4)=-32.
}
\tag{16}
$$

The corresponding \(A\) moment is zero: its fast and Cartan chirality connections cannot simultaneously remove the one fast fermion and the one Cartan spinor into (2). Hence

$$
\langle p_{\mathrm{col}},MBN_1\rangle=24i,
\qquad
\langle p_{\mathrm{col}},MAN_1\rangle=0.
\tag{17}
$$

## Actual transport and sum

At \(a=1\), the leading large-speed actual planar transport satisfies

$$
\int_0^{t_*}Y_D(t)\,dt
=\frac1w\left[\sqrt2 A+(\sqrt6-2)B\right]+O(w^{-3}).
\tag{18}
$$

The order \(w^{-2}\) changes of the actual scalar trajectory are included in the error, as in [the planar transport calculation](planar-double-pair-transport.md). Because the mixed moments in (14) vanish, the time ordering in the second action does not create a commutator term in this selected contraction. Equations (7), (14) and (18) give

$$
\langle p_{\mathrm{col}},MU_w(wD_0/2)\rangle
=\frac{-8(6-2\sqrt6)}w+O(w^{-3}).
\tag{19}
$$

Equations (17)--(18) give the Cartan-one contribution

$$
\langle p_{\mathrm{col}},MU_wN_1\rangle
=\frac{24(\sqrt6-2)}w+O(w^{-3}).
\tag{20}
$$

The complete Cartan-type-three contact source is the previously established
\((\chi/w)\mathcal R_C\), including both the quadratic value and angular derivative. Its contribution is

$$
\langle p_{\mathrm{col}},MU_w(\chi\mathcal R_C/w)\rangle
=\frac{48}w+O(w^{-3}).
\tag{21}
$$

Adding (19)--(21) gives

$$
48-8(6-2\sqrt6)+24(\sqrt6-2)=40\sqrt6-48>0.
\tag{22}
$$

No Cartan component of the complete central contact symbol has been suppressed in this leading inverse-speed sum. The canonical \(T\)-to-\(D\) second-order vertex has Cartan degree at most one by the odd total fast-occupation change. The cubic internally transported first-order jet has at most two Cartan generators. Its Cartan-two part is precisely the coefficient used in (21). Its Cartan-zero momentum part is (7), and its Cartan-one part is (8). The remaining angular derivatives on the fast and ordinary factors have unchanged Cartan highest coefficient and coefficient \(O(w^{-1})\). They need two further Yukawa insertions to reach (2), hence contribute only \(O(w^{-3})\). The right ordinary derivative has zero compression on the source \(H\)-type column; its other ordinary components are orthogonal to the detector column used here.

More generally, unchanged Cartan vector parity requires an even number of Yukawa insertions on a Cartan-zero or Cartan-two input and an odd number on a Cartan-one input. The next possible terms after those counted in (19)--(21) therefore have two additional insertions. The selected instantaneous quartic row preserves the Cartan coefficient. These facts, together with the \(O(w^{-2})\) trajectory correction, give the \(O(w^{-3})\) selected scalar error before the common Airy factor.

## Homogeneity and separated event

The Cartan-zero contact coefficient scales as \(w a^{-5/2}\), the Cartan-one coefficient as \(a^{-2}\), and the Cartan-two/angular coefficient as \(a^{-3/2}/w\). One internal transport insertion scales as \(\sqrt a/w\). Every contribution retained in (19)--(21) consequently has the common scale \(a^{-3/2}/w\). Restoring the pair-transfer factor \(s_*^{-4}\) and the cubic moment proves (3).

For the actual fixed nonzero lobes of the odd \(C\)-profile, use [the force-separated history](stationary-separated-higher-pair-geometry.md). There is one chronologically allowed pair-transfer product on each lobe. With its actual intermediate internal transport and scalar action, its one-sided central limit is \(\tfrac12M(s_*)U_w\). The complete contact coefficient is smooth in the transverse initial data. Hence, after choosing a sufficiently large fixed energy, a sufficiently small fixed lobe support preserves the nonzero contraction (3), divided by two in this one-product limit. The principal two-simple-switch factor is \(2\pi i/\sqrt{|\alpha_1\alpha_2|}\), together with its nonzero scalar half-density and unit-modulus phase.

The associated composed local coefficient has order \(h^{13/3}\). Establishing that order for the original complete stationary Cauchy family additionally requires the backward detector, its remainder estimate, and exclusion of other canonical relations. Those analytic steps are not replaced by the finite coefficient calculation. The [competing-history geometry](stationary-competing-history-geometry.md) and [complete backward detector](stationary-full-backward-detector.md) provide the corresponding separate reductions.
