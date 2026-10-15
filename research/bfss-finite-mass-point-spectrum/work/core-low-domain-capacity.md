# Low-domain capacity with a physical Casimir observation

## Result

The actual low-domain output of the finite bulk tree admits a further observation whose image lies in the high fermion-Casimir sector, whose original Gram loss is paid by the already established whole-row energy, and whose capacity retains both spatial masks and the exact center-energy convolution. No commutation of the output density with its target Hamiltonian is needed. The new mathematical derivations are pending independent review.

The useful operator is the positive contraction

$$
C=F P F,
\tag{1}
$$

where $P$ is a genuine native product spectral projection and $F$ is the actual fermion-Casimir filter. The symmetric order in (1) matters. It makes the image lie in the desired Casimir sector while allowing $C^2\le C$ to preserve the local mask in the trace estimate. The filter is an internal matrix operator, not a scalar configuration multiplier.

For the actual tree map $Z$, a scalar support mask $WZ=Z$, and $b=\|Z\|_{\rm op}^2$, the new estimate is

$$
\boxed{
\operatorname{Tr}(Z^*C^2Z)
\le b\operatorname{Tr}(P W^2F^2P).
}
\tag{2}
$$

The right side is a genuine local Casimir-weighted native spectral trace. Its center convolution and a quantitative joint-radius estimate are derived below. These estimates improve the weights and constants in the earlier coarse $N^{3J}$ bound; fixed-radius free-center counting by itself does not provide a smaller general power of $N$.

## Actual output and domain

Use the normalization

$$
d_N=N^2-1,\qquad h=d_N^{-1},\qquad
a_N=\sqrt{d_N}\,N^{-1/6},\qquad
c_N=(d_NN^{1/3})^{-1},\qquad m=c_N/N.
\tag{3}
$$

The accepted finite bulk-radius tree and original observation ledger give an actual row $Z=(Z_\lambda)_\lambda$. Each target consists of finitely many genuine finite-rank child kernels, one ordinary physical bulk of rank $n=N-d$, and $J$ free nine-dimensional centers. The bounded integers $d,J$ and all geometric parameters are fixed before $N\to\infty$. Write

$$
\mathcal K_\lambda
=\mathcal G_\lambda\otimes
\mathcal H_{n,N}^D(\Omega_\lambda)
\otimes L^2(D_{c,\lambda};\mathcal F_{c,J}),
\qquad \dim\mathcal F_{c,J}=256^J,
$$
$$
H_\lambda=I\otimes L_{n,N}^D(\Omega_\lambda)\otimes I
 +I\otimes I\otimes\left(-\frac{h^2}{2}\Delta_{D_{c,\lambda}}^D\right),
\qquad g_\lambda=\dim\mathcal G_\lambda.
\tag{4}
$$

Both factors in the Hamiltonian are nonnegative actual physical forms. The bulk has its full Gauss constraint and Clifford space. The center Clifford factor is retained in full. There is no frozen scalar replacement for the interacting bulk.

The actual stopped low branch is radially cut away from the origin and has angular support $\rho\le2a$, where

$$
\rho(B)=\frac{\|\operatorname{col}(B_i)\|_{\rm op}}{|B|}.
\tag{5}
$$

Consequently one may use an enclosing annular native domain
$\Omega_\lambda=\{x_{0,\lambda}<|B|<x_{1,\lambda},\ \rho(B)<3a\}$, with a strict inner margin and the actual outer Dirichlet support. Core approximation by physical compactly supported vectors proves membership in this domain. The earlier zero-inner-radius low cone need not be treated as though it already were the annular domain of the Casimir theorem.

The new native Casimir theorem is stated at own rank. It applies here by the exact physical dilation

$$
y_n=(a_N/a_n)B,\qquad
L_{n,N}=(c_N/c_n)L_{n,n},\qquad
(c_n/c_N)Tm=T(n/N)m_n.
\tag{6}
$$

The angular ratio is unchanged. Thus its angular parameter is $a_c=3a/2$, and its own radial bounds are $(a_N/a_n)x_{i,\lambda}$. Because the rank loss and number of branches are bounded, these radii and the inherited fixed spectral gap have uniform fixed bounds for large $N$. This is an actual domain and parameter transfer, not a claim that a tree coefficient is spectrally truncated.

