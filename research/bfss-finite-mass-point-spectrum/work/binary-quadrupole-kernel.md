# Binary quadrupole kernel

## Result

The common sixteen-charge constraint in [the weak binary channel asymptotic](binary-weak-channel-asymptotic.md) leaves exactly one complex amplitude. On the complete relative Clifford module, without imposing a singlet or a fermion-parity condition in advance,

$$
\boxed{
\mathcal K_2
=\left\{Y\in\mathcal Y_2(S^8)\otimes\mathcal F_{\mathrm{rel}}:
D_\alpha(r^{-9}Y)=0\ \text{for every }\alpha\right\}
=\mathbb C Y_*.
}
\tag{1}
$$

Here $\mathcal F_{\mathrm{rel}}=44\oplus84\oplus128$, and $Y_*$ is the unique unit vector, up to phase, in the diagonal Spin(9)-invariant subspace of $\mathcal Y_2\otimes44$. In a symmetric traceless tensor realization of the $44$,

$$
Y_*(\omega)=c_*\omega_i\omega_j|s_{ij}\rangle,
\qquad c_*>0
\tag{2}
$$

after fixing the phase of that realization. The normalization is given below. No $84$ or $128$ component, and no nonsinglet component of $\mathcal Y_2\otimes44$, survives all sixteen equations.

The finite-dimensional identity proving (1) is

$$
\boxed{
\sum_{\alpha=1}^{16}\int_{S^8}
\left\|D_\alpha(r^{-9}Y)\big|_{r=1}\right\|^2\,d\omega
=22\langle Y,C_{\mathrm{tot}}Y\rangle_{S^8},
}
\tag{3}
$$

where $C_{\mathrm{tot}}$ is the nonnegative Casimir of the diagonal Spin(9) action. This is an exact algebraic identity, not a numerical rank calculation. In particular, (1) does not assert that an actual channel occupies this one-dimensional space nontrivially.

## Convention

Choose real symmetric $16\times16$ matrices $\Gamma^i$ with $\{\Gamma^i,\Gamma^j\}=2\delta_{ij}I$, and Hermitian relative fermions with $\{\theta_\beta,\theta_\gamma\}=\delta_{\beta\gamma}I$. Put

$$
\begin{aligned}
M_{\alpha i}&=\Gamma^i_{\alpha\beta}\theta_\beta,
&D_\alpha&=-iM_{\alpha i}\partial_i,
&H_\alpha&:=iD_\alpha=M_{\alpha i}\partial_i,\\
\Gamma^{ij}&:=\tfrac12[\Gamma^i,\Gamma^j],
&J_{ij}&:=-\frac{i}{4}\theta_\beta
\Gamma^{ij}_{\beta\gamma}\theta_\gamma,
&L_{ij}&:=-i(x_i\partial_j-x_j\partial_i).
\end{aligned}
\tag{4}
$$

The $J_{ij}$ and $L_{ij}$ are Hermitian rotation generators, with $J_{ji}=-J_{ij}$ and $L_{ji}=-L_{ij}$. Define

$$
\begin{aligned}
C_F&:=\sum_{i<j}J_{ij}^{\,2},
&C_L&:=\sum_{i<j}L_{ij}^{\,2},\\
L\mathbin{\cdot}J&:=\sum_{i<j}L_{ij}J_{ij},
&C_{\mathrm{tot}}&:=\sum_{i<j}(L_{ij}+J_{ij})^2
=C_L+C_F+2L\mathbin{\cdot}J.
\end{aligned}
\tag{5}
$$

