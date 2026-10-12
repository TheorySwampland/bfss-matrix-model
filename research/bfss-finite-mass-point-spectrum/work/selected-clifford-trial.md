# A selected Clifford trial

Sixteenth-batch continuation: [An exact selected charge cancellation](selected-charge-cancellation.md) proves that these selected Cartan multipliers are purely Clifford degree eight. It removes every derivative of the zero state from their energy and expresses the remaining cancellation as explicit signed multiplication expectations. The required $O(N^{-1})$ upper bound remains unproved.

Status: an exact reduction to a scalar radial trial in one selected Spin(9) irreducible copy of the physical slice Clifford orbit. Available copies have dimension 450, 1980, or 3900, so one controlled scalar profile supplies at least 256 orthogonal Dirichlet vectors. Transport within a single irreducible copy has a scalar norm factor, avoiding the matrix conditioning problem of transport of the whole orbit. The necessary scalar residual and cutoff estimates at the natural radius remain unproved. An explicit countermodel shows that the compressed charge identities, Spin(9) covariance, protected Gram rank, and a unique zero seed do not alone imply the desired low count. It is not a counterexample for the full BFSS operator. Written 2026-10-12; this derivation has not received a separate independent review.

Equations (36)--(49) give a second actual trial bound that needs no constant-rank interval. The $43/r$ second commutator isolates a charge remainder of norm at most $2752/r$, and the selected even trials cancel the chirality term exactly. The remaining sufficient premise is the explicit commutant cancellation norm in (47); the controlled error is already below $N^{-1}$ at natural radius.

## Selected result

Retain the polar half-density convention and physical slice orbit from [radial-trial-transport.md](radial-trial-transport.md):

$$
\Phi(r)=r^{(D-1)/2}\Omega(r\,\cdot),\qquad
E(r)=\operatorname{span}\{C_I\Phi(r)\},\qquad D=9(N^2-1).
\tag{1}
$$

Work on an interval $J\Subset(0,R)$ where the nonzero orbit has constant rank. Let $U(r):\mathbb C^k\to E(r)$ be its parallel isometric frame, with $U^*U'=0$, as constructed in the preceding note. The frame can also be chosen Spin(9) equivariant: the projection onto $E(r)$ and its parallel transport commute with physical rotations. Hence the rotation representation on $\mathbb C^k$ is independent of $r$.

There is a smooth isometric intertwiner $V(r):V_\pi\to\mathbb C^k$ for a Spin(9) irreducible representation of one of the following dimensions:

$$
d_\pi=450,\quad1980,\quad\text{or }3900.
\tag{2}
$$

The available choice depends on which ground-state Schmidt branch is nonzero on $J$. A scalar phase makes $V^*V'=0$. Below we construct a real scalar $s_\pi(r)$ and a nonnegative scalar $\varrho_\pi(r)$ such that, for every $h\in C_c^\infty(J)$ and $z\in V_\pi$,

$$
\begin{aligned}
\|\mathcal U^{-1}(hUVz)\|^2
&=\|z\|^2\int_J|h|^2\,dr,\\
q_H[\mathcal U^{-1}(hUVz)]
&=\|z\|^2\int_J\left[
\frac12|h'+s_\pi h|^2
+\varrho_\pi|h|^2\right]dr.
\end{aligned}
\tag{3}
$$

Here $\mathcal U$ is the polar unitary map, rather than the orbit frame $U$. All trial vectors in (3) belong to the physical Dirichlet form domain in $B_R$. For nonzero $h$, equation (3) proves

