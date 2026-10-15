# Actual constraint return and normal phase response

## Result

The second constraint image from the [position-energy theorem](core-diffuse-position-energy.md) closes a positive response on the original mass space. Let $\mathsf A=L/h$, $Y=(\Phi+2U)/\sqrt h$, $\Pi=\mathbf1_{[0,\varepsilon]}(L)$ and $T=Yg\Pi$, with the original balanced observation $w=gu$. Then

$$
\boxed{
T^*\mathsf A T
=\frac12\Pi g[Y,[\mathsf A,Y]]g\Pi+O_{\rm op}(h^{1/4}).
}
\tag{1}
$$

The right side contains the complete signed tangential current. Its compression is positive up to the displayed error, and is coercive on any subspace with a uniform lower bound for the original observation. The algebraic double commutator is exact; the new conclusion is its operator-norm comparison with this actual positive mass-space response.

A separate coefficient calculation gives $\operatorname{ad}_Y^3S_\alpha=O(\sqrt h)$ on the local physical form space, where $S_\alpha=Q_\alpha/\sqrt h$. Consequently the actual phase $V_t=e^{itY}$ preserves that form space uniformly for bounded $t$, and

$$
\boxed{
S_\alpha V_tw
=V_t\left(it\,r_\alpha+\frac{t^2}{2}c_\alpha\right)
+O_{L^2,T}(h^{1/4}),\qquad
r_\alpha=S_\alpha Yw,\quad
c_\alpha=[Y,[S_\alpha,Y]]w.
}
\tag{2}
$$

This supplies a quartic normal-phase energy response and positive energy for each sufficiently small fixed nonzero $t$ under nonvanishing observation. Both $YV_tw$ and $Y^2V_tw$ retain bounded actual form norm. Fixed-parameter resolvent returns and characteristic returns also remain actual form vectors and have positive compressions on the same original mass space.

These fifty-seventh-batch direct derivations are pending independent review. They do not identify a Gaussian oscillator, give a form estimate for the raw charge $r_\alpha$, bound the dimension of an output band, or establish nonvanishing of the original observation.

## Actual input

Keep the same original global or full native Dirichlet operator and observation as in the position-energy theorem:

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\delta=hs,\\
L=-h^2\Delta+2\Phi+2U,\qquad
B=\Phi+2U,\qquad \mathsf A=L/h,\qquad Y=B/\sqrt h,\\
S_\alpha=Q_\alpha/\sqrt h,\qquad
\Pi=\mathbf1_{[0,\varepsilon]}(L),\quad
\varepsilon\le C_0h^{5/3},\\
u\in\operatorname{Ran}\Pi,\qquad w=gu,\qquad
g=G\chi,\qquad z=Yw,\qquad b_2=Y^2w.
\end{gathered}
\tag{3}
$$

The real scalar $g$ is the original compact interior annular observation. Its support lies in $s\mu(y)\le M$, and $|\nabla g|\le Cs$. All enlarged cutoffs below have fixed separated balanced buffers. Write
$\|f\|_{\mathcal H_{\mathsf A}}^2=\|f\|^2+q_{\mathsf A}[f]$.
The physical charge form satisfies $\|S_\alpha f\|^2=q_{\mathsf A}[f]$ for compact physical form vectors. All spin types and both fermion parities are retained.

The accepted input, uniformly and homogeneously in $u$, is

$$
\begin{gathered}
\|S_\alpha w\|\le Ch^{1/4}\|u\|,\qquad
\|YS_\alpha w\|\le Ch^{1/4}\|u\|,\\
\|z\|_{\mathcal H_{\mathsf A}}
+\|b_2\|_{\mathcal H_{\mathsf A}}
+\sum_{\alpha=1}^{16}\|r_\alpha\|
\le C\|u\|,\qquad r_\alpha=S_\alpha z,\\
\|Bz\|_{\mathcal H_{\mathsf A}}\le C\sqrt h\|u\|,
\qquad \|Br_\alpha\|\le C\sqrt h\|u\|.
\end{gathered}
\tag{4}
$$

