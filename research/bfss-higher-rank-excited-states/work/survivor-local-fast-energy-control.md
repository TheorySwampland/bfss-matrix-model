# Survivor local fast energy control

Date: 2026-10-23. Batch: 083. The [entry](../ENTRY.md) was read in full. The actual [binary potential comparison](su3-explicit-binary-potential-comparison.md) and [connection and density estimate](su3-explicit-binary-connection-density.md) imply a full physical fast-energy bound on a tube with bounded child coordinates. This connects those previously established operator estimates to the [coherent survivor excitation inequality](anisotropic-survivor-coherent-excitation.md).

The bound holds for every physical form vector supported in the tube, including its vacuum component and arbitrary slow/fast entanglement. It is not a compression to the fast-vacuum complement. The only new argument is to keep the actual child size bounded when applying the existing pointwise potential estimate. A global quantum tube and its long-time interaction estimate are still absent.

## Actual local form

Use exactly the true binary normal coordinate, Clifford representation and density flattening of the two inputs. Write the block-diagonal base as $b=C+B$, the actual normal coordinate as $Y\in N_b$, and

$$
r=|C|,\qquad s=|Y|,\qquad
K>0,\qquad R_K=\max\{1024,4096K\}.
\tag{1}
$$

Consider physical form vectors supported in

$$
\mathcal T_K=\{r\ge R_K,\ |B|\le K,\ s<1\}.
\tag{2}
$$

The normal and orbital variables, the noncommuting child and the complete fermion space are retained. Support is understood first on the smooth physical core and then in its form closure; no boundary condition is imposed on an unlocalized eigenvector.

The accepted nonnegative slow form and fast comparison operator are

$$
\begin{aligned}
q_{\mathrm{slow}}&=q_2^{\mathrm{ung}}+T_C^{\mathrm{hor}}+T_{\mathrm{orb}},\\
H_{\mathrm{app}}(b)&=
T_Y+\tfrac12Y^{\mathsf T}\Omega(b)^2Y-E_b(b)
+F_f(b)+E_f(b),\\
E_b&=\tfrac12\operatorname{Tr}_{32}\Omega,
\qquad E_f=\tfrac14\operatorname{Tr}_{64}|\mathcal D|.
\end{aligned}
\tag{3}
$$

The two normal-ordered summands of $H_{\mathrm{app}}$ are separately nonnegative. The child form is the full ungauged SU(2) supersymmetric form, including all residual representations. The actual metric and density estimate retains arbitrary orbital covectors and gives kinetic loss $9/r$ and scalar loss $81/(8r)$.

## Bounded child removes the growing scalar loss

In equation (20) of the potential input, the parameter $\varepsilon$ occurs only in pointwise bounds on the child size and potential multipliers. In the present region these bounds can therefore use

$$
\varepsilon(r)=K/r\le1/4096.
\tag{4}
$$

No derivative is applied to (4), and no change to the actual chart, vacuum, projection or operator is made. The independently proved kinetic estimate still uses $\alpha=\eta=9/r$. Keeping those quantities inside the form integral gives

$$
\begin{aligned}
q_{H_3}[w]\ge{}&
\bigl[(1-9/r)q_{\mathrm{slow}}\bigr][w]
+\left\langle w,
\left(1-\frac{9+25K/6}{r}\right)H_{\mathrm{app}}w\right\rangle\\
&-\int\left[
208+\frac{81}{8r}
+\left(\frac{319}{3}+\frac{126}{r}\right)K
\right]|w|^2.
\end{aligned}
\tag{5}
$$

The weighted slow form in (5) is well defined: its weight depends only on the center radius and commutes with the child operator. Its child contribution is nonnegative at each fixed center, and its center and orbital kinetic contributions have positive form densities. The $H_{\mathrm{app}}$ weight also commutes with the fast fiber operator.

On (2), both displayed positive coefficients exceed one half, while

$$
208+\frac{81}{8r}<209,
\qquad
\frac{319}{3}+\frac{126}{r}<107.
\tag{6}
$$

Thus, with $C_K=209+107K$, the full actual physical form satisfies

$$
\boxed{
q_{H_3}[w]+C_K\|w\|^2
\ge\tfrac12q_{\mathrm{slow}}[w]
+\tfrac12\langle w,H_{\mathrm{app}}w\rangle.
}
\tag{7}
$$

Unlike the previously established [complement gap](su3-numerical-binary-complement-gap.md), this estimate does not require $P_\kappa w=0$. The bounded child replaces that gap argument: the potentially growing scalar cost $O(\varepsilon r)$ is now $O(K)$. Equation (7) includes the full normal Yukawa multiplier, the nonnegative fast quartic, child-curvature cross terms, both zero-point shifts, gauge reconstruction and density losses already present in the two inputs. Their coefficients are not recalculated here.

## All fast occupations

Let $N_B(b)$ be the total occupation of the 32 real oscillators with covariance $\Omega(b)$, and let $N_F(b)$ be the sum of the 32 fermionic excitation occupations above the actual fast ground. These are fiber operators; their definitions do not discard the neutral Clifford factor. The accepted frequency bounds give