$$
\boxed{
\lambda_{256}^D(R)
\leq\lambda_{d_\pi}^D(R)
\leq
\frac{\displaystyle\int_J\left[
\frac12|h'+s_\pi h|^2+\varrho_\pi|h|^2\right]dr}
{\displaystyle\int_J|h|^2\,dr}.
}
\tag{4}
$$

This uses one irreducible copy, not the trace of the complete Clifford orbit. Its dimension is smaller than the orbit rank, and it does not contain the singlet zero-state seed. The complete-orbit obstruction in the preceding note therefore does not apply to (4).

## Irreducible copy

The angular Clifford factor is $S_{256}$, with

$$
S_{256}|_{\operatorname{Spin}(9)}=V_{44}\oplus V_{84}\oplus V_{128}.
\tag{5}
$$

This is the branching identity already sourced and used in [radial-clifford-trial.md](radial-clifford-trial.md). The singlet slice has a reduced density $a_{44}I_{44}\oplus a_{84}I_{84}\oplus a_{128}I_{128}$. Wherever $a_j>0$, its Schmidt partner space contains one smoothly varying copy $M_j(r)\cong V_j^*$. Thus

$$
V_j\otimes M_j(r)\subset E(r)
\tag{6}
$$

contains the Cartan component of highest weight $2\lambda_j$. The three representations are self-dual, and the Cartan component occurs with multiplicity one within the tensor product in (6).

For clarity, its dimension can be computed without a tensor-product table. In orthonormal weight coordinates for $B_4$, the three highest weights and their doubles are

$$
\begin{array}{c|c|c|c}
j&\lambda_j&2\lambda_j&\dim V_{2\lambda_j}\\ \hline
44&(2,0,0,0)&(4,0,0,0)&450\\
84&(1,1,1,0)&(2,2,2,0)&1980\\
128&(3/2,1/2,1/2,1/2)&(3,1,1,1)&3900.
\end{array}
\tag{7}
$$

With $\rho=(7/2,5/2,3/2,1/2)$, these values follow from the $B_4$ Weyl product

$$
\dim V_\lambda
=\prod_{i=1}^4\frac{\lambda_i+\rho_i}{\rho_i}
\prod_{i<j}
\frac{(\lambda_i+\rho_i)^2-(\lambda_j+\rho_j)^2}
{\rho_i^2-\rho_j^2}.
\tag{8}
$$

The highest-weight tensor produces the required irreducible copy. Its multiplicity in the rest of $E(r)$ may be larger; the construction selects one copy, and the transport below may mix equivalent copies. It always preserves its dimension and rotation type.

No lower bound on $a_j$ uniform in $N$ is used to prove existence and orthonormality on a fixed compact subinterval. Small Schmidt values can still worsen the resulting radial or angular coefficients. Neither a rank-uniform regular interval nor a uniform bound for those coefficients follows from the branching argument.

## Common charge completion

For the full parallel orbit frame, use the finite matrices from [radial-trial-transport.md, equation (22)](radial-trial-transport.md):

$$
q_H[\mathcal U^{-1}(Uf)]
=\int_J\left[
\frac12\|f'+S_\alpha f\|^2
+\langle f,R_\alpha f\rangle
\right]dr,
\qquad R_\alpha\geq0.
\tag{9}
$$

Here $S_\alpha=i\sqrt2\,c_\alpha a_\alpha$ is Hermitian, $a_\alpha=U^*A_\alpha U$, and $c_\alpha=U^*C_\alpha U$ is constant. Each charge gives the same physical form. Averaging over the sixteen charge labels and completing the square gives

$$
\begin{aligned}
\overline S&=\frac1{16}\sum_\alpha S_\alpha,\\
\mathcal R&=\frac1{16}\sum_\alpha R_\alpha
+\frac1{32}\sum_\alpha(S_\alpha-\overline S)^2\geq0,\\
q_H[\mathcal U^{-1}(Uf)]
&=\int_J\left[
\frac12\|f'+\overline Sf\|^2
+\langle f,\mathcal Rf\rangle\right]dr.
\end{aligned}
\tag{10}
$$

The variance term retains the incompatibility of cancelling different charges with a single coefficient derivative. It must not be omitted merely because the sixteen integrated forms agree.

Both $\overline S$ and $\mathcal R$ commute with Spin(9). To see this explicitly, the compressed $a_\alpha$ and $c_\alpha$ transform in the real spinor $16$, so $\sum_\alpha c_\alpha a_\alpha$ is invariant. Also $\{a_\alpha,c_\alpha\}=0$ gives $S_\alpha^2=2a_\alpha^2$. Consequently

$$
\mathcal R
=\frac1{16}\sum_\alpha(R_\alpha+a_\alpha^2)
-\frac12\overline S^2.
\tag{11}
$$

The first residual sum is invariant because its defining normal charge maps transform linearly in the charge label. Equation (11) proves invariance of the remaining terms as well, while the first expression in (10) proves positivity.

The seed coefficient $f_0=U^*\Phi$ satisfies

$$
f_0'+\overline Sf_0=0,\qquad \mathcal Rf_0=0.
\tag{12}
$$

Indeed, each actual charge annihilates $\Phi$, so all sixteen square terms and normal charge images vanish pointwise on this coefficient. The coefficient is a rotation singlet; (12) does not supply a nontrivial irreducible kernel of $\mathcal R$.

## Scalar selected form

Fix a smooth isometric intertwiner $V$ for an irreducible copy $\pi$. Schur's lemma makes $V^*V'$ a purely imaginary scalar multiple of the identity. After removing this scalar connection by a phase, $V^*V'=0$. Define

$$
\begin{aligned}
V^*\overline S V&=s_\pi I_{d_\pi},\\
T_\pi&=(1-VV^*)(V'+\overline SV),\\
V^*\mathcal RV&=r_\pi I_{d_\pi},\\
T_\pi^*T_\pi&=t_\pi^2 I_{d_\pi},\qquad
\varrho_\pi=r_\pi+\frac12t_\pi^2.
\end{aligned}
\tag{13}
$$

These are scalar identities because every map displayed is equivariant. Here $s_\pi$ is real, $r_\pi\geq0$, and $t_\pi^2\geq0$. The map $T_\pi$ is the defect between the motion of the selected copy and transport by the averaged charge connection. It is a distinct cost from the normal motion of the complete orbit, which is already included in $\mathcal R$.

For $f=hVz$,

$$
f'+\overline Sf
=V(h'+s_\pi h)z+hT_\pi z.
\tag{14}
$$

The two terms are orthogonal. Substitution in (10) proves (3). The identity holds for all $z$, including linear combinations, so the energy form on the entire $d_\pi$-dimensional trial space is the stated scalar times its Gram matrix. This is stronger than separately bounding the energies of a chosen basis.

On the compact support of $h$, the angular frame $UV$ is smooth and physical. Its inverse polar image is in $H^1_c(B_R;F_N)$. The compact-annulus approximation and gauge averaging used in the preceding notes therefore give the physical Dirichlet form domain. Pointwise isometry gives an exact Gram matrix $(\int|h|^2)I_{d_\pi}$, and min--max proves (4).

## Irreducible transport

The selected-copy defect $T_\pi$ can be removed by a finite-dimensional evolution without assuming it is small. Starting with any equivariant isometric copy at one radius, solve

$$
V'=-(1-VV^*)\overline S V.
\tag{15}
$$

This smooth matrix equation preserves isometry, $V^*V'=0$, and equivariance. It exists throughout every compact regular interval on which the coefficients are smooth. By definition it makes $T_\pi=0$, hence

$$
\varrho_\pi=r_\pi
=\frac1{d_\pi}\operatorname{Tr}(V^*\mathcal RV).
\tag{16}
$$

It does not preserve a chosen low spectral subspace of $\mathcal R$ unless an additional compatibility condition holds. Following instantaneous low residual eigenvectors instead generally restores the defect $t_\pi^2/2$.

Let $w_\pi>0$ solve

$$
w_\pi'=-s_\pi w_\pi.
\tag{17}
$$

Then $W=w_\pi V$ satisfies $W'=-\overline S W$ and

$$
W^*W=w_\pi^2 I_{d_\pi}.
\tag{18}
$$

Thus the nonunitary transport has only one scalar norm factor on an irreducible copy. Its matrix condition number within that copy is exactly one. The remaining growth cannot be discarded: it affects the scalar radial measure.

Taking $h=\chi w_\pi$ in (4), with real $\chi\in C_c^\infty(J)$, gives

$$
\boxed{
\lambda_{256}^D(R)
\leq
\frac{\displaystyle\frac12\int_J|\chi'|^2w_\pi^2\,dr
+\int_J\chi^2w_\pi^2r_\pi\,dr}
{\displaystyle\int_J\chi^2w_\pi^2\,dr}.
}
\tag{19}
$$

The denominator is positive for nonzero $\chi$, and no condition number of a $256$-dimensional Gram matrix remains. Equation (19) is an actual physical trial theorem, conditional on the chosen regular interval and the resulting coefficients. It is not a bound for the coefficients themselves.

For intervals of width comparable to $\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6}$ at radius $R_N=C_0\mathfrak s_N$, a sufficient new premise is

$$
\frac{\int|\chi_N'|^2w_{\pi,N}^2}
{\int\chi_N^2w_{\pi,N}^2}=O(N^{-1}),
\qquad
\frac{\int\chi_N^2w_{\pi,N}^2r_{\pi,N}}
{\int\chi_N^2w_{\pi,N}^2}=O(N^{-1}).
\tag{20}
$$

For example, a fixed-shape cutoff with $|\chi_N'|\leq L/\mathfrak s_N$ has the first bound if its transition-to-retained ratio for the scalar measure $w_{\pi,N}^2dr$ is $O(N^{2/3})$. This is a different measure from the ground radial density, and no estimate for it is proved here. Equations (19)--(20) would give $\lambda_{256}^D(R_N)=O(N^{-1})$ without requiring the complete zero-state Clifford orbit to have low trace.

## Insufficiency of compressed algebra

There is no forced low multiplicity of $\mathcal R$ coming just from the compressed identities, the branching in (5), and a Clifford-cyclic singlet seed. The following construction also shows why allowing arbitrary radial excitations does not repair that implication.

Let

$$
\mathcal E=S_{256}\otimes V_{44}^*,\qquad
\Gamma|_{S_+}=1,\quad\Gamma|_{S_-}=-1,
\qquad S_+=44\oplus84,\quad S_-=128.
\tag{21}
$$

The Clifford generators $c_\alpha$ act on the first factor and anticommute with $\Gamma$. The normalized invariant tensor

$$
x=\frac1{\sqrt{44}}\sum_{j=1}^{44}e_j\otimes e^j,
\qquad P_x=|x\rangle\langle x|
\tag{22}
$$

has $\Gamma x=x$ and is Clifford-cyclic in $\mathcal E$. Its orbit rank is exactly $11264$, and its 44 nonzero Schmidt eigenvalues are all $1/44$. In particular, the protected Gram property holds without small eigenvalues in its nonzero block.

Use a second identical copy of $\mathcal E$ as the normal space. Fix $\kappa>0$, put $K=\kappa I$, $a=\kappa/\sqrt2$, and $b=\sqrt3a$. Define normal charge maps

$$
\begin{aligned}
Z_\alpha&=(-ia+b\Gamma)c_\alpha+(ia+b)[c_\alpha,P_x],\\
D_\alpha&=Z_\alpha+ia c_\alpha
=b\Gamma c_\alpha+(ia+b)[c_\alpha,P_x].
\end{aligned}
\tag{23}
$$

The normal copy carries the same Clifford action. The identities

$$
\{D_\alpha,c_\alpha\}=0,
\qquad
Z_\alpha c_\alpha+c_\alpha Z_\alpha=-i\sqrt2 K
\tag{24}
$$

hold directly. Put $y=c_\alpha x$. The vectors $x,y$ are orthonormal because they have opposite chirality, and

$$
Z_\alpha x=0,\qquad
Z_\alpha y=-2iax.
\tag{25}
$$

On their invariant orthogonal complement, $Z_\alpha=(-ia+b\Gamma)c_\alpha$. Hence

$$
\boxed{R_\alpha=Z_\alpha^*Z_\alpha=2\kappa^2(I-P_x).}
\tag{26}
$$

The paired residual identity from the transport note holds exactly; more explicitly,

$$
D_\alpha^*D_\alpha
=\frac{3\kappa^2}{2}I-\kappa^2(P_x+c_\alpha P_xc_\alpha),
\qquad
R_\alpha+c_\alpha R_\alpha c_\alpha
=K^*K+2D_\alpha^*D_\alpha.
\tag{27}
$$

These formulas are linear in the charge generator. Replacing $c_\alpha$ by $c(v)=\sum v_\alpha c_\alpha$ gives $Z(v)^*Z(v)=2\kappa^2|v|^2(I-P_x)$ for every real $v$. Polarization therefore retains the mixed compressed charge-form identities, not just the equality of sixteen diagonal forms. Spin(9) covariance is retained because $P_x$ and $\Gamma$ are invariant.

To include radial evolution, choose any real smooth $s(r)$ and set

$$
S_\alpha=s\Gamma,
\qquad a_\alpha=-\frac{i}{\sqrt2}s c_\alpha\Gamma.
\tag{28}
$$

The $a_\alpha$ are Hermitian and anticommute with their Clifford generator. A concrete moving embedding into $\mathcal E\oplus\mathcal E$ is

$$
U(r)z=(\cos(\kappa r)z,\sin(\kappa r)z),
\qquad
N(r)z=(-\sin(\kappa r)z,\cos(\kappa r)z).
\tag{29}
$$

It has $U'=\kappa N$ and $U^*U'=0$. In this moving decomposition, the angular matrix

$$
A_\alpha(r)=
\begin{pmatrix}a_\alpha&D_\alpha^*\\D_\alpha&0\end{pmatrix}
\tag{30}
$$

is Hermitian and anticommutes with the ambient radial Clifford generator. For the corresponding formal charge $-ic_\alpha\partial_r/\sqrt2+A_\alpha$,

$$
Q_\alpha(Uf)
=-\frac{i}{\sqrt2}Uc_\alpha(f'+s\Gamma f)+NZ_\alpha f.
\tag{31}
$$

Thus all real charge directions give the same compressed form, with the expected $|v|^2$ factor:

$$
\boxed{
q_{\mathrm{model}}[f]
=\int\left[
\frac12\|f'+s\Gamma f\|^2
+2\kappa^2\|(I-P_x)f\|^2\right]dr.
}
\tag{32}
$$

Its local zero seed is $f_0=\exp(-\int s)\,x$, annihilated by every restricted charge. Here $\overline S=s\Gamma$ and $\mathcal R=2\kappa^2(I-P_x)$, so the only zero residual direction is the singlet. Every selected nontrivial rotation copy has $r_\pi=2\kappa^2$.

The failure of low multiplicity persists for the entire compressed radial operator. Take $s(r)=\mu(r-r_0)$ with $\mu>0$. On the full radial line the operator represented by (32) is

$$
H_{\mathrm{model}}
=-\frac12\partial_r^2+\frac12\mu^2(r-r_0)^2
-\frac\mu2\Gamma+2\kappa^2(I-P_x).
\tag{33}
$$

Its spectra in the seed line, the remaining positive-chirality space, and the negative-chirality space are, respectively,

$$
\mu n,\qquad \mu n+2\kappa^2,\qquad
\mu(n+1)+2\kappa^2,
\qquad n=0,1,2,\ldots.
\tag{34}
$$

It has a unique Gaussian zero mode and gap $\min(\mu,2\kappa^2)$. Restricting its form to any interval by zero extension and applying min--max gives

$$
\boxed{
\lambda_{256}^D(H_{\mathrm{model}};J)
\geq\lambda_2^D(H_{\mathrm{model}};J)
\geq\min(\mu,2\kappa^2).
}
\tag{35}
$$

The interval can have arbitrarily large length, and $r_0$ can be placed inside an annulus at any chosen radius. Consequently the compressed identities also permit a gap that does not fall when the annular width grows.

This construction is deliberately limited to an insufficiency statement. The ambient completion (30) does not establish a common square for all charges on the complementary space. It does not realize the full BFSS angular differential operator, its homogeneous coefficients, its gauge geometry, or the separate $43/r$ bound for $[\{Q_\alpha,C_\beta\},C_\gamma]$ in the original Clifford trial. It proves that the compressed identities, covariance, branching, cyclicity, and unique zero seed alone cannot force the desired low count. A further restriction from that actual second-commutator estimate, the full BFSS charge algebra, or the actual zero-state profile could still do so.

## Actual Clifford twirl

The actual $43/r$ second-commutator bound does improve the selected trial estimate. It isolates a bounded remainder in the charges, while retaining an explicit leading cancellation problem. This uses the BFSS bound omitted by the countermodel above.

On the physical annular smooth core, let

$$
\mathbb E(B)=2^{-16}\sum_I C_I B C_I^*,
\qquad \Gamma=C_1\cdots C_{16}.
\tag{36}
$$

The finite average maps operators into the commutant of the Clifford matrix algebra; it can be applied to the differential operators here on their common local core. Define

$$
\begin{aligned}
N_{\alpha\beta}&=\{\widetilde Q_\alpha,C_\beta\},\\
D_{\alpha\beta}&=\frac12\mathbb E(N_{\alpha\beta}),\\
T_\alpha&=\mathbb E(\Gamma\widetilde Q_\alpha).
\end{aligned}
\tag{37}
$$

Every $D_{\alpha\beta}$ and $T_\alpha$ commutes with every Clifford generator. The exact diagonal identity and off-diagonal antisymmetry give

$$
D_{\alpha\alpha}=-\frac{i}{\sqrt2}\partial_r,
\qquad D_{\alpha\beta}=-D_{\beta\alpha}\quad(\alpha\ne\beta).
\tag{38}
$$

There is a physical multiplication remainder $\mathcal E_\alpha$ such that

$$
\boxed{
\widetilde Q_\alpha
=\sum_{\beta=1}^{16}C_\beta D_{\alpha\beta}
+\Gamma T_\alpha+\mathcal E_\alpha,
\qquad
\|\mathcal E_\alpha(X)\|\leq\frac{2752}{r}.
}
\tag{39}
$$

Here is a direct bound with nonoptimized constants. The average Clifford word length is eight. The actual estimate $\|[N_{\alpha\beta},C_\gamma]\|\leq43/r$ therefore gives

$$
\|N_{\alpha\beta}-\mathbb E(N_{\alpha\beta})\|
\leq\frac{344}{r}.
\tag{40}
$$

Set $B_\alpha=\widetilde Q_\alpha-\sum_\beta C_\beta D_{\alpha\beta}$. Its anticommutator with $C_\gamma$ is the bounded difference in (40). Since $[\Gamma B_\alpha,C_\gamma]=\Gamma\{B_\alpha,C_\gamma\}$, another word average gives

$$
\|\Gamma B_\alpha-\mathbb E(\Gamma B_\alpha)\|
\leq\frac{8\cdot344}{r}.
$$

The average of $\Gamma C_\beta$ vanishes, so $\mathbb E(\Gamma B_\alpha)=T_\alpha$. Multiplication by $\Gamma$ proves (39). All first-order parts cancel in these differences; the initial second commutators are multiplication operators, so the stated bounds are local multiplication bounds, not estimates requiring control of an unbounded derivative of the test vector.

The large chirality term $\Gamma T_\alpha$ commutes with every even Clifford matrix. For an even matrix $A$, realized as a constant linear combination of the homogeneous multipliers $C_I$, the actual zero-charge equation consequently gives

$$
\boxed{
\widetilde Q_\alpha(A\Phi)
=\mathcal L_\alpha(A)
+(\mathcal E_\alpha A-A\mathcal E_\alpha)\Phi,
\qquad
\mathcal L_\alpha(A)
=\sum_\beta[C_\beta,A]D_{\alpha\beta}\Phi.
}
\tag{41}
$$

The commutant coefficients commute with $A$, and $A$ has no radial coefficient derivative. Equation (41) uses $\widetilde Q_\alpha\Phi=0$; it does not assume that the separate terms in (39) annihilate the zero state. The potentially large $\Gamma T_\alpha$ contribution cancels exactly. The remaining leading term retains cancellations among the diagonal radial derivative and all off-diagonal commutant coefficients.

## Selected cancellation bound

There is an implementation of (41) that needs no constant-rank radial interval. Fix any real annular $\chi\in C_c^\infty((0,R))$ with $m=\|\chi\Omega\|^2>0$. For each $j\in\{44,84,128\}$, choose a Hilbert--Schmidt isometric embedding of the Cartan component,

$$
z\longmapsto A_z\in\operatorname{End}(V_j)
\subset\operatorname{End}(S_{256}),
\qquad \operatorname{Tr}(A_z^*A_w)=\langle z,w\rangle.
\tag{42}
$$

Its dimension $d_j$ is respectively $450,1980,3900$. These matrices are even and have $\|A_z\|_{\mathrm{op}}\leq\|z\|$. Their physical realizations are smooth degree-zero Clifford multipliers. With $a_j(r)$ denoting the slice reduced-density coefficient,

$$
\langle A_z\Phi(r),A_w\Phi(r)\rangle
=a_j(r)\langle z,w\rangle,
\qquad
m_j=\int\chi^2a_j\,dr.
\tag{43}
$$

Thus the trial family $\chi A_z\Omega$ has Gram matrix $m_jI_{d_j}$. Zeros or rank changes of individual slice branches cause no domain problem because no division by $a_j$ occurs. The identity $m=\sum_j j m_j$ guarantees that at least one branch satisfies $m_j\geq m/256$.

For an orthonormal basis $e_a$ of this Cartan component, define its leading cancellation norm by

$$
\ell_j(\chi)^2
=\frac1{16d_j}\sum_{\alpha=1}^{16}\sum_{a=1}^{d_j}
\|\chi\mathcal L_\alpha(A_{e_a})\|^2.
\tag{44}
$$

The twirl is equivariant under rotations, since it is the normalized conditional trace of the Clifford matrix factor. Consequently the quadratic form $16^{-1}\sum_\alpha\|\chi\mathcal L_\alpha(A_z)\|^2$ is Spin(9) invariant on the irreducible component and equals $\ell_j(\chi)^2\|z\|^2$.

Let $b=\|\chi'\Omega\|$ and $c=\|\chi\Omega/r\|$, as in the original trial. The scalar cutoff commutator and (39)--(41) give

$$
\widetilde Q_\alpha(\chi A_z\Phi)
=\chi\mathcal L_\alpha(A_z)
-\frac{i\chi'}{\sqrt2}C_\alpha A_z\Phi
+\chi(\mathcal E_\alpha A_z-A_z\mathcal E_\alpha)\Phi.
\tag{45}
$$

The last two terms, measured in the normalized direct sum over the sixteen charges, have norms at most $(b/\sqrt2+5504c)\|z\|$. The common physical charge form and Minkowski's inequality therefore prove

$$
\boxed{
\lambda_{256}^D(R)
\leq
\frac{\left(\ell_j(\chi)+b/\sqrt2+5504c\right)^2}{m_j}
\quad\text{whenever }m_j>0.
}
\tag{46}
$$

This is a bound on the form throughout the selected trial space, with its exact Gram norm. For a branch with $m_j\geq m/256$, the right side is at most $256(\ell_j+b/\sqrt2+5504c)^2/m$.

At a fixed natural-scale annulus, $c^2/m=O(N^{-5/3})$. Thus the actual second-commutator remainder already lies below the desired $N^{-1}$ energy scale. A sufficient remaining premise for (46) is

$$
\frac{\ell_j(\chi)^2+b^2}{m}=O(N^{-1})
\quad\text{for a branch with }m_j\geq m/256.
\tag{47}
$$

Unlike the original full-word bound, (47) retains the combined commutant cancellation map instead of estimating its radial and mixed pieces separately by the full seed derivative. No bound for $\ell_j$ at the required scale is obtained here.

## Surviving cubic coefficient

The small remainder in (39) does not imply that the surviving commutant coefficients are small. This limitation is visible directly in the actual BFSS formula, without a substitute model. Use the real color bracket $[X,Y]=(XY-YX)/i$ and trace inner product from [Radial Clifford trial](radial-clifford-trial.md#convention-and-domain). The scalar cubic part of (37) is unchanged by the twirl:

$$
D_{\alpha\beta}^{\mathrm{cub}}
=\frac{3}{\sqrt2r}\sum_{i<j<k}
(\gamma^{ijk})_{\alpha\beta}\tau_{ijk},
\qquad
\tau_{ijk}=\langle[X_i,X_j],X_k\rangle.
\tag{48}
$$

It is homogeneous of degree two and commutes with the Clifford multipliers exactly, so its size is invisible to the $43/r$ second-commutator estimate. The diagonal $D_{\alpha\alpha}=-i\partial_r/\sqrt2$ is another surviving unbounded term. The actual ground equation constrains their sum with the other charge terms, not their separate norms.

Nor does the Cartan representation choice automatically annihilate (48). For a fixed charge label, put $v_{\alpha\beta}=D_{\alpha\beta}^{\mathrm{cub}}$ and $C(v_\alpha)=\sum_\beta v_{\alpha\beta}C_\beta$. This coefficient vector is real. Every $A$ in (42) is supported in one chirality of the Clifford factor. Therefore the two terms in $[C(v_\alpha),A]\Phi$ have opposite chirality and are orthogonal, giving pointwise

$$
\boxed{
\|[C(v_\alpha),A]\Phi\|^2
=|v_\alpha|^2\|A\Phi\|^2
+\|A C(v_\alpha)\Phi\|^2
\geq |v_\alpha|^2\|A\Phi\|^2.
}
\tag{49}
$$

The full map $\mathcal L_\alpha$ can still have cancellation between its cubic, fermionic, orbital, and radial terms. Equation (49) is not a lower bound on that sum or on the trial energy. It shows that the selected representation alone does not remove the actual scalar cubic coefficient. Establishing (47) requires a further BFSS-specific cancellation or control of its action on the actual zero state.

## Remaining question

The selected irreducible trial is a genuine alternative to the complete-orbit trace: it supplies at least 256 vectors from one scalar energy estimate, has an exact Gram matrix, and makes its transport conditioning scalar. The remaining input is suppression of the actual residual $r_{\pi,N}$ along the selected transport, together with the scalar weighted cutoff estimate in (20), or equivalent control of (4) when following an instantaneous low residual copy. The actual $43/r$ estimate also supplies the separate selected bound (46): its error is already below the natural-scale target, and its remaining premise is the explicit commutant cancellation in (47).

Neither branching nor the common zero seed establishes a low nontrivial irreducible residual branch. The countermodel isolates that logical gap without imposing a conclusion on BFSS. These results supply only a conditional upper Dirichlet count. They neither construct exact positive full-space eigenvectors nor establish finite positive mass accumulation, and Physics Atlas #70 remains unresolved.
