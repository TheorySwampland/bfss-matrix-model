# Scalar active kinetic constraint

## Result

The small Clifford-valued derivative from the [potential-frame theorem](core-potential-frame-frequency.md) controls an ordinary scalar sum of curl squares. A second exact identity and physical scalar localization then control the entire color-active derivative, including its symmetric spatial part. All fermion terms and curvature terms are retained before being bounded.

Use the Cartesian convention of that theorem:

$$
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
L=-h^2\Delta_y+2\Phi(y)+2s^2v(y),
\qquad
v(y)=\frac12\sum_{i<k}\|[y_i,y_k]_{\mathfrak g}\|_{\rm HS}^2.
\tag{1}
$$

Write the real bracket in a trace-orthonormal basis as $[T_a,T_b]_{\mathfrak g}=f_{abc}T_c$. For a color-valued gradient $\partial_i=(\partial_{y_i^a})_a$, define scalar vector fields

$$
X_{a,ki}=[y_k,\partial_i]_{\mathfrak g}^{a},
\qquad
D_a=\sum_iX_{a,ii},
\qquad
\mathscr C_{a,ki}=X_{a,ki}-X_{a,ik}\quad(k<i).
\tag{2}
$$

These act componentwise on the fermion-valued wave function. Their scalar coefficients are real and their divergences vanish. For $u$ supported in a fixed ball $|y|\le\rho$, let $n=\|u\|$ and $e=q_L[u]$. The main estimate is

$$
\boxed{
\begin{aligned}
e\le E_0n^2\quad\Longrightarrow\quad
h^2\sum_{a,k,i}\|X_{a,ki}u\|^2
&\le C_{\rho,E_0}\left(s^{-1}n^2+\sqrt{Ne}\,n\right),\\
h^2\left(\sum_a\|D_au\|^2+
\sum_{a,k<i}\|\mathscr C_{a,ki}u\|^2\right)
&\le C_{\rho,E_0}\left(s^{-1}n^2+\sqrt{Ne}\,n\right).
\end{aligned}
}
\tag{3}
$$

In particular,

$$
\boxed{
q_L[u]\le C_0h\|u\|^2
\quad\Longrightarrow\quad
\left(h^2\sum_{a,k,i}\|X_{a,ki}u\|^2\right)^{1/2}
\le C_{\rho,C_0}s^{-1/2}\|u\|
=O(N^{-1/4})\|u\|.
}
\tag{4}
$$

The theorem concerns every compact physical form vector, not only a spectral packet. An unnormalized version below applies to compact observations of the actual global packet and to the complete row of joint mass observations. It does not control the ordinary derivative in a common color commutant, does not bound the dimension of an angular band, and does not by itself separate the centered charge coefficients.

These are forty-third-batch direct derivations, pending independent review. The focused exploration supplied the exact Clifford-to-scalar identity and a further active-derivative identity before its turn ended without a saved note. The main task completes their physical localization, domain and packet consequences here. The preceding potential-frame theorem, its Fierz identity and its correlated Yukawa column are used unchanged; no additional external theorem is imported.

## Exact scalarization

Keep the actual real coefficient space $\mathfrak{su}(N)\otimes\mathbb R^{16}$ and matrices

$$
A=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i,\qquad
A_j=\partial_jA,\qquad
(E\xi)^a=\sum_i y_i^a\gamma^i\xi,\qquad
E_j=\partial_jE.
\tag{5}
$$

Here the matrices of $\operatorname{ad}_{T_a}$ have entries $-f_{abc}$ in the convention of the potential-frame theorem. The Clifford generators satisfy $\{c_r,c_t\}=2\delta_{rt}$, and

$$
\mathcal J(M)=-\frac i4c^{\mathsf T}Mc,\qquad
F_j=\mathcal J(A_j),\qquad
[\mathcal J(A),F_j]=i\mathcal J([A_j,A]).
\tag{6}
$$

The actual first-order operator is

$$
\mathscr P_{A,\alpha}
=h\sum_jc(AE_je_\alpha)\partial_j
=h\sum_r c_r V_{r\alpha},
\qquad
V_{r\alpha}=\sum_j(AE_j)_{r\alpha}\partial_j.
\tag{7}
$$

The identity $\sum_jA_jE_j=0$ follows because each color summand contains $\operatorname{ad}_{T_a}T_a$. Hence every $V_{r\alpha}$ is divergence-free, so $\mathscr P_{A,\alpha}$ is formally skew-adjoint on the compact core.