The second estimate in the first line is the earlier actual charge bootstrap $\|BQ_\alpha w\|\le Ch^{5/4}\|u\|$. The $b_2$ form estimate is the new input from the preceding theorem. If $\|w\|\ge b_0\|u\|$, the norms of $z,r_\alpha$ and $q_{\mathsf A}[z]^{1/2}$ have positive lower bounds proportional to $\|u\|$. These follow from the established actual band capture and do not use a form bound for $r_\alpha$.

## Positive compressed current

The exact double-form identity is

$$
\frac12\langle w,[Y,[\mathsf A,Y]]w\rangle
=q_{\mathsf A}[Yw]
-\operatorname{Re}q_{\mathsf A}(w,Y^2w).
\tag{5}
$$

It begins on compact smooth physical vectors. The strong form estimate for $b_2=Y^2w$ makes its actual use legitimate. Indeed

$$
\left|q_{\mathsf A}(w,Y^2w)\right|
\le q_{\mathsf A}[w]^{1/2}q_{\mathsf A}[b_2]^{1/2}
\le Ch^{1/4}\|u\|^2.
\tag{6}
$$

Polarization, or the corresponding bounded sesquilinear forms on $\operatorname{Ran}\Pi$, proves (1). Here $T^*\mathsf A T$ denotes the bounded positive form $q_{\mathsf A}(Tu,Tv)$, not an assertion that $Tu$ is in the operator domain of $\mathsf A$.

The complete differential expression can be displayed without suppressing its matrix current. Since $\Phi$ is linear, $U$ is scalar, and $[B,2\Phi+2U]=0$,

$$
\boxed{
\mathscr D:=[Y,[\mathsf A,Y]]
=2\sum_j(\partial_jB)^2
-2\sum_j[\Phi,\partial_j\Phi]\partial_j.
}
\tag{7}
$$

In obtaining (7), the possible zero-order term $-[B,\Delta B]$ vanishes because $\Delta B=2\Delta U$ is scalar. The current is tangential and symmetric on the compact physical core:

$$
\sum_jy_j[\Phi,\partial_j\Phi]=0,
\qquad
\sum_j\partial_j[\Phi,\partial_j\Phi]=0.
\tag{8}
$$

The first identity uses homogeneity of $\Phi$; the second uses its linearity. Each current coefficient is anti-Hermitian, so the second identity gives the stated symmetry after integration by parts. This is the actual full angular current, without an assigned sign before compression.

Let $\mathcal E_N\subset\operatorname{Ran}\Pi$ satisfy $\|gu\|\ge b_0\|u\|$ for every $u\in\mathcal E_N$. The accepted lower bound for the actual constraint energy and (1) imply

$$
\langle u,\Pi g\mathscr Dg\Pi u\rangle
\ge (2c_{b_0}-Ch^{1/4})\|u\|^2,
\qquad u\in\mathcal E_N.
\tag{9}
$$

This is a positive response on an observed original subspace. It is not a lower bound for $L$ on that subspace: $u$ itself still lies in the original mass interval.

## Fixed resolvent return

For each fixed $\tau>0$, define

$$
\mathsf R_\tau=(\mathsf A+\tau)^{-1},\qquad
K_\tau=T^*\mathsf R_\tau T.
\tag{10}
$$

The operator $K_\tau$ is bounded and positive on the original mass space. It has an actual physical return vector. Choose a balanced buffered cutoff $\eta=1$ near $\operatorname{supp}g$, and put

$$
a_\tau=\eta\mathsf R_\tau z,\qquad
k_\tau=gY a_\tau.
\tag{11}
$$

