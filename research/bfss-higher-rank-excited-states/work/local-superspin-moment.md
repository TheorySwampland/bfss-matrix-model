# Local superspin moment

Date: 2026-10-12. Status: constructive derivation, not an independent review. This note gives local differential expressions for superspin moments, an exact finite local realization of every superspin projector after multiplication by a power of the Hamiltonian, and a sufficient variational criterion using these moments. It asserts no favorable numerical inequality.

## Quadratic identity

Use the [global positive-energy superspin action](superspin-route.md), with $D_\alpha^2=H$, $\{D_\alpha,D_\beta\}=2\delta_{\alpha\beta}H$, and $c_\alpha=D_\alpha H^{-1/2}$ on $\mathcal H^+=\mathbf1_{(0,\infty)}(H)\mathcal H$. Let $J_a$ be the physical rotation generators in the convention where

$$
C_J=\sum_aJ_a^2,
\qquad c_2(\lambda)=\sum_{j=1}^4\lambda_j(\lambda_j+9-2j).
$$

The active Clifford generators and superspin generators are

$$
B_a=\frac i4c^tS_ac,
\qquad K_a=J_a-B_a.
$$

The three active representations $44=(2,0,0,0)$, $84=(1,1,1,0)$, and $128=(3/2,1/2,1/2,1/2)$ all have quadratic Casimir $18$. Therefore $\sum_aB_a^2=18$. Covariance gives $[J_a,B_a]=0$ for each fixed $a$, and hence

$$
\boxed{
C_W=C_J+18-2\sum_aJ_aB_a.
}
\tag{1}
$$

In particular only one inverse power of $H$ occurs, rather than the two suggested by an unsimplified square of $K$. Define

$$
\boxed{
A=H(C_J+18)-\frac i2\sum_aJ_aD^tS_aD.
}
\tag{2}
$$

On a gauge-invariant Schwartz core, (2) is a local differential operator. On the positive-energy space it equals $HC_W$. Its zero-energy extension is zero. Every term in (2) annihilates the zero-energy space, since the charges do and physical rotations preserve that space.

For any fixed ordinary type $\lambda$, only finitely many superspins occur: they belong to the irreducible support of $V_\lambda\otimes F$, where $F=44\oplus84\oplus128$ is self-dual. Thus $C_W$ is bounded on that ordinary isotypic subspace. Equation (2) extends there to the self-adjoint operator $HC_W$ with its natural spectral domain. This also gives a direct domain justification for its products on smooth rapidly decreasing trials; no independent manipulation of an unbounded $H^{-1}$ is needed. At $\lambda=(8,8,8,0)$, $C_J=312$ and

$$
A=330H-\frac i2\sum_aJ_aD^tS_aD.
\tag{3}
$$

The exact finite support and its Casimirs are in [the representation calculation](superspin-8880-projector.md). One quadratic-Casimir value is shared by two distinct superspins, so a scalar polynomial in $C_W$ cannot distinguish every type.

## Local variational criterion

Let $S_\lambda$ be the finite superspin support of an ordinary type, and let $\tau_\kappa$ be the bottom of essential spectrum in the corresponding positive-energy superspin restriction. An additional color-conjugation label may be fixed throughout. Choose a real polynomial

$$
p(x)=\sum_{j=0}^d a_jx^j
\quad\hbox{such that}\quad
p(c_2(\kappa))\leq\tau_\kappa\quad(\kappa\in S_\lambda).
\tag{4}
$$

At a collision of Casimir values, the upper constraint is the smaller threshold. Let $r\geq\max\{1,d\}$ and take a nonzero ordinary-$\lambda$ trial $\psi$ with the required finite moments. Define

$$
\mathcal B_{r,p}(\psi)
=\langle\psi,H^{r+1}\psi\rangle
-\sum_{j=0}^d a_j\langle\psi,H^{r-j}A^j\psi\rangle.
\tag{5}
$$

All terms in (5) are local finite differential expressions on a Schwartz trial. Odd powers of $H$ can equivalently be evaluated as quadratic forms. Since $A=HC_W$, spectral calculus gives

$$
\mathcal B_{r,p}(\psi)
=\sum_{\kappa\in S_\lambda}
\int_{(0,\infty)}t^r\bigl[t-p(c_2(\kappa))\bigr]\,d\mu_{\psi,\kappa}(t).
\tag{6}
$$

Consequently

$$
\boxed{\mathcal B_{r,p}(\psi)<0}
\tag{7}
$$

forces a positive eigenvalue strictly below $\tau_\kappa$ for at least one supported superspin $\kappa$. Indeed, if every positive spectrum lay above its sector threshold, every integrand in (6) would be nonnegative. A negative value produces positive spectral mass below a threshold; spectrum strictly below the bottom of essential spectrum consists of isolated finite-multiplicity eigenvalues. The factor $t^r$, with $r\geq1$, removes zero-energy contributions without a separate assumption about the trial's overlap with the kernel.

For an affine threshold lower envelope $p(x)=a+bx$, the sufficient condition uses only

$$
\boxed{
\|H\psi\|^2<a\,q[\psi]+b\langle\psi,A\psi\rangle.
}
\tag{8}
$$

