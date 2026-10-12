# Shared child current

## Result

The actual $SU(4)$ $3+1$ and $2+2$ extractions admit a common $2+1+1$ comparison which retains the full interacting $SU(2)$ child. On a fixed regular shared collar, the frozen lowest projection factors exactly over the three terminal cross-block edges. Its energy is generally positive. The actual tree phases need not agree, but their difference has a curvature-controlled derivative. The composed binary compressed charge has a five-halves weighted diagonal error, and actual coefficients of the same physical eigenstate agree with weight three halves in the complete shared canonical charge graph.

This gives a finite comparison of the coarse differential neck currents with their common shared-child current. A mass-weighted convex Graf function is exactly ancestor-center-only on each coarse plateau and has a positive full center Hessian in the shared neck. A separate local estimate handles a positive $SU(2)$ point threshold in the eighteen shared center coordinates without any $SU(3)$ smoothing assumption.

The result is local to a fixed persistent pair and buffered shared collars. The deep $3+1$ source and propagation estimate, the full physical scalar-frame assembly across all persistent-pair choices, and the remaining child and coarse boundary currents are retained below. No full $SU(4)$ first moment is claimed. This is a new nineteenth-batch derivation, pending independent review; the preceding eighteen batches are inputs rather than objects of a new audit.

## Shared physical collar

Let $A$ be the persistent rank-two block and $B,C$ two rank-one blocks. Write their means as $p,b,c\in\mathbb R^9$, with $2p+b+c=0$, and let $Y$ be the entire traceless physical $SU(2)$ tuple in $A$. Use

$$
x=\frac{b-c}{\sqrt2},\qquad z=2p,\qquad
Z=(x,z),\qquad \rho=|Z|,
\qquad
\rho^2=2|p|^2+|b|^2+|c|^2.
\tag{1}
$$

The shared canonical product has charges and Hamiltonian

$$
D_{0,\alpha}=Q_{2,\alpha}+\Pi_2D_{Z,\alpha},
\qquad D_{0,\alpha}^2=H_2-\tfrac12\Delta_Z.
\tag{2}
$$

Choose the small Graf cone parameter $\delta>0$ used below first, then a positive separation ratio $\kappa\ll\delta$, and finally a sufficiently small $a=a(\kappa)>0$ with $a\ll\kappa$. This order leaves a nonempty buffered intersection of the shared collar and each coarse plateau's current support. All these parameters stay fixed. Work in the exterior collar

$$
\rho\ge R_0,\qquad |Y|\le a\rho,
\qquad \min\{|p-b|,|p-c|,|b-c|\}\ge\kappa\rho.
\tag{3}
$$

All uses of (3) have a larger collar with strict margins. A finite choice of spatial axes gives actual ordered axial charts on which the three selected center differences are at least $c_\kappa\rho$. Taking $a$ smaller preserves the corresponding operator interval separation after $Y_e$ is included in the rank-two block. No diagonalization of the tuple $Y$ is made.

The relevant binary trees are $((AB)C)$, $((AC)B)$, and $(A(BC))$. Their coarse types are $3+1$, $3+1$, and $2+2$, respectively. Each is refined only to the same terminal partition $A|B|C$; the child $A$ is not projected onto a bound state or split into two scalar leaves. The native relative-center coordinates of these trees are related to (1) by constant orthogonal Jacobi transformations.

Put

$$
\delta_Y^2=\sum_{i<j}\|[Y_i,Y_j]\|^2.
\tag{4}
$$

On (3), the canonical weighted kinetic and curvature estimate gives

$$
\|\rho^{-1/2}\nabla_Yv\|
+\|\rho^{-1/2}\delta_Yv\|
\le C_{\kappa,a}\bigl(\|D_0v\|+\|v\|\bigr)
\tag{5}
$$

for a localized shared coefficient $v$, with a larger-collar ordinary graph norm on the right. This follows by applying the canonical product form to a bounded approximation of $\rho^{-1/2}v$: the Yukawa lower bound is $-C|Y|$, and $|Y|\le a\rho$. It does not assert an unweighted bound on $\nabla_Yv$ from the charge form.

## Exact edge band

First use one common axial slice and set all descendant fast coordinates equal to zero. The background is

$$
\mathsf B_i=\operatorname{diag}(Y_i+p_iI_2,b_i,c_i).
\tag{6}
$$

The off-block real color space is the orthogonal sum

$$
\mathfrak n=\mathfrak n_{AB}\oplus\mathfrak n_{AC}
\oplus\mathfrak n_{BC}.
\tag{7}
$$

Each $K_i=\operatorname{ad}(\mathsf B_i)|_{\mathfrak n}$ preserves these three Hom spaces. So do $K_e^{-1}$ and the eliminated axial momentum $-K_e^{-1}\sum_{i\ne e}K_ip_{t_i}$. The exact frozen linear charge therefore separates into odd operators on disjoint edge fast Clifford and oscillator factors:

$$
E_\alpha=\widehat{\sum}_{e\in\{AB,AC,BC\}}E_{e,\alpha},
\qquad
\{E_{e,\alpha},E_{f,\alpha}\}=0\quad(e\ne f).
\tag{8}
$$

Here the hat denotes the graded tensor sum. Consequently

$$
H_f=\tfrac1{16}\sum_\alpha E_\alpha^2
=H_{AB}\boxplus H_{AC}\boxplus H_{BC}.
\tag{9}
$$

