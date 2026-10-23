# True-normal magnetic coefficient

Date: 2026-10-23. Batch: 091. The [entry](../ENTRY.md) was read in full. This note computes the homogeneous quartic child multiplier at order $m^{-3}$ in the actual true-normal chart. It is a new chart-specific calculation; the fixed-affine calculation in [positive threshold static virial](positive-threshold-static-virial.md) is used only for comparison and was not rerun.

Let $e$ be the center direction, let $m$ be the root separation, and put $T=I-3ee^{\mathsf T}$. With $F_{ij}=[B_i,B_j]_{\mathbb R}$ and $V_4=\frac12\sum_{i<j}\|F_{ij}\|^2$, the result is

$$
\boxed{
\mathcal E_{\mathrm{quad}}(m,B)
=\frac1{m^3}\left(
\frac12\sum_{\alpha\perp e}\|F_{e\alpha}\|^2
-\sum_{\alpha<\beta,\ \alpha,\beta\perp e}\|F_{\alpha\beta}\|^2
\right)+O_K(m^{-4})
=-\frac{(TB)\cdot\nabla_BV_4}{2m^3}+O_K(m^{-4}).
}
\tag{1}
$$

The coefficient acts as the identity on the complete neutral Clifford fiber. It is the magnetic partner of the [known true-normal returned kinetic tensor](survivor-child-kinetic-return.md). Equation (1) does not determine the neutral Yukawa partner by itself.

## Actual normal Hessian

Work in the complex two-component off-block representation, with Hermitian traceless child matrices. Write $D_i=me_iI_2+B_i$, $S=\sum_iD_i^2$, and define

$$
(Ly)_i=D_i y,\qquad
P=I-LS^{-1}L^*,\qquad N_B=\operatorname{Ran}P.
\tag{2}
$$

The omitted common factor $-i$ in $L$ has no effect on its range or on $P$. The complex normal dimension is sixteen. Expand the actual potential $V_4(b+Y)$ to second order in the off-block displacement. Its two terms are the linear-curvature square and the magnetic cross term:

$$
\sum_{i<j}\|D_i y_j-D_j y_i\|_{\mathbb C^2}^2
+2\operatorname{Re}\sum_{i<j}y_i^*[B_i,B_j]y_j.
\tag{3}
$$

In (3) the bracket inside the complex matrix expression is the ordinary commutator. It is $iF_{ij}$, so its Hilbert–Schmidt norm equals that of $F_{ij}$. The first summand in (3) has matrix $S\delta_{ij}-D_iD_j+[D_i,D_j]$. The second supplies one more commutator. Since $L^*y=0$ on the normal space, the actual normal Hessian is therefore

$$
M_N=\left.P\mathcal A P\right|_{N_B},
\qquad
\mathcal A_{ij}=S\delta_{ij}+2[B_i,B_j].
\tag{4}
$$

The normal kinetic metric at $Y=0$ is Euclidean. Hence its bosonic vacuum energy is $\operatorname{Tr}_{N_B}\sqrt{M_N}$. The real dimension is twice the complex dimension, canceling the bosonic factor $1/2$. For Hermitian Euclidean gamma matrices the fast Dirac matrix is $\mathcal D=\sum_i\gamma_i\otimes D_i$, so

$$
\mathcal D^2=I_{16}\otimes S
+\sum_{i<j}\gamma_i\gamma_j\otimes[B_i,B_j],
\qquad
\mathcal E_{\mathrm{quad}}
=\operatorname{Tr}_{N_B}\sqrt{M_N}
-\frac12\operatorname{Tr}_{\mathbb C^{16}\otimes\mathbb C^2}|\mathcal D|.
\tag{5}
$$

At $B=0$ these energies are $16m$ and $-16m$. The normal and fermionic gaps persist for bounded $B$ and large $m$, so the finite traces have analytic inverse-mass expansions. No charge-square replacement of the frozen Hamiltonian has been made.

## Transverse curvature

First set $B_e=0$. For an SU(2) child, $\sum_\alpha B_\alpha^2=qI_2$. Let $\mathcal C_{ij}=[B_i,B_j]$, $\mathcal A_2=qI+2\mathcal C$, and let $P_0$ project onto $e^\perp$. With $\varepsilon=m^{-1}$,

$$
P=P_0+\varepsilon P_1+\varepsilon^2P_2+O(\varepsilon^3),
\qquad
P_2=-BB^*+qee^*,
\qquad
\mathcal A=m^2(I+\varepsilon^2\mathcal A_2).
\tag{6}
$$

Adjoin the constant eigenvalue $m^2$ on the two-dimensional orbit range. The normal square-root trace is then the trace of $m\sqrt{I+\varepsilon^2P\mathcal A_2P}$ minus $2m$. Its quartic coefficient is

$$
\frac12\operatorname{Tr}(\mathcal A_2P_2)
-\frac18\operatorname{Tr}(\mathcal A_2P_0\mathcal A_2P_0).
\tag{7}
$$

Put $\mathcal F_\perp=\sum_{\alpha<\beta}\|F_{\alpha\beta}\|^2$. Cyclicity gives $\operatorname{Tr}\sum_{\alpha,\beta}B_\alpha[B_\alpha,B_\beta]B_\beta=\mathcal F_\perp$, and hence

