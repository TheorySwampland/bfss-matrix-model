# Active spin-three quartic

Date: 2026-10-14. Batch: 038. Status: explicit pure-spin-three quartic and full transverse scalar Hessian at its tetrahedral zero; new algebra awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. The [averaged cubic calculation](averaged-cubic-core.md) and [weighted quartic cell](weighted-quartic-core-operator.md) are accepted inputs. No quantum reducing subspace or real approximate eigenvalue is asserted.

## Result

Let $c_i=C_i$ be the active spin-three profile, with $C_{ijk}$ real, fully symmetric, and trace free. Set

$$
Q_{ij}=\operatorname{Tr}(C_iC_j),\qquad
n=\operatorname{Tr}Q=\|c\|^2,\qquad Q_0=Q-\frac n3I.
$$

The complete periodic-cell quartic on this seven-dimensional block is

$$
\boxed{\mathcal V_4(0,c,0,0)=\frac92\operatorname{Tr}Q_0^2.}
\tag{1}
$$

It is nonnegative, despite the negative kinetic term $-\mu|D_c|^2/2$. In particular, it is not a negative confining potential for that kinetic sign. It has a nontrivial zero cone, containing all rotations and real multiples of

$$
(C^\star_1,C^\star_2,C^\star_3)
=(E_{23}+E_{32},E_{31}+E_{13},E_{12}+E_{21}).
\tag{2}
$$

Here $n=6$ and $Q=2I$. Let $e=C^\star/\sqrt6$ be the mass-one profile. At $Y=(0,Re,0,0)$ the mass-metric scalar Hessian of the **complete** quartic has the following blocks; mixed blocks vanish.

| Normal block | Subspace | Dimension | Hessian eigenvalue |
| --- | --- | ---: | ---: |
| $c$ | Tangent to the rotated zero cone | 4 | $0$ |
| $c$ | Orthogonal spin-three shape variation | 3 | $24R^2/5$ |
| $s$ | Diagonal shear in the frame of (2) | 2 | $0$ |
| $s$ | Off-diagonal shear | 3 | $-12\mu R^2$ |
| $a$ | Entire active spin-one block | 3 | $-8R^2/35$ |
| $b$ | All six perpendicular spin-two copies | 30 | $0$ |

Thus the new flat classical direction has three inverted quadratic directions within the $c$ block and three within the shear block. The active spin-one quadratic block has both kinetic and potential signs negative. The thirty perpendicular variables retain their kinetic term even though their scalar quadratic curvature at this cone is zero. None can be deleted from the quantum operator.

## Pure block calculation

It suffices to use unit orbit amplitude. For $Z=q c$, define the time-independent quadratic source

$$
D_i(c)=\sum_{j=1}^3\left(
[C_j,[C_j,T_i]]+[C_j,[T_j,C_i]]+[T_j,[C_j,C_i]]
\right).
$$

The cell source is $\mathcal C=q^3D(c)$. Direct contraction of the symmetric trace-free tensor gives

$$
D_i(c)=\sum_j(2n\delta_{ij}-5Q_{ij})T_j,
\qquad
V(c)=\operatorname{Tr}Q^2-\frac{n^2}{4}.
\tag{3}
$$

These are finite polynomial identities in all seven components, not an inference from one representative. An explicit coordinate form that verifies them by multiplication is

$$
C_1=\begin{pmatrix}
\alpha&\beta&\gamma\\
\beta&\delta&\varepsilon\\
\gamma&\varepsilon&-\alpha-\delta
\end{pmatrix},\quad
C_2=\begin{pmatrix}
\beta&\delta&\varepsilon\\
\delta&\zeta&\eta\\
\varepsilon&\eta&-\beta-\zeta
\end{pmatrix},
$$

$$
C_3=\begin{pmatrix}
\gamma&\varepsilon&-\alpha-\delta\\
\varepsilon&\eta&-\beta-\zeta\\
-\alpha-\delta&-\beta-\zeta&-\gamma-\eta
\end{pmatrix},
\qquad (T_i)_{jk}=-i\epsilon_{ijk}.
\tag{4}
$$

The source has only a radial part and a shear part:

$$
D_{\mathrm{rad}}=\frac n3\mathbf T,
\qquad (D_s)_i=-5(Q_0)_{ij}T_j,
$$

$$
\|D_{\mathrm{rad}}\|^2=\frac23n^2,
\qquad \|D_s\|^2=50\operatorname{Tr}Q_0^2.
\tag{5}
$$

They belong to the $\lambda=6$ and $\lambda=0$ Jacobi blocks, respectively. Since

$$
\mathcal J_0q=2q^3,\qquad
\mathcal J_6q=-4q^3,
$$

and these solutions are orthogonal to their respective periodic kernels,

