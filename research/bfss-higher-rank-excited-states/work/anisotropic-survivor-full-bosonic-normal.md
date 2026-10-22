# Full bosonic normal mode along the survivor

Date: 2026-10-23. Batch: 079. The unit [ENTRY](../ENTRY.md) was read in full. The accepted survivor and terminal estimate are inputs; this note does not revisit their construction.

The actual survivor has at least six exact, physical hyperbolic scalar mode pairs in the full BFSS bosonic linearization. Two have the previously obtained rate \(\lambda_*\); four have the new rate \(\lambda_8=0.4717918662327034\ldots\,a_H\). They all satisfy linear Gauss and have vanishing first variation of every ordinary angular momentum. The limiting binary child has three further parametric unstable mode pairs, whose persistence in the coupled actual system is not asserted here.

The off-block calculation also gives the physical fast frequencies after Gauss reduction. A moving child contributes a positive kinetic curvature term to one of those frequencies. Instantaneous frequency sums alone are not an effective potential for that nonstationary background.

## Convention

Use the bosonic equation

$$
\ddot X_I=-\sum_J[X_J,[X_J,X_I]],
\qquad
\sum_I[X_I,\dot X_I]=0.
\tag{1}
$$

The actual background is

$$
B_1=uT_1,\quad B_2=uT_2,\quad
B_3=wT_3,\quad B_4=wD,\quad B_5=eE,
\qquad B_6=\cdots=B_9=0,
\tag{2}
$$

where \((T_i)_{jk}=-i\epsilon_{ijk}\), \(D=\operatorname{diag}(1,-1,0)\), and \(E=\operatorname{diag}(1,1,-2)/\sqrt3\). Define

$$
F=\begin{pmatrix}0&1&0\\1&0&0\\0&0&0\end{pmatrix}.
\tag{3}
$$

Restricted to the first two color indices, \((F,T_3,D)=(\sigma_1,\sigma_2,\sigma_3)\). All these profiles have squared trace norm two. The exact equations needed below are

$$
w''=-4w^3-2u^2w,\qquad e''=-6eu^2.
\tag{4}
$$

For a matrix variation \(Y_I\), the full linearized force is

$$
\ddot Y_I=-\sum_J\left(
[Y_J,[B_J,B_I]]+[B_J,[Y_J,B_I]]+[B_J,[B_J,Y_I]]
\right).
\tag{5}
$$

Its linear Gauss constraint is

$$
\sum_I\bigl([B_I,\dot Y_I]+[Y_I,\dot B_I]\bigr)=0.
\tag{6}
$$

The angular momentum convention is \(J_{IJ}=\operatorname{Tr}(X_I\dot X_J-X_J\dot X_I)\).

## Exact unstable shear

Besides the known stretch \(Y_3=zT_3,\ Y_4=-zD\), take

$$
Y_3=bD,\qquad Y_4=dT_3,
\qquad Y_I=0\quad(I\ne3,4).
\tag{7}
$$

Direct substitution in (5) gives a closed block:

$$
\begin{pmatrix}b\\d\end{pmatrix}''
+\begin{pmatrix}2u^2&-4w^2\\-4w^2&2u^2\end{pmatrix}
\begin{pmatrix}b\\d\end{pmatrix}=0.
\tag{8}
$$

In particular the symmetric shear \(b=d=\eta\) obeys exactly

$$
\boxed{\eta''=(4w^2-2u^2)\eta.}
\tag{9}
$$

This is identical to the previously obtained stretch equation. The vanishing of all other components of (5) in (7) is part of the closure; no omitted cross-block matrix mode is sourced.

For general \((b,d)\), the left side of (6) is