The required vector-field commutator is exact:

$$
\boxed{
\sum_\alpha[V_{r\alpha},V_{t\alpha}]
=7\sum_j[A_j,A]_{rt}\partial_j.
}
\tag{8}
$$

For a direct verification, fix a coordinate $k=(\ell,c)$ and put

$$
U_k=\sum_jE_j(A_jE_k)^{\mathsf T}.
\tag{9}
$$

In color and spinor indices, the spin contraction is $\sum_i\gamma^i\gamma^\ell\gamma^i=-7\gamma^\ell$. The fully antisymmetric color tensor identifies the remaining coefficient with that of $A_k$. Thus $U_k=-7A_k$. The coefficient of $\partial_k$ in the left side of (8) is

$$
AU_k-(AU_k)^{\mathsf T}
=7(A_kA-AA_k),
\tag{10}
$$

which proves (8). This calculation includes the derivative of the coordinate-dependent coefficient $A$.

Expand the square in (7), using the Clifford relation and then (8):

$$
\sum_\alpha\mathscr P_{A,\alpha}^*\mathscr P_{A,\alpha}
=h^2\sum_{r,\alpha}V_{r\alpha}^*V_{r\alpha}
-\frac{7h^2}{2}\sum_jc^{\mathsf T}[A_j,A]c\,\partial_j.
\tag{11}
$$

The coefficient of the scalar vector-field array has the gamma decomposition

$$
A\,E(\partial)
=D\otimes I_{16}
+\sum_{k<i}\mathscr C_{ki}\otimes\gamma^{ki}.
\tag{12}
$$

Trace orthogonality of these fixed spin matrices applies to the scalar array in the first term of (11). It gives

$$
\sum_{r,\alpha}\|V_{r\alpha}u\|^2
=16\left(\sum_a\|D_au\|^2+
\sum_{a,k<i}\|\mathscr C_{a,ki}u\|^2\right).
\tag{13}
$$

Only after keeping the second term of (11) can one conclude the exact form identity

$$
\boxed{
\begin{aligned}
\sum_\alpha\|\mathscr P_{A,\alpha}u\|^2
={}&16h^2\left(\sum_a\|D_au\|^2+
\sum_{a,k<i}\|\mathscr C_{a,ki}u\|^2\right)\\
&-14h^2\sum_j
\langle u,[\mathcal J(A),F_j]\partial_ju\rangle.
\end{aligned}
}
\tag{14}
$$

The last expression is real. Indeed the coefficient is skew-adjoint and its summed divergence is zero:

$$
\sum_j\partial_j[\mathcal J(A),F_j]
=\sum_j[F_j,F_j]=0.
\tag{15}
$$

Thus no omitted scalar term is generated by integration by parts.

## Bound for the fermion correction

The accepted full correlated column gives, on the fixed ball,

$$
\left\|([\mathcal J(A),F_j])_j\right\|
\le C_\rho\sqrt{Nd}.
\tag{16}
$$

Its adjoint row has the same norm, since every entry is skew-adjoint. Consequently the absolute value of the last line of (14) is at most

$$
C_\rho h\sqrt{Nd}\,n\|h\nabla u\|
=C_\rho s^{-1}n\|h\nabla u\|.
\tag{17}
$$

The ordinary compact kinetic estimate is

$$
\|h\nabla u\|^2\le e+C_\rho n^2,
\tag{18}
$$

since the scalar potential is nonnegative and $\Phi$ is bounded on that ball. The potential-frame theorem also has the unnormalized bound

$$
\sum_\alpha\|\mathscr P_{A,\alpha}u\|^2
\le C_\rho\left[
s^{-1}n(n+\sqrt e)+
\sqrt N\sqrt e(n+\sqrt e)
\right].
\tag{19}
$$

It follows directly from the unsimplified commutator estimate there, the force estimate and the cubic anomaly bound. No division by $n$ is needed. Equations (14), (17)--(19) prove

$$
\boxed{
h^2\left(\sum_a\|D_au\|^2+
\sum_{a,k<i}\|\mathscr C_{a,ki}u\|^2\right)
\le C_\rho\left[
s^{-1}n(n+\sqrt e)+
\sqrt N\sqrt e(n+\sqrt e)
\right].
}
\tag{20}
$$

If $e\le E_0n^2$, this gives the second line of (3). On a physical vector the Gauss equation additionally identifies $D_au$ with the fermionic color generator up to its conventional factor $i$. The existing color Casimir bound therefore gives the stronger separate estimate