This is the same fermionic normalization as in [the common-row monopole calculation](binary-effective-channel-transport.md#十六行共同约束排除-monopole). The scalar product is conjugate-linear in its first slot.

## Clifford contraction

For a fixed row, the symmetric part of the product of the $M_{\alpha i}$ gives

$$
\{M_{\alpha i},M_{\alpha j}\}=\delta_{ij}I,
\qquad
H_\alpha^2=\frac12\Delta,
\qquad
D_\alpha^2=-\frac12\Delta.
\tag{6}
$$

Summing over the sixteen rows instead gives

$$
\begin{aligned}
\sum_\alpha M_{\alpha i}M_{\alpha j}
&=\theta_\beta(\Gamma^i\Gamma^j)_{\beta\gamma}\theta_\gamma\\
&=8\delta_{ij}I+4iJ_{ij}.
\end{aligned}
\tag{7}
$$

For $i=j$, the first term is $\sum_\beta\theta_\beta^2=8I$; for $i\ne j$, (7) is precisely the definition of $J_{ij}$. With $E=x\cdot\nabla$ and $M_\alpha(x)=x_iM_{\alpha i}$, (7) implies the operator identity

$$
\begin{aligned}
\sum_\alpha M_\alpha(x)H_\alpha
&=8E+4i\sum_{i,j}x_iJ_{ij}\partial_j\\
&=8E-4L\mathbin{\cdot}J.
\end{aligned}
\tag{8}
$$

The sign follows from $\sum_{i,j}x_iJ_{ij}\partial_j=iL\mathbin{\cdot}J$. All sums and operators in (7)–(8) act on the full $256$-dimensional module.

## Casimir value

The angular quadratic harmonic representation is $\mathcal Y_2(S^8)\cong44$, so

$$
C_L=2(2+7)I=18I.
\tag{9}
$$

The same value holds on each of the three fermionic summands. To check its normalization explicitly, in $B_4$ orthonormal weight coordinates the Weyl vector and the three highest weights are

$$
\begin{aligned}
\rho&=(7/2,5/2,3/2,1/2),\\
\lambda_{44}&=(2,0,0,0),\\
\lambda_{84}&=(1,1,1,0),\\
\lambda_{128}&=(3/2,1/2,1/2,1/2).
\end{aligned}
\tag{10}
$$

The Casimir $(\lambda,\lambda+2\rho)$ equals $18$ in each case. Thus

$$
C_F=18I\quad\text{on all of }\mathcal F_{\mathrm{rel}},
\qquad
C_{\mathrm{tot}}=36I+2L\mathbin{\cdot}J
\quad\text{on }\mathcal Y_2\otimes\mathcal F_{\mathrm{rel}}.
\tag{11}
$$

For $f=r^{-9}Y$ in the sector of interest, $Ef=-9f$. Equations (8) and (11) already show that

$$
\sum_\alpha M_\alpha(x)H_\alpha f=-2C_{\mathrm{tot}}f.
\tag{12}
$$

Consequently the common charge kernel is contained in the diagonal invariant subspace. The next identity proves the converse as well.

## Positive shell identity

Let $f=r^hY$ be any smooth vector-valued homogeneous harmonic function on $\mathbb R^9\setminus\{0\}$. Set

$$
N(f):=\sum_\alpha\int_{S^8}
\|H_\alpha f|_{r=1}\|^2\,d\omega,
\qquad
B(f):=\langle Y,(8h-4L\mathbin{\cdot}J)Y\rangle_{S^8}.
\tag{13}
$$

For every row, (6) and $\Delta f=0$ give

$$
\sum_i\partial_i\langle f,M_{\alpha i}H_\alpha f\rangle
=\|H_\alpha f\|^2+\langle f,H_\alpha^2f\rangle
=\|H_\alpha f\|^2.
\tag{14}
$$

Integrate (14) over the shell $a<r<b$, with $0<a<b<\infty$, and sum over rows. Homogeneity evaluates the left bulk integral and the two boundary integrals as

$$
N(f)\int_a^b r^{2h+6}\,dr
=B(f)\bigl(b^{2h+7}-a^{2h+7}\bigr).
\tag{15}
$$

Indeed, the outer flux at radius $r$ is $r^{2h+7}B(f)$ by (8), while the inner flux has the opposite normal. In particular, for $2h+7\ne0$,

$$
N(f)=(2h+7)\langle Y,(8h-4L\mathbin{\cdot}J)Y\rangle_{S^8}.
\tag{16}
$$

No boundary condition at zero or infinity has been imposed. In the quadrupole sector, $h=-9$ and $Y\in\mathcal Y_2$ make $f$ harmonic. Using (11), formula (16) becomes

$$
\begin{aligned}
N(f)
&=-11\langle Y,(-72-4L\mathbin{\cdot}J)Y\rangle\\
&=22\langle Y,C_{\mathrm{tot}}Y\rangle\\
&=22\sum_{i<j}\|(L_{ij}+J_{ij})Y\|_{L^2(S^8)}^2.
\end{aligned}
\tag{17}
$$

Since $\|H_\alpha f\|=\|D_\alpha f\|$, this is (3). The left side vanishes exactly when every charge vanishes on the sphere, and hence everywhere off zero by homogeneity. The right side vanishes exactly when $Y$ is invariant under the connected group Spin(9).

## Singlet multiplicity

Schur's lemma now yields

$$
\begin{aligned}
\dim\mathcal K_2
&=\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
\bigl(\mathcal Y_2^*,44\oplus84\oplus128\bigr)\\
&=1,
\end{aligned}
\tag{18}
$$

because $\mathcal Y_2\cong44$ is irreducible and self-dual, and occurs exactly once in $\mathcal F_{\mathrm{rel}}$. This proves the full classification (1), including the absence of other Spin(9) types.

For an explicit unit convention, realize the $44$ by symmetric traceless states satisfying

$$
\langle s_{ij},s_{kl}\rangle
=\frac12(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})
-\frac19\delta_{ij}\delta_{kl}.
\tag{19}
$$

The contraction in (2) is invariant and has pointwise squared norm $8/9$. With the usual surface measure,

$$
c_*=\sqrt{\frac{9}{8|S^8|}},
\qquad
|S^8|=\frac{32\pi^4}{105},
\qquad
\|Y_*\|_{L^2(S^8)}=1.
\tag{20}
$$

This normalization fixes the magnitude of the basis profile only. It supplies no normalization, lower bound, or nonvanishing statement for a coefficient selected by an actual BFSS zero mode.

## Channel consequence

For the fixed parent and child zero modes of the weak-asymptotic theorem, its unique leading profile can therefore be written

$$
Y_2=A\,Y_*,\qquad A\in\mathbb C,
\tag{21}
$$

with precisely the remainder and convergence estimates established there. With the scalar-product convention in this note, $A=\langle Y_*,Y_2\rangle_{S^8}$. Thus one fixed normalized singlet test determines the leading profile; quadratic tests orthogonal to $Y_*$ have zero leading coefficient.

The scalar $A$ may be zero. This algebraic classification neither makes the channel-amplitude map injective nor excludes parent mass in other channels or outside the tube. It adds no rank-uniform estimate and does not imply a positive point-spectrum atom.

## Provenance

The unit entry was read in full. The forum is closed, there is no partner, and neither another research unit nor `AGENTS2.md` was read. The Markdown style skill is used. A focused algebra helper derived the same shell-Casimir identity with anti-Hermitian generators; the displayed proof fixes the Hermitian convention of the existing common-row calculation and includes the complete kernel multiplicity and unit-profile normalization. Only this new note was written; no old note, shared metadata or commit was changed. The result is a new finite-dimensional derivation, pending separate review.