Let $V$ be the original closed subspace under study and let $A_0\le I$ be its original observation Gram. The accepted tree supplies, on $V$,

$$
0\le A_0-Z^*Z\le\delta_N I,
\qquad A_0\ge\eta I,
\qquad \int q_\lambda[Z_\lambda u]\,d\mu(\lambda)
\le E_Zm\|u\|^2,
$$
$$
\int\|Z_\lambda\|_{\rm op}^2\,d\mu(\lambda)\le B_Z<\infty.
\tag{7}
$$

Here $\eta>0$, $E_Z,B_Z$ are fixed and the allocated $\delta_N$ is explicit in the tree construction. For a full native counting problem the initial observation is the identity on its native spectral space. Equation (7), rather than a fictitious native spectral property of $Z_\lambda u$, is the input used below.

## Native Casimir input

The new [native Casimir dynamics](core-casimir-native-dynamics.md) proves the following operator statement on the actual annular low-domain bulk. Let $\mathcal C_{F,n}$ be the finite-dimensional fermion color Casimir, let $R_c=2x_1a_c$ in own coordinates, and choose a fixed sufficiently small $\kappa>0$. Set

$$
T_c=\frac{\kappa n^2}{R_c^2},\qquad
F=\zeta(\mathcal C_{F,n}/T_c),\qquad
\zeta=0\ \text{on }(-\infty,1/2],\quad
\zeta=1\ \text{on }[1,\infty),\quad 0\le\zeta\le1.
\tag{8}
$$

The source uses the doubled Hamiltonian $H_{\rm src}=-h_n^2\Delta+2\Phi+2U=2L_{n,n}^D$. Its fixed threshold is $E_{0,\rm src}=\gamma/4$, where $\gamma=625/(36x_1^2)$, and its smallness condition is $2\sqrt{1920\kappa}\le\gamma/4$. Thus use $E_0=E_{0,\rm src}/2$ in the present ordinary normalization. For $P_0=\mathbf1_{[0,E_0]}(L_{n,n}^D)$, the source theorem gives

$$
\|(I-F)P_0\|
+\|L_{n,n}^D(I-F)P_0\|
\le C\exp(-c n/a_c^2).
\tag{9}
$$

Its proof uses the radial Hardy gap, the actual low-Casimir Yukawa estimate and the exact Casimir bandwidth $34n$. It is a native theorem, including the Dirichlet domain. It does not borrow a global spectral property of a zero-extended native vector. In particular (9) also bounds the half-form norm and its norm adjoint. The finite-rank fermion operator $F$ is gauge invariant, commutes with scalar coordinate multipliers, and preserves the native physical form domain; it does not in general commute with the bulk Hamiltonian.

Extend $F$ by the identity on the finite kernels and centers. For fixed $T>0$ put

$$
P_\lambda=\mathbf1_{[0,Tm]}(H_\lambda).
\tag{10}
$$

Nonnegativity of the two summands in (4), their strong commutation, and (6) imply that the bulk spectral support of $P_\lambda$ lies below the fixed native threshold of (9) when $N$ is large. Hence, uniformly over the fixed branch family,

$$
\|(I-F_\lambda)P_\lambda\|\le\epsilon_N,
\qquad
\|H_\lambda^{1/2}(I-F_\lambda)P_\lambda\|
\le\epsilon_{g,N},
$$
$$
\epsilon_N+\epsilon_{g,N}\le C e^{-cN/a^2}.
\tag{11}
$$

For the second estimate, the bulk part follows from (9); the center part contributes at most $\sqrt{Tm}\epsilon_N$, since the center Hamiltonian commutes with $F$ and is at most $Tm$ on $P_\lambda$. No spectral assertion about the incoming $Z_\lambda u$ has been made.

## The positive observation

Define actual bounded maps

$$
C_\lambda=F_\lambda P_\lambda F_\lambda,
\qquad B_\lambda=C_\lambda Z_\lambda,
\qquad B=(B_\lambda)_\lambda.
\tag{12}
$$

Each $C_\lambda$ is self-adjoint, positive and at most the identity. Its image lies in the actual fermion-Casimir sector $\mathcal C_{F,n}>T_c/2$, because the leftmost filter vanishes on the complementary sector. It retains the physical native domain by (9). The output need not lie in $\operatorname{Ran}P_\lambda$ and need not retain the original exact mask after spectral filtering.