This is an identity for the actual frozen charge, including its axial gauge metric. It does not require the matrices $Y_i$ to commute. The two $2\times1$ edges use the actual common fast band of a rank-three $2+1$ cut; the $1\times1$ edge uses the ordinary rank-two pair band.

Let $e_e$ be the lowest edge eigenvalue, $P_e$ its projection, and $\Delta_e$ the gap above it. The [common-band curvature estimate](common-fast-band.md#curvature-of-the-frozen-ground-energy) and the ordered gap on (3) give

$$
e_e\le C_\kappa\delta_Y^2\rho^{-3},
\qquad e_{BC}=0,
\qquad \Delta_e\ge c_\kappa\rho.
\tag{10}
$$

For small $a$, $\delta_Y^2\le C|Y|^4\le Ca^4\rho^4$ puts every edge and every grouped ancestor band strictly inside its simple retained plateau. Each $P_e$ has rank one on its fast Hilbert space. Thus the isolated joint lowest eigenvalue and projection are exactly

$$
\boxed{
e_0=e_{AB}+e_{AC}+e_{BC},\qquad
P^0=P_{AB}\otimes P_{AC}\otimes P_{BC},\qquad
\Delta_0=\min_e\Delta_e.
}
\tag{11}
$$

Both binary groupings in question produce (11): one groups $AC,BC$ before $AB$, while the other groups $AB,AC$ before $BC$. This is associativity of the isolated lowest band. An arbitrary total-energy spectral cutoff of (9) need not factor into edge cutoffs. Also $e_0$ need not vanish, and the common line is not a simultaneous kernel of the sixteen $E_\alpha$.

## Actual phase and diagonal

The projectors in (11) agree exactly, whereas the actual normalized sections can differ by a phase. Let $\chi_T^0$ be the zero-descendant-fast section of a tree and let $\chi_\mathrm{edge}$ be the product of the three edge sections in the same axial coordinates. On a fixed collar,

$$
\chi_T^0=e^{i\phi_T(Y,Z)}\chi_\mathrm{edge}.
\tag{12}
$$

Both sides are residual-$SU(2)$ equivariant, so the phase is gauge invariant. At every internally commuting $Y$ their actual phases are the same real pair-product phase of [Forest ground overlap](forest-ground-overlap.md#common-commuting-vacuum). Moreover, their Berry covectors vanish there in every ambient slow direction. For the common line this follows from the selected-line cancellation and the common-versus-selected Berry comparison in [Common fast band, equation (42)](common-fast-band.md#common-diagonal). Product and pullback preserve that zero at a commuting point.

The form $d\phi_T$ thus vanishes at every commuting $Y$. Its first derivative in $Y$ at zero also vanishes, because each individual coordinate line through zero is a commuting tuple. Fixed-order derivatives follow by repeated differentiation of the isolated-band Riesz projection on the scaled gap collar. In particular $D_Y^2(d\phi_T)=O_\kappa(\rho^{-3})$.

To obtain a curvature bound, regard $Y$ as a real $9\times3$ Pauli-coordinate matrix, with singular values $s_1\ge s_2\ge s_3$. Let $Y_0$ be its rank-one truncation. Then $Y_0$ commutes, $|Y-Y_0|\le\sqrt2s_2$, and $\delta_Y\ge c s_1s_2$. Taylor's formula from $Y_0$, together with the zero first jet at zero, gives

$$
\boxed{
|d_{Y,Z}\phi_T|\le C_\kappa\delta_Y\rho^{-3},
\qquad
|\phi_T|\le C_\kappa |Y|\delta_Y\rho^{-3}.
}
\tag{13}
$$

The branch of $\phi_T$ is fixed to be zero at $Y=0$. Rephasing is allowed, but its charge correction is the retained multiplier $c_\alpha(d\phi_T)$, whose five-halves weighted action is bounded by (5). No Berry-flatness assertion is made off the commuting locus. The comparison below can instead keep all native phases and pay their difference with (13).

For a normalized composed binary lift $S_T=S_\mathrm{parent}S_\mathrm{child}$, compress the exact physical charge one stage at a time. The established vanishing of the diagonal derivative remainder at each binary stage gives the exact native-coordinate identity

$$
\boxed{
S_T^*Q_{4,\alpha}S_T=D_{0,\alpha}+W_{T,\alpha},
\qquad
W_T=W_\mathrm{child}
+S_\mathrm{child}^*W_\mathrm{parent}S_\mathrm{child}.
}
\tag{14}
$$

The spectator charges pass through the even child map. In particular, (14) contains no principal derivative correction in these native canonical variables. Every Berry term remains in the exact $W$ at its stage.

At zero descendant fast coordinate, $W_\mathrm{parent}$ vanishes on every commuting $Y$, has zero first $Y$ jet at zero, and has second $Y$ derivative bounded by $C_\kappa\rho^{-3}$. The same Pauli singular-value argument as in [the rank-two curvature refinement](two-core-second-jet.md#rank-two-curvature-refinement) therefore bounds it by $C_\kappa\delta_Y/\rho^3$. The child diagonal has the same bound on the shared collar. Taylor-expand the parent diagonal in the descendant fast coordinate $t$. Its linear term integrates to zero against the normalized boson-even child line. Its second derivative is $O_\kappa(\rho^{-3})$, and the child second Gaussian moment is $O_\kappa(\rho^{-1})$. Thus

$$
\boxed{
\begin{aligned}
\|W_T\|&\le C_\kappa
(\delta_Y\rho^{-3}+\rho^{-4}),\\
\|\partial_ZW_T\|&\le C_\kappa
(\delta_Y\rho^{-4}+\rho^{-5}),\\
\|\rho^{5/2}W_Tv\|
&\le C_\kappa\left(
\|\rho^{-1/2}\delta_Yv\|+\|\rho^{-3/2}v\|\right).
\end{aligned}
}
\tag{15}
$$

Normalized compact-line gates change these formulas by arbitrarily high inverse powers of $\rho$, with their fixed parameter derivatives. The common-band gates are identically one on the collar by (10). A change to a common resliced representation, rather than the native representation of (14), can introduce an $O(\rho^{-3})$ principal correction. It must then be kept: its five-halves weighted internal derivative costs exactly $\rho^{-1/2}\nabla_Yv$ in (5). The block identity $[\mathfrak n,\mathfrak k]\subset\mathfrak n$ and even fast parity remove the linear correction to every retained Clifford symbol, including the $Y$ symbol; the surviving quadratic correction has Gaussian mean $O(\rho^{-3})$.

There is a useful corresponding fast-energy current bound. Positivity and (10) imply that the first three $Y$ jets of $e_0$ at zero vanish. For $g=\partial_Ze_0$, both $g$ and $D_Yg$ vanish on every commuting $Y$, and the finite scaled band jets give $\|D_Y^2g(Y)\|\le C_\kappa|Y|^2/\rho^4$. Taylor's formula twice from $Y_0$ then yields

$$
|\partial_Z^ke_0|\le C_{k,\kappa}\delta_Y^2\rho^{-3-k},
\qquad
|a_R\cdot\partial_Ze_0|
\le C_\kappa\delta_Y^2\rho^{-2}
\quad(|a_R|\le C\rho^2).
\tag{16}
$$

The last term is bounded by $CR_0^{-1}$ times the weighted curvature form in (5). This derivative bound uses the band jets and positivity; it is not obtained by formally differentiating the upper bound (10).

## Actual coefficient and source

Let $n_T$ be the actual coefficient of a common physical $SU(4)$ eigenmultiplet, extracted in tree $T$ with its actual slices, normalized lines, and fast gates. Strip scalar chart factors only on a smaller collar where their auxiliary extensions are one. Every original normal, fast, common-band, and discarded-vector term is retained. The complete recursive forced-source estimate and (14)--(15) give there

$$
(D_{0,\alpha}-\sqrt\varepsilon\,\Gamma_\alpha)n_T=s_{T,\alpha},
\qquad
\rho^{5/2}s_{T,\alpha}\in L^2.
\tag{17}
$$

This is a local equation on (3), with fixed enlarged collars, for the actual coefficient of the eigenstate. The inherited source remains explicit in the recursive calculation. The curvature term in (15) is paid by the actual canonical or physical weighted quartic budget; it is not replaced by a radius moment of the child. The complete source input is [Recursive eigenstate source](recursive-eigenstate-source.md), applied before stripping auxiliary scalar factors on their plateaux. Equation (17) does not assert a global five-halves source in a deep $3+1$ tube.

For two trees in the same axis, first use (11)--(13) at descendant fast coordinate zero. The actual ancestor section depends on the descendant fast coordinate. Its first parameter derivative is $O_\kappa(\rho^{-1})$, while $t=O(\rho^{-1/2})$ in the Gaussian norm. The aligned section difference is therefore $O_\kappa(\rho^{-3/2})$. The composed section is a normalized conditional product, not assumed to be a single Gaussian.

Different axes require the actual reslice. The first commutator of an off-block gauge change with a block-diagonal tuple is off block even when $Y$ does not commute. Hence the retained-coordinate displacement, including the $Y$ coordinate, starts quadratically:

$$
|\Delta(Y,Z,t)|\le C_\kappa|t|^2/\rho,
\qquad |\partial_{Y,Z}\Delta|\le C_\kappa|t|^2/\rho^2.
\tag{18}
$$

The cross-axis frozen section discrepancy is $C_\kappa\delta_Y/\rho^2$, by the rank-two curvature refinement on each $2\times1$ edge. Spin, half-density, and nonlinear Gaussian errors have the usual $O(\rho^{-3/2})$ Gaussian-polynomial bound. The phase difference in (13) is covered by the same curvature term. Applying these kernels to the same physical form vector $\Phi$ gives

$$
\boxed{
\|\rho^{3/2}(n_T-n_U)\|
\le C_\kappa\left[
\|\Phi\|+\|\langle r\rangle^{-1/2}\nabla_X\Phi\|
+\|\langle r\rangle^{-1/2}\delta_X\Phi\|
\right].
}
\tag{19}
$$

For the displacement, $\rho^{3/2}\Delta$ has squared Gaussian mean $O(\rho^{-1})$, which pays exactly the physical weighted gradient. For curvature, the diagonal physical block commutator is $[Y_i,Y_j]$ plus terms quadratic in the cross fast coordinate. Thus $\delta_Y\le C(\delta_X+|t|^2)$ on the common slice, and the Gaussian row in (19) is paid by the physical weighted quartic budget. No fixed moment of $Y$ is assumed. Scalar chart sums use their square-integrated derivative budget, as in the fully broken comparison.

Subtract (17) for the two actual germs. For a smaller-collar cutoff $\xi$ with $|d\xi|\le C_\kappa/\rho$, bounded truncations of $\rho^{3/2}\xi$ and closedness of $D_0$ give

$$
\boxed{
\rho^{3/2}\xi(n_T-n_U)\in D(D_{0,\alpha}),
\qquad
\rho^{3/2}\xi Q_{2,\alpha}(n_T-n_U),
\quad\rho^{3/2}\xi\nabla_Z(n_T-n_U)\in L^2.
}
\tag{20}
$$

Indeed the source difference costs $\rho^{3/2}(s_T-s_U)$, and the weight and collar commutators cost only $\rho^{1/2}(n_T-n_U)$. The canonical tensor sum of squares separates the child charge and center derivative. This argument requires no second physical derivative and does not claim a three-halves weighted raw derivative in $Y$.

## Positive shared center geometry

In (1), the three coarse ancestor centers and their orthogonal merge coordinates are

$$
\begin{array}{lll}
z_A=z,&r_A=x,& A|(BC),\\
z_B=z/\sqrt3-\sqrt{2/3}\,x,
&r_B=x/\sqrt3+\sqrt{2/3}\,z,& (AC)|B,\\
z_C=z/\sqrt3+\sqrt{2/3}\,x,
&r_C=x/\sqrt3-\sqrt{2/3}\,z,& (AB)|C.
\end{array}
\tag{21}
$$

Their center-axis inner products have absolute values $1/\sqrt3,1/\sqrt3,1/3$. Thus on $|r_i|\le t|z_i|$ the competing center satisfies

$$
|z_j|^3\le K(t)|z_i|^3,
\quad
K(t)=\max\left\{
(1/\sqrt3+\sqrt{2/3}\,t)^3,
(1/3+2\sqrt2\,t/3)^3
\right\}.
\tag{22}
$$

With the fixed small $\delta>0$ chosen before $\kappa$ and $a$, set $d_0=\delta/4$, $d_1=\delta/2$, $d_2=3\delta/4$, and $\beta=(1+d_1^2)^{-3/2}$. For independent positive smooth weights $A_j$ of mean one, supported in a sufficiently narrow interval $[a_-,a_+]$ satisfying

$$
\frac{a_+}{a_-}<\min\left\{
\frac{(1+d_0^2)^{-3/2}}\beta,
\frac\beta{(1+d_2^2)^{-3/2}},
\frac\beta{K(d_2)}\right\},
\tag{23}
$$

define

$$
F(Z)=\mathbb E\max\left\{
A_0\beta\rho^3/3,
A_A|z_A|^3/3,A_B|z_B|^3/3,A_C|z_C|^3/3
\right\}.
\tag{24}
$$

This is smooth away from zero, convex, homogeneous of degree three, and comparable to $\rho^3$. It is exactly $|z_i|^3/3$ where $|r_i|\le d_0|z_i|$, and exactly $\beta\rho^3/3$ outside all $d_2$ cones. Its Hessian satisfies

$$
\begin{aligned}
D^2F&\ge c_\delta\rho P_{z_i}
&&\text{in the }i\text{th }d_2\text{ cone},\\
D^2F&\ge c_\delta\rho I
&&\text{outside all }d_1\text{ cones}.
\end{aligned}
\tag{25}
$$

The proof is the weighted-angle version of the averaged-maximum argument: in a small coarse cone only that branch and the radial branch can be active; outside the $d_1$ cones the radial branch wins on the event that $A_0$ is largest, of probability $1/4$. The more general partition construction is [Partition Graf geometry](partition-graf-geometry.md).

Use the plateau-preserving truncation

$$
F_R=\Psi_R(F),\quad
\Psi_R'(s)=(1+s^{1/3}/R)^{-2},\quad
a_R=\nabla_ZF_R,\quad
A_R=\tfrac12(a_R\cdot p_Z+p_Z\cdot a_R).
\tag{26}
$$

As in the rank-three construction, $|a_R|\le CR^2$, $D^2F_R\ge(1+F^{1/3}/R)^{-3}D^2F$, and $|\Delta\operatorname{div}a_R|\le C/\rho$. Extend $F_R$ independently of $Y$. Then $[H_2,A_R]=0$ exactly. On a coarse plateau it also ignores the merge coordinate $r_i$, so its extension into that coarse product is purely an ancestor-center field.

On the shared neck one uses the same eighteen-dimensional field in every Jacobi coordinate system. A nonzero field cannot be ancestor-center-only for two distinct coarse splittings on an open overlap: their center subspaces have zero intersection. The exact plateau statements and the common full center field, rather than that impossible simultaneous restriction, are what (24) supplies.

## Shared canonical current

Let $\vartheta(Y,Z)$ be a real smooth collar cutoff, with $|d^j\vartheta|\le C_j\rho^{-j}$, and initially let $n$ be a smooth common-product section supported in a buffered collar. Define the coefficient-weighted positive term and complete current by

$$
\begin{aligned}
\mathcal E_{\vartheta,R}[n]
&=\int\vartheta^2
\langle\nabla_Zn,D^2F_R\nabla_Zn\rangle,\\
\mathcal J_{\vartheta,R}[n]
&=\langle n,i[D_0^2,\vartheta A_R\vartheta]n\rangle
-\mathcal E_{\vartheta,R}[n]
+\tfrac14\int\vartheta^2\Delta_Z\operatorname{div}_Za_R\,|n|^2.
\end{aligned}
\tag{27}
$$

The definition extends by its first-derivative form. Its persistent-child part and center part are exactly

$$
\begin{aligned}
B_\vartheta&=i[Q_2,\vartheta],\qquad
C_\vartheta=B_\vartheta A_R\vartheta
+\vartheta A_RB_\vartheta,\\
\mathcal J^Y_{\vartheta,R}[n]
&=2\operatorname{Re}\langle Q_2n,C_\vartheta n\rangle,\\
\mathcal J^Z_{\vartheta,R}[n]
&=2\operatorname{Re}\int
\vartheta(a_R\cdot\nabla_Zn)^*
(\nabla_Z\vartheta\cdot\nabla_Zn)\\
&\quad-\tfrac14\int
\left[\Delta_Z\operatorname{div}_Z(\vartheta^2a_R)
-\vartheta^2\Delta_Z\operatorname{div}_Za_R\right]|n|^2.
\end{aligned}
\tag{28}
$$

The parity strings in (2) are included in the displayed child Clifford symbol. Every derivative coefficient has size $O(\rho)$, and the scalar coefficient has size $O(\rho^{-1})$. The child potential and Yukawa multiplier commute with the scalar cutoff; they remain present through the exact charge $Q_2n$. No raw unweighted $Y$ gradient is used.

If $\sum_j\vartheta_j^2=1$ on a common collar, the corresponding complete currents satisfy

$$
\sum_j\mathcal J_{\vartheta_j,R}[n]=0.
\tag{29}
$$

Indeed the localized generators sum to $A_R$, the coefficient-weighted bulk terms sum to the unlocalized bulk, and $[H_2,A_R]=0$. This cancellation includes the persistent-child cutoff terms and every scalar lower term in (28).

For actual germs $n_T,n_U$ from (17), the graph comparison (20) gives

$$
\boxed{
|\mathcal J_{\vartheta,R}[n_T]
-\mathcal J_{\vartheta,R}[n_U]|
\le C_{\kappa,E,R_0}\|\Psi\|^2,
}
\tag{30}
$$

uniformly in the Graf truncation, whenever the current support lies in the smaller comparison collar. To see this, polarize (28). Its largest products have the form $\rho\,Q_2(n_T-n_U)\nabla_Zn_T$ or $\rho\,Q_2n_U\nabla_Z(n_T-n_U)$, and the three-halves weighted graph on the difference pays them against the ordinary graph of the other factor. The center-only products have the same estimate. This is an actual shared-child representation theorem, because (19)--(20) were proved for the same physical input and the true low-band extractions.

For a test reaching a boundary of the shared collar, first insert its actual physical and canonical auxiliary cutoffs, with a buffer. Their corresponding boundary current is retained in (28). Equation (30) compares their common interior or their matching cutoff profiles; it does not discard a genuine boundary of the $2+1+1$ region.

## Coarse boundary lift

The shared current also describes the actual boundary current of a coarse $3+1$ or $2+2$ canonical germ after its child refinement. This assertion uses the generator only on that coarse plateau, where it is a function of the ancestor center $c=z_i$.

For a $3+1$ germ, let $M=Q_3$ be the physical rank-three child charge and let $S(Y,r_i)$ be its actual normalized $2+1$ common-line lift. In its native phase it is independent of $c$, and

$$
S^*S=1,\qquad [S,p_c]=0,\qquad
S^*MS=M_0+W,\qquad
M_0=Q_2+\Pi_2D_{r_i}.
\tag{31}
$$

Here $W$ is the actual child diagonal, with $\|W\|\le C_\kappa\delta_Y/\rho^3$ on the shared neck. For $2+2$, take $M$ to be the graded sum of the two physical rank-two charges and refine only the nonpersistent pair. Then $M_0$ has the same form, $S$ is independent of both $Y$ and $c$, and $W=0$. The exact normal column is

$$
\mathcal R=MS-S(M_0+W),\qquad S^*\mathcal R=0.
\tag{32}
$$

Its common fast-charge term is not zero. The row-column bounds give the local scale

$$
\|\mathcal Rv\|
\le C_\kappa\left(
\|\rho^{-1}v\|+
\|\rho^{-3/2}\nabla_{Y,r_i}v\|
+\|\rho^{-3/2}\delta_Yv\|
\right).
\tag{33}
$$

The last two terms are finite by (5) and the ordinary center graph. They are the retained noncommuting-child contribution to the normal column.

Choose a coarse radial profile whose free restriction is

$$
\theta_f(Y,r_i,c)
=\theta\!\left(\frac{(|Y|^2+|r_i|^2)^{1/2}}{|c|}\right).
\tag{34}
$$

Its physical version $\theta_p$ uses the full physical coarse-child radius, including the extracted fast coordinate. For $2+2$ that radius includes both physical child radii. Choose the profile so that its current support lies within the center plateau of (24). Keeping $|Y|$ in (34) is necessary: it is a genuine slow coordinate, not a Gaussian fast error. The actual physical/free radius difference is only the added squared fast radius.

Let $A_R^c$ denote the center-only generator there. Put

$$
B_p=i[M,\theta_p],\quad B_f=i[M_0,\theta_f],\qquad
C_p=B_pA_R^c\theta_p+\theta_pA_R^cB_p,
\quad C_f=B_fA_R^c\theta_f+\theta_fA_R^cB_f.
\tag{35}
$$

The exact radial Clifford calculation, with the orbit-radial symbol zero, gives

$$
\begin{aligned}
\|\theta_pS-S\theta_f\|_f&\le C_\kappa\rho^{-3},\\
\|B_pS-SB_f\|_f&\le C_\kappa\rho^{-5/2},\\
\|(C_pS-SC_f)v\|
&\le C_\kappa\left(
\|\rho^{-1/2}\nabla_cv\|+\|\rho^{-3/2}v\|
\right).
\end{aligned}
\tag{36}
$$

Center differentiation gives the corresponding additional inverse-radius factors. The scalar estimate uses the Gaussian second moment of the fast radius. The Clifford estimate retains the term linear in the fast coordinate and the exact gauge symbol; it does not replace a Clifford radial derivative by a scalar derivative.

For the actual local coarse germ $u$, the [forced child estimate](forced-child-fast-source.md) supplies, after its complete localization,

$$
u=Sv+w+t,
\tag{37}
$$

with hard normal part and separate fast tail satisfying

$$
\begin{gathered}
\rho^{3/2}w,\quad\rho Mw,\quad\rho\nabla_cw\in L^2,\\
\rho^{3/2}t,\quad\rho^{1/2}Mt,
\quad\rho^{1/2}\nabla_ct\in L^2.
\end{gathered}
\tag{38}
$$

Its hypothesis is the ordinary canonical coarse domain and one total-radius power on the complete forced charge source. Actual root germs have that hypothesis by the global critical correction bound; a five-halves source on the entire deep coarse tube is not used in (38). Auxiliary shared-collar multipliers are included in this forcing with their $O(\rho^{-1})$ commutators. Their own physical boundary currents remain separate when the localized forms are assembled.

Define $\mathcal J^p_{\theta,R}$ by subtracting the coefficient-weighted center Hessian bulk from the coarse canonical commutator, as in [Child escape transport, equations (43)--(45)](child-escape-transport.md#normalized-local-graf-current). Define $\mathcal J^f_{\theta,R}$ using $M_0^2-\Delta_c/2$. In the pure-lift part, (31)--(36) give the exact leading difference

$$
\mathcal J^{p,\mathrm{child}}_{\theta,R}[Sv]
-\mathcal J^{f,\mathrm{child}}_{\theta,R}[v]
=2\operatorname{Re}\langle Wv,C_fv\rangle
+\text{the pairings containing }C_pS-SC_f.
\tag{39}
$$

The potentially leading normal pairing vanishes exactly:

$$
\langle\mathcal Rv,SC_fv\rangle=0.
\tag{40}
$$

The new diagonal term in (39) is retained and finite. Indeed $\|C_fv\|\le C(\|\rho\nabla_cv\|+\|v\|)$ as a coefficient estimate, and pairing it with $Wv$ costs

$$
|\langle Wv,C_fv\rangle|
\le C_\kappa R_0^{-3/2}
\|\rho^{-1/2}\delta_Yv\|
\bigl(\|\nabla_cv\|+\|v\|\bigr).
\tag{41}
$$

No weighted center derivative on $v$ is assumed in (41): the factor $\rho$ was put on $W$. The remaining pure-lift terms are bounded by (33)--(36), the ordinary shared graph, and (5). The center current uses $[S,p_c]=0$ in (31) and the scalar radius mismatch in (36). The $w$ and $t$ terms are controlled exactly as in the normalized current proof, with the distinct graph weights (38); Gaussian separation pays the lift-tail cross terms.

For a concise quantitative statement, write

$$
\begin{aligned}
\mathcal V&=\|v\|+\|Q_2v\|+\|\nabla_{r_i,c}v\|,\\
\mathcal K&=\|\rho^{-1/2}\nabla_Yv\|
+\|\rho^{-1/2}\delta_Yv\|,\\
\mathcal W&=\|\rho^{3/2}w\|+\|\rho Mw\|
+\|\rho\nabla_cw\|,\\
\mathcal T&=\|\rho^{3/2}t\|+\|\rho^{1/2}Mt\|
+\|\rho^{1/2}\nabla_ct\|.
\end{aligned}
\tag{42}
$$

With all norms on a fixed larger collar, the actual finite current comparison is

$$
\boxed{
|\mathcal J^p_{\theta,R}[u]-\mathcal J^f_{\theta,R}[v]|
\le C_\kappa\left[
(\mathcal V+\mathcal K)^2
+(\mathcal V+\mathcal K)(\mathcal W+\mathcal T)
+\mathcal W^2+\mathcal T^2\right],
}
\tag{43}
$$

uniformly in $R$. The stated norms are actual finite quantities supplied by the physical form, forced normal estimate, and (5). Equation (43) is a finite representation-change bound, not a sign for the common current.

The map in (31) is the single child refinement on a coarse plateau. The full joint lift $S_T$ in (14) is not center-constant. In general it obeys

$$
p_{Z_j}S_T=S_T(p_{Z_j}+\mathcal B_j)-i\mathcal N_j,
\quad
\mathcal B_j=-iS_T^*\partial_{Z_j}S_T,
\quad
\mathcal N_j=(1-S_TS_T^*)\partial_{Z_j}S_T.
\tag{44}
$$

Here $\mathcal N_j=O(\rho^{-1})$, so multiplication by $a_R=O(\rho^2)$ gives a normal generator column of order $\rho$. Equations (30) and (43) do not delete that column from a putative global physical Graf generator. They avoid that step by comparing the native coarse boundary lift to the shared canonical current and keeping the full shared interior equation (17). Native tree phases are kept in (31); if one rephases that lift by a function depending on $c$, its extra commutator is retained through (13), rather than reusing $[S,p_c]=0$ after the rephasing.

## Positive form with its remaining face

The actual shared germs can be glued on a larger collar before a genuine boundary cutoff is inserted. For a quadratic scalar chart partition $\sum_Ta_T^2=1$, set $n=\sum_Ta_T^2n_T$. The exact source is

$$
\begin{aligned}
(D_0-q)n&=s,\\
s&=\sum_Ta_T^2s_T
+\sum_{T,U}a_U^2[D_0,a_T^2](n_T-n_U),
\qquad \rho^{5/2}s\in L^2.
\end{aligned}
\tag{45}
$$

The last assertion follows from (19)--(20) and $[D_0,a_T]=O(\rho^{-1})$. It is an identity among actual coefficients of the same state; no forest Gram inverse is used.

Let $\lambda(Y,Z)$ be a genuine shared-region cutoff, equal to one on a smaller collar, supported where (45) is available, and including any desired persistent-child gate. At every fixed $R$, $\lambda A_R\lambda$ and its charge commutator are bounded from the ordinary product-charge graph to $L^2$. The exact charge-source cancellation gives

$$
\begin{aligned}
\mathcal E_{\lambda,R}[n]+\mathcal J_{\lambda,R}[n]
={}&2\operatorname{Im}
\langle(2q\lambda A_R\lambda+[D_0,\lambda A_R\lambda])n,s\rangle\\
&+\tfrac14\int\lambda^2
\Delta_Z\operatorname{div}_Za_R\,|n|^2.
\end{aligned}
\tag{46}
$$

The term involving the source paired with the observable acting on the source cancels as real before taking a graph limit. Thus (46) needs no source derivative. The Hessian bound, $a_R\otimes a_R\le C\rho^3D^2F_R$, and the strong source in (45) imply

$$
\boxed{
\mathcal E_{\lambda,R}[n]+\mathcal J_{\lambda,R}[n]
\le C\|\Psi\|\mathcal E_{\lambda,R}[n]^{1/2}
+C\|\Psi\|^2.
}
\tag{47}
$$

All constants here are for fixed rank four and fixed collars. Equation (47) is an actual positive Graf form with an explicit remaining current, not an assertion that the positive term is already bounded uniformly in $R$.

To display what cancels and what remains, let $\theta_i$ be coarse cutoffs supported in their respective plateaux, and put $\chi^2+\sum_i\theta_i^2=1$. For a common persistent-child gate $\lambda$, the exact common-product identity is

$$
\boxed{
\mathcal J_{\lambda\chi,R}[n]
+\sum_i\mathcal J_{\lambda\theta_i,R}[n]
=\mathcal J_{\lambda,R}[n].
}
\tag{48}
$$

It follows either by summing the localized generators or by the linearity of (28) in the squared cutoff. The coarse currents on the left can be changed to their actual coarse-child descriptions using (30) and (43), with finite errors and matching auxiliary gates. The right side remains. For a gate $\lambda=\lambda(|Y|/(a\rho))$, it includes

$$
2\operatorname{Re}\left\langle Q_2n,
\bigl(i[Q_2,\lambda]A_R\lambda
+\lambda A_Ri[Q_2,\lambda]\bigr)n\right\rangle
\tag{49}
$$

and the full moving-center current in the last two lines of (28). Their support is the genuine growing child face $|Y|\asymp a\rho$. The child commutator has size $O(\rho^{-1})$, but $A_R$ has size $O(\rho^2)$ before truncation; consequently (49) is an order-$\rho$ graph current and is not assigned a finite bound from ordinary norms alone.

## Local resonant point sector

There is a useful analytic consequence on the shared product which requires no $SU(3)$ limiting absorption theorem. Let $P_\nu$ be a fixed positive $SU(2)$ point projection and suppose $\nu=q^2$. Its finite point basis has the established Schwartz child regularity. Work with a local germ $U(Y,Z)$ satisfying

$$
(Q_2+\Pi_2D_Z-q)U=F
\tag{50}
$$

on an enlarged center cone and $|Y|<a\rho$, with its complete physical correction in $F$ and $\rho^{5/2}F$ finite there. Equation (45) supplies precisely such a local germ on the smaller shared collar.

Choose $\kappa_\rho(Y)$ supported in $|Y|<a_1\rho<a\rho$ and equal to one for $|Y|\le a_0\rho$. Define

$$
u_\nu=P_\nu\kappa_\rho U,\qquad
f_\nu=P_\nu\kappa_\rho F+P_\nu[D_0,\kappa_\rho]U.
\tag{51}
$$

Both child and moving-center derivatives are in the last commutator. They are $O(\rho^{-1})$ on $|Y|\asymp\rho$. By applying its adjoint to the Schwartz point basis, for every fixed $m$,

$$
\|P_\nu[D_0,\kappa_\rho]\|
\le C_m\rho^{-m-1}.
\tag{52}
$$

Taking $m\ge3/2$ gives $\|\rho^{5/2}f_\nu\|\le\|\rho^{5/2}\kappa_\rho F\|+C\|U\|$ on the center cone. This projection is made after all mixed corrections have been included in $F$. In an unsynthesized corrected equation, the off-diagonal point row cannot be omitted.

On the point range put $M_\nu=Q_2|_{P_\nu}$ and $D_\nu=M_\nu+\Pi_2D_Z$. The exact projected equation is $(D_\nu-q)u_\nu=f_\nu$. At resonance its weak square is

$$
-\tfrac12\Delta_Zu_\nu=(D_\nu+q)f_\nu.
\tag{53}
$$

Let $d=18$, take a real degree-zero angular cutoff $\theta(Z)$ supported inside the enlarged cone, and use bounded radial weights

$$
b_R(\rho)=\frac{\rho^3}{(1+\rho/R)^3},\qquad
w_R=\frac{b_R}{\rho^2},\qquad
v=\theta u_\nu.
\tag{54}
$$

Fixed inner radial cutoffs contribute only an ordinary local graph error $C_0$. In polar coordinates, for $z_\nu=\rho^{(d-1)/2}v$, the exact weighted kinetic form is

$$
\begin{aligned}
\operatorname{Re}k(v,b_Rv)=\int\bigg[
&\tfrac12b_R|\partial_\rho z_\nu|^2
+\frac{b_R}{2\rho^2}|\nabla_Sz_\nu|^2\\
&+\left(\frac{(d-1)(d-3)b_R}{8\rho^2}
-\frac{b_R''}{4}\right)|z_\nu|^2\bigg].
\end{aligned}
\tag{55}
$$

Since $\rho^2b_R''/b_R=6(1-\rho/R)/(1+\rho/R)^2\le6$, its scalar coefficient is at least $(d-5)(d+1)w_R/8$. It therefore controls

$$
\mathcal E_R^2=\int\left(
b_R|\nabla_Zv|^2+w_R|v|^2\right).
\tag{56}
$$

The localized weak equation (53) gives

$$
\operatorname{Re}k(v,b_Rv)
=\operatorname{Re}\langle f_\nu,(D_\nu+q)b_R\theta v\rangle
+\tfrac12\int b_R|\nabla\theta|^2|u_\nu|^2+C_0.
\tag{57}
$$

The mixed term $\nabla b_R\cdot\nabla\theta$ is zero because $\theta$ is angular. Thus its localization cost is only $C\int_{\operatorname{supp}d\theta}w_R|u_\nu|^2$. If $\Theta=1$ on the support of $\theta$ and its derivative in the larger cone, the source pairing is bounded by

$$
C\mathcal E_R\left(
\|\rho^{3/2}\Theta f_\nu\|
+\|\rho^{5/2}\Theta(M_\nu+q)f_\nu\|
\right).
\tag{58}
$$

Here $\sqrt{b_R}\le\rho^{3/2}$, $b_R/\sqrt{w_R}\le\rho^{5/2}$, and $|\nabla(b_R\theta)|/\sqrt{w_R}\le C\rho^{3/2}$. The bounded matrix $M_\nu+q$ is moved onto $f_\nu$; no source derivative is taken. Young's inequality proves the local resonant estimate

$$
\boxed{
\begin{aligned}
\mathcal E_R^2\le C\bigg[&
\|\rho^{3/2}\Theta f_\nu\|^2
+\|\rho^{5/2}\Theta(M_\nu+q)f_\nu\|^2\\
&+\int_{\operatorname{supp}d\theta}w_R|u_\nu|^2+C_0
\bigg].
\end{aligned}
}
\tag{59}
$$

At $\nu=q^2$, $M_\nu+q=2q\mathbf1_{\{M_\nu=q\}}$, so only the resonant charge component requires the stronger source weight. The angular neck term is bounded by the corresponding neck mass of $\kappa_\rho U$ by point-projection contractivity. If that neck moment is controlled by the coupled form, monotone convergence gives $\rho^{1/2}\theta u_\nu$ and $\rho^{3/2}\nabla_Z(\theta u_\nu)$ in $L^2$. This is a local estimate with its neck term; it does not manufacture a global shared-product equation or discard an angular-cutoff source.

## Remaining propagation

The shared stratum now has an actual normalized low-band comparison, a complete local canonical source, charge-graph overlap, a positive common center form, and the exact residual current (49). Its reduced continuous $SU(2)$ sector can use the established child escape observable once the corresponding center kinetic and enlarged child-neck mass are controlled. Low child energy uses the center-kinetic gap argument, high child energy uses the strict charge gap, and a resonant positive child point can use (59). These statements use only the existing $SU(2)$ spectral inputs.

Two distinct steps remain before a full $SU(4)$ moment can be inferred. First, the common forms must be assembled across the genuine child face and across the different choices of persistent pair, with the complete physical scalar connections and Gram defects retained. Equations (30), (43), and (48) provide local interface terms for that assembly; they are not themselves a global isometry statement. Second, the deep $3+1$ region permits internal rank-three separation much smaller than the ancestor radius. Neither the strong source estimate (17), whose interblock gaps are fixed fractions of $\rho$, nor a linear-radius $SU(3)$ smoothing bound has been established there by this note.

The eighteenth-batch $SU(3)$ first moment and finite point multiplicity on compact positive intervals do not imply such a smoothing bound, and do not give Schwartz tails for its positive point states at child thresholds. The Schwartz premise in (52) concerns only the already established positive $SU(2)$ point states. No stronger $SU(3)$ input is used here.
