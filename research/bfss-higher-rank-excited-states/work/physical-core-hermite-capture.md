# Physical core to complete Hermite capture

Date: 2026-10-20. Batch: 070. Status: an explicit conversion for a normalized physical eigenvector with a certified core-mass lower bound. The unit [ENTRY](../ENTRY.md) was read in full. These new deductions await independent review.

This new conversion applies to an actual normalized physical BFSS eigenvector. It needs a quantitative core-mass estimate, but no global radial moment or global kinetic expectation. It is intended for the complete Hermite observation, including every physical fermionic component and ordinary Spin(9) type.

## Input

Write

$$
H=T+V_4+V_F,\qquad
T=-\tfrac12\Delta,\qquad
V_4\ge0,\qquad
V_F(X)\ge-c_n|X|,
\qquad d=9(n^2-1).
\tag{1}
$$

Use the accepted finite fermionic bound from [first-moment capture](first-moment-hermite-capture.md)

$$
c_n=4\sqrt{2n(n^2-1)},\qquad c_3=16\sqrt3.
\tag{2}
$$

Suppose

$$
H\psi=E\psi,\qquad
\|\psi\|=1,\qquad 0\le E\le M,
\tag{3}
$$

and a real gauge-invariant Lipschitz cutoff satisfies

$$
0\le\chi\le1,\qquad
\operatorname{supp}\chi\subset\{|X|\le R_1\},\qquad
\|\nabla\chi\|_\infty\le l,\qquad
\|\chi\psi\|^2\ge\kappa_0>0.
\tag{4}
$$

All estimates below are uniform on that eigenspace. They do not require that the cutoff commute with the normalized charges.

## Local oscillator energy

For

$$
L_\omega=T+\tfrac12\omega^2|X|^2,
\qquad \omega>0,
\tag{5}
$$

the local IMS identity gives

$$
\langle\chi\psi,H\chi\psi\rangle
=E\|\chi\psi\|^2+\tfrac12\|(\nabla\chi)\psi\|^2.
\tag{6}
$$

The potential bound and the support of $\chi$ therefore imply

$$
\langle\chi\psi,L_\omega\chi\psi\rangle
\le a+\tfrac12\omega^2R_1^2,\qquad
a=M+c_nR_1+\tfrac12l^2.
\tag{7}
$$

The identity first holds with smooth compact cutoffs. Approximation in $W^{1,\infty}$ and local elliptic regularity give the displayed Lipschitz version. Only the localized vector is put in the oscillator form domain.

## Heat commutator

Let $K_t(x,y)$ be the scalar kernel of $e^{-tL_\omega}$. Positivity and domination by the free heat kernel yield

$$
0\le K_t(x,y)
\le (2\pi t)^{-d/2}
\exp\!\left(-\frac{|x-y|^2}{2t}\right).
\tag{8}
$$

The commutator kernel is $(\chi(x)-\chi(y))K_t(x,y)$. Its absolute row and column integrals are at most

$$
l\,\mathbb E|Z_t|\le l\sqrt{dt},
\qquad Z_t\sim N(0,tI_d).
\tag{9}
$$

The Schur bound is consequently

$$
\|[\chi,e^{-tL_\omega}]\|
\le l\sqrt{dt}.
\tag{10}
$$

This also holds after tensoring with the full finite fermion space and restricting to physical gauge invariants.

Since $(1-e^{-x})^2\le x$ for $x\ge0$, (7) gives

$$
\|(1-e^{-tL_\omega})\chi\psi\|
\le \sqrt t\,A,\qquad
A=\sqrt{a+\tfrac12\omega^2R_1^2}.
\tag{11}
$$

Using $\|\chi\|\le1$ and (10),

$$
\begin{aligned}
\|e^{-tL_\omega}\psi\|
&\ge\|\chi e^{-tL_\omega}\psi\|\\
&\ge\|e^{-tL_\omega}\chi\psi\|-l\sqrt{dt}\\
&\ge\sqrt{\kappa_0}-\sqrt t\,(A+\sqrt d\,l).
\end{aligned}
\tag{12}
$$

Choose

$$
B=A+\sqrt d\,l,\qquad
t=\frac{\kappa_0}{4B^2}.
\tag{13}
$$

Then

$$
\|e^{-tL_\omega}\psi\|^2\ge\frac{\kappa_0}{4}.
\tag{14}
$$

## Complete finite observation

Let $\Pi_L$ be the full physical Hermite projection through total bosonic degree $L$, with no fermionic or ordinary-type deletion. Because

$$
\operatorname{spec}L_\omega
=\{\omega(k+d/2):k=0,1,\ldots\},
\tag{15}
$$

the spectral theorem gives

$$
\|e^{-tL_\omega}\psi\|^2
\le\|\Pi_L\psi\|^2
+e^{-2t\omega(L+1+d/2)}.
\tag{16}
$$

Thus the explicit sufficient condition

$$
L+1+\frac d2
\ge
\frac{2B^2}{\kappa_0\omega}
\log\!\frac8{\kappa_0}
\tag{17}
$$

implies the exhaustive capture estimate

$$
\boxed{\|\Pi_L\psi\|^2\ge\kappa_0/8.}
\tag{18}
$$

One admissible integer cutoff is the nonnegative ceiling of the right side of (17) minus $1+d/2$.

The physical Hermite projection commutes with gauge and Spin(9) actions. The same bound consequently holds on each ordinary-type eigenvector, while the full finite observation remains available for the complete counting criterion.

## Explicit choice

If a certified exterior estimate gives

$$
\|1_{\{|X|>R\}}\psi\|^2\le1-\kappa_0,
\tag{19}
$$

take the radial cutoff equal to one on $|X|\le R$, decreasing linearly to zero on $R<|X|<2R$. Then $R_1=2R$ and $l=1/R$ are explicit.

For fixed $R_1,l,M,\kappa_0$, the factor $B^2/\omega$ in (17) has an explicit minimum. Put $b=\sqrt d\,l$ and

$$
A_*=\frac{b+\sqrt{b^2+8a}}2,\qquad
\omega_*=\frac{\sqrt{2(A_*^2-a)}}{R_1}.
\tag{20}
$$

The stationary equation is $A_*^2-bA_*-2a=0$; the objective diverges as $\omega\downarrow0$ or $\omega\uparrow\infty$, so this is its global minimum.

The [degree-four physical current](degree-four-physical-core-current.md) supplies a core-mass bound in explicit named geometric and source budgets, with the actual mixed interfaces retained. Their numerical evaluation is still needed before $\kappa_0$ and $R$ become numbers. It removes the need to quantify a first radial moment once a uniform physical core-mass estimate is available.