$$
\begin{aligned}
T_Y+\tfrac12Y^{\mathsf T}\Omega^2Y-E_b&\ge\tfrac65rN_B,\\
\Delta_F(b):=F_f(b)+E_f(b)&\ge\tfrac98rN_F,\\
H_{\mathrm{app}}&\ge\tfrac98r(N_B+N_F).
\end{aligned}
\tag{8}
$$

For a fast-compactly-supported vector these full-fiber operators are evaluated on its extension by zero. Equations (7)–(8) imply

$$
\boxed{
\begin{aligned}
\langle w,\Delta_F(b)w\rangle
&\le2\bigl(q_{H_3}[w]+C_K\|w\|^2\bigr),\\
\int r\langle w,(N_B+N_F)w\rangle_F
&\le\frac{16}{9}\bigl(q_{H_3}[w]+C_K\|w\|^2\bigr).
\end{aligned}}
\tag{9}
$$

In particular a normalized packet supported in $\mathcal T_K\cap\{r\ge R\}$ with total form energy at most $E_*$ has

$$
\langle N_B+N_F\rangle
\le\frac{16(E_*+C_K)}{9R}.
\tag{10}
$$

This is an actual local physical energy estimate, including arbitrary coherent superpositions and entanglement. It does not assume that the normal Yukawa coupling is small in a time-integrated norm.

## Prescribed survivor observable

The comparison with a central survivor observable can also retain a bounded child displacement. Let $\bar b=C+\bar B$ have the same center and binary color split, with $|\bar B|\le K_0$. Use the common exact Clifford identification. The finite-dimensional trace estimate in the potential input gives

$$
\|F_f(B)-F_f(\bar B)\|
\le8\sqrt2\,|B-\bar B|,
\qquad
|E_f(B)-E_f(\bar B)|
\le8\sqrt2\,|B-\bar B|.
\tag{11}
$$

Consequently

$$
\Delta_F(\bar b)\le\Delta_F(b)+23(K+K_0)I.
\tag{12}
$$

For the reference survivor $\bar B_3=wT_3$, $\bar B_4=wD$, in its aligned center frame, the accepted exact fermion decomposition reads

$$
\Delta_F(\bar b)=mD_u+\sqrt{m^2+4w^2}\,D_c,
\qquad m=\sqrt{3/2}\,r.
\tag{13}
$$

Here $D_c$ is precisely the coupled excitation observable of the coherent-crossing note. Equations (9), (12) and (13), on $r\ge R$, give

$$
\boxed{
\langle w,D_cw\rangle
\le\frac{
2q_{H_3}[w]+[2C_K+23(K+K_0)]\|w\|^2
}{\sqrt{3/2}\,R}.
}
\tag{14}
$$

The observation in (14) is defined fiberwise using the same center. To identify it with the single prescribed-time observable at a crossing, the actual packet must also have the corresponding center frame and central parameters, or a separately controlled variation thereof. This geometric identification is not supplied by the form bound. The exponentially small classical off-block coefficient can be restored by the accepted finite-dimensional fast-cluster comparison, which changes the normalized occupation by $O(|u|/m)$.

Thus any proposed normalized packet with a uniform bound on its localized physical energy and the required center identification has endpoint $D_c$ occupation tending to zero as its support escapes. If its exact dynamics also satisfied the vanishing integrated defect hypothesis of the coherent-crossing note, the latter's two-endpoint lower bound would contradict (14). The actual energy comparison on such a bounded-child tube is now available. Construction of such a packet and control of its complete interaction defect remain the unresolved steps.

## Eigenstate localization and its cost

For a physical eigenvector $H_3\psi=E\psi$ and a real smooth scalar physical cutoff $\chi$ supported in (2), the exact kinetic localization identity is

$$
q_{H_3}[\chi\psi]
=E\|\chi\psi\|^2
+\tfrac12\int|\nabla_X\chi|^2|\psi|^2.
\tag{15}
$$

The gradient uses the actual ambient metric. Multiplication by the potential and Yukawa terms commutes with $\chi$; physical gauge invariance of $\chi$ keeps its range in the physical Hilbert space. Combining (9) and (15) gives

$$
\int r\langle\chi\psi,(N_B+N_F)\chi\psi\rangle_F
\le\frac{16}{9}\left[
(E+C_K)\|\chi\psi\|^2
+\frac12\int|\nabla_X\chi|^2|\psi|^2
\right].
\tag{16}
$$

Every cutoff term is explicit in this identity. After normalizing the localized state, its cost includes the ratio of the boundary term to $\|\chi\psi\|^2$. That ratio need not be bounded when the tube has vanishing mass. A global finite eigenenergy alone therefore does not furnish the uniform conditional packet bound used above. Neither persistent tube mass nor a time-dependent tube evolution follows from (16).

## Remaining dynamical question

The [normal Yukawa variance](survivor-normal-yukawa-variance.md) shows that an undressed vacuum product has a large absolute interaction budget on the exponentially long crossing window. Its scalar static coefficient already cancels in the earlier [binary vacuum calculation](binary-vacuum-coefficient.md); no nonzero static force should be inferred from an isolated term. A complete noncommuting-child dynamical dressing, its induced fermion transport and its physical localization cost are the next requirements. The original positive-point-spectrum assertion remains unresolved.