The [buffered resolvent-constraint estimate](core-diffuse-resolvent-constraint.md#buffered-actual-resolvent) extends to each fixed $\tau>0$ with constants depending on $\tau$. Applying it to $z$, using (4), gives

$$
\|Ba_\tau\|_{\mathcal H_{\mathsf A}}
\le C_\tau\sqrt h\|u\|,
\qquad
\|k_\tau\|_{\mathcal H_{\mathsf A}}\le C_\tau\|u\|,
\qquad \Pi k_\tau=K_\tau u.
\tag{12}
$$

For the last identity, $g\eta=g$ and $Y$ commutes with both scalar cutoffs. Thus no approximation occurs in the original mass compression. Multiplication by $g$ is uniformly bounded on the actual form space because its charge product-rule cost is $O(\sqrt h\,s)=O(h^{1/4})$.

The lower bound can be proved without assigning $b_2$ to a positive band. Spectral Cauchy–Schwarz gives

$$
\langle u,K_\tau u\rangle
=\langle z,\mathsf R_\tau z\rangle
\ge\frac{\|z\|^4}{q_{\mathsf A}[z]+\tau\|z\|^2}
\ge c_{\tau,b_0}\|u\|^2,
\qquad u\in\mathcal E_N.
\tag{13}
$$

These returns are coupled through the same source $T$. In operator order,

$$
(-1)^m\partial_\tau^mK_\tau
=m!T^*(\mathsf A+\tau)^{-m-1}T\ge0,
\qquad
T^*T-\tau K_\tau
=T^*\mathsf A(\mathsf A+\tau)^{-1}T\ge0.
\tag{14}
$$

The statements hold for fixed positive $\tau$. They supply no uniform inverse as $\tau\downarrow0$ and no independent dimensions for different returns.

## Third charge commutator

Use the one-particle skew matrix $\mathcal A(y)$ to distinguish it from the Hamiltonian $\mathsf A$:

$$
\Phi=\delta\mathcal J(\mathcal A),\qquad
D_j=-ih\partial_j,\qquad c_{\alpha j}=c(E_je_\alpha),
\qquad Q_\alpha=\sum_jc_{\alpha j}D_j+P_\alpha.
\tag{15}
$$

Here $P_\alpha=c(sb e_\alpha)$ is the actual potential-charge multiplier. Let $C_{k,j}=\operatorname{ad}_{\Phi}^kc_{\alpha j}$. The Clifford convention gives

$$
C_{k,j}=(-i\delta)^k c(\mathcal A^kE_je_\alpha).
\tag{16}
$$

Commuting through $D_j$ differentiates $B$. Keeping every resulting term gives the exact formula

$$
\boxed{
\begin{aligned}
\operatorname{ad}_B^3Q_\alpha
={}&\sum_jC_{3,j}D_j\\
&+ih\sum_j\left(
3C_{2,j}\partial_jB
+3C_{1,j}[\Phi,\partial_j\Phi]
+c_{\alpha j}[\Phi,[\Phi,\partial_j\Phi]]
\right)
+\operatorname{ad}_{\Phi}^3P_\alpha.
\end{aligned}
}
\tag{17}
$$

For example, the induction identity producing (17) is
$\operatorname{ad}_B^kQ_\alpha=\sum_jC_{k,j}D_j+ih\sum_{t=0}^{k-1}\binom{k}{t}\sum_jC_{t,j}\operatorname{ad}_\Phi^{k-1-t}(\partial_jB)+\operatorname{ad}_\Phi^kP_\alpha$.
Only $k=2,3$ will be used. This calculation treats the differential operator explicitly; a conjugation bandwidth for a multiplication coefficient is not assigned to the whole differential operator.

On the fixed balanced support, put $a=\|\mathcal A(y)\|\le M/s$. The real vectors $\gamma_i e_\alpha$ are orthonormal, so $\sum_jE_je_\alpha(E_je_\alpha)^t\le I$. Consequently the complete coefficient rows obey

$$
\begin{aligned}
\|(C_{0,j})_j\|_{\rm row}&=3\sqrt d,\\
\|(C_{k,j})_j\|_{\rm row}
&\le\delta^k\|\mathcal A^k\|_{\rm HS}
\le C\delta^ka^{k-1}\sqrt N
\le C_kh^{k-1/2},\qquad 1\le k\le3.
\end{aligned}
\tag{18}
$$

The actual full quadratic-column estimate used in the [balanced kinetic calculation](core-balanced-kinetic.md#frequency-dependent-double-commutator) gives $\|(\partial_j\Phi)_j\|_{\rm col}\le C$. Conjugation by $e^{it\Phi}$ preserves this entire column norm. Each quadratic coefficient has conjugation frequencies in $[-2\delta a,2\delta a]$, so the same column argument gives

$$
\left\|(\operatorname{ad}_\Phi^m\partial_j\Phi)_j\right\|_{\rm col}
\le C_m(\delta a)^m\le C_mh^m,
\qquad 0\le m\le2.
\tag{19}
$$

For clarity, this frequency estimate applies to each scalar matrix coefficient of the operator from the fermion space into its direct sum over $j$. Its conjugated operator norm is constant, and the scalar band-limited derivative estimate, followed by the supremum over the two test vectors, controls the whole column. It therefore introduces no factor from summing its entries. The frequencies are at most twice the one-particle frequency because each coefficient is quadratic in Clifford generators.

The scalar force bound $|\nabla U|\le C$ and the bound $U\le C$ hold on this support. Thus $(\partial_jB)_j$ has bounded column norm and $\|\operatorname{ad}_\Phi^3P_\alpha\|\le Ch^3$. Physical positivity also gives
$\|h\nabla f\|\le C(\|f\|+\sqrt{q_L[f]})$.
The three zero-order products in (17) have respective bounds
$h\,h^{3/2}$, $h\,h^{1/2}h$ and $h\,h^{-1/2}h^2$.
Combining these bounds with the first-order row in (18) proves

$$
\boxed{
\|\operatorname{ad}_B^3Q_\alpha f\|
\le Ch^{5/2}\bigl(\|f\|+\sqrt{q_L[f]}\bigr),
\qquad
\|\operatorname{ad}_Y^3S_\alpha f\|
\le C\sqrt h\,\|f\|_{\mathcal H_{\mathsf A}}.
}
\tag{20}
$$

The $k=2$ version of the same row and column calculation gives
$\|\operatorname{ad}_Y^2S_\alpha f\|\le C\|f\|_{\mathcal H_{\mathsf A}}$.
All estimates initially hold on the compact physical core and extend by the established local form approximation. No derivative of the frequency norm $\mu(y)$ is taken.

## Actual phase family

The accepted sharp first-commutator estimate supplies

$$
\|[S_\alpha,Y]f\|\le C\|f\|_{\mathcal H_{\mathsf A}}.
\tag{21}
$$

For $V_t=e^{itY}$, multiplication preserves support and the full gauge constraint. At finite $N$ it preserves compact smooth physical vectors. Differentiating their charge norm gives

$$
\frac{d}{dt}\|S_\alpha V_tf\|^2
=2\operatorname{Re}\langle S_\alpha V_tf,
i[S_\alpha,Y]V_tf\rangle.
\tag{22}
$$

The term involving $iY S_\alpha V_tf$ has zero real part. Since $V_t$ is unitary on $L^2$, (21) and Gronwall imply

$$
\boxed{
\|V_tf\|_{\mathcal H_{\mathsf A}}
\le e^{C|t|}\|f\|_{\mathcal H_{\mathsf A}}.
}
\tag{23}
$$

Physical form approximation now extends (23) to the actual vectors. This argument uses local multipliers and the native charge form; it does not assert that a charge preserves a Dirichlet spectral interval or operator domain.

Three Duhamel differentiations, with the signs fixed by $V_t^*S_\alpha V_t$, yield

$$
\begin{aligned}
V_t^*S_\alpha V_tf
={}&S_\alpha f+it[S_\alpha,Y]f
+\frac{t^2}{2}[Y,[S_\alpha,Y]]f+\mathcal R_{\alpha,t}f,\\
\mathcal R_{\alpha,t}f
={}&\frac{i}{2}\int_0^t(t-s)^2
V_s^*\operatorname{ad}_Y^3(S_\alpha)V_sf\,ds,\\
\|\mathcal R_{\alpha,t}f\|
\le{}& C_T|t|^3\sqrt h\,\|f\|_{\mathcal H_{\mathsf A}},
\qquad |t|\le T.
\end{aligned}
\tag{24}
$$

In particular (4) gives $[S_\alpha,Y]w=r_\alpha+O_{L^2}(h^{1/4}\|u\|)$ and $\|c_\alpha\|\le C\|u\|$. This proves (2) with its homogeneous error. For unit $u$, the actual energy is therefore

$$
\boxed{
q_{\mathsf A}[V_tw]
=t^2\|r_\alpha\|^2
+t^3\operatorname{Re}\langle ir_\alpha,c_\alpha\rangle
+\frac{t^4}{4}\|c_\alpha\|^2
+O_T(h^{1/4}).
}
\tag{25}
$$

The coefficients may depend on $N$ and the original packet. The left side is the same physical energy for every $\alpha$; the sixteen expressions on the right describe coupled responses of one input.
When $\|w\|\ge b_0$, choose a fixed $t_0>0$ using the uniform lower bound for $\|r_\alpha\|$ and upper bound for $\|c_\alpha\|$. Then

$$
q_{\mathsf A}[V_tw]\ge c_{b_0}t^2-C_{t_0}h^{1/4},
\qquad |t|\le t_0.
\tag{26}
$$

In particular the lower bound is positive for each sufficiently small fixed nonzero $t$ once $h$ is small. No uniform assertion at an arbitrary $N$-dependent $t\to0$ follows from this additive error.

The strong constraint closes through the same phase family without new moment estimates. Since $V_t$ commutes with $Y$, (4) and (23) give

$$
\boxed{
\sum_{j=0}^2\|Y^jV_tw\|_{\mathcal H_{\mathsf A}}
=\sum_{j=0}^2\|V_tY^jw\|_{\mathcal H_{\mathsf A}}
\le C_T\|u\|,\qquad |t|\le T.
}
\tag{27}
$$

This does not control $Y^3w$, $Y^2r_\alpha$, or the form norm of $r_\alpha$.

## Positive characteristic return

The strong second image controls the fourth moment of the actual constraint distribution. Put $T_2=Y^2g\Pi$ and define the bounded original mass-space operator

$$
F_t=\Pi g(1-\cos(tY))g\Pi\ge0.
\tag{28}
$$

The scalar inequality $0\le x^2/2-(1-\cos x)\le x^4/24$, applied by spectral calculus to the multiplication operator $Y$, gives the operator order

$$
\boxed{
0\le\frac{t^2}{2}T^*T-F_t
\le\frac{t^4}{24}T_2^*T_2,
\qquad \|T_2\|\le C.
}
\tag{29}
$$

The remainder uses exactly the actual $b_2$ norm. It requires neither an exponential moment nor an unproved higher constraint image.
On the observed subspace $\mathcal E_N$, choose a sufficiently small fixed $t_1>0$. The lower bound for $T$ and (29) then imply

$$
\langle u,F_tu\rangle\ge c_{b_0}t^2\|u\|^2,
\qquad u\in\mathcal E_N,\quad 0<|t|\le t_1.
\tag{30}
$$

Unlike (26), this estimate follows directly from a uniform fourth-moment remainder and has no additive $h^{1/4}$ error. The return vector itself is physical and has controlled actual energy:

$$
k_t=g(1-\cos(tY))w,\qquad
\Pi k_t=F_tu,\qquad
\|k_t\|_{\mathcal H_{\mathsf A}}\le C_T\|u\|,
\qquad |t|\le T.
\tag{31}
$$

Equation (23) proves the form statement by writing the cosine as $(V_t+V_{-t})/2$. Thus the characteristic return is an actual vector of energy $O(h)$ whose original mass compression is quantitatively positive. It is not an additional independent mass state.

## Remaining closure

The original source, its first two constraint images, the actual phases, and the two positive return families are connected by (1), (12), (24), (27) and (29). These relations improve the common actual module; they do not permit a separate dimension count for each image.

The coefficient $c_\alpha$ in (25) need not vanish under the established estimates. Consequently the phase calculation alone identifies neither a linear oscillator charge nor a Gaussian constraint law. It proves bounded actual phase energy, but does not prove that this energy is uniformly tight in a bounded scaled spectral interval. The raw charge still has no proved form bound. A route to $Y^2r_\alpha$ would additionally require control of $B^3Q_\alpha w$; that estimate is not used or claimed here.

The positive compressed current in (1) controls a particular original mass-space response. It gives no upper bound for the full transverse gradient, no coupled upper count for the actual output band, and no proof that the original observation is nonvanishing. The original finite-mass point-spectrum question remains open.

## Fifty-eighth-batch continuation

The [second-response calculation](core-diffuse-second-response.md) evaluates the actual differentiated BFSS coefficients of the phase response. Its new color and Clifford estimates sharpen the second response and the resulting phase energy, retaining the full physical source and the unresolved higher form questions. The fixed-resolvent returns and original observation premise in this note remain in force.
