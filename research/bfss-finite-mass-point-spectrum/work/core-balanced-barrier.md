# Balanced charge barrier in the natural core

## Result

Retaining the free/potential charge interference improves the unconditional core exclusion radius by a factor $2^{1/3}$. The estimate applies to the full physical Dirichlet operator and to observation of the entire global low spectral window. It imposes no angular, fermion-parity or rotation restriction.

Put

$$
d=N^2-1,\quad D=9d,\quad h=d^{-1},\quad
\mathfrak s_N=\sqrt d\,N^{-1/6},\quad
\kappa_N=4\sqrt{2Nd}.
\tag{1}
$$

For the physical Dirichlet Hamiltonian on $B_R$, define

$$
T_0(R)=\frac{(D-2)^2}{8R^2},\qquad A(R)=\kappa_NR.
\tag{2}
$$

Then

$$
\boxed{
H_D(B_R)\ge
\left(\sqrt{T_0(R)}-\frac{A(R)}{2\sqrt{T_0(R)}}\right)_+^2 I.
}
\tag{3}
$$

In normalized units $L_D=2\mathfrak s_N^2H_D/d^2$, at $R=\rho\mathfrak s_N$ this is

$$
\boxed{
L_D\ge g_N(\rho)I,\qquad
g_N(\rho)=
\left(\frac{9-2h}{2\rho}
-\frac{8\sqrt2\rho^2}{9-2h}\right)_+^2.
}
\tag{4}
$$

Consequently, for every fixed

$$
0<\rho<\rho_{\rm bal}:=
\left(\frac{81}{16\sqrt2}\right)^{1/3},
\tag{5}
$$

the normalized gap is bounded below by a positive constant at sufficiently large rank. The physical gap is of order $N^{7/3}$. This excludes every Dirichlet level at the original mass scale inside that ball, including the level of index 256. It extends the preceding [radial turning radius](low-window-radial-bound.md), whose cube is $81/(32\sqrt2)$.

For every fixed $b>0$ and $0<\rho_0<\rho_{\rm bal}$, there are constants $C,c>0$ independent of rank such that

$$
\boxed{
\left\|\mathbf1_{\{r\le\rho_0\mathfrak s_N\}}
\mathbf1_{[0,b/(2N)]}(H_N)\right\|
\le Ce^{-c d}.
}
\tag{6}
$$

The global projection in (6) includes continuous spectrum and the zero state. These are direct fortieth-batch derivations, pending independent review. A larger excluded core does not supply a global massive-window exclusion or decide the original positive point-spectrum question.

## Scalar optimization

On a unit physical form vector supported in the ball, use any actual supercharge and write

$$
Q_\alpha=Q_\alpha^{\rm f}+Q_\alpha^{\rm p},\qquad
T=\|Q_\alpha^{\rm f}u\|^2,
U=\|Q_\alpha^{\rm p}u\|^2,
Y=2\operatorname{Re}\langle Q_\alpha^{\rm f}u,Q_\alpha^{\rm p}u\rangle.
\tag{7}
$$