$$
\mathcal J^\dagger\mathcal C
=q\left(\frac12D_s-\frac14D_{\mathrm{rad}}\right).
\tag{6}
$$

The bare broken-group momentum vanishes because position and velocity are proportional to the same profile. The drift correction also vanishes: the response (6) is even in time whereas every broken tangent to $X_0'$ is odd. Hence $d=0$ for every pure $c$ profile.

Using $\langle q^4\rangle=1/3$, the complete fixed-action cell gives

$$
\begin{aligned}
\mathcal V_4(c)
&=\frac13V(c)+\frac1{12}\|D_s\|^2
-\frac1{24}\|D_{\mathrm{rad}}\|^2\\
&=\left(\frac13+\frac{25}{6}\right)
\operatorname{Tr}Q_0^2
+\frac{n^2}{36}-\frac{n^2}{36},
\end{aligned}
$$

which proves (1). The negative radial response is essential to the cancellation of the isotropic invariant.

For orientation, the harmonic tensor with polynomial $x^3-3xy^2$ has $(n,\operatorname{Tr}Q^2)=(4,8)$ and $\mathcal V_4=12$, giving the mass-one coefficient $3/4$. The tensor with polynomial $2z^3-3zx^2-3zy^2$ has $(n,\operatorname{Tr}Q^2)=(10,44)$ and $\mathcal V_4=48$, giving the mass-one coefficient $12/25$. The polynomial convention is $C_{ijk}x_ix_jx_k$.

## Tetrahedral zero

The profile (2) belongs to an exact family of breathing configurations. Direct matrix multiplication proves the stronger polynomial identity

$$
Y_i=uT_i+wC_i^\star
\quad\Longrightarrow\quad
\sum_j[Y_j,[Y_j,Y_i]]=2(u^2+w^2)Y_i.
\tag{7}
$$

For $u=\cos\theta$, $w=\sin\theta$, $X_i(t)=q(t)Y_i$ therefore solves the full active bosonic equations with the original period and amplitude. At $\theta=0$, its first and second coefficients are $qC^\star$ and $-q\mathbf T/2$. The latter is exactly (6), because $D(C^\star)=2\mathbf T$. The quartic bare term is $1$, the response term is $-1$, and the charge term is zero.

To obtain the curvature, linearize $Q_0$ in (4) at $\varepsilon=1$ with all other components zero:

$$
\delta Q_0=
\begin{pmatrix}
0&2(\gamma+\eta)&-2\zeta\\
2(\gamma+\eta)&0&-2\alpha\\
-2\zeta&-2\alpha&0
\end{pmatrix}.
$$

Consequently the quadratic coefficient in $\mathcal V_4(C^\star+z)$ is

$$
36\left[\alpha^2+\zeta^2+(\gamma+\eta)^2\right].
\tag{8}
$$

The trace metric on these seven coordinates is obtained from

$$
\|z\|^2=
4\alpha^2+6\beta^2+4\gamma^2+6\delta^2
+6\varepsilon^2+4\zeta^2+4\eta^2
+6\alpha\delta+6\beta\zeta+2\gamma\eta.
\tag{9}
$$

The Hessian relative to (9) has eigenvalues $144/5$ with multiplicity three and zero with multiplicity four. The nonzero eigenspace is spanned by the three zonal harmonic cubics $x_i(5x_i^2-3|x|^2)$, each having tensor norm squared $10$. The kernel consists of the radial direction and the three infinitesimal spatial rotations of $C^\star$. Near a nonzero point of this orbit cone, these four directions account for the whole local zero set: three independent entries of $Q_0$ have rank-three derivative, and the rotated cone is already a four-dimensional submanifold of their common zero set.

## Transverse cell

The complete scalar Hessian can be computed without solving any new non-elementary time equation. Let $p$ be a profile in one of the $s,a,b$ blocks, with time factor $f=1,qr,r$, respectively, and write

$$
Z=qC^\star+\epsilon f p.
$$

Let $D_p=\frac12D^3V(\mathbf T)[p,p]$, let $D_{cp}=D^3V(\mathbf T)[C^\star,p]$, and let $B_p$ be the coefficient of $\epsilon^2$ in $V(C^\star+\epsilon p)$. The source is

$$
q^3D(C^\star)+\epsilon q^2fD_{cp}
+\epsilon^2qf^2D_p.
$$

Pairing its last term with the radial response $-q\mathbf T/2$ contributes

$$
-\frac{\lambda_p}{2}\langle q^2f^2\rangle\|p\|^2,
\tag{10}
$$

since $(\mathbf T,D_p)=\lambda_p\|p\|^2$. The relevant scalar identities are