$$
h^2\sum_a\|D_au\|^2
\le24h^2Nd\,n^2=24s^{-2}n^2.
\tag{21}
$$

That improvement is consistent with (20), but it is not needed to discard the nonnegative Gauss term.

## Full active derivative and curvature

Define

$$
\mathcal K[u]=h^2\sum_{a,k,i}\|X_{a,ki}u\|^2,\qquad
\mathcal Q[u]=h^2\left(\sum_a\|D_au\|^2+
\sum_{a,k<i}\|\mathscr C_{a,ki}u\|^2\right).
\tag{22}
$$

The symmetric spatial part missing from the curl obeys another exact identity:

$$
\boxed{
\mathcal Q[u]
=\mathcal K[u]
-h^2\sum_{i,k}
\langle\partial_i u,\operatorname{ad}_{[y_i,y_k]_{\mathfrak g}}\partial_k u\rangle.
}
\tag{23}
$$

The color inner product and fermion inner product are understood in the last term. Its tensor is symmetric under simultaneous interchange of the two color-spatial indices, even though its color matrix and spatial slots are separately antisymmetric.

To verify every lower-order term, expand the curl square and the Gauss square. The difference of their scalar operators and the active operator is

$$
\sum_{a,i,k}(X_{a,ki}X_{a,ik}-X_{a,ii}X_{a,kk}).
\tag{24}
$$

The principal coefficient, by the Jacobi identity and skew-adjointness of $\operatorname{ad}$, is

$$
\mathcal F_{(ic),(ke)}
=\langle T_c,\operatorname{ad}_{[y_i,y_k]_{\mathfrak g}}T_e\rangle.
\tag{25}
$$

The adjoint Casimir equals $2N$. Differentiating (25) gives

$$
\sum_{i,c}\partial_{y_i^c}\mathcal F_{(ic),(ke)}
=-16N\,y_k^e.
\tag{26}
$$

The product rule in (24) gives exactly this same first-order coefficient. Therefore (24) is $\operatorname{div}(\mathcal F\nabla)$, whose quadratic form is the negative curvature term in (23). This verifies (23) without dropping a first-order operator.

Pointwise Cauchy--Schwarz and the color commutator bound imply

$$
\left|h^2\sum_{i,k}
\langle\partial_i u,\operatorname{ad}_{[y_i,y_k]}\partial_k u\rangle\right|
\le C\int \sqrt{v(y)}\,|h\nabla u(y)|^2\,dy.
\tag{27}
$$

The right side requires an actual weighted kinetic bound. A scalar potential moment alone would not justify its smallness.

## Physical localization of the curvature

Choose a fixed number $M_\rho$ so large that $2M_\rho-2\|\Phi\|_{|y|\le\rho}\ge1$. Use a real smooth scalar partition

$$
\chi_{\rm lo}^2+\chi_{\rm hi}^2=1,
\qquad
\operatorname{supp}\chi_{\rm hi}\subset\{s^2v\ge M_\rho\},
\qquad
\operatorname{supp}\chi_{\rm lo}\subset\{s^2v\le2M_\rho\}.
\tag{28}
$$

It is obtained from a fixed smooth angle profile of $s^2v/M_\rho$. The polynomial force bound $|\nabla v|^2\le C_\rho v$ on the compact ball gives

$$
|\nabla\chi_{\rm lo}|^2+|\nabla\chi_{\rm hi}|^2
\le C_\rho s^2.
\tag{29}
$$

Both multipliers are gauge invariant and preserve the physical form domain. Physical nonnegativity and scalar IMS imply

$$
q_L[\chi_{\rm hi}u]\le e+C_\rho h^2s^2n^2.
\tag{30}
$$

On its support the total potential is nonnegative, so this bounds $\|h\nabla(\chi_{\rm hi}u)\|^2$. The product rule and (29) then give

$$
\int\chi_{\rm hi}^2|h\nabla u|^2
\le C_\rho(e+h^2s^2n^2).
\tag{31}
$$

On the low part, $\sqrt v\le C_\rho/s$; on the whole ball, $\sqrt v\le C_\rho$. Equations (18), (28) and (31) therefore yield the needed estimate

$$
\boxed{
\int\sqrt v\,|h\nabla u|^2
\le C_\rho\left[
s^{-1}(e+n^2)+e+h^2s^2n^2
\right].
}
\tag{32}
$$