The actual physical identities, also used in [the deep-potential barrier](core-constraint-propagation.md#complete-charge-barrier), give

$$
q_H[u]=T+U+Y,\qquad T=\tfrac12\|\nabla u\|^2,
\qquad U=\langle u,\mathcal V u\rangle.
\tag{8}
$$

The gauge term vanishes on this physical input. No intermediate state is required to be a separate singlet. Cauchy--Schwarz and the full Yukawa norm bound imply simultaneously

$$
Y\ge-2\sqrt{TU},\qquad Y\ge-A(R),\qquad T\ge T_0(R).
\tag{9}
$$

The last inequality is Hardy. The second follows from $\|F(\omega)\|\le\kappa_N$ and $r\le R$; it is a bound for the same interference term in (7).

For fixed $T>0$ and $A\ge0$, minimize the resulting scalar lower bound over $U\ge0$:

$$
\begin{aligned}
T+U-\min(A,2\sqrt{TU})
&\ge\min_{s\ge0}\{T+s^2-\min(A,2\sqrt T s)\}\\
&=\left(\sqrt T-\frac{A}{2\sqrt T}\right)_+^2.
\end{aligned}
\tag{10}
$$

If $T\le A/2$, choose $s=\sqrt T$ to obtain zero. If $T>A/2$, the two pieces meet at $s=A/(2\sqrt T)<\sqrt T$. The first piece $(\sqrt T-s)^2$ decreases up to that meeting point, and the second $T+s^2-A$ increases afterward. This proves the stated minimum. Its value is nondecreasing in $T$ and is strictly increasing above $A/2$. Equations (9)--(10) prove (3).

The improvement does not follow by discarding the nonnegative potential term. It uses the fact that a small charge also forces the free and potential charge norms to balance. The scalar bound (10) is optimal under the three numerical constraints in (9): the minimizing $T,U,Y$ attain it. This is a statement about that optimization, not a construction of a BFSS trial state.

Substitute (1)--(2) into (3). The condition for a positive gap is

$$
R^3<\frac{(D-2)^2}{4\kappa_N},
\qquad\text{equivalently}\qquad
\rho^3<\frac{(9-2h)^2}{16\sqrt2}.
\tag{11}
$$

This gives (4)--(5), with no limiting interchange in the finite-rank inequality (3).

## Full-window observation

Choose $\rho_0<\rho_1<\rho_{\rm bal}$, and work in scaled Cartesian coordinates $y=X/\mathfrak s_N$. Let $L=2\mathfrak s_N^2H_N/d^2$ be the full global operator and $\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L)$, where $\varepsilon=b/(dN^{4/3})$. By (4), every physical form vector supported in $|y|<\rho_1$ has form energy at least $\nu\|u\|^2$, for some fixed $\nu>0$ and sufficiently large rank.

Take $J$ nested smooth radial cutoffs $\chi_j$, with $\chi_J=1$ on $|y|\le\rho_0$, each $\chi_j$ supported in $|y|<\rho_1$, and

$$
|\nabla_y\chi_j|\le C J\chi_{j-1},\qquad \chi_0=1.
\tag{12}
$$

Scalar IMS is valid on the actual global spectral range. Set $m_j=\|\chi_j\Pi_\varepsilon\|$. Taking operator norms in the spectral term gives

$$
\begin{aligned}
\nu m_j^2
&\le\varepsilon m_j^2+C h^2J^2m_{j-1}^2,\\
m_j&\le \frac{ChJ}{\sqrt{\nu-\varepsilon}}m_{j-1}.
\end{aligned}
\tag{13}
$$

In particular this is an estimate for the whole packet, rather than an eigenvector estimate. The spectral step uses $|\langle\chi_j^2u,Lu\rangle|\le\varepsilon\|\chi_j\Pi_\varepsilon\|^2\|u\|^2$ for $u\in\operatorname{Ran}\Pi_\varepsilon$; it does not assert that the multiplier preserves that range.

Choose $J=\lfloor c_0/h\rfloor$, with $c_0$ small enough that the ratio in (13) is at most $1/2$. Since $m_0=1$, the last cutoff has norm at most $2^{-J}\le Ce^{-cd}$. This proves (6).

At fixed rank, a compact radial multiplier sends the global physical charge domain into the local Dirichlet form domain. Local ellipticity, the scalar product rule and physical core closure justify (12)--(13). The chosen cutoffs are constant near the origin, so no singular angular multiplier is introduced. The same argument applies to an outer Dirichlet realization wherever these interior cutoffs are supported.

## Remaining target

The enlarged ball has a full gap, stronger than a finite-index count on that ball. States beyond its fixed natural-radius boundary remain in the original problem. Neither a rank-uniform bound on their exterior probability distribution nor a point-spectrum exclusion in the full complement follows from this calculation. Increasing the radius further requires information beyond the scalar Hardy, Yukawa and charge-norm constraints optimized in (10).