$$
\mathcal J_2^\dagger(q^2)=-\frac12,
\qquad \mathcal J_2^\dagger(q^2r)=\frac14r,
$$

$$
\langle q^2r^2\rangle=\frac25\mu,
\qquad \langle q^4r^2\rangle=\frac2{21}.
\tag{11}
$$

The averages follow from $\langle q^{m+4}\rangle=(m+1)\langle q^m\rangle/(m+3)$.

For a shear $s_i=S_{ij}T_j$, use

$$
S=\begin{pmatrix}x&u&v\\u&y&w\\v&w&-x-y\end{pmatrix},
\qquad d=x^2+xy+y^2,\quad o=u^2+v^2+w^2.
$$

Exact contraction gives

$$
\|s\|^2=4(d+o),\quad B_s=4d+16o,
\quad \|D_{cs}\|^2=16d+640o.
$$

The mixed source lies entirely in $\lambda=2$; it may include removed gauge directions, which have the same scalar cell. Time parity sets the charge correction to zero. Equations (10)–(11) give the $c^2s^2$ coefficient at $c=C^\star$:

$$
\mu\left(B_s-\frac14\|D_{cs}\|^2\right)
=-144\mu o=-36\mu\|s_{\mathrm{off}}\|^2.
\tag{12}
$$

For the active spin-one profile

$$
p_{i,jk}=\delta_{ij}v_k+\delta_{ik}v_j
-\frac23\delta_{jk}v_i,
$$

one finds

$$
\|p\|^2=\frac{20}{3}|v|^2,\quad B_p=-8|v|^2,
\quad D_{cp}=0.
$$

The mixed broken-group momentum also vanishes. With $\lambda_p=12$, the coefficient is

$$
\frac2{21}\left(B_p-6\|p\|^2\right)
=-\frac{32}{7}|v|^2=-\frac{24}{35}\|p\|^2.
\tag{13}
$$

Finally, put one perpendicular profile $B=S$ in a single spatial coordinate. Here $\|B\|^2=2(d+o)$, and contraction gives

$$
B_B=6d+2o,\qquad
\|D_{cB}\|^2=32o.
$$

The mixed source belongs to the broken spatial-rotation $\lambda=2$ block. For a generator rotating active coordinate $i$ into this perpendicular coordinate, set $h_i=\operatorname{Tr}(C_i^\star B)$. Its Gram matrix is $G_{ij}=2\delta_{ij}$, and

$$
j_i=-\frac43h_i,\qquad
(t_i,D_{cB})=-4h_i,\qquad
2\langle(t_i r,\mathcal J^\dagger(q^2rD_{cB}))\rangle
=-\frac43h_i.
$$

Thus $d_i=0$ even though the bare charge need not vanish. The complete coefficient is

$$
\frac{2\mu}{5}\left(B_B-3\|B\|^2
+\frac18\|D_{cB}\|^2\right)=0.
\tag{14}
$$

Spatial reflection excludes cross terms between distinct perpendicular copies. Canonical conjugation and time reflection exclude mixed Hessian blocks: $s$ has conjugation sign plus, $c,a,b$ sign minus; $c$ is time even and $a$ time odd; a single perpendicular factor is forbidden. This proves the complete table following (2). All displayed source-block identities, including $D^2V(\mathbf T)D_{cs}=2D_{cs}$ and $D^2V(\mathbf T)D_{cB}=2D_{cB}$, were evaluated as exact polynomial matrix identities using `uv run --with sympy`.

## Quantum consequence

At $c=Re$, the nonzero scalar transverse quadratic part, expressed in mass-one normal coordinates, is

$$
R^2\left(
\frac{12}{5}|z_{c,\perp}|^2
-6\mu|s_{\mathrm{off}}|^2
-\frac4{35}|a|^2
\right).
\tag{15}
$$

The $c$ and off-diagonal shear blocks therefore have inverted oscillator signs once paired with their actual kinetic terms. The $a$ block is the negative of a confining quadratic oscillator. Equation (15) supplies actual coefficients for a possible tube analysis around the zero cone. Such an analysis must also retain the radial and rotational cone derivatives, the diagonal shears, all thirty perpendicular coordinates, the higher transverse terms of the quartic polynomial, and the linear fermion matrices $\mathcal F_1(s)+\mathcal F_r(b)$ on the full equivariant fiber. The latter are not compressed to a fixed seed.

The exact family (7) is a classical family of profiles. Functions supported on its configuration curve are not a nonzero subspace of the normal $L^2$ space. Neither (7) nor the vanishing of (14) gives a quantum reducing subspace. The concrete new information is the full pure-$c$ invariant and the complete scalar Hessian at one of its zero rays; a compact equivariant Weyl sequence or a real approximate eigenvalue of the inherited minimal operator remains to be constructed.
