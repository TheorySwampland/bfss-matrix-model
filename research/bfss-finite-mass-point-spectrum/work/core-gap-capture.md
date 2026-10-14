# Actual capture across a fixed gap

## Result

The genuine component-gap channels of [Actual frequency block frame](core-frequency-block.md) admit fast-line capture and a coupled physical slow-energy estimate. The argument starts with the entire actual state and its entire fast orthogonal complement. It first proves a fast-energy bound, then uses a smooth fast spectral cutoff whose discarded norm is controlled. A Gaussian localization in the slow variables preserves the integrability of their derivatives in the remaining estimate. Spatial narrowness is used in the first energy bound; it is not substituted for small oscillator occupation.

Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\lambda=hs.
\tag{1}
$$

Fix a rank bound $K$, a positive component-gap lower bound $g$, and a compact slow-radius bound $B$. All constants in this note may depend on these three fixed quantities. They are independent of $N$. On each binary channel let

$$
1\le k\le K,\qquad \ell=N-k,\qquad m=2k\ell,
\qquad |b|\le B,\qquad \|K_e^{-1}\|\le g^{-1}.
\tag{2}
$$

Take $N$ sufficiently large that $k\le N/2$. Let $u$ be the exact flat-density slice representative of an actual physical channel vector, supported in

$$
|t|\le r_N,\qquad r_N=C_*s^{-3/2},
\tag{3}
$$

where the fixed constant $C_*$ may include $g^{-2}$. Write $\mathcal M=\|u\|^2$ and $\mathcal Q=q_L[U^{-1}u]$. More generally these symbols may denote the corresponding totals over a discrete family or direct integral of channels with the same fixed bounds. Choose one fixed charge spinor $v$ per channel as in the accepted fast-line theorem, and let $P_v=J_vJ_v^*$ be its even neutral fast ground-line projection. Put $\eta=J_v^*u$.

Then the complete estimates are

$$
\boxed{
\begin{aligned}
\|(1-P_v)u\|^2
&\le C\left(\frac{\mathcal Q}{\lambda}+s^{-1/2}\mathcal M\right),\\
q_{\rm slow}^{\rm phys}[\eta]
&\le C\left(\mathcal Q+\lambda s^{-1/2}\mathcal M\right).
\end{aligned}}
\tag{4}
$$

For a family, the left sides are summed or integrated. The slow form is the canonical form of the two internal blocks at the same $h,s$, together with the free relative-center form. Its coefficient is an ordinary physical slow vector; no separate block singlet premise is imposed on $u$.

For every fixed high-frequency threshold $a>0$, the force-width version of the preceding actual frame supplies (2)–(3), with $K=C_a$, $g=c_a>0$, and exponentially small norm loss. Its total form energy on the actual mass packet is $\mathcal Q\le C_a(\varepsilon+h^2)+Ce^{-c_aN}$. Thus, for $\varepsilon\le C_0h^{5/3}$,

$$
\boxed{
\begin{aligned}
\sum_c\int\|(1-P_{v_c})U_{ct}\widetilde Z_{ct}\Pi_\varepsilon\psi\|^2\,dt
&\le C_a s^{-1/2}\|\psi\|^2,\\
\sum_c\int q_{{\rm slow},ct}^{\rm phys}
\left[J_{ct}^*U_{ct}\widetilde Z_{ct}\Pi_\varepsilon\psi\right]dt
&\le C_a h\sqrt s\,\|\psi\|^2.
\end{aligned}}
\tag{5}
$$