$$
\operatorname{Tr}(\mathcal A_2P_2)=-2\mathcal F_\perp,
\qquad
\operatorname{Tr}(\mathcal A_2P_0\mathcal A_2P_0)
=16q^2+8\mathcal F_\perp.
\tag{8}
$$

Thus the bosonic coefficient is $-2q^2-2\mathcal F_\perp$. In the fermionic trace, $\operatorname{Tr}(\gamma_i\gamma_j)=0$ for $i\ne j$ and $\operatorname{Tr}(\gamma_i\gamma_j\gamma_k\gamma_l)=-16\delta_{(ij),(kl)}$ on ordered pairs give the coefficient $2q^2+\mathcal F_\perp$. Their sum is exactly $-\mathcal F_\perp$.

## Longitudinal curvature

For the remaining coefficient choose $B_e=a\sigma_3$, $B_1=b\sigma_1$, and all other child matrices zero. The seven inactive spatial directions each have squared-frequency matrix $S=(mI+a\sigma_3)^2+b^2I$. On the active two-direction space use the nonorthonormal normal inclusion

$$
N=\begin{pmatrix}-(mI+a\sigma_3)^{-1}b\sigma_1\\ I_2\end{pmatrix},
\qquad
G=N^*N,\qquad
M=N^*\begin{pmatrix}S&2C\\-2C&S\end{pmatrix}N,
\qquad C=[a\sigma_3,b\sigma_1].
\tag{9}
$$

The two active squared frequencies are the eigenvalues of $G^{-1}M$. This keeps the true normal metric, rather than substituting the affine-slice kinetic matrix. Their combined $m^{-3}$ coefficient and that of the seven inactive spatial pairs are respectively

$$
-3a^2b^2-\frac14b^4,
\qquad
7a^2b^2-\frac74b^4.
\tag{10}
$$

The Dirac matrix uses only two anticommuting gamma matrices, whose irreducible two-dimensional representation occurs eight times. Its absolute trace is $32\sqrt{m^2+b^2}$ for sufficiently large $m$, so the fermionic energy contributes $2b^4$ at this order. The total is $4a^2b^2=\frac12\|F_{e1}\|^2$. The [new exact symbolic calculation](true-normal-magnetic-coefficient.py), with [recorded output](true-normal-magnetic-coefficient.txt), evaluates (9)–(10) and this last equality. The earlier affine calculation was not executed.

## General child tuple

The homogeneous fourth-degree coefficient is invariant under child SU(2) and the spatial stabilizer of $e$. Identify $B_e$ with a color vector $h$ and $B_\alpha$ with color vectors $v_\alpha$. Every such real invariant is a linear combination of

$$
|h|^4,\quad
|h|^2\sum_\alpha|v_\alpha|^2,\quad
\sum_\alpha(h\cdot v_\alpha)^2,\quad
\left(\sum_\alpha|v_\alpha|^2\right)^2,\quad
\sum_{\alpha,\beta}(v_\alpha\cdot v_\beta)^2.
\tag{11}
$$

No spatial epsilon tensor has sufficiently low degree to add an invariant. On every commuting tuple the two color eigenlines have ordinary separation vectors; their eight complex normal oscillator frequencies cancel their filled spinor energies exactly. Imposing this vanishing on (11) leaves precisely the two curvature invariants $\sum_\alpha\|F_{e\alpha}\|^2$ and $\mathcal F_\perp$. The calculations above determine their coefficients as $1/2$ and $-1$. The same invariance and commuting-locus vanishing eliminate lower-degree terms, proving (1) for arbitrary bounded noncommuting child tuples.

## Normalization and scope

At radial order $m^{-3}$, (1) is the full homogeneous fourth-degree child multiplier of the normalized reduction. The remaining fast quartic, gauge, density, and Born–Huang terms start at $m^{-2}$; their next bounded-child jet is linear in $B$, not quartic. The leading normal Yukawa return likewise starts at $m^{-2}$ and its next coefficient has degree one in the child. The insertion of the common scalar child potential into the leading reconstruction metric cancels under positive Gram normalization, since it commutes with that leading fast dressing. Slow derivative ordering does not add a fourth-degree child multiplier at this order. These facts leave (5) as the complete contribution to the specified monomial class.

The fixed-affine result is $m^{-3}(3V_{4,e\perp}+2V_{4,\perp\perp})$, whereas (1) is $m^{-3}(V_{4,e\perp}-2V_{4,\perp\perp})$. Their difference is exactly $-m^{-3}(P_\perp B)\cdot\nabla_BV_4$. This agrees with the separately computed normal-to-affine base displacement, and explains why the affine coefficient must not be inserted unchanged into the true-normal frame.

The separate [normalized chart transfer](binary-normal-chart-transfer.md) supplies the full child coefficient, including its neutral Yukawa partner, by transporting the complete accepted affine dressed graph and fixing its true-normal coefficient frame by polar normalization. It gives $(2m^3)^{-1}S_T$ on the established finite-window annular source class. That conclusion is not supplied by a zero-fermion determinant or by the scalar equality (1). General physical center-momentum terms and a uniform survivor-window propagator remain separate. The new deductions await independent review.