The noncommuting order is controlled directly:

$$
\begin{aligned}
C_\lambda-P_\lambda
&=(F_\lambda-I)P_\lambda F_\lambda
  +P_\lambda(F_\lambda-I),\\
\|C_\lambda-P_\lambda\|&\le2\epsilon_N,\\
\|C_\lambda^2-P_\lambda\|&\le4\epsilon_N.
\end{aligned}
\tag{13}
$$

The second term uses the adjoint of the first bound in (11). The last line uses $P_\lambda^2=P_\lambda$ and the norms of both contractions. Therefore

$$
0\le I-C_\lambda^2
\le I-P_\lambda+4\epsilon_NI.
\tag{14}
$$

For every actual native form vector $v$, the spectral theorem gives
$\|(I-P_\lambda)v\|^2\le q_\lambda[v]/(Tm)$. Summing (14) on the actual row yields the original-space positive Gram bound

$$
\boxed{
0\le A_0-B^*B
\le\left(\delta_N+E_Z/T+4\epsilon_N\right)I
\quad\text{on }V.
}
\tag{15}
$$

Only one whole-row spectral-tail payment occurs. It is not multiplied by the number of labels, centers or kernel branches. In particular, the conclusion is valid for $Z\Pi Z^*$ that does not commute with the target Hamiltonian.

The actual final form can also be bounded. For $v=P_\lambda F_\lambda Z_\lambda u$, (11) gives

$$
\begin{aligned}
\|H_\lambda^{1/2}F_\lambda v\|
&\le\|H_\lambda^{1/2}v\|
 +\|H_\lambda^{1/2}(F_\lambda-I)P_\lambda v\|\\
&\le(\sqrt{Tm}+\epsilon_{g,N})\|Z_\lambda u\|.
\end{aligned}
$$
$$
\boxed{
\int q_\lambda[B_\lambda u]\,d\mu(\lambda)
\le(\sqrt{Tm}+\epsilon_{g,N})^2\|u\|^2.
}
\tag{16}
$$

Thus the Casimir observation has a true mass-order physical output, while its energy constant is the chosen finite target cutoff $T$. It does not assert that $F$ is uniformly energy-contractive on arbitrary form-low inputs.

## Local capacity on the original space

Suppose the actual pre-filter output obeys

$$
W_\lambda Z_\lambda=Z_\lambda,
\qquad 0\le W_\lambda\le1,
\tag{17}
$$

where $W_\lambda$ is a scalar multiplier in bulk and center coordinates. It may be a characteristic mask, used only as a bounded norm multiplier. The actual ancestor constraints on the full bulk blocks, including their rank-weighted center means, are allowed. No differentiation of this mask is performed. Since $F_\lambda$ acts only on the fermion factor, $[W_\lambda,F_\lambda]=0$.

Set $b_\lambda=\|Z_\lambda\|_{\rm op}^2$. The support identity gives
$Z_\lambda Z_\lambda^*\le b_\lambda W_\lambda^2$. As $C_\lambda$ is a positive contraction, $C_\lambda^2\le C_\lambda$. Cyclicity of the finite spectral trace then proves

$$
\begin{aligned}
\operatorname{Tr}(B_\lambda^*B_\lambda)
&\le b_\lambda\operatorname{Tr}(C_\lambda W_\lambda^2C_\lambda)\\
&=b_\lambda\operatorname{Tr}(W_\lambda^2C_\lambda^2)\\
&\le b_\lambda\operatorname{Tr}(W_\lambda^2C_\lambda)\\
&=b_\lambda\operatorname{Tr}(P_\lambda W_\lambda^2F_\lambda^2P_\lambda).
\end{aligned}
\tag{18}
$$

This proves (2). The insertion of the final $P_\lambda$ changes no trace because $P_\lambda$ is a projection. The argument does not commute $P_\lambda$ with $F_\lambda$ or with $W_\lambda$, and does not replace a local trace by the rank of an intersection of noncommuting spectral subspaces.

Consequently, whenever the denominator is positive,