Here $\widetilde Z$ is the stronger actual transverse observation in equations (17a)–(17b) of [the frame note](core-frequency-block.md#force-width-on-the-same-frame). Since $s\asymp N^{1/2}$, the squared capture loss is $O_a(N^{-1/4})$ and the slow energy is $O_a(N^{-7/4})$. This retains the existing high-frequency observed norm up to a vanishing absolute error. It does not assert that this observed norm is positive, preserve the mass energy order, or produce internal point-spectrum atoms.

These are forty-eighth-batch derivations. The preceding exact binary charge, fixed-gap Gaussian normal form, compact actual observation, and Gauss transfer are used at their accepted scope.

## Complete charge and scale

The exact binary slice is $y=b+t$, $t_e=0$, with

$$
\mathfrak{su}(N)=\mathfrak k_0\oplus\mathfrak n,
\qquad \mathfrak k_0=\mathfrak s(\mathfrak u(k)\oplus\mathfrak u(\ell)),
\qquad K_i=\operatorname{ad}(b_i)|_{\mathfrak n}.
\tag{6}
$$

The exact density is $j=|\det_{\mathfrak n}K_e|$. Pullback and multiplication by $j^{1/2}$ identify physical vectors with $K_0$-equivariant slice vectors, including all fast and slow fermions. In the normalization (1), the accepted identity is

$$
UQ_vU^{-1}=E_v+D_{s,v}+R_{{\rm der},v}+R_{{\rm curv},v}+h\mathcal C_v,
\tag{7}
$$

where $E_v=E_v^{h,s}$, $D_{s,v}=D_v^{\mathrm{slow},h,s}$, and

$$
\begin{aligned}
R_{{\rm der},v}
&=-h\sum_{A,r\ne e}\lambda_A\langle[w_A,t_r],p_{b_r}\rangle,
& w_A&=-K_e^{-1}n_A,\quad \lambda_A=\theta_f^A(\gamma^ev),\\
R_{{\rm curv},v}
&=-s\sum_{i<j}\theta_s(\gamma^{ij}v)\cdot[t_i,t_j],
&\mathcal C_v&=\tfrac12\sum_A\{\lambda_A,G(w_A)\}.
\end{aligned}
\tag{8}
$$

The density cancellation is already included in the pure cubic multiplier $\mathcal C_v$. The exact fast missing momentum is $\pi_e=-K_e^{-1}\sum_{r\ne e}K_rp_{t_r}$, in that order. No term in (7) is discarded.

Fix a spatial axis $d\perp e$. An orthonormal spinor basis can be chosen with $\gamma^dv_\beta=\pm v_\beta$. Every $E_\beta=E_{v_\beta}$ then has the accepted fast normal form and uniform fixed-gap bounds

$$
c\lambda\mathcal N_\beta\le E_\beta^2\le C\lambda\mathcal N_\beta,
\qquad
E_\beta^2\ge c\lambda(1-P_\beta).
\tag{9}
$$

The total occupation $\mathcal N_\beta$ includes all bosonic and fermionic modes in that frozen normal form. It is used as a spectral operator; no occupation restriction is imposed on the input. The sixteen lines need not coincide on noncommuting backgrounds.

Several scales used below follow directly from (1)–(3):

$$
r_N^2\le C\lambda,
\qquad s^2r_N^4\le Ch,
\qquad h^2Nm\le Ch,
\qquad \frac{h\sqrt{Nm}}{\sqrt\lambda}\le Cs^{-1/2},
\qquad hD_\perp\le C,
\tag{10}
$$

where $D_\perp=8\dim\mathfrak k_0$ is the number of slow coordinates perpendicular to $e$.

## Unrestricted cubic spin bound

The Gaussian-row estimate from the preceding batch has an unrestricted strengthening:

$$
\boxed{\ \|\mathcal C_v\|\le C\sqrt{Nm}/g.\ }
\tag{11}
$$

This holds on the full Clifford module and hence on the entire fast orthogonal complement. Its proof uses a symmetric-pair Dirac identity and does not use a vacuum covariance.

Rotate the sixteen fermion spin labels so that $\gamma^ev$ is the first basis vector. For a different spin label $\sigma$, let $\alpha$ denote the first fast Majoranas, $\beta$ the $\sigma$ fast Majoranas, and $\theta$ the $\sigma$ slow Majoranas. These are three independent Clifford sets, normalized by $\{\theta_I,\theta_J\}=\delta_{IJ}$. Let $G$ be the adjoint gauge generator on the combined $\theta,\beta$ set. First put

$$
D=\sum_{A=1}^m\alpha_AG(n_A),
\qquad H_a=\operatorname{ad}(q_a)|_{\mathfrak n},
\qquad F_a=-\frac i2\alpha^tH_a\alpha,
\tag{12}
$$

for an orthonormal basis $q_a$ of $\mathfrak k_0$. With the convention $[G(X),G(Y)]=-iG([X,Y])$, the CAR and $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$ give exactly

$$
\begin{aligned}
D^2
&=\frac12\sum_AG(n_A)^2-\sum_aF_aG(q_a)\\
&=\frac12\left(C_{\mathfrak g}+C_F-C_{\rm tot}\right),\\
C_{\mathfrak g}&=\frac{N(N^2-1)}4I,
\qquad C_F=\sum_aF_a^2,
\qquad C_{\rm tot}=\sum_a(G(q_a)+F_a)^2.
\end{aligned}
\tag{13}
$$

Here the adjoint Casimir is $2N$ in the trace metric. To bound the difference in (13), use the common diagonal Cartan and write $\rho_0=(\rho_k,\rho_\ell)$, with zero block-center component. The spin representation of $\mathfrak k_0$ is a multiple of the representation with highest weight $\rho_0$: its character is a constant multiple of $e^{\rho_0}\prod_{\alpha>0}(1+e^{-\alpha})$, the Weyl character for this highest weight. Its Casimir is

$$
C_s=3|\rho_0|^2
=\frac{k(k^2-1)+\ell(\ell^2-1)}4,
\qquad C_{\mathfrak g}-C_s=\frac34k\ell N.
\tag{14}
$$

Every weight of $\operatorname{Spin}(\mathfrak n)$ is of the form

$$
\nu=\frac12\sum_{i\le k,\,j\le\ell}
\epsilon_{ij}(e_i-e_{k+j}),\qquad \epsilon_{ij}\in\{-1,1\}.
\tag{15}
$$

Its small-block coordinates have absolute value at most $\ell/2$ and its large-block coordinates at most $k/2$. Thus $|\nu|^2\le Ck\ell N$ and $|\langle\rho_0,\nu\rangle|\le Ck\ell N$. The same statements, with a changed constant, hold for a sum of two such weights. In particular $C_F\le Ck\ell N$.

Every irreducible constituent of $V_{\rho_0}\otimes\operatorname{Spin}(\mathfrak n)\otimes\operatorname{Spin}(\mathfrak n)$ has highest weight $\rho_0+\nu$, with $\nu$ a weight of the two fast factors. To see the required shift property, take a highest vector and its nonzero component of smallest lowering height in the first factor. Raising operators cannot cancel that component's first-factor raising with second-factor actions at a lower height. The component must therefore lie on the highest line of the first factor. The Casimir on this constituent obeys

$$
|\rho_0+\nu|^2+2\langle\rho_0,\rho_0+\nu\rangle
=C_s+4\langle\rho_0,\nu\rangle+|\nu|^2
\ge C_s-Ck\ell N.
\tag{16}
$$

The block-center square is nonnegative and is included in this expression. Equations (13)–(16) prove $\|D\|\le C\sqrt{k\ell N}$.

This estimate extends to $D_W=\sum_A\alpha_AG(Wn_A)$ for an arbitrary real operator $W$ on $\mathfrak n$. Set $V=W/\|W\|$, adjoin auxiliary Majoranas $\alpha'$, and form $\widetilde\alpha=V\alpha+(I-VV^t)^{1/2}\alpha'$. These satisfy the original CAR and anticommute with the other two Clifford sets. Apply the preceding bound to $\sum_A\widetilde\alpha_AG(n_A)$ and then the norm-contractive tracial conditional expectation that kills the auxiliary Majoranas. This proves

$$
\|D_W\|\le C\|W\|\sqrt{k\ell N}.
\tag{17}
$$

No commutation of $W$ with $H_a$ is required.

For the coincident spin label, put $T_a=H_aW$. Its exact contribution is $(i/2)\sum_{a,A,B}(T_a)_{BA}\theta_a[\alpha_A,\alpha_B]$. Start with the decoupled contribution $i\sum(T_a)_{BA}\theta_a\alpha_A\beta_B$, rotate $(\alpha,\beta)$ to $((\alpha+\beta)/\sqrt2,(\alpha-\beta)/\sqrt2)$, and take tracial expectation over $\beta$. The product $\alpha_A\beta_B$ becomes $[\alpha_A,\alpha_B]/4$. The desired contribution is twice this conditional expectation, so it has the same bound up to a factor two. Finally take $W=-K_e^{-1}$ and sum the fixed sixteen spin labels. This proves (11), with no occupation or equivariance assumption on a test vector.

## Relative fast and slow square

For any selected fast charge $E=E_v$ and any canonical slow charge $D_{s,w}$, the slow potential anticommutes with $E$ and the slow derivative gives

$$
\{E,D_{s,w}\}=-ih\sum_\mu c_{w,\mu}\partial_\mu E.
\tag{18}
$$

This is a weak identity on the common compact core. At each fixed background use the fast normal form of $E$, with occupation $\mathcal N$. In the constant $h,s$ dilation, $E=\sqrt\lambda\,\theta_f\cdot L(b)Z$, up to fixed gap rescalings. The accepted coefficient formula and the adjoint Casimir yield

$$
\sum_{\text{slow }\mu}\|\partial_\mu L\|_{\rm HS}^2\le CNm.
\tag{19}
$$

The fixed-gap canonical transformation changes the right side by a constant only. Consequently the right side of (18), divided by $h\sqrt\lambda$, is a sum of products of one bosonic creation or annihilation operator and one fast fermionic creation or annihilation operator, with coefficients linear in slow Clifford variables. If these coefficients are $K_{ij}$, their Clifford norms obey

$$
\sum_{i,j}\|K_{ij}\|^2\le CNm.
\tag{20}
$$

The needed occupation-band bound is

$$
\|\mathbf1_{\{\mathcal N=p\}}
\textstyle\sum K_{ij}f_i^{\#}a_j^{\#}
\mathbf1_{\{\mathcal N=q\}}\|
\le C\left(\sum\|K_{ij}\|^2\right)^{1/2}(q+1),
\qquad |p-q|\le2.
\tag{21}
$$

For two creation operators, the fermionic creation row has norm $\sqrt{q_f+1}$ and the bosonic creation row has norm $\sqrt{q_b+1}$. For a creation and an annihilation operator, use the annihilation column and creation row. The two opposite cases follow by adjoints. Cauchy–Schwarz in the coefficient index proves (21). The slow Clifford coefficients are bounded operators independent of the fast occupations, so the proof allows arbitrary entanglement with the slow fermions.

Summing the finitely many occupation diagonals and using (9) gives the untruncated form estimate

$$
\boxed{
|\langle u,\{E,D_{s,w}\}u\rangle|
\le\kappa_N\left(\|Eu\|^2+\lambda\|u\|^2\right),
\qquad \kappa_N=C\frac{h\sqrt{Nm}}{\sqrt\lambda}
\le Cs^{-1/2}.
}
\tag{22}
$$

In particular,

$$
(1-\kappa_N)\|Eu\|^2+\|D_{s,w}u\|^2
\le\|(E+D_{s,w})u\|^2+\kappa_N\lambda\|u\|^2.
\tag{23}
$$

The zero-point dimension has not been estimated by an unrelated scalar kinetic bound. The boson–fermion occupation structure in (21) is the reason the mixed term is relatively small.

## Preliminary complete energy bound

Let

$$
\mathcal F=\frac1{16}\sum_{\beta=1}^{16}\|E_\beta u\|^2,
\qquad
\mathcal S=q_{\rm slow}[u]
=\frac1{16}\sum_\beta\|D_{s,\beta}u\|^2.
\tag{24}
$$

The canonical slow form is nonnegative on the full slow kinematic space and includes the relative center. The accepted compact fermion bound therefore gives

$$
\|h\nabla_bu\|^2\le C(\mathcal S+\mathcal M).
\tag{25}
$$

The exact commuting-coefficient remainder estimate from the preceding batch is

$$
\|R_{{\rm der},\beta}u\|^2
\le C\int |t|^2|h\nabla_{b_{\ne e}}u|^2
\le Cr_N^2(\mathcal S+\mathcal M).
\tag{26}
$$

Here $g^{-2}$ is absorbed in the fixed constant. Equations (3), (8), and (11) also give

$$
\|R_{{\rm curv},\beta}u\|^2\le Cs^2r_N^4\mathcal M\le Ch\mathcal M,
\qquad
\|h\mathcal C_\beta u\|^2\le Ch\mathcal M.
\tag{27}
$$

Apply (23) to $E_\beta+D_{s,\beta}$, insert the complete charge (7), and average over the fixed sixteen spinors. Physicality gives $\|Q_{v_\beta}U^{-1}u\|^2=\mathcal Q$ for every $\beta$. The term $Cr_N^2\mathcal S$ is absorbed for large $N$. Thus

$$
\boxed{\qquad \mathcal F+\mathcal S
\le C(\mathcal Q+\lambda\mathcal M).\qquad}
\tag{28}
$$

This is the first quantum estimate. It bounds the full fast occupation expectation of each selected charge by $C(\mathcal Q/\lambda+\mathcal M)$ and retains the complete orthogonal complement. It is not yet ground-line capture.

## Smooth fast spectral cutoff

Fix the charge $E=E_v$ used in the result, set $H_0=E^2/\lambda$, and take a fixed smooth function $\phi$ equal to one on $[0,1]$, zero on $[2,\infty)$, and between zero and one. For $M\ge1$ put

$$
A_M=\phi(H_0/M),\qquad u_M=A_Mu.
\tag{29}
$$

The cutoff is even, gauge covariant, and commutes with $E$ and $P_v$. It preserves the compact slow support and the component gap. It can create tails in $t$, which will be handled by oscillator estimates rather than the original spatial cutoff. Equation (28) gives

$$
\|(1-A_M)u\|^2
\le\frac C M\left(\frac{\mathcal Q}{\lambda}+\mathcal M\right).
\tag{30}
$$

Uniformly for $M\ge1$, the derivative and slow-charge commutator bounds are

$$
\sum_\mu\|\partial_\mu A_M\|^2\le CMNm,
\qquad
\boxed{\ \|[D_{s,w},A_M]\|\le Ch\sqrt{MNm}.\ }
\tag{31}
$$

To justify the second bound without a factor counting slow directions, first contract the derivatives with the slow Clifford coefficients. Equation (21) bounds $\{D_{s,w},E\}/(h\sqrt\lambda)$ on occupation $q$ by $C\sqrt{Nm}(q+1)$. Since $E/\sqrt\lambda$ preserves occupation,

$$
[D_{s,w},H_0]
=\lambda^{-1}\bigl(\{D_{s,w},E\}E-E\{D_{s,w},E\}\bigr)
\tag{32}
$$

has occupation bandwidth at most two and norm at most $Ch\sqrt{Nm}(q+1)^{3/2}$ on that band. In the divided-difference formula for $[D_{s,w},\phi(H_0/M)]$, a nonzero entry has at least one energy in the support of $\phi(\cdot/M)$; the band property then bounds both occupations by $CM+2$. Restrict to this window and use the smooth operator-Lipschitz bound $C/M$, obtained from the Fourier representation of $\phi(\cdot/M)$. This proves (31). The first bound follows by the same argument for each scalar derivative and (19). It is not used as a substitute for the direct Clifford contraction.

It follows that

$$
q_{\rm slow}[u_M]
\le C\left(\mathcal Q+\lambda\mathcal M+Mh\mathcal M\right).
\tag{33}
$$

The ranges of $A_M$ and of each $\partial_\mu A_M$ lie in frozen total occupation at most $CM+2$. This follows from the same divided-difference formula, including when oscillator frequencies cross.

There is also finite-band shielding for the outgoing derivative remainder. Take $M'=C_1(M+1)$ with a sufficiently large fixed $C_1$. The fast coefficient of $R_{\rm der}$ is linear in a fast fermion and in $t$, and therefore has bandwidth at most two. The derivative of $A_{M'}$ has the same finite bandwidth and is supported away from the low window of $A_M$. Consequently, as differential operators,

$$
\boxed{\quad A_MR_{\rm der}u=A_MR_{\rm der}A_{M'}u.\quad}
\tag{34}
$$

This includes the term where the slow derivative hits $A_{M'}$. It does not assert that $A_M$ commutes with the other fifteen fast charges.

## Anisotropic slow kinetic bound

Split a slow color $\xi$ into traceless $k$-block, traceless $\ell$-block, and the orthonormal relative-center component. The exact rectangular trace identity is

$$
\|\operatorname{ad}(\xi)|_{\mathfrak n}\|_{\rm HS}^2
=2\left(\ell|\xi_k|^2+k|\xi_\ell|^2+N|\xi_c|^2\right).
\tag{35}
$$

Define the corresponding positive kinetic form, summed over the eight slow spatial components perpendicular to $e$,

$$
\mathcal K_{\rm an}[w]
=\sum_{r\ne e}\left(
\ell\|h\nabla_{b_{r,k}}w\|^2
+k\|h\nabla_{b_{r,\ell}}w\|^2
+N\|h\nabla_{b_{r,c}}w\|^2\right).
\tag{36}
$$

Each canonical internal form is nonnegative on its kinematic factor. Its ordinary kinetic part is bounded by that form plus $Chs\,j^{3/2}B\|w\|^2$ for a block of rank $j$. The relative center has no Yukawa term. Multiplying these separate bounds by the weights in (36) proves

$$
\boxed{\ \mathcal K_{\rm an}[w]
\le CNq_{\rm slow}[w]+C\|w\|^2.\ }
\tag{37}
$$

The constant uses $k\le K$ and $hsN^{3/2}\le C$. Thus the large bulk's order-one ordinary kinetic energy has weight $k$, while weight $N$ occurs only for the fixed-rank block and the free relative center. In particular (33) yields

$$
\mathcal K_{\rm an}[u_M]
\le C\left(N\mathcal Q+(1+M/N)\mathcal M\right).
\tag{38}
$$

The harmless term $N\lambda\mathcal M$ has been absorbed into $C\mathcal M$.

## Gaussian localization of the derivative remainder

The following estimate supplies the moving-window step:

$$
\boxed{
\|R_{\rm der}u_M\|^2
\le CM\frac h s
\left[\mathcal K_{\rm an}[u_M]+hkN^2\|u_M\|^2\right]
\le CM\frac h s
\left[N\mathcal Q+(1+M/N)\mathcal M\right].
}
\tag{39}
$$

Its proof is an integrated estimate for the actual moving cutoff. It does not apply a vacuum covariance to unrelated pointwise derivative vectors.

Keep $b_e$ fixed and localize only $b_\perp=(b_r)_{r\ne e}$ by the normalized Gaussian family

$$
\chi_z(b_\perp)=(\pi h)^{-D_\perp/4}
\exp\left(-\frac{|b_\perp-z|^2}{2h}\right),
\qquad \int\chi_z(b_\perp)^2\,dz=1.
\tag{40}
$$

The coefficients of $R_{\rm der}$ depend only on $b_e,t$, so its exact scalar IMS identity gives

$$
\|R_{\rm der}w\|^2
\le\int\|R_{\rm der}(\chi_zw)\|^2\,dz.
\tag{41}
$$

At each center $(b_e,z)$, freeze the bosonic number $\mathcal N_{b,z}$ of the fast Gaussian normal form. Fourier transformation in $b_\perp$ is now legitimate with this fixed number operator. The exact CAR square of $R_{\rm der}$ reduces its symbol to $K_e^{-1}\sum_{r\ne e}[t_r,\xi_r]$. The Hilbert–Schmidt coefficient bound and (35) give

$$
\begin{aligned}
\|R_{\rm der}\psi\|^2
\le C\frac h s\,\mathcal P(\rho_z,g^{-1})
\sum_\mu w_\mu
\|(\mathcal N_{b,z}+1)^{1/2}h\partial_\mu\psi\|^2,
\end{aligned}
\tag{42}
$$

where $w_\mu$ are exactly the weights $\ell,k,N$ in (36), $\rho_z=1+|(b_e,z)|/g$, and $\mathcal P$ is a fixed polynomial. Indeed a linear coordinate multiplier with coefficient matrix $A$ has squared norm bounded by $C\|A\|_{\rm HS}^2(\mathcal N_{b,z}+1)$ after the frozen normal-form transformation. This statement holds for all fast fermion states. Fourier transformation makes the slow momentum $\xi$ a single scalar covector and therefore retains the integrability relation between its components.

The frozen number can be compared with the moving one without a dimension loss. For any vector in total occupation at most $Q$ at $b$,

$$
\| (\mathcal N_{b,z}+1)^{1/2}w\|^2
\le C(Q+1)\mathcal P(\rho_b,\rho_z,g^{-1})
\left(1+\|L_z-L_b\|_{\rm HS}^2\right)\|w\|^2.
\tag{43}
$$

To prove this, let $\Sigma_b$ be the pure Gaussian covariance and choose the positive symplectic matrix $S_b=(2\Sigma_b)^{1/2}$. The covariance formula, and the resolvent formulas for matrix square roots and inverses, give Hilbert–Schmidt Lipschitz bounds with constants polynomial in the displayed condition numbers. Hence the creation block $\beta_{zb}$ of the Bogoliubov transformation between $S_b$ and $S_z$ satisfies

$$
\|\beta_{zb}\|_{\rm HS}
\le\mathcal P(\rho_b,\rho_z,g^{-1})\|L_z-L_b\|_{\rm HS},
\tag{44}
$$

while its annihilation and creation blocks have polynomial operator bounds. Apply $a_z=\alpha_{zb}a_b+\beta_{zb}a_b^*$ to a vector with bosonic occupation at most $Q$. The annihilation part costs $CQ$, and the creation part costs $C\|\beta_{zb}\|_{\rm op}^2Q+C\|\beta_{zb}\|_{\rm HS}^2$. This proves (43), including for vectors entangled with all fermions.

For fixed $b_e$, the coefficient $L_z-L_b$ is exactly linear in $z-b_\perp$: the only variable blocks are $K_e^{-1}K_r$ and $K_r/g$. Under the Gaussian in (40),

$$
\mathbb E|z-b_\perp|^2\le ChD_\perp\le C,
\qquad
\mathbb E\|L_z-L_b\|_{\rm HS}^2\le ChNm\le C.
\tag{45}
$$

All fixed moments obey the same uniform type of bound, by Gaussian moment estimates. The component gap is unchanged because $b_e$ is never moved. The polynomial factors in (43) are therefore integrable with constants independent of $N$.

For $w=u_M$, both $w$ and every $\partial_{b_\perp}w$ lie in moving occupation at most $CM+2$, by (31)–(32). Thus so do the derivatives of $\chi_zw$. Insert (43) into (42), use (41), and integrate $z$. The derivatives falling on $w$ give $CM(h/s)\mathcal K_{\rm an}[w]$. For a derivative falling on the Gaussian, $h\partial_\mu\chi_z=-(b_\mu-z_\mu)\chi_z$. Its weighted Gaussian moment is bounded by

$$
Ch\sum_\mu w_\mu\le ChkN^2.
\tag{46}
$$

The extra fixed polynomial moments in (43) change only the constant. Equations (38), (41)–(46) prove (39), with linear dependence on $M$. This is where slow derivative integrability and the small-block rank are both needed.

## Capture and physical slow energy

Apply $A_M$ to the full selected-charge equation (7), commute the canonical slow charge through it, and use the exact shielding (34). The resulting equality is

$$
(E+D_{s,v})u_M
=A_MUQ_vU^{-1}u+[D_{s,v},A_M]u
-A_MR_{m der}u_{M'}
-A_M(R_{m curv}+h\mathcal C_v)u.
\tag{47}
$$

The spatial cutoff (3) is used only on the original vector in the final term. No spatial support is asserted for $u_M$. Equations (11), (27), (31), and (39) give, for $1\le M\le\sqrt s$ and $M'=C_1(M+1)$,

$$
\|(E+D_{s,v})u_M\|^2
\le C\left[\mathcal Q+Mh\mathcal M
+M\frac h s\bigl(N\mathcal Q+(1+M/N)\mathcal M\bigr)\right]
\le C(\mathcal Q+Mh\mathcal M).
\tag{48}
$$

Use (23) once more, now on the actual output $u_M$, and choose $M=\sqrt s$. Since $Mh=\lambda s^{-1/2}$ and $\kappa_N\le Cs^{-1/2}$,

$$
\boxed{\quad
\|Eu_{\sqrt s}\|^2+\|D_{s,v}u_{\sqrt s}\|^2
\le C\left(\mathcal Q+\lambda s^{-1/2}\mathcal M\right).
\quad}
\tag{49}
$$

The fast gap (9) controls the orthogonal complement of this output. Its discarded input norm is controlled by (30). Combining the two proves the first inequality of (4).

Since $A_M$ equals one at fast energy zero, $J_v^*u_M=\eta$ exactly. The accepted neutral equivariant section gives the distributional contraction formula

$$
J_v^*D_{s,v}u_M
=D_{s,v}^{\rm phys}\eta+h\,c_v(A)\eta
+J_v^*D_{s,v}(1-P_v)u_M.
\tag{50}
$$

The normal derivative row is bounded by $Ch\sqrt{Nm}$, from the preceding Casimir connection estimate. The fixed-gap global Berry covector is bounded by $Cm$. Consequently

$$
\|D_{s,v}^{\rm phys}\eta\|
\le\|D_{s,v}u_M\|+Ch(\sqrt{Nm}+m)\|u\|.
\tag{51}
$$

The original Gauss law and the even neutral fast section imply that $\eta$ is an ordinary physical slow vector. Therefore its selected slow charge squares to the canonical two-block Hamiltonian including the free relative center. Equations (10), (49), and (51) prove the second inequality of (4). The distributional identity with an $L^2$ right side also places $\eta$ in the canonical slow charge domain; a second derivative or slow eigenvector premise is unnecessary.

## Domain and remaining task

All estimates first hold on compact slice cores inside the true gap chart. The original scalar observations preserve the physical form domain and a native Dirichlet trace. Their exact slice representatives have residual $K_0$ equivariance. The estimates (23), (26)–(28) pass by form closure and give the separate fast and slow forms needed afterward. Smooth fiber functional calculus supplies (29)–(34); it preserves the gap and compact slow support. Gaussian localization moves only a comparison background in the eight perpendicular slow components, so it never crosses the component-gap boundary. The frozen Fourier argument applies after zero extension of the compact slow support. The moment bounds and (39) justify all subsequent contractions by closure.

The constants in (4) are uniform for fixed $K,g,B$. The present proof does not give a uniform theorem for a prescribed shrinking frequency threshold $a_N$. At each fixed $a>0$, however, it applies to the entire continuous frame and retains all output rotation types and both parities. No scalar angular sector, fast occupation sector, fermion vacuum, or internal gauge singlet was imposed on the original packet.

The result closes fixed-gap fast-line capture and supplies physical slow energy $O(h\sqrt s)$ for the actual retained coefficient. This energy still exceeds the original mass energy $O(h^{5/3})$. The exact projected charge retains its Berry and curvature terms and its controlled sources. A passage from this physical slow packet to internal spectral atoms, a mass-order coupled estimate, and a conclusion about the original positive point spectrum remain separate requirements.

The forty-ninth-batch [effective charge across a fixed gap](core-gap-effective-charge.md) improves the squared capture loss to $O_a(s^{-1})$ and the actual canonical slow energy to $O_a(h/s)$. Its linear internal-curvature estimate bounds the squared norm of the complete Berry, curvature and cubic-spin diagonal by $O_a(h^2)$ on the actual mass packet. An exact full-complement Schur correction also preserves mass-order energy, but its effective form is nonlocal and has not been identified with the canonical child Hamiltonian. The canonical mass-order transfer and the original spectral conclusion remain open.