Since $h^2s^2\le Cs^{-1}$, the right side is bounded by a constant times the right side of (20). The positive term $e$ is absorbed by $\sqrt N\sqrt e(n+\sqrt e)$. Combining (20), (23), (27) and (32) proves the full unnormalized estimate

$$
\boxed{
\mathcal K[u]\le C_\rho\left[
s^{-1}n(n+\sqrt e)+
\sqrt N\sqrt e(n+\sqrt e)
\right].
}
\tag{33}
$$

This proves the first line of (3) and the low-form conclusion (4). No spectral localization or exact eigenvector equation was used.

## Actual packet and joint observation

The full true Dirichlet low packet on a fixed ball or annulus satisfies (4) when $\eta\le C_0h$, hence at the mass scale $\varepsilon=b/(dN^{4/3})$. For a unit vector in the actual global packet and a fixed compact radial cutoff $\chi$, scalar spectral IMS gives

$$
\|\chi u\|\le C_\chi,\qquad
q_L[\chi u]\le C_\chi(\eta+h^2).
\tag{34}
$$

Insert these absolute bounds in (33), without normalizing a potentially tiny observation. At $\eta\le C_0h$,

$$
\boxed{\mathcal K[\chi u]+\mathcal Q[\chi u]\le C_{\chi,C_0}s^{-1}.}
\tag{35}
$$

The same estimate applies to a whole family with controlled total norm and energy. If $n_*^2=\sum_\ell\|u_\ell\|^2$ and $e_*=\sum_\ell q_L[u_\ell]$, Cauchy--Schwarz in (33) gives

$$
\boxed{
\sum_\ell\mathcal K[u_\ell]
\le C_\rho\left[
s^{-1}n_*(n_*+\sqrt{e_*})+
\sqrt N\sqrt{e_*}(n_*+\sqrt{e_*})
\right].
}
\tag{36}
$$

The same formula holds for $\sum_\ell\mathcal Q[u_\ell]$. Apply this to the actual joint frame $u_\ell=G_{jk}u$ from [the mass-resolution theorem](core-mass-scale-resolution.md). Its exact norm sum and aggregate image energy imply

$$
\sum_{j,k}\mathcal K[G_{jk}u]
\le C_\chi s^{-1}
\tag{37}
$$

at mass energy for the permitted growing channel numbers. There is again no extra channel-count factor. This observation keeps every angular component and the continuous part of the global packet.

For a geometric interpretation, define the positive color matrix

$$
\Lambda_y=\sum_k\operatorname{ad}_{y_k}^*\operatorname{ad}_{y_k}.
\tag{38}
$$

Then $\mathcal K[u]=\sum_i\|\Lambda_y^{1/2}h\partial_i u\|^2$. For any $a>0$, its pointwise high-frequency projector obeys

$$
\sum_i\|\mathbf1_{[a^2,\infty)}(\Lambda_y)h\partial_i u\|^2
\le a^{-2}\mathcal K[u].
\tag{39}
$$

In the low-form case, derivative components with $a\gg N^{-1/4}$ therefore have vanishing total norm. This constrains color-active momentum, while leaving the common commutant and sufficiently small eigenvalues of $\Lambda_y$ unconstrained. Typical color scales can be smaller than this threshold; no uniform scalar ellipticity follows.

## Domain and remaining target

All identities begin on smooth compact physical vectors. Their coefficients are polynomial on a fixed ball, and every first-order norm and curvature form above is continuous on its $H^1$ form space at fixed rank. The physical $L$ form norm is equivalent to the $H^1$ norm on that compact region. Gauge averaging preserves the approximation. The scalar partition in (28) preserves physicality and the Dirichlet zero trace, so (30) uses the same nonnegative physical operator. Form closure proves (3), (20) and (33) for the stated domain without a boundary assumption on a differentiated image.

The completed scalarization removes the missing fermion and curvature step in the earlier kinetic constraint. It supplies actual ordinary derivative information that can also be applied to a compact mean-drift image once that image's form energy is known. It does not show that all ordinary momenta are small, that the centered mean-product is $o(h)$, or that a joint potential–Yukawa band has bounded dimension. Those coupled conditions and the original positive point-spectrum question remain unresolved.

## Frequency continuation

The [forty-sixth-batch refinement](core-balanced-kinetic.md) retains the one-particle coefficient size through this scalarization and bounds curvature directly by its square. On the natural small-frequency region it improves the active derivative norm to $O(N^{-1/2})$, with full unnormalized and actual mean-image estimates. Ordinary orbit energy can still have order one, as the same note proves for a nonvanishing actual observation.