$$
\boxed{
\dim V\le
\frac{\displaystyle\int b_\lambda
\operatorname{Tr}(P_\lambda W_\lambda^2F_\lambda^2P_\lambda)\,d\mu(\lambda)}
{\eta-\delta_N-E_Z/T-4\epsilon_N}.
}
\tag{19}
$$

Apply (15) to an arbitrary finite orthonormal family in $V$ and sum (18). This proves (19) even when finiteness of the original space was not known in advance. The integral is the actual bounded-analysis trace; no dimension is assigned to a continuum of labels.

An approximate actual support can be retained with an explicit original-norm loss. Suppose instead that
$\int\|(I-W_\lambda)Z_\lambda u\|^2d\mu\le\varepsilon_s\|u\|^2$.
Replace $B_\lambda$ by $C_\lambda W_\lambda Z_\lambda$. Its capacity still satisfies the right side of (18), because $Z_\lambda Z_\lambda^*\le b_\lambda I$. Its original squared norm is at least

$$
\left(\sqrt{\eta-\delta_N-E_Z/T-4\epsilon_N}
-\sqrt{\varepsilon_s}\right)_+^2\|u\|^2.
\tag{20}
$$

Here the characteristic mask is again used only as a bounded observation. In fact no regularity of $W$ is required for the final form: the proof of (16) shows that $H_\lambda^{1/2}C_\lambda$ is bounded on the entire target Hilbert space with norm at most $\sqrt{Tm}+\epsilon_{g,N}$. Thus $C_\lambda W_\lambda Z_\lambda$ has the same whole-row bound (16), without differentiating $W$ or paying a new IMS cost. This conclusion concerns the filtered observation, not the unfiltered vector $W_\lambda Z_\lambda u$.

## Exact center convolution

Let $\phi_j(B)$ be a normalized physical bulk eigenbasis in $\Omega_\lambda$ with eigenvalues $\lambda_j$, and let $e_\ell(z)$ be a normalized scalar center Dirichlet eigenbasis in $D_{c,\lambda}$ with energies $\varepsilon_\ell$. Then the numerator integrand in (19) is exactly

$$
\boxed{
g_\lambda256^J
\sum_{\lambda_j+\varepsilon_\ell\le Tm}
\int W_\lambda(B,z)^2
\|F_\lambda\phi_j(B)\|^2
|e_\ell(z)|^2\,dB\,dz.
}
\tag{21}
$$

No bulk-Casimir simultaneous eigenbasis is assumed. The Casimir acts inside the norm $\|F\phi_j(B)\|^2$. This is the exact finite-dimensional spin weight of the local physical bulk spectral density.

For a bulk-only mask the formula reduces to the exact energy convolution

$$
g_\lambda256^J\sum_\ell
\operatorname{Tr}\left(
W_{B,\lambda}^2F_\lambda^2
\mathbf1_{[0,Tm-\varepsilon_\ell]}
(L_{n,N}^D(\Omega_\lambda))\right).
\tag{22}
$$

For $J$ equal center cubes $(-L_c,L_c)^{9J}$,
$\varepsilon_\ell=\pi^2h^2|\ell|^2/(8L_c^2)$, $\ell\in\mathbb N^{9J}$.
Each summand in (22) has the exact own-rank energy

$$
\frac{c_n}{c_N}(Tm-\varepsilon_\ell)
=\left[T\frac nN-
\frac{c_n\varepsilon_\ell}{c_Nm_n}\right]m_n,
\tag{23}
$$

and each bulk spatial radius is multiplied by $a_N/a_n$. Negative remaining energies give zero. The formula retains the energy spent by all center modes instead of bounding every summand by the bulk count at $Tm$.

## A joint-radius bound

Put $D=9J>0$. For any scalar center Dirichlet domain, define its local spectral density

$$
e_c(E;z)=\sum_{\varepsilon_\ell\le E}|e_\ell(z)|^2.
\tag{24}
$$

The Dirichlet heat kernel is bounded by the free Gaussian heat kernel. Indeed extend a nonnegative initial function by zero, compare its free heat solution with the Dirichlet solution by the parabolic maximum principle, and approximate a point mass. Hence for $t>0$,

$$
e_c(E;z)\le e^{tE}\sum_\ell e^{-t\varepsilon_\ell}|e_\ell(z)|^2
\le e^{tE}(2\pi h^2t)^{-D/2}.
$$

