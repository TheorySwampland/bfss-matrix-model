# Collective binary dressing at a scalar axis

The twenty-seventh-batch [vacuum correction](binary-vacuum-correction.md) computes the complete next static normal column, including the slow bivector and excited fast-fermion sectors, and solves its homological equation. It also gives the leading velocity Gram without the extensive trace loss. The [actual thin-binary observation](binary-thin-observation.md) limits low-band capture by these finite corrections on the specified narrow slow tube. Neither result yet upgrades the full complement theorem to the per-mode separation scale.

## Result

Two exact calculations remove specific obstructions to a binary band estimate governed by $N/d^3$ rather than $Nnm/d^3$. They do not yet prove that estimate for the full Hamiltonian.

First, the complete order-$d^{-2}$ scalar term at a commuting scalar binary axis cancels on the entire slow Clifford space. With $N=n+m$ and $M=nm$, its six contributions, in units $NM/d^2$, are

$$
\underbrace{7}_{\text{quartic}}
\underbrace{-16}_{\text{mixed Yukawa Schur term}}
\underbrace{1+8}_{\text{bosonic and fermionic Born term}}
\underbrace{4}_{\text{orbit spin}}
\underbrace{-4}_{\text{slow divergence}}
=0.
\tag{1}
$$

The slow divergence is a contribution of the actual slow differential operator. Setting the slow background equal to the scalar axis before differentiating would erase it and give an incorrect answer.

Second, a pointwise even Spin rotation removes the pair-creating part of the linear mixed Yukawa coupling. Its first transformed normal form is

$$
H_0+R_1,\qquad
R_1P_0=0,\qquad [R_1,\mathcal N_B+\mathcal N_F]=0,
\qquad
|R_1|\le C\sqrt{\frac N{d^3}}\,H_0,
\tag{2}
$$

as a quadratic-form inequality on the full fast Fock space tensored with the full slow Clifford space. Here $H_0=d(\mathcal N_B+\mathcal N_F)$ and $P_0$ projects onto its fast vacuum. In particular, this first normal form has a gap at least $(1-C\sqrt{N/d^3})d$ above its vacuum, with no occupation cutoff. The proof uses a color-Dirac estimate with norm $O(\sqrt N)$, followed by a direct annihilator-row estimate.