Equivalently the test vector is $H^{1/2}\psi$. It need not be constructed numerically: $D_\alpha\psi$ has exactly the same energy and superspin weights because each normalized charge commutes with superspin. Formula (8) is therefore a genuinely local sum-rule criterion, although the available threshold lower envelope may be too weak to make it negative.

The criterion does not turn threshold upper bounds into lower bounds. In particular the finite internal SU(2) trial upper bounds cannot be substituted into (4). At ranks where all superspin thresholds are zero, every permitted $p$ is nonpositive on the finite support and (7) is impossible for a nonzero positive-energy trial.

## Finite local projector

There is also a universal finite expression for an individual superspin projector. Fix an orthonormal real charge basis, and for an increasing even subset $I\subset\{1,\ldots,16\}$ write $c_I=\prod_{\alpha\in I}c_\alpha$ and $D_I=\prod_{\alpha\in I}D_\alpha$ in that order. The active spin lift belongs to the even Clifford algebra, so

$$
V_c(g)^{-1}=\sum_{|I|\text{ even}}v_I(g)c_I.
$$

The scalar coefficients $v_I$ are fixed finite-dimensional representation matrix coefficients. Haar projection gives

$$
P_\kappa^W
=\sum_{|I|\text{ even}}c_I\,T_{\kappa,I},
\qquad
T_{\kappa,I}
=d_\kappa\int_{\operatorname{Spin}(9)}
\overline{\chi_\kappa(g)}v_I(g)U(g)\,dg.
\tag{9}
$$

On a fixed ordinary type, $T_{\kappa,I}$ is a finite matrix on $V_\lambda$, tensored with the identity on the physical multiplicity space. Thus it can be computed entirely by finite representation theory. Multiplying (9) by $H^8$ removes every denominator:

$$
\boxed{
R_\kappa:=H^8P_\kappa^W
=\sum_{|I|\text{ even}}H^{8-|I|/2}D_I\,T_{\kappa,I}.
}
\tag{10}
$$

Equation (10) uses local derivatives of order at most sixteen on a finite collection of ordinary-type partners of the given trial. It does not assert that $T_{\kappa,I}$ is local on the unrestricted configuration Hilbert space. For the dressed seed $\psi=A(X)e^{-tB(X)}s_N$ with invariant scalar amplitude, those partners are explicit: $U(g)\psi=A(X)e^{-tB(X)}U_F(g)s_N$, so only the constant fermion seed is rotated. Its extension vanishes on the zero-energy space. Whenever $R_\kappa\psi\ne0$, it is an exact positive-energy superspin trial. Norm and energy can be evaluated through finite local derivatives and fermion contractions, without evaluating a normalized supercharge or an inverse power of $H$.

This general construction is substantially more expensive than a specialized highest-weight charge product. For the ordinary $(8,8,8,0)$ seed, [the eight-charge construction](superspin-eight-charge-trial.md) produces the exact superspin $(9,9,9,0)$ already at differential order eight, proves nonvanishing on every pure Gaussian width, and gives a concrete finite Gaussian form evaluation.

## Energy weighting

Multiplication by powers of $H$ is not energy preserving. If $P=P_\kappa^W$ and $s>0$, then

$$
\frac{q[H^{s/2}P\psi]}{\|H^{s/2}P\psi\|^2}
=\frac{\int t^{s+1}\,d\mu_\kappa(t)}{\int t^s\,d\mu_\kappa(t)}
\geq
\frac{\int t\,d\mu_\kappa(t)}{\int1\,d\mu_\kappa(t)}.
\tag{11}
$$

The inequality is the nonnegative covariance of the increasing functions $t$ and $t^s$. A favorable energy for a local denominator-cleared trial is sufficient for binding; an unfavorable one does not rule out a favorable energy for the exact bounded projection of the original trial.

There is a useful norm estimate when a local highest-weight map $T$ has the identity

$$
\|T\psi\|^2=c\int t^s\,d\mu_\kappa(t),
\qquad q[T\psi]=c\int t^{s+1}\,d\mu_\kappa(t),
\qquad c>0.
$$

Put $n=\|T\psi\|^2$ and $e=q[T\psi]/n$. Hölder's inequality gives

$$
\boxed{
\|P_\kappa^W\psi\|^2\geq\frac{n}{c e^s},
\qquad
\frac{q[P_\kappa^W\psi]}{\|P_\kappa^W\psi\|^2}\leq e.
}
\tag{12}
$$

For the eight-charge map, $s=8$ and $c=399/1196$. Thus a finite local calculation supplies a lower bound on the norm of the exact energy-preserving superspin projection as well as an upper bound on its Rayleigh quotient. The word energy-preserving here means that $P_\kappa^W$ commutes with the spectral resolution of $H$; selecting one component need not preserve the original trial's average energy.

The nonsmooth homogeneous shape factor $\exp(-\eta V_4/r^2)$ was proved admissible only at the second-order operator level in the existing dressed-trial note. High-order local filters require an additional domain argument. Pure Gaussians times the smooth matrix exponential $e^{-tB}$ are Schwartz. The smooth invariant replacement $V_4/(r^2+\varepsilon^2)$, with fixed $\varepsilon>0$, also restores Schwartz regularity and permits every finite filter above.