Optimizing at $t=D/(2E)$ proves, for $E>0$,

$$
\boxed{
e_c(E;z)\le k_Dh^{-D}E^{D/2},
\qquad k_D=\left(\frac{e}{\pi D}\right)^{D/2}.
}
\tag{25}
$$

The zero-energy case follows by a limit. The constant is explicit, though no sharp local Weyl constant is claimed. This proof works for an arbitrary Dirichlet center domain and does not require the mask to factor.

Define the actual center-slice volume of the squared mask by

$$
v_W(B)=\int W(B,z)^2\,dz.
\tag{26}
$$

Applying (25) directly to the exact sum (21) gives

$$
\boxed{
\operatorname{Tr}(P W^2F^2P)
\le g_\lambda256^J k_Dh^{-D}
\sum_j(Tm-\lambda_j)_+^{D/2}
\int v_W(B)\|F\phi_j(B)\|^2\,dB.
}
\tag{27}
$$

This is a local bulk Riesz mean with the genuine remaining center volume. It retains all ancestor-mask restrictions through $v_W$. Its bulk eigenvalues and eigenvectors remain those of the actual interacting native problem.

For a verified joint-radius support $|B|^2+|z|^2\le R^2$, or a mask supported there,
$v_W(B)\le\omega_D(R^2-|B|^2)_+^{D/2}$. Thus

$$
\boxed{
\operatorname{Tr}(P W^2F^2P)
\le g_\lambda256^J\omega_D k_Dh^{-D}
\sum_j(Tm-\lambda_j)_+^{D/2}
\int(R^2-|B|^2)_+^{D/2}\|F\phi_j(B)\|^2\,dB.
}
\tag{28}
$$

For a positive quadratic center metric $z^TM(B)z$ in place of $|z|^2$, the same argument replaces the volume factor by
$\omega_D\det M(B)^{-1/2}(R^2-|B|^2)_+^{D/2}$, whenever that is an actual support inequality. For an ancestor constraint written in rank-weighted center coordinates, this determinant must be computed in the trace-metric normalized coordinates. It is not discarded or declared one without the corresponding isometry.

The general estimate (27) applies to the actual masks already supplied by the tree. The simpler ball budget (28) is asserted only when that joint support has been proved for the chosen output; individual enlarged center boxes alone do not establish it.

For a branch with $J=0$, no center estimate is needed: its exact capacity is $g_\lambda\operatorname{Tr}(P_bW^2F^2P_b)$, and its center factor is one. No expression containing $D^{-1}$ or a zero-dimensional radius moment is used for that branch.

## The free-center power

The exact normalization gives

$$
h^{-D}m^{D/2}
=\left(\frac{d_N}{N^{4/3}}\right)^{D/2}
=N^{D/3}(1-N^{-2})^{D/2}
=N^{3J}(1-N^{-2})^{9J/2}.
\tag{29}
$$

Therefore a fixed positive center volume and a fixed positive fraction of the mass energy still produce the power $N^{3J}$ in (27) or (28). Energy convolution and radius loss can strongly reduce particular terms. They do not imply a smaller uniform power without an additional rank-dependent smallness of the weighted bulk Riesz mean, a shrinking center volume, or a vanishing remaining-energy fraction.

The matching elementary free-center example is quantitative. Let $Q_r=(-r,r)^D$ be a fixed cube contained in a fixed allowed center ball. Its scalar Dirichlet energies are $\pi^2h^2|\ell|^2/(8r^2)$, $\ell\in\mathbb N^D$. If $\delta>0$ is fixed and
$L_N=\lfloor r\sqrt{8\delta m}/(\pi h\sqrt D)\rfloor$, then every $\ell\in\{1,\ldots,L_N\}^D$ has center energy at most $\delta m$. Since $\sqrt m/h\asymp N^{1/3}$,

$$
\#\{\varepsilon_\ell\le\delta m\}\ge L_N^D
\ge c_{D,r,\delta}N^{3J}
\tag{30}
$$

for large $N$. Thus even a fixed joint-radius budget containing a bulk region and this center cube allows this free-center capacity. If an actual bulk mode with a spare energy fraction and positive local mass is present, it multiplies such center capacity. Equation (30) is a statement about the free target count, not a construction of an actual low-domain BFSS eigenstate. In particular it does not prove that the actual interacting capacity has this lower bound.