The projected transverse slow principal metric also has largest relative correction exactly $N/d^3$; its child coefficients are $m/d^3$ and $n/d^3$. These facts identify a concrete mechanism behind the natural per-mode parameter. A further exact calculation shows why a second dressing is needed: the first-rotated actual scalar slow jet has nonzero two-boson and, already at rank two, four-boson vacuum columns at order $d^{-2}$. Thus canceling the scalar expectation does not cancel the full extensive interaction. A full collective band theorem still requires a connected remainder estimate or further dressing, including the slow velocity and orbit connection. The [absolute-width actual complement theorem](binary-background-band.md#absolute-width-complement), which assumes $d^3\ge CNM$, is not strengthened to $d^3\ge CN$ by this note.

This twenty-sixth-batch derivation is new and pending independent review. The child-zero-projection subagent contributed the contractions, color-Dirac and annihilator-row bounds; the free-pair-moment subagent contributed the slow-jet interpretation of the compression. Only the present research unit and the references explicitly identified below were used.

## Scalar axis and exact operator

Use the normalization and the exact density identity of [Binary background band](binary-background-band.md#exact-annihilation-factorization). The Hermitian bracket is $[X,Y]=-i(XY-YX)$, the color metric is $\operatorname{Tr}(XY)$, and real fermions satisfy $\{\theta_A,\theta_B\}=\delta_{AB}$. Let

$$
b_e=c_eT_{n,m},\qquad b_r=0\quad(r\ne e),
\qquad d=\sqrt{N/M}\,c_e>0.
\tag{3}
$$

There are $16M$ real transverse bosonic coordinates $z_j$ and $16M$ complex fast fermion modes. Write the normalized fast vacuum as $\Omega=\Omega_B\otimes\Omega_F$, with

$$
\Omega_B(z)=\left(\frac d\pi\right)^{4M}e^{-d|z|^2/2},
\qquad
\mathbb E_\Omega(z_jz_k)=\frac{\delta_{jk}}{2d},
\qquad
\mathbb E_\Omega|z|^2=\frac{8M}{d}.
\tag{4}
$$

The projection $P_0$ is the vacuum projection on the fast factors and the identity on all slow fermions. The scalar quadratic excitation Hamiltonian is

$$
H_0=H_B+H_F=d(\mathcal N_B+\mathcal N_F).
\tag{5}
$$

For a trace-orthonormal basis $q$ of $\mathfrak k_0=\mathfrak{su}(n)\oplus\mathfrak{su}(m)\oplus\mathbb RT_{n,m}$, put $T_q=\operatorname{ad}(q)|_{\mathfrak n}$. The restricted Casimir identity is

$$
\sum_qT_q^*T_q=NI_{\mathfrak n},
\qquad
\sum_q\operatorname{Tr}_{\mathbb C^M}\Delta_q^2=NM.
\tag{6}
$$

The second formula is the complex cross-space version of the first.

The actual kinetic operator must be retained as a slow differential operator during the calculation. In the notation $A=\mathcal L_b$, $B=\mathcal L_z$, and $a_b=p_z-iR_bz$, its exact annihilation identity is

$$
K+V_{q,b}-E_B(b)
=K_s+\frac12a_b^*a_b
+\frac12(Aa_b+Bp_{b_\perp}-\mathcal J_b)^*
             (Aa_b+Bp_{b_\perp}-\mathcal J_b)+W_b,
\tag{7}
$$

where

$$
W_b=\frac12\operatorname{div}_{b_\perp}(B^*AR_bz).
\tag{8}
$$

At (3), $A=0$ and $R_b=dI$, but $\partial_{b_\perp}A$ is nonzero. Equations (7)--(8) are identities before restriction to (3).

## Quartic contraction

For each transverse spatial coordinate, $z_r$ is a Gaussian in the real off-block space $\mathfrak n$, with covariance $(2d)^{-1}I$. Since $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$, (6) gives

$$
\sum_{A,B}\|[t_A,t_B]\|^2=2NM,
\qquad
\mathbb E\|[z_r,z_s]\|^2=\frac{NM}{2d^2}\quad(r\ne s).
\tag{9}
$$

The $t_A$ are an orthonormal real off-block basis. There are $\binom82=28$ transverse spatial pairs. Thus the exact quartic potential satisfies

$$
P_0V_4P_0
=\frac12\sum_{r<s}\mathbb E\|[z_r,z_s]\|^2P_0
=\frac{7NM}{d^2}P_0.
\tag{10}
$$

## Mixed Yukawa contraction

The actual mixed Yukawa operator has one slow and one fast real fermion and is linear in $z$. Write it as $i\theta_f^{\mathsf T}\mathcal A(z)\theta_s$, with the fixed spatial gamma matrices included in $\mathcal A$. Its coefficient norm is

$$
\operatorname{Tr}\mathcal A(z)^*\mathcal A(z)=16N|z|^2.
\tag{11}
$$

The real fast vacuum covariance is $\frac12(I+iJ_f)$, where $J_f=\gamma^e\otimes J_{\rm col}$. After the Gaussian contraction, the term with $J_f$ vanishes as an operator on the slow Clifford space. Indeed, each slow-color matrix entry reduces to a trace of the form $\operatorname{Tr}(T_q^*J_{\rm col}T_{q'})$. The color complex structure commutes with every $T_q$. This trace is antisymmetric under $q\leftrightarrow q'$ by transposition, and symmetric under the same exchange because its antisymmetric part is the trace of $J_{\rm col}[T_q,T_{q'}]$, which is zero by cyclicity. The spin factors do not change this vanishing.

The remaining symmetric slow contraction is scalar, since $\{\theta_s^a,\theta_s^b\}=\delta_{ab}$. Equations (4) and (11) give

$$
P_0F_{\rm mix}^2P_0
=\frac14\mathbb E\operatorname{Tr}\mathcal A^*\mathcal A\,P_0
=\frac{32NM}{d}P_0.
\tag{12}
$$

Moreover, $F_{\rm mix}P_0$ has exactly one fast boson and one fast fermion. Its excitation energy is $2d$. Therefore the second-order fast Schur term is exactly

$$
-P_0F_{\rm mix}H_0^{-1}(1-P_0)F_{\rm mix}P_0
=-\frac{16NM}{d^2}P_0.
\tag{13}
$$

The inverse in (13) is only the gapped fast inverse on the displayed range. This calculation does not invert the full slow Hamiltonian.

## Born term

Let $J_b\eta=\Omega_b\eta$ denote the isometry associated with the physical quadratic principal band near (3). Choose the scalar phase so that its Berry connection vanishes at the point under calculation. The normal derivative norm is independent of this choice.

For a normalized real Gaussian of precision $R$, direct differentiation gives

$$
\|(1-P_B)\partial_h\Omega_B\|^2
=\frac18\operatorname{Tr}_{\mathbb R}
       \bigl((R^{-1}\partial_hR)^2\bigr).
\tag{14}
$$

At the scalar axis, a longitudinal slow variation $h=(e,q)$ has $\partial_hR$ equal to the realification of $\Delta_q$ in all eight transverse spatial slots. Hence

$$
\|\partial_{e,q}\Omega_B\|^2
=\frac2{d^2}\operatorname{Tr}_{\mathbb C^M}\Delta_q^2.
\tag{15}
$$

The first transverse bosonic derivative vanishes. Summing the longitudinal derivatives and multiplying by the kinetic coefficient $1/2$ gives $NM/d^2$.

For the fermionic Slater line, let $P_-$ be the negative one-body spectral projection. Its normal derivative satisfies

$$
\|(1-P_F)\partial_h\Omega_F\|^2
=\frac12\operatorname{Tr}(\partial_hP_-)^2.
\tag{16}
$$

At the scalar axis the one-body matrix is $d\gamma^e$, and a transverse slow derivative is $\gamma^r\otimes\Delta_q$. Consequently

$$
\partial_{r,q}P_-=-\frac1{2d}\gamma^r\otimes\Delta_q,
\qquad
\|\partial_{r,q}\Omega_F\|^2
=\frac2{d^2}\operatorname{Tr}\Delta_q^2.
\tag{17}
$$

The longitudinal fermionic derivative vanishes. The eight transverse directions, (6), and the kinetic coefficient $1/2$ give $8NM/d^2$. Thus the complete Born scalar at this order is

$$
V_{\rm Born}=\frac{9NM}{d^2}I_{\mathcal F_s}.
\tag{18}
$$

These derivatives are derivatives of the physical principal band, including its transverse fermion polarization. Keeping only the changing Gaussian frequency would miss eight ninths of (18).

## Orbit and slow divergence

At the scalar axis, $K_e^{-1}$ has norm $d^{-1}$ and the off-block spin Gauss generator exchanges slow and fast fermions. Its contraction uses the same restricted color trace and the same vanishing skew covariance as in (12), without a Gaussian factor. It gives

$$
\frac12P_0\mathcal J_b^*\mathcal J_bP_0
=\frac{4NM}{d^2}P_0.
\tag{19}
$$

More explicitly, before multiplying by $1/(2d^2)$, the sum of squared spin generators has compression $8NM$. This follows from $\frac14$ times the spin multiplicity $16$ times the off-block color sum $2NM$.

For $h=(r,q)$, the coefficients in (7) obey $B_h=-(\partial_hA)z$ at the scalar axis. Since $A=0$ and $R=dI$, (8) and (6) give the exact multiplication term

$$
W_b(z)=-\frac{N}{2d}|z|^2,
\qquad
P_0W_bP_0=-\frac{4NM}{d^2}P_0.
\tag{20}
$$

Thus the orbit and slow-divergence scalar contributions cancel each other at this order.

For clarity about the differential meaning, compress (7) before specializing the background. Since $a_bJ_b=0$, the exact compression contains

$$
J_b^*H_sJ_b+e_G(b)
+J_b^*(V_4+W_b)J_b
+\frac12\bigl((Bp_{b_\perp}-\mathcal J_b)J_b\bigr)^*
             \bigl((Bp_{b_\perp}-\mathcal J_b)J_b\bigr).
\tag{21}
$$

The vacuum compression of $F_{\rm mix}$ itself is zero. The leading scalar term in the last square is (19). Terms involving $B\partial_bJ_b$ have extra powers of $d^{-1}$; their cross term with the orbit column vanishes by bosonic parity. Formula (21), followed by the fast Schur correction (13), proves the order-$d^{-2}$ cancellation (1) in the local slow differential expansion. It is not a calculation of the ground energy of an independently frozen fiber Hamiltonian.

## Color-Dirac estimate

The rank improvement in (2) uses more than a sum of coefficient squares. The required operator norm can be proved directly from the representation carried by the slow Clifford variables.

For $\mathfrak{su}(k)$, choose Hermitian generators $t_a$ with $\operatorname{Tr}(t_at_b)=\delta_{ab}$, and let $\vartheta_a$ be a single slow spin component, so that $\{\vartheta_a,\vartheta_b\}=\delta_{ab}$. Define

$$
\mathscr D_k=\sum_a t_a\otimes\vartheta_a.
\tag{22}
$$

If $[t_a,t_b]=if_{abc}t_c$, the adjoint spin generators are $G_c=-\frac i2f_{cab}\vartheta_a\vartheta_b$. Expanding the square gives

$$
\mathscr D_k^2=\frac12\left(k-\frac1k\right)I-\sum_ct_c\otimes G_c.
\tag{23}
$$

The spin representation of the adjoint representation is a direct sum of copies of the highest-weight representation $V_\rho$, where $\rho$ is half the sum of positive roots. A character proof is short: its nonzero weights occur in root pairs, so its character, up to the multiplicity from the Cartan zero weights, is $\prod_{\alpha>0}(e^{\alpha/2}+e^{-\alpha/2})$; the Weyl character formula identifies this product with $\operatorname{ch}V_\rho$. This standard fact is also given as Theorem 17 in [Sternberg, Lie Algebras](https://people.math.harvard.edu/~shlomo/docs/lie_algebras.pdf).

Tensoring $V_\rho$ with the defining representation gives the $k$ summands $V_{\rho+\mu_i}$, where $\mu_i$ are the defining weights. Each $\rho+\mu_i$ is dominant. This special minuscule tensor formula follows directly by multiplying the Weyl alternant by $\sum_i e^{\mu_i}$; it is the one-box case of the usual type-A tensor rule. In the trace normalization used here,

$$
\rho_i=\frac{k+1-2i}{2},\qquad
C(\lambda)=(\lambda,\lambda+2\rho),\qquad
C(\mu_1)=k-\frac1k.
\tag{24}
$$

The coupling $\sum_ct_c\otimes G_c$ on the $i$th summand therefore has eigenvalue

$$
\frac12\bigl(C(\rho+\mu_i)-C(\rho)-C(\mu_1)\bigr)
=\frac{k+3-4i}{2}.
\tag{25}
$$

Combining (23)--(25) proves

$$
\boxed{\ \|\mathscr D_k\|^2\le2k.\ }
\tag{26}
$$

The same bound holds for the conjugate defining representation. It holds on every representation of the full slow Clifford algebra because restriction to this single-spin Clifford subalgebra only adds multiplicity.

For the binary cross representation, the two child color-Dirac pieces anticommute: their color actions commute, while their slow Clifford generators anticommute. The relative-center piece also anticommutes with both and has square $N/(2M)$. Consequently, for every slow spin component $\mu$,

$$
\left\|\mathscr D_{n,m,\mu}\right\|^2
\le2n+2m+\frac N{2M}\le3N.
\tag{27}
$$

The $\mathfrak{su}(1)$ piece is interpreted as zero. This bound contains no factor $M$.

## Spin rotation and first normal form

Decompose the mixed Yukawa operator with respect to fast fermion number:

$$
F_{\rm mix}=\sum_jz_j(L_{j,+}+L_{j,-}),\qquad
L_{j,-}=L_{j,+}^*,\qquad
[\mathcal N_F,L_{j,\pm}]=\pm L_{j,\pm}.
\tag{28}
$$

Each $L_{j,+}$ has one fast fermion creation operator and one slow Clifford generator. Set

$$
S(z)=-\frac1{2d}\sum_jz_j(L_{j,+}-L_{j,-}),
\qquad U(z)=e^{S(z)}.
\tag{29}
$$

$S$ is anti-Hermitian and quadratic in real fermions, so $U$ is a pointwise even Spin rotation. It is a well-defined unitary multiplication operator, whether or not its norm difference from the identity is small. On the vacuum,

$$
SP_0=-H_0^{-1}F_{\rm mix}P_0.
\tag{30}
$$

Thus its first vacuum correction is exactly the fast Schur correction, with no assumption that the extensive corrected vector has small norm.

With $p_j=-i\partial_{z_j}$ and

$$
a_j=\frac1{\sqrt2}\left(\sqrt d\,z_j+\frac{i}{\sqrt d}p_j\right),
\tag{31}
$$

the first commutator in $U^{-1}(H_0+F_{\rm mix})U$ gives

$$
\begin{aligned}
R_1
&=F_{\rm mix}+[H_0,S]\\
&=\frac12\sum_j\left[
 (z_j+ip_j/d)L_{j,+}+(z_j-ip_j/d)L_{j,-}\right]\\
&=\frac1{\sqrt{2d}}\sum_j
 \left(a_jL_{j,+}+a_j^*L_{j,-}\right).
\end{aligned}
\tag{32}
$$

Every summand exchanges one fast boson with one fast fermion. It follows immediately that $R_1P_0=0$ and $[R_1,\mathcal N_B+\mathcal N_F]=0$.

Write $L_{j,+}=\sum_kc_k^*\ell_{kj}$, where $c_k$ annihilates a fast fermion and $\ell_{kj}$ is odd on the slow Clifford space. The coefficient matrix $\mathscr L=(\ell_{kj})$ maps the one-boson coordinate space to the one-fast-fermion space, with operator coefficients on slow spin. Its fixed spin and spatial components are color-Dirac matrices of the form (27). There are only sixteen spin components and eight spatial components, so

$$
\|\mathscr L\|\le C\sqrt N.
\tag{33}
$$

For an arbitrary vector $\psi$ in the polynomial Fock core, including vectors entangled across all slow and fast factors, move the fast creation operator to the first slot of the inner product. The resulting row estimate is

$$
\begin{aligned}
\left|\left\langle\psi,\sum_{j,k}a_jc_k^*\ell_{kj}\psi\right\rangle\right|
&\le\|\mathscr L\|
 \left(\sum_k\|c_k\psi\|^2\right)^{1/2}
 \left(\sum_j\|a_j\psi\|^2\right)^{1/2}\\
&\le\frac{C\sqrt N}{2}
 \langle\psi,(\mathcal N_F+\mathcal N_B)\psi\rangle.
\end{aligned}
\tag{34}
$$

Grading changes only signs in this norm estimate. Equations (32)--(34) prove (2), and the inequality extends to the form domain by closure. For $N/d^3$ sufficiently small, $H_0+R_1$ is a closed semibounded form. Its restriction to $P_0^\perp$ has lower bound $(1-C\sqrt{N/d^3})d$.

The underlying one-body rotation angle in (29) is bounded by $C\zeta/d$, where $\zeta=(\sum_r\|z_r\|_{\rm op}^2)^{1/2}$. The second-quantized rotation need not be close to the identity. At the scalar Gaussian, the natural operator-size ratio $\zeta/d$ is of order $\sqrt{N/d^3}$, whereas the norm of the first corrected vacuum can contain an additional factor $\sqrt M$. The proof of (34) uses the former parameter without assuming the latter is small.

## Projected slow metric

For $q=q_n\oplus q_m+q_cT_{n,m}$, Gaussian contraction gives

$$
\mathbb E\|[z_r,q]\|^2
=\frac1d\left(m\|q_n\|^2+n\|q_m\|^2+Nq_c^2\right).
\tag{35}
$$

Indeed $\operatorname{Tr}_{\mathbb C^M}\Delta_q^2$ equals the parenthesized expression; child tracelessness removes cross terms. At the scalar axis $B_{r,q}=K_e^{-1}[z_r,q]$, and cross contractions vanish for different $r$. Thus

$$
P_0B_{r,q}^*B_{s,q'}P_0
=\delta_{rs}\frac1{d^3}
 \operatorname{Tr}_{\mathbb C^M}(\Delta_q\Delta_{q'})P_0.
\tag{36}
$$

Relative to the canonical slow kinetic metric, its eigenvalues are $m/d^3$, $n/d^3$, and $N/d^3$ on the two child and relative-center sectors. This is an exact calculation of a principal coefficient in (21).

The band isometry also has a normal velocity column

$$
(1-P_b)H_sJ_b
=-\sum_\mu(1-P_b)(\partial_\mu J_b)\partial_\mu
  +\text{terms with no slow derivative}.
\tag{37}
$$

At the scalar axis its leading coefficient is of order $d^{-1}$. Eliminating this column produces slow second-order terms of order $d^{-3}p_b^2$. They must be included in a retained slow operator or controlled relative to its kinetic energy. A scalar potential calculation cannot remove them.

## Second vacuum column

The obstruction after the first rotation can be computed in the physical operator. Put $A_j=L_{j,+}+L_{j,-}$ and $B_j=L_{j,+}-L_{j,-}$. The second BCH term of $H_0+F_{\rm mix}$ under (29) is

$$
\begin{aligned}
R_2
&=[F_{\rm mix},S]+\frac12[[H_0,S],S]\\
&=-\frac3{8d}\sum_{j,k}z_jz_k[A_j,B_k]
  -\frac i{8d^2}\sum_{j,k}z_kp_j[B_j,B_k]
  -\frac1{8d^2}\sum_jB_j^2.
\end{aligned}
\tag{38}
$$

For the same bosonic mode in both slots, $P_F[A_j,B_j]P_F=2Q_{jj}$, where $Q_{jj}=P_FL_{j,-}L_{j,+}P_F$. The scalar Clifford component of $Q_{jj}$ is $4N$. At $n=m=1$ the whole operator is $Q_{jj}=8I$. Therefore

$$
\langle 2_j,0_F|R_2|0_B,0_F\rangle
=-\frac{3\sqrt2}{8d^2}Q_{jj}.
\tag{39}
$$

This is already nonzero for the isolated $H_0+F_{\rm mix}$ calculation. The remaining order-$d^{-2}$ columns of the actual Hamiltonian can also be included.

Use Wick ordering with respect to the Gaussian (4). The quartic potential obeys $\Delta_zV_4=7N|z|^2$, so

$$
V_4={:V_4:}+\frac{7N}{4d}{:|z|^2:}+\frac{7NM}{d^2}.
\tag{40}
$$

Consequently its $|2_j,0_F\rangle$ column is $7\sqrt2 N/(8d^2)$. Equation (20) contributes $-2\sqrt2 N/(8d^2)$.

To obtain the full Born column, rather than only its scalar expectation, apply the slow Laplacian to the principal band section $J_b\eta$ with constant local coefficient jet $\eta$. In a longitudinal direction set $Q_q=\partial_{e,q}R$ on the real transverse coordinate space. The first logarithmic derivative is $-\frac12{:zQ_qz:}$. Wick expanding its square in the second derivative, and using $\sum_qQ_q^2=NI$, gives the two-boson part

$$
-\frac12\sum_q\partial_{e,q}^2\Omega_B
\quad\rightsquigarrow\quad
-\frac N{4d}{:|z|^2:}\,\Omega_B.
\tag{41}
$$

For a transverse tuple $U_r=\Delta_r$, the physical principal precision has expansion

$$
R=dI+\frac1{2d}\left(I_8\otimes\sum_rU_r^2
                         -2(U_sU_r)_{r,s}\right)+O(U^4/d^3).
\tag{42}
$$

It follows that $\sum_{r,q}\partial_{r,q}^2R=(6N/d)I$ at the scalar axis. The first transverse Gaussian derivatives vanish, and hence

$$
-\frac12\sum_{r,q}\partial_{r,q}^2\Omega_B
\quad\rightsquigarrow\quad
+\frac{3N}{2d}{:|z|^2:}\,\Omega_B.
\tag{43}
$$

The arrows in (41) and (43) mean projection onto the pure two-boson component. The longitudinal and transverse Gaussian contributions are respectively $-1$ and $+6$ in units $\sqrt2 N/(8d^2)$ per mode. The Slater second derivative contributes a boson-constant vacuum scalar, and its cross term with a first Gaussian transverse derivative vanishes. The orbit square is also boson-constant at this order. The additional terms from $(Bp-\mathcal J)J_b$ in (21) enter at higher fixed-rank powers of $d^{-1}$.

Combining (39)--(43), the scalar part of the actual first-rotated slow-jet column is therefore

$$
\boxed{
\langle2_j,0_F|H_{\rm eff}^{(2)}|0_B,0_F\rangle_{\rm scalar}
=\frac{\sqrt2 N}{8d^2}(7-12-2-1+6)
=-\frac{\sqrt2 N}{4d^2}.
}
\tag{44}
$$

Here $H_{\rm eff}^{(2)}$ denotes the order-$d^{-2}$ local slow jet after the first rotation, with the complete slow Laplacian acting on the physical band section. It is not an independently frozen fiber operator. For the physical rank-two channel, the displayed scalar component is the entire slow-spin operator in this matrix element. Equations (1) and (44) are compatible: the scalar vacuum expectation vanishes, while the normal column does not.

There is also a rank-two four-boson column, which excludes removing the whole residual by a Gaussian squeeze alone. For $n=m=1$, write each real off-block coordinate as $z_r=(x_r,y_r)$. The degree-four part of the actual order-$d^{-2}$ polynomial multiplying the scalar Gaussian is

$$
|x|^2|y|^2-(x\cdot y)^2
-\frac14(|x|^2+|y|^2)^2
=-\frac14(|x|^2-|y|^2)^2-(x\cdot y)^2.
\tag{45}
$$

The first two terms on the left come from $V_4$; the last comes from the longitudinal slow Gaussian Laplacian. The other contributions at this order have bosonic degree at most two. In particular,

$$
\boxed{
\langle4_{x_1},0_F|H_{\rm eff}^{(2)}|0_B,0_F\rangle
=-\frac{\sqrt6}{8d^2}I_{\mathcal F_s}.
}
\tag{46}
$$

The scalar two-boson column (44) can be canceled at this order by the exact metaplectic generator

$$
T_2=\frac N{8d^3}\sum_j(a_j^{*2}-a_j^2),
\qquad
[H_0,T_2]=\frac N{4d^2}\sum_j(a_j^{*2}+a_j^2).
\tag{47}
$$

Its squeeze angle per mode is $N/(8d^3)$, although its action on the extensive vacuum need not be norm-small. Equation (47) only removes this scalar quadratic component. The four-boson column (46), and potentially other slow-spin components at higher rank, still require a further construction.

## Remaining collective estimate

Equations (1), (2), and (36) are exact at their stated orders or for their explicitly defined operators. They do not control the whole transformed Hamiltonian. Higher commutators of (29), the quartic fluctuation, transformed slow derivatives, and the orbit connection remain.

Even the desired shape of a remainder estimate requires care. Put $\lambda=N/d^3$. Subtracting the scalar vacuum expectation of an order-$\lambda$ term does not imply a bound by $C\lambda H_0+C\lambda^2Md$. For example, an uncanceled column $\lambda d(a^2+a^{*2})$ has a vacuum-to-two-boson matrix element. Testing a vacuum plus a two-boson component of size $\sqrt\lambda$ gives an order-$\lambda^{3/2}d$ expectation while the proposed right side, for fixed $M$, is only order $\lambda^2d$. Equations (39) and (44) realize this obstruction in the physical rank-two channel. The entire column must be canceled by a further dressing or retained in a more suitable positive structure.

Accordingly, the current proved gap is the gap of the first normal form (2), not a dressed-band complement theorem for the actual binary operator. The substantive next step is to construct a further dressing or a supersymmetric connected estimate that controls the complete vacuum column and the slow velocity column without reintroducing an extensive scalar loss. Neither channel capture nor a conclusion about the positive point spectrum follows from the present calculation.
