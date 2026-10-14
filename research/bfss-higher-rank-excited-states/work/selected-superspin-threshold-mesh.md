# Selected superspin threshold mesh

Date: 2026-10-14. Batch: 044. Status: new physical finite-band construction and exact superspin channel admission, pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The fixed-occupation SU(2) operator theorem and the established positive-energy normalized-charge transfer are used at their existing scope. This note does not independently continue an exact superspin restriction through complex distortion.

## Result

Let $F=44\oplus84\oplus128$, and let $\kappa$ be any highest weight satisfying

$$
\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_{(10,10,10,0)},F\otimes V_\kappa)\ne0.
\tag{1}
$$

For either canonical parent conjugation sign $\chi$, there is a sequence of genuine positive physical SU(2) eigenvalues $e_a$, admitted as child thresholds in the **exact parent superspin** $(\kappa,\chi)$, such that

$$
e_a=c_Na^{2/3}+O_\kappa(a^{-1/3}),
\qquad c_N=\frac32(\sqrt2N)^{2/3},
\tag{2}
$$

where $N>0$ is fixed and $a$ runs through a fixed arithmetic progression. Consequently the actually admitted threshold set satisfies

$$
\boxed{\operatorname{dist}(E,\mathcal T^W_{\kappa,\chi})
\le C_{\kappa,\chi}E^{-1/2}}
\tag{3}
$$

for every sufficiently large $E$. The finite collection in (1) permits one uniform constant and lower energy cutoff. Thus every nonzero exact superspin component that the [high-angular compact core](high-angular-compact-core.md) can select has this physical threshold mesh, including its negative conjugation sign. Identifying a particular nonzero component is unnecessary for (3).

The ordinary mesh in [the preceding batch](rectangular-signed-threshold-mesh.md) is not used to infer (3). The child labels below are selected for exact superspin admission, and the last part of this note verifies that admission by the actual normalized charges.

## Weight range

All representations of $\operatorname{Spin}(9)$ here are self-dual, so (1) is equivalent to $V_\kappa\subset V_{(10,10,10,0)}\otimes F$. The weights of $F$ move each ordered highest-weight coordinate by at most two, including the shifted Weyl reordering at a wall. Equivalently, apply the tensor weight bound already used in the compact-frame construction. Thus

$$
\kappa_3\ge8,\qquad 0\le\kappa_4\le2.
\tag{4}
$$

For the last coordinate, this also follows directly from the shifted parent coordinates $(27/2,25/2,23/2,1/2)$: the first three remain above $19/2$ after any $F$ weight shift, whereas the last absolute coordinate is at most $5/2$. Sorting therefore leaves that last coordinate last. The finite set (1) contains integral and half-integral weights. Write

$$
b=\kappa_3,\qquad c=\kappa_4.
$$

## Integral physical fiber

Suppose $\kappa$ is integral. Set

$$
\mu_a=(a,b,c,0),\qquad
s=\begin{cases}2,&b+c\text{ even},\\1,&b+c\text{ odd},\end{cases}
\qquad k=\frac{b-s-c}{2}.
\tag{5}
$$

By (4), $k$ is an integer at least two. Let $u,v$ be an isotropic highest flag in the transverse $\mathbb C^8$. In terms of the charge-$\pm1$ bosonic creators, put

$$
x_\pm=u\cdot b_\pm^\dagger,\qquad
y_\pm=v\cdot b_\pm^\dagger,
$$

$$
P_+=x_+x_-,\qquad
\Delta=x_+y_--y_+x_-,
$$

$$
P_-=x_+^2(b_-^\dagger\cdot b_-^\dagger)
-(b_+^\dagger\cdot b_+^\dagger)x_-^2.
\tag{6}
$$

These are nonzero neutral highest polynomials. Their weights, occupations and root-exchange signs are respectively

$$
\begin{array}{c|c|c|c}
&\text{Spin}(8)\text{ weight}&N&\text{exchange sign}\\
\hline
P_+&(2,0,0,0)&2&+\\
\Delta&(1,1,0,0)&2&-\\
P_-&(2,0,0,0)&4&-.
\end{array}
\tag{7}
$$