The same lower power holds for a local mask inside a larger native center cube. For $0<r<L_c$, its one-dimensional normalized sine modes obey

$$
\int_{-r}^{r}L_c^{-1}
\sin^2\!\left(\frac{\pi\ell(z+L_c)}{2L_c}\right)dz
=\frac r{L_c}-\frac{(-1)^\ell\sin(\pi\ell r/L_c)}{\pi\ell}
\ge\frac r{2L_c}
\tag{30a}
$$

for all sufficiently large $\ell$. Choose all $D$ coordinate indices in the upper half of the cube of indices used in (30). There are order $N^{3J}$ such modes, every one has a fixed positive mass in $(-r,r)^D$, and every one still has energy at most $\delta m$. Thus retaining a fixed positive center subset in a local trace does not generally eliminate the power either. The corresponding interacting lower bound remains conditional on actual bulk mass in the region allowing this center subset.

The precise possible compensations are visible in (27): if the available radius is $R_N$ and the spare energy fraction is $\delta_N$, the center scale is

$$
R_N^{9J}\delta_N^{9J/2}N^{3J}.
\tag{30b}
$$

For example, a verified radius $R_N\asymp h^{1/6}$ or a verified spare fraction $\delta_N\asymp N^{-2/3}$ makes this free-center scale bounded. A fixed positive radial exclusion of the bulk gives only a fixed volume improvement when the remaining center radius is still fixed and positive.

## Simultaneous removal of the minimal quadratic cone

The new [minimal-cone theorem](core-quadratic-minimal-cone.md), equations (19) and (23)–(25), supplies a further actual scalar observation. Its scope is any invariant native domain $\mathcal D\subset B_R$, including the annular low-cone domain in (4). It does not regard the native low-cone spectral space as a full-ball spectral space.

In own bulk coordinates put $\beta_n=n\rho^2-1$. Choose fixed $R_+>R$ and $0<\eta_0<\eta_1<\eta_2<1/9$ with

$$
R_+^3<\frac{81+(1-9\eta_2)^2/\eta_2}{16\sqrt2}.
\tag{31}
$$

Such a choice exists for every fixed $R$. Let $\chi_{\rm in}$ vanish for $x\le r_0$ and equal one for $x\ge2r_0$, with the latter radius inside the actual radial forbidden core. Let $\theta$ vanish below $\eta_0$ and equal one above $\eta_1$. The actual scalar multiplier is

$$
G=\chi_{\rm in}(x)\theta(\beta_n).
\tag{32}
$$

For a sufficiently small fixed native threshold and its projection $P_0$, the source proves

$$
\|(I-G)P_0\|+\|H_b^{1/2}(I-G)P_0\|
\le C e^{-c n^{3/2}}.
\tag{33}
$$

Choose the smaller of this threshold and the threshold in (9). The actual product projection (10) then obeys both estimates for large $N$. The multiplication operator $G$ commutes with $F$ and every scalar mask, preserves the native form domain, and is zero unless $x>r_0$ and $n\rho^2>1+\eta_0$. It does not remove the entire scale $\rho\asymp n^{-1/2}$.

The product filter $A=GF$ has the same norm and graph closeness. Here is a form argument that avoids commuting a Hamiltonian through the product. Write the actual bulk form as $H_b=H_{b,0}+Y_b$, where $H_{b,0}$ is the scalar nonnegative kinetic-plus-bosonic-potential form. The constant matrix $F$ commutes with $H_{b,0}$ and is contractive. The accepted full Yukawa bound on the fixed ball gives $\|Y_b\|\le C_R$. Therefore, for every physical native form vector,

$$
q_b[Fv]\le q_b[v]+2C_R\|v\|^2.
\tag{34}
$$

Use the exact identity
$(I-GF)P=(I-F)P+F(I-G)P$.
Equations (11), (33) and (34), together with the commuting nonnegative center factor, imply