$$
\bigl[w(b'-d')-w'(b-d)\bigr][T_3,D].
\tag{10}
$$

Also

$$
\delta J_{34}=-2\bigl[w(b'-d')-w'(b-d)\bigr],
\tag{11}
$$

and every other \(\delta J_{IJ}\) vanishes by trace orthogonality. Thus \(b=d\) obeys both constraints for arbitrary initial \((\eta,\eta')\). The shear is not a gauge direction: a child color rotation mixes \(B_3,B_4\) with opposite signs, whereas (9) has equal signs.

The proof in [normal hyperbolicity](anisotropic-survivor-normal-hyperbolicity.md) applies verbatim to (9). Therefore the two stretch/shear pairs have the same exact exponential dichotomy, with bounded invertible conjugacies and rates

$$
\boxed{
\lambda_*=
\frac{a_H}{K(1/2)}
\operatorname{arcosh}\!\left(\sqrt2\cosh\frac{\pi\sqrt7}{4}\right)
=1.3119254416347438\ldots\,a_H,
\qquad a_H=(H/4)^{1/4}.
}
\tag{12}
$$

At \(u=0\), the antisymmetric combination \(b-d\propto w\) is gauge. At \(u\ne0\), that same child-only variation is an ordinary spatial rotation of \(X_3,X_4\); a color gauge rotation also changes \(X_1,X_2\). This distinction does not affect the symmetric unstable shear.

## Exact transverse parametric mode

For each spatial spectator \(I\in\{6,7,8,9\}\), choose

$$
Y_I=y_I F,\qquad Y_J=0\quad(J\ne I).
\tag{13}
$$

Since \(B_I=0\), (5) cannot source any other spatial component. The necessary color identities are

$$
\begin{aligned}
(\operatorname{ad}_{T_1}^2+\operatorname{ad}_{T_2}^2)F&=2F,\\
(\operatorname{ad}_{T_3}^2+\operatorname{ad}_{D}^2)F&=8F,\\
\operatorname{ad}_{E}F&=0.
\end{aligned}
\tag{14}
$$

Consequently each spectator is an exact decoupled scalar mode:

$$
\boxed{y_I''+(8w^2+2u^2)y_I=0.}
\tag{15}
$$

Equation (6) vanishes because both \(B_I\) and \(\dot B_I\) vanish. Every linear angular momentum vanishes because \(\operatorname{Tr}(FB_J)=\operatorname{Tr}(F\dot B_J)=0\). Gauge transformations cannot produce a nonzero variation in a spatial component whose background matrix is zero. Thus all four scalar pairs are physical even on the linear zero-angular-momentum surface.

For the limiting periodic child \(w_0=a_H C(2a_Ht+\phi)\), with \(C(\theta)=\operatorname{cn}(\theta\mid1/2)\), (15) becomes

$$
Y_{\theta\theta}+2C(\theta)^2Y=0.
\tag{16}
$$

The scalar family \(Y_{\theta\theta}+\alpha C^2Y=0\) has coefficient-period discriminant

$$
\Delta(\alpha)=2\sqrt2\cos\!\left(\frac\pi4\sqrt{1+8\alpha}\right),
\qquad \text{period }2K(1/2).
\tag{17}
$$

One derivation uses \(x=C(\theta)\), so that

$$
(1-x^4)Y_{xx}-2x^3Y_x+2\alpha x^2Y=0.
\tag{18}
$$

Its two hypergeometric branches are

$$
{}_2F_1(a,b;3/4;x^4),\qquad
x\,{}_2F_1(a+1/4,b+1/4;5/4;x^4),
\qquad a,b=\frac{1\pm\sqrt{1+8\alpha}}8.
\tag{19}
$$

Expanding at \(x=1\) as \(A+B\sqrt{1-x^4}\) and \(C_0+D_0\sqrt{1-x^4}\), reflection across the turning point gives trace \(2(AD_0+BC_0)/(AD_0-BC_0)\). The gamma reflection identity then gives (17), with removable exceptional parameter values obtained by continuity. At \(\alpha=2\), the discriminant is less than \(-2\). Its multipliers are negative and have moduli \(2.39824531723652\ldots\) and its reciprocal. Hence

$$
\boxed{
\lambda_8=
\frac{a_H}{K(1/2)}
\operatorname{arcosh}\!\left(
\left|\sqrt2\cos\frac{\pi\sqrt{17}}4\right|
\right)
=0.4717918662327034\ldots\,a_H.
}
\tag{20}
$$

This instability persists with the exact rate along the actual survivor. Use the accepted exact child coordinate and time change

$$
w=aC(\theta),\qquad
\tau=\frac{\theta}{2a_H},\qquad r=\frac{d\tau}{dt},\qquad
y=r^{-1/2}Y.
\tag{21}
$$

The [terminal estimate](anisotropic-terminal-child-dynamics.md) gives \(r\to1\), \(\tau-t\to t_\infty\), and the same bounds used in the proof of (12). Equation (15) becomes

$$
Y_{\tau\tau}+\bigl[8a_H^2C(2a_H\tau)^2+R_8(\tau)\bigr]Y=0,
\tag{22}
$$

where

$$
R_8=
8\left(\frac{a^2}{r^2}-a_H^2\right)C^2
+\frac{2u^2}{r^2}
+\frac{3(r')^2}{4r^4}-\frac{r''}{2r^3}.
\tag{23}
$$

The primes on \(r\) refer to physical time. As in the stretch proof, \(|R_8(\tau(t))|\le CQ(t)\) and \(Q\in L^1(dt)\). In particular \(R_8\in L^1(d\tau)\). Doubling the coefficient period makes both frozen multipliers positive, so a real periodic Floquet frame diagonalizes the frozen system into exponents \(\pm\lambda_8\). The same integrable-perturbation conjugacy argument as for (12) then yields a bounded invertible exact conjugacy along the actual survivor. Its periodic limit has the full child period \(2K/a_H\), and each pair has exact rates \(\pm\lambda_8\).

Thus the explicitly identified invariant physical subspace has twelve phase-space dimensions and exponents

$$
\boxed{
+\lambda_*\ (2),\quad +\lambda_8\ (4),\quad
-\lambda_8\ (4),\quad -\lambda_*\ (2).
}
\tag{24}
$$

The parenthesized numbers are multiplicities. This is a subspace statement, not a complete actual BFSS tangent spectrum.

Linear Gauss must be distinguished from the nonlinear constraint when combining these pairs. For

$$
X_3=(w+z)T_3+\eta D,\qquad
X_4=(w-z)D+\eta T_3,
\tag{24a}
$$

the quadratic Gauss contribution is

$$
2(z\eta'-\eta z')[T_3,D].
\tag{24b}
$$

Thus arbitrary simultaneous stretch and shear coordinates do not define an unconstrained nonlinear two-coordinate ansatz. A full reduced slice must include the appropriate compensating gauge momentum. In contrast, all four spectator coordinates \(X_I=y_I F\), \(I=6,\ldots,9\), satisfy \([X_I,\dot X_I]=0\) exactly and simultaneously, so adjoining them to the background preserves the exact Gauss constraint. This is a statement about the constraint chart, not nonlinear invariance of the background plus spectator ansatz under the full equations.

## Periodic child spectrum

At \(u=0\), the first two color indices form an independent \(\mathfrak{su}(2)\) child. There are 27 real child configuration variations; the three nontrivial child gauge directions leave 24 physical linear configuration modes. Their equations are

| Multiplicity | Scalar equation | Floquet behavior |
| --- | --- | --- |
| 2 | \(y''-4w^2y=0\) | Real hyperbolic stretch and shear |
| 7 | \(y''+8w^2y=0\) | Parametric hyperbolicity |
| 14 | \(y''+4w^2y=0\) | Parabolic band edge |
| 1 | \(y''+12w^2y=0\) | Radial amplitude and phase tangent |

The seven \(+8w^2\) modes are the color profile \(F\) in the seven spatial directions other than 3 and 4. At \(u=0\), each satisfies Gauss and every linear angular constraint. The fourteen \(+4w^2\) modes use the profiles \(T_3,D\) in those spatial directions. Their conserved linear angular momenta are proportional to \(w y'-w' y\); restricting those momenta to zero leaves the spatial orientation variations \(y\propto w\).

The active child Gauss constraint removes the three color rotation modes. This elimination remains regular in phase space across zeros of \(w\), where \(w'\ne0\), even though a configuration-only gauge slice degenerates there.

The seven parametric modes of this limiting table are not all exact invariant modes at \(u\ne0\). The four in (13) are; the remaining three spatial indices 1, 2, and 5 can couple to other full BFSS variations. No multiplicity-seven statement for the actual survivor follows from this table alone.

## Fast off-block reduction

This section concerns the exact binary background \(u=0\), with \(w''=-4w^3\) and \(e''=0\). It also describes the leading far-end matrix block, but the actual survivor with \(u\ne0\) has further couplings not included here.

Write a Hermitian off-block fluctuation as

$$
Y_I=\begin{pmatrix}0_{2\times2}&y_I\\y_I^\dagger&0\end{pmatrix},
\qquad y_I\in\mathbb C^2,
\qquad m=\sqrt3e>0.
\tag{25}
$$

The color differences acting on \(y_I\) are

$$
D_3=w\sigma_2,\qquad D_4=w\sigma_3,\qquad D_5=mI_2,
\qquad L=\sum_I D_I^2=m^2+2w^2.
\tag{26}
$$

With \(G=\sum_I D_Iy_I\), the temporal-gauge equations and constraint are

$$
y_I''=-Ly_I+D_IG+2\sum_J[D_J,D_I]y_J,
\qquad
\sum_I(D_Iy_I'-D_I'y_I)=0.
\tag{27}
$$

The residual gauge solution is \(y_I=D_I\zeta\) with constant \(\zeta\in\mathbb C^2\). Because the background moves, its instantaneous Hessian does not annihilate this vector. Deleting an ordinary Hessian eigenvector is therefore not the Gauss reduction.

The six inactive spatial directions \(I=1,2,6,7,8,9\) give twelve complex oscillators

$$
y_I''+Ly_I=0,\qquad \Omega_0^2=L.
\tag{28}
$$

For the active directions, the horizontal slice is

$$
w(\sigma_2y_3+\sigma_3y_4)+my_5=0.
\tag{29}
$$

Let \(S=\sigma_2y_3+\sigma_3y_4\), \(r_c=w/m\), and

$$
\mathsf J=\begin{pmatrix}0&i\sigma_1\\-i\sigma_1&0\end{pmatrix},
\qquad \mathsf J^2=1.
\tag{30}
$$

On \((y_3,y_4)\), \(S^\dagger S\) has matrix \(I+\mathsf J\). Each \(\mathsf J\) eigenspace has complex dimension two. The minus eigenspace has \(S=y_5=0\) and gives exactly

$$
\boxed{\Omega_-^2=m^2-2w^2\qquad\text{(two complex modes)}.}
\tag{31}
$$

For the plus eigenspace, normalize the horizontal coordinate by \(\sqrt{1+2r_c^2}\). Its exact scalar frequency is

$$
\boxed{
\Omega_+^2=
L+\frac{4m^2w^2}{L}
+\frac{6(mw'-wm')^2}{L^2}
\qquad\text{(two complex modes)}.
}
\tag{32}
$$

Here the frequency includes the moving horizontal-frame contribution. A direct derivation uses the active two-component temporal-gauge block, once for each color multiplicity:

$$
q''+\mathsf Kq=0,
\qquad
\mathsf K=
\begin{pmatrix}
m^2+4w^2&-\sqrt2mw\\
-\sqrt2mw&2w^2
\end{pmatrix},
\qquad
v=\begin{pmatrix}\sqrt2w\\m\end{pmatrix},
\tag{33}
$$

with Gauss \(v\cdot q'-v'\cdot q=0\). Set \(\hat v=v/\sqrt L\), \(n=(m,-\sqrt2w)^T/\sqrt L\), and write \(q=nQ+\hat vR\). Their rotation rate is

$$
\vartheta'=\frac{\sqrt2(mw'-wm')}{L}.
\tag{34}
$$

Gauss gives \(R'-(\log\sqrt L)'R=2\vartheta'Q\). Since \(v''+\mathsf Kv=0\), the remaining \(R\) term cancels in the horizontal equation, leaving

$$
Q''+\bigl(n^T\mathsf Kn+3(\vartheta')^2\bigr)Q=0.
\tag{35}
$$

This is precisely (32). Equivalently, elimination of the off-block temporal gauge field gives the quadratic reduced kinetic expression

$$
\sum_I|y_I'|^2
-\frac1L\left|\sum_I(D_Iy_I'-D_I'y_I)\right|^2,
\tag{36}
$$

before choosing the horizontal coordinate. Both derivations account for the moving Gauss constraint.

At frozen velocities, (32) reduces to

$$
\Omega_{+,\mathrm{fr}}^2
=L+\frac{4m^2w^2}{L}
=m^2+6w^2-\frac{8w^4}{m^2+2w^2}.
\tag{37}
$$

Thus the physical horizontal frozen Hessian differs at order \(w^4/m^2\) from the simpler background-gauge expression \(m^2+6w^2\). Both \(\Omega_-^2\) and \(\Omega_+^2\) are positive for sufficiently large separation. Their leading frequency is \(m\), but positivity of an instantaneous frequency does not by itself exclude parametric behavior over long times.

## Scope of frequency counting

The off-block sector has sixteen complex physical linear oscillators: twelve in (28), two in (31), and two in (32). Its leading bosonic zero-point sum is \(16m+O(m^{-1})\). A comparison with fermions must use the same normalization and the nonstationary fermionic evolution.

For example, the frozen horizontal bosonic sum is

$$
12\sqrt{m^2+2w^2}
+2\sqrt{m^2-2w^2}
+2\sqrt{m^2+2w^2+4m^2w^2/(m^2+2w^2)}.
\tag{38}
$$

This formula specifies an instantaneous quadratic oscillator quantity. It does not define a gauge-independent one-loop potential for the periodic child. In particular, the moving-frame term in (32), fermionic adiabatic transport, derivative terms, and the residual gauge projection can contribute at the same orders as a formal inverse-separation expansion of (38). No radial force is inferred here.

There is also a counting subtlety at \(u=0\). The background has a residual \(U(1)\) stabilizer generated by \(E\). The linear slice comprises 24 real child configuration modes, nine commuting \(E\)-profile variations, and 32 real off-block modes: 65 in total. The residual \(U(1)\) acts on the off-block fluctuations and first enters its moment map at quadratic order. This is a singular linear slice, not the smooth generic 64-configuration-dimensional reduced \(SU(3)\) BFSS space. At \(u\ne0\), the eighth gauge-orbit direction is restored.

The exact six hyperbolic pairs in (24) avoid this subtlety: their Gauss constraint and vanishing linear angular momentum were verified directly on the actual background with \(u\not\equiv0\), including its isolated zeros. They establish additional full-matrix classical instability, without establishing a complete tangent spectrum, a nonlinear invariant manifold, or a BFSS spectral conclusion. The [quadratic quantum obstruction](anisotropic-survivor-normal-quantum-obstruction.md) specifies the corresponding smooth phase-space reduction and proves compact phase-space local decay in the four-spectator quantum normal factor.