For $s=2$, choose a highest vector $v_s$ in the slow $35_v\subset44$. For $s=1$, choose one in the slow $8_v\subset44$, represented by $e_9\odot u$. Their highest weights are $(s,0,0,0)$. Their physical disconnected extensions are respectively $+$ and $-$: the normalizer half-turn reverses $e_9$ in the second expression. This keeps the full slow Clifford module; both chosen constituents have even fermion parity.

With the canonical even fast vacuum $\Omega_f$, define

$$
\Phi_0=P_+^k\Delta^c v_s\Omega_f,
\qquad
\Phi_1=P_-P_+^{k-1}\Delta^c v_s\Omega_f.
\tag{8}
$$

Both vectors are nonzero because the bosonic creator polynomial algebra has no zero divisors. Both have Spin(8) type

$$
\beta=(b,c,0,0).
$$

Their occupations and physical disconnected extensions are

$$
N_j=b+c-s+2j,\qquad
\epsilon_j=(-1)^{c+s+j}=(-1)^{b+j},\qquad j=0,1.
\tag{9}
$$

For the equality of signs, $b+c-s$ is even. The scalar minus sign on each creator under the physical color/spatial normalizer contributes $+1$, since both occupations are even. The fast vacuum phase is $+1$ in the [canonical signed construction](signed-child-threshold-mesh.md#child-normalizer-and-canonical-phase).

The physical branch of $\mu_a$ on the self-conjugate $\beta$ has extension

$$
(-1)^{|\mu_a|-|\beta|}=(-1)^a.
\tag{10}
$$

Spin(9)/Spin(8) interlacing holds for all $a\ge b$. Thus $\Phi_j$ gives actual global physical angular sections at every sufficiently large integer $a\equiv b+j\pmod2$, at the fixed occupation $N_j$. This imposes the color normalizer before applying the operator theorem.

For $a\ge\kappa_1$, the [exact scalar harmonic rule](minimal-channel-orbit.md) gives

$$
\sum_{\ell\ge0}\dim\operatorname{Hom}
(V_\kappa,V_{\mu_a}\otimes\mathcal H_\ell)t^\ell
=t^{a-\kappa_1+\kappa_2}
\left(1+t^2+\cdots+t^{2(\kappa_1-\kappa_2)}\right).
\tag{11}
$$

The two remaining gap factors vanish and the fourth-row factor equals one. Hence the exact superspin channel sign is

$$
\chi=(-1)^{a-\kappa_1+\kappa_2}.
\tag{12}
$$

Choose the unique $j\in\{0,1\}$ with

$$
\chi=(-1)^{b+j-\kappa_1+\kappa_2}.
\tag{13}
$$

Equations (8)–(13) then supply an infinite physical child progression with the required parent sign. For example, if $\kappa=(10,10,10,0)$, the positive sign uses $N=8$ and even $a$, while the negative sign uses $N=10$ and odd $a$. These occupations need not be the minimal ones; fixed admission is sufficient.

## Half-integral physical fiber

Suppose $\kappa$ is half-integral, so $c\ge1/2$. Set

$$
\mu_a=(a,b,c,\tfrac12),\qquad
s=\begin{cases}\tfrac32,&b+c\text{ even},\\
\tfrac12,&b+c\text{ odd},\end{cases}
$$

$$
q=c-\tfrac12,\qquad
k=\frac{b-s-q}{2},\qquad
N=2(k+q)=b+c-s-\tfrac12.
\tag{14}
$$

Here $b+c$ is an integer; $q,k$ are nonnegative integers and $N>0$ is even. The bounds (4) leave a strict margin in the dominance and exponent inequalities.

The slow $128$ restricts to the Spin(8) constituents $56_s\oplus56_c\oplus8_s\oplus8_c$. In particular it contains highest vectors $v_{s,\pm}$ of weights

$$
(s,\tfrac12,\tfrac12,\pm\tfrac12)
$$

for either value of $s$ in (14). The nonzero actual Fock vectors

$$
P_+^k\Delta^q v_{s,\pm}\Omega_f
\tag{15}
$$

have occupation $N$ and highest weights

$$
\beta_\pm=(b,c,\tfrac12,\pm\tfrac12).
\tag{16}
$$

These two inequivalent Spin(8) components are exchanged by the physical normalizer. As in [the established half-integral physical branch](su3-half-integral-channel-branch.md#physical-normalizer), a nonzero intertwiner on $\beta_+$ extends to $\beta_-$ by the normalizer action; the square actions agree. This gives a physical global angular section in every $\mu_a$ on the half-integral lattice with sufficiently large $a$. There is no separate first-row parity restriction for an exchanged pair.

For $a\ge\kappa_1$, the exact harmonic polynomial is

$$
t^{a-\kappa_1+\kappa_2-1/2}
\left(1+t^2+\cdots+t^{2(\kappa_1-\kappa_2)}\right)(1+t).
\tag{17}
$$

Its exponent is integral and it supplies both harmonic parities. Thus the same fixed physical child band admits both canonical parent signs.

## Actual child eigenvalue

For each chosen band above, the hypotheses of [the fixed-occupation operator quasimode theorem](su2-fixed-tail-operator-quasimode.md) hold: the tail is fixed, the finite oscillator fiber is neutral, and the physical color-normalizer identification is imposed. That theorem includes the actual density, gauge, angular, Yukawa, radial and transverse terms, and gives normalized physical operator-domain vectors with

$$
\|(H_2-c_Na^{2/3})\Psi_a\|\le C_\kappa a^{-1/3}.
\tag{18}
$$

Every child type has second row $b\ge8>2$, so it belongs to the established compact-resolvent ordinary sum. The spectral theorem therefore produces a genuine positive eigenvalue $e_a$ of the actual restriction $H_{2,\mu_a}$ satisfying (2). No invariant interacting oscillator block or identification with a ground eigenvalue is required.

For every sufficiently large $E$, select $a$ in its admitted progression nearest to $(E/c_N)^{3/2}$. The progression spacing is two in the integral case and one in the half-integral case. The mean-value theorem and (18) give

$$
|E-e_a|\le C_\kappa a^{-1/3}\le C'_{\kappa,\chi}E^{-1/2}.
\tag{19}
$$

It remains to justify that these are thresholds of the actual exact superspin sector, rather than merely ordinary tensor occurrences.

## Exact positive-energy channel admission

Fix one actual child eigenvalue $e=e_a>0$. Start with its finite-dimensional eigenspace in the selected ordinary restriction and close that space under physical rotations and all internal supercharges. The normalized Clifford algebra is finite dimensional and the charges transform covariantly under rotations, so this closure remains finite dimensional and carries the full internal Clifford action. It contains the ordinary constituent $V_{\mu_a}$ selected above even when the full eigenvalue has additional ordinary types elsewhere in the Hilbert space.

Let $a_\alpha=Q_{2,\alpha}/\sqrt e$ denote the internal normalized charges. For a relative kinetic energy $t>0$, use the graded tensor convention for the free normalized generators $b_\alpha(n)$, where $n$ is the relative momentum direction. They obey

$$
\{a_\alpha,a_\beta\}=\{b_\alpha,b_\beta\}=2\delta_{\alpha\beta},
\qquad\{a_\alpha,b_\beta\}=0.
$$

The actual leading total charges at this threshold are

$$
Q_\alpha^{\mathrm{ch}}
=\sqrt e\,a_\alpha+\sqrt t\,b_\alpha(n),
\qquad
c_\alpha^{\mathrm{ch}}=Q_\alpha^{\mathrm{ch}}/\sqrt{e+t}.
\tag{20}
$$

The orthogonal rotation of each pair $(a_\alpha,b_\alpha)$ that sends $c_\alpha^{\mathrm{ch}}$ to $b_\alpha$ is implemented by the Spin(32) exponential generated by $\frac12\sum_\alpha a_\alpha b_\alpha$. Both generator families transform as the same spatial spinor and commute with the physical parent conjugation. The rotation therefore commutes with the Hamiltonian, physical rotations and conjugation. Removing the total active Clifford factor leaves the ordinary internal module as spectator.

The free relative family differs from fixed relative fermions by $\Gamma\cdot n\in SO(16)$. Its Spin(16) lift trivializes the free superspin bundle. The antipodal transition of that lift cancels the original relative fermion parity. With the canonical fast vacuum phase and physical $C_2=I$, this gives the **unitary channel identity**

$$
\mathcal M_{2+1}^W\simeq
\mathcal H_2^{\mathrm{ordinary}}\otimes L^2(\mathbb R^9_y),
\qquad H_{\mathcal M}=H_2-\tfrac12\Delta_y,
\qquad Cf(y)=f(-y).
\tag{21}
$$

This is the positive-child recoupling proved in [the low-rank channel calculation](low-rank-superspin-channel.md#exact-recoupling-of-an-excited-cluster), including its Clifford lift. It is not the operation of dropping an arbitrary outer $44$, $84$ or $128$ from an ordinary tensor product. Equations (11) and (17) select a nonzero exact channel superspin amplitude in (21), with $C=\chi$; inverse recoupling supplies its full physical channel amplitude and finite Clifford orbit.

To transfer this amplitude to the full SU(3) operator, fix $t>0$ and $E=e+t$. Use a smooth escaping center annulus with radial phase $\exp(i\sqrt{2t}\,|y|)$ and the actual covariant outer fast vacuum. The [superspin exterior theorem, upper construction](superspin-exterior-threshold.md#upper-bound-at-the-sharp-value) gives a physical form Weyl family $\psi_R$ at $E$, and a vanishing charge defect for (20) on every vector in its finite Clifford orbit. The internal eigenvectors may first be approximated in charge norm by compact vectors; sending the outer separation to infinity sufficiently fast removes any internal moment assumption.

For clarity, the additional projection step supplied by that construction is essential. The fixed positive energy $E$ and the charge defects imply convergence of the bounded normalized full charges $c_\alpha=Q_{3,\alpha}H_3^{-1/2}$ to the matrices $c_\alpha^{\mathrm{ch}}$ on this prepared family. Telescoping transfers every Clifford word. The active rotation $V_c(g)$ is a finite Clifford polynomial, so exact ordinary rotation covariance transfers the superspin Haar projector. Consequently

$$
\boxed{\|P^W_\kappa P^C_\chi P_+\psi_R-\psi_R\|\longrightarrow0.}
\tag{22}
$$

The target projectors are the exact full-operator reducing projectors. They preserve the form Weyl residual and weak convergence to zero, and (22) preserves the norm. Normalizing their image proves an actual Weyl family in the exact joint sector for every $E=e+t$, $t>0$. The threshold endpoint follows by closedness. Thus each $e_a$ is an admitted positive-child threshold of that exact sector, proving (3). The order is to fix $a,e,t$ first and then let the separation tend to infinity; no uniform transfer as $a\to\infty$ or $t\downarrow0$ is assumed.

## Scope for the compact core

The [compact frame](high-angular-compact-core.md) selects a nonzero exact superspin from the finite set (1), and its Clifford completion retains that superspin and the canonical negative conjugation sign. Equations (3) and (22) close the corresponding **physical threshold-admission** gap for every possible selection. Raising the ordinary core type to $(10,10,10,0)$ and selecting superspin therefore do not remove the dense physical child thresholds.

This conclusion does not prove a distorted resolvent lower bound in a complex realization of an exact superspin block. The previously established distorted-ray construction was stated in ordinary reducing sectors. Applying its circular-contour consequence after exact superspin selection additionally requires a compatible continued block and the corresponding charge/projection transfer. This note does not infer that continuation from (22), and it does not establish a scalar self-energy estimate, a resonance, or a positive bound state.