$$
\|(I-A)P_\lambda\|
+\|H_\lambda^{1/2}(I-A)P_\lambda\|
\le\widehat\epsilon_N,
\qquad
\widehat\epsilon_N
=C\left(e^{-cN/a^2}+e^{-c'N^{3/2}}\right).
\tag{35}
$$

The exact inherited dilation (6) is used first, so the constants are uniform for the fixed bounded-rank-loss family. No generic angular-cutoff energy of size $h^2N$ is charged: the scalar source already controls its derivative on an exponentially unobserved region.

Now replace (12) by

$$
\widehat C_\lambda=A_\lambda P_\lambda A_\lambda,
\qquad\widehat B_\lambda=\widehat C_\lambda Z_\lambda.
\tag{36}
$$

All proofs (13)–(20) apply with $F$ replaced by $A$ and $\epsilon_N$ replaced by $\widehat\epsilon_N$. In particular the actual final image lies simultaneously in the native physical domain, in the Casimir sector $\mathcal C_{F,n}>T_c/2$, and in the spatial region $x>r_0$, $n\rho^2>1+\eta_0$. Its original Gram and capacity satisfy

$$
\boxed{
\begin{aligned}
0\le A_0-\widehat B^*\widehat B
&\le(\delta_N+E_Z/T+4\widehat\epsilon_N)I,\\
\operatorname{Tr}(\widehat B^*\widehat B)
&\le\int b_\lambda\operatorname{Tr}
\left(P_\lambda W_\lambda^2G_\lambda^2F_\lambda^2P_\lambda\right)
\,d\mu(\lambda).
\end{aligned}}
\tag{37}
$$

The same native form bound as (16) holds with the joint graph error from (35). The exact convolution (21) now contains $\|G_\lambda F_\lambda\phi_j(B)\|^2$. Likewise the joint-radius Riesz estimate (28) retains this full weight. This is an actual simultaneous spatial and Casimir observation, with the noncommuting native spectral projection still in its prescribed place.

The minimal-cone cutoff supplies neither an $N$-dependent shrinking center radius nor an $N$-dependent remaining-energy fraction. Its implication $n\rho^2>1+\eta_0$ is an operator-norm condition; no Frobenius-variance lower bound is inferred from it. The new weights in (37) therefore do not by themselves replace the interacting low-domain capacity by a bounded number.

At fixed $a_c$, the actual lower Casimir threshold in (8) is of order $n^2$. If an independently matched native target has the smaller angular domain $a_c=b n^{-1/3}$, the same source theorem is uniform there and the observed threshold becomes order $n^{8/3}$. This is a valid critical-scale variant of the present observation theorem. The fixed-$a$ tree does not establish capture in that shrinking domain merely by satisfying (37).

The additional variance observation in equations (26)–(31) of the minimal-cone source requires the actual stronger balanced support $\rho\le M/\sqrt n$, with fixed $M$. Its summed-family form statement is compatible with the original-space ledger here, but that balanced-cap capture is not an input of the general fixed-$a$ theorem. It is therefore not silently inserted as another weight in (37).

## Scope

The new conclusions are the positive physical Casimir observation (12)–(16), its exact original-space capacity (18)–(19), the noncommuting local convolution (21)–(23), the quantitative radius-weighted Riesz estimate (27)–(28), and the simultaneous minimal-cone/Casimir observation (35)–(37). They close the observation interface from the actual low-domain tree output into the specified physical spatial and Casimir region without spectral re-entry assumptions on that output. They do not yet estimate the resulting interacting weighted bulk density by a rank-uniform number, or by a number below 256.

The own-unit entry was reread in full. The existing unique helper supplied the new center local-density bound and free-center power estimate; its completed note was read in full. It also checked the new positive-observation and convolution formulas and identified the stronger bounded-filter form conclusion after (20), which is included. Both the complete new minimal-cone proof, including its separate balanced-cap variance continuation, and the complete new native Casimir proof were read. The latter is imported at the explicit operator and graph interface (9), with its factor-two normalization and exact own-to-inherited parameter transfer stated. No external source, numerical research calculation, extra descendant, other research unit, partner-local or partner-linked derivation, excluded material, old-file or index edit, git operation or forum action is used.

## Sixty-fifth-batch continuation

The sixty-fifth-batch continuation propagates the actual joint radius, restores all center support once, bounds the complete center-capacity series and retains exact mask-witness confinement, label budgets and the interacting bulk heat input. See the [new derivation](core-low-capacity-dynamics.md).
