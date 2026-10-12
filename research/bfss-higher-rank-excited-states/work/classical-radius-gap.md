# Classical radius gap

Date: 2026-10-12. Status: new complete derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note strengthens the [full classical obstruction](full-classical-obstruction.md) by a uniform inverse-radius term, then uses the exact formulas in [the localized coherent-state bound](localized-coherent-bound.md) to obtain a positive quantum core correction. Neither result by itself compares the subleading quantum breakup threshold or decides eigenvalue existence.

Subsequent result: the [exact angular matching estimate](angular-matching-core.md) applies the classical inequality below directly on quantum orbital fibers. It improves the rectangular quantum core radius to $c k^{2/3}$ without coherent-state angular smoothing. The classical inequality and the earlier quantum estimate below remain valid.

## Classical result

Use the classical SU(3) Hamiltonian, angular matrix, and function $F$ from the full classical obstruction. Write

$$
Q=\sum_i\operatorname{Tr}X_i^2>0,
\qquad \lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0.
$$

Then, without imposing Gauss law,

$$
\boxed{
H(X,P)\ge F(\lambda_2,\lambda_3,\lambda_4)
+\frac{\lambda_1^2}{11Q}.
}
\tag{1}
$$

For $\lambda_3>0$, a stronger coefficient is

$$
H-F\ge\frac{C(\lambda)}Q,
\qquad
C(\lambda)=\max\left\{
\frac{\lambda_1^2-\lambda_3^2}{2},
\frac{\lambda_1^2-\lambda_2^2}{2}+\frac{\lambda_3^2}{9}
\right\}.
\tag{2}
$$

The constants are explicit and are not claimed optimal. The separating SU(2)+1 family has $H-F=\lambda_1^2/(2R^2)$ and $Q=R^2+O(1)$, so an asymptotically sharp coefficient could be at most $\lambda_1^2/2$.

## Scalar comparison

The full proof reduces to at most four radii and charges using the scalar potential

$$
B(q)=\frac{(\sum q_i)^2}{4}-\frac12\sum q_i^2
+\frac14(2q_{\max}-\sum q_i)_+^2.
$$

Let the ordered radii be $u\ge v\ge w\ge z\ge0$, their sum be $Q_4$, and the ordered charges be $A\ge b\ge c\ge d\ge0$, with $c>0$. Rearrangement puts the kinetic energy above its monotone assignment. Set

$$
h=\frac{uv}{u+v},\qquad p=u+v,\qquad r=u-v,\qquad s=w+z.
$$

The existing harmonic-merge inequality is

$$
B\ge h(w+z)+wz.
\tag{3}
$$

If $u\ge v+w+z$, then $B=vw+vz+wz$. The original three internal radii give directly

$$
\sum_{j=0}^3\frac{\ell_j^2}{2q_j}+B-F(b,c,d)
\ge\frac{A^2}{2u}\ge\frac{A^2}{2Q_4}.
\tag{4}
$$

It remains to consider the balanced region $u\le v+w+z$. Here $0\le r\le s\le p$, and the exact remainder in (3) is

$$
D:=B-h(w+z)-wz
=\frac{(p-s)(ps-r^2)}{4p}\ge0.
\tag{5}
$$

First replace $A$ by $b$ in the kinetic term, retaining the excess $(A^2-b^2)/(2u)$. The remaining scalar energy is at least

$$
G(h,w,z)+D,
\qquad
G(h,w,z)=\frac{b^2}{2h}+\frac{c^2}{2w}+\frac{d^2}{2z}
+hw+hz+wz.
$$

Terms with $d=z=0$ are interpreted by taking the last effective radius to zero.

If $h\le9w/16$, replace $(h,w)$ by $(\sqrt{hw},\sqrt{hw})$. Their product is unchanged and their sum decreases. Since $b\ge c$,

$$
\begin{aligned}
G(h,w,z)-F(b,c,d)
&\ge G(h,w,z)-G(\sqrt{hw},\sqrt{hw},z)\\
&\ge\frac{c^2}{2h}\left(1-\sqrt{h/w}\right)^2
\ge\frac{c^2}{32h}
\ge\frac{c^2}{8Q_4}.
\end{aligned}
\tag{6}
$$

The last inequality uses $h\le(u+v)/4\le Q_4/4$.

If $h>9w/16$, put $x=s/p$ and $y=r/p$. Since $s\le2w$ and $h=p(1-y^2)/4$,

$$
0\le y\le x<\frac89(1-y^2)\le\frac89.
$$

Equation (5) yields

$$
\frac{D}{hs}
=\frac{(1-x)(x-y^2)}{x(1-y^2)}
\ge\frac{1-x}{1+x}\ge\frac1{17}.
\tag{7}
$$

The middle inequality is equivalent to $x^2\ge y^2$. Consequently the potential remainder pays for increasing $h$ to $18h/17$. The kinetic energy decreases by $b^2/(36h)$, so

$$
G(h,w,z)+D-F(b,c,d)
\ge\frac{b^2}{36h}\ge\frac{b^2}{9Q_4}.
\tag{8}
$$

Combining (4), (6), and (8), including the retained first-charge excess, proves

$$
E_4-F(b,c,d)
\ge\frac1{Q_4}\left[\frac{A^2-b^2}{2}+\frac{c^2}{9}\right].
\tag{9}
$$

There is a second useful merge. Pair $u$ with $w$ and set $\widetilde h=uw/(u+w)$. The same scalar identity proves

$$
B\ge\widetilde h(v+z)+vz.
\tag{10}
$$

Indeed, in the balanced region use $\widetilde p=u+w\ge v+z=\widetilde s$ and $0\le\widetilde r=u-w\le\widetilde s$ in (5); in the dominant region (10) follows from $\widetilde h\le w$. Combine the first and third kinetic terms with charge $c$, leaving $(A^2-c^2)/(2u)$. The three effective radii $(v,\widetilde h,z)$ carry charges $(b,c,d)$, giving

$$
E_4-F(b,c,d)\ge\frac{A^2-c^2}{2Q_4}.
\tag{11}
$$

In particular, the weighted average of (11) and the weaker $c^2/(9Q_4)$ consequence of (9), with weights $2/11$ and $9/11$, gives

$$
E_4-F(b,c,d)\ge\frac{A^2}{11Q_4}.
\tag{12}
$$

## Radius-preserving conclusion

The exchange-concavity reduction does not preserve the total radius of its chosen vertex. This cannot be ignored when using (12). Instead, fix $t>0$ and apply the reduction to $H+tQ$.

In the notation of the full proof, $a_i=y_i/q_i$ and the exchange functional becomes

$$
f_t(\zeta)=\frac12\sum_i a_i\zeta_i
+B(\zeta_i/a_i)+t\sum_i\zeta_i/a_i.
\tag{13}
$$

The added term is affine, so all exchange-concavity steps continue to hold. Deleting a zero-charge coordinate also decreases $tQ$. The resulting four-charge vertex has first charge $A\ge\lambda_1$ and remaining charges $(\lambda_2,\lambda_3,\lambda_4)$. Thus (12) gives, for its own radius $Q_4$,

$$
H+tQ\ge F+\frac{\lambda_1^2}{11Q_4}+tQ_4
\ge F+2\lambda_1\sqrt{t/11}.
\tag{14}
$$

Optimizing the right side after subtracting $tQ$, with $t=\lambda_1^2/(11Q^2)$, proves (1). The same argument with the maximum of the coefficients in (9) and (11) proves (2).

If $\lambda_3=0$, then $F(\lambda_2,0,0)=0$ and the kinetic estimate

$$
TQ\ge\frac12\left(\sum_i y_i\right)^2\ge\frac{\lambda_1^2}{2}
$$

already proves (1). The case $Q=0$ has $L=0$ and is handled by nonnegativity, without assigning a value to the displayed quotient.

## Exact coherent-state consequence

Use the scale and conventions of [localized-coherent-bound.md](localized-coherent-bound.md): $h=k^{-1}$, $X=k^{1/3}x$, $H_h=k^{-4/3}h_3$, and ordinary scaled highest weight $\nu=h\lambda$ satisfying $\nu_1\le M$, $\nu_3\ge a>0$. Let $S=\langle|x|^2\rangle$, let $\delta>0$ be the coherent position width, and let $D_\psi$ be the exact angular Husimi variance in equation (13) of that note.

The new classical term can be averaged without a pointwise momentum or position cutoff:

$$
\begin{aligned}
\int\frac{s_1(\ell)^2}{|x|^2}\,d\mu_\psi
&\ge\frac{\left(\int s_1(\ell)\,d\mu_\psi\right)^2}
{\int|x|^2\,d\mu_\psi}\\
&\ge\frac{(\nu_1-\sqrt{D_\psi})_+^2}{S+36\delta^2}.
\end{aligned}
\tag{15}
$$

The first step is Cauchy--Schwarz; the second uses the angular Hoffman--Wielandt bound and the exact Gaussian position variance. The zero-position set has no effect, and the inequality remains valid if the left side is infinite. The exact form lower bound is therefore

$$
\begin{aligned}
\langle H_h\rangle\ge{}&F(\nu_2,\nu_3,\nu_4)
-L(a,M)\sqrt{D_\psi}
+\frac{(\nu_1-\sqrt{D_\psi})_+^2}{11(S+36\delta^2)}\\
&-18\frac{h^2}{\delta^2}-12\delta^2S-216\delta^4
-B_3h\sqrt{S+36\delta^2}.
\end{aligned}
\tag{16}
$$

Here $L(a,M)$ is any valid one-sided Lipschitz constant from the existing note, and $B_3\le16\sqrt3$. As there, the argument is first applied to total highest-weight vectors and then extended to the ordinary isotypic component by invariance.

## Growing core

Assume $S\le R^2$, $R\ge1$. Choose a fixed $E_0>\sup F+M^2/11+1$. It suffices to consider energy at most $E_0$, since larger energies satisfy the bounds below immediately. Positivity of the quartic potential gives

$$
\langle p^2\rangle\le2(E_0+B_3hR).
\tag{17}
$$

For $1\le R\le h^{-1/2}$, choose the width

$$
\delta^2=hR.
\tag{18}
$$

This differs from the fixed-width choice in the earlier note. The exact angular variance now obeys

$$
D_\psi\le C_D^2hR,
\qquad
C_D^2=(4\sqrt M+\sqrt{C_S})^2+8(E_0+B_3)+292,
\tag{19}
$$

where $C_S=\|\sum_{i<j}S_{ij}^2\|$. Indeed, its position term is $4hR$ and its kinetic term is $4hR\langle p^2\rangle$. Equation (16) implies

$$
\boxed{
\langle H_h\rangle\ge F(\nu_2,\nu_3,\nu_4)
+\frac{(\nu_1-C_D\sqrt{hR})_+^2}{11(R^2+36hR)}
-C_1\sqrt{hR}-C_2hR^3,
}
\tag{20}
$$

with, for example,

$$
C_1=L(a,M)C_D+18+B_3\sqrt{37},\qquad C_2=228.
$$

The deliberately loose constants use $h\le1$ and $1\le R\le h^{-1/2}$. Formula (16) retains the sharper individual errors if needed.

Choose $\varepsilon>0$ sufficiently small that

$$
C_1\varepsilon^{5/2}+C_2\varepsilon^5\le a^2/176.
\tag{21}
$$

For all sufficiently small $h$, uniformly for $1\le R\le\varepsilon h^{-1/5}$, the numerator in (20) is at least $\nu_1^2/4$ and its denominator is at most $22R^2$. Multiplying the error terms by $R^2$ and using (21) gives

$$
\boxed{
\langle H_h\rangle
\ge F(\nu_2,\nu_3,\nu_4)+\frac{\nu_1^2}{176R^2}.
}
\tag{22}
$$

All constants depend only on $a,M$ and the fixed SU(3) representation. This holds under a second-moment bound, and hence for vectors supported in the indicated core. In physical variables that core reaches

$$
|X|\le\varepsilon k^{8/15},
\qquad
\langle h_3\rangle\ge k^{4/3}F(\lambda_2/k,\lambda_3/k,\lambda_4/k)
+\frac{(\lambda_1/k)^2k^{4/3}}{176R^2}.
\tag{23}
$$

At $R=\varepsilon k^{1/5}$ the positive correction has order $k^{14/15}$. The fixed-width choice $\delta^2=h$ in (16) also proves the simpler range $R\le\varepsilon h^{-1/6}$, corresponding to physical radius $\varepsilon k^{1/2}$ and a correction of order $k$. Neither statement supplies an estimate on the quantum threshold's error relative to $k^{4/3}F$.

## Superspin consequence

The same result holds for an exact positive superspin type $\kappa$, with either color-conjugation sign, when $\eta=h\kappa$ satisfies $\eta_1\le M$, $\eta_3\ge a$ and the vector satisfies the stated moment hypothesis. Replace $\nu$ by $\eta$ in (20)--(23), allowing the constants and $\varepsilon$ to change.

To justify the moment version, decompose into ordinary constituents of $V_{256}\otimes\kappa$. Their scaled highest weights differ from $\eta$ by $O(h)$. Sum their Husimi measures and their angular variance estimates before using Cauchy--Schwarz in (15). The position and kinetic moments then add to those of the original vector, and the bounded weight shifts cost $O(h)$ in $F$ and in the mean largest angular value. These errors are absorbed into $C_1\sqrt{hR}$ and $C_D\sqrt{hR}$. A componentwise common moment bound is unnecessary.

This does not assert that radial multiplication preserves an exact superspin sector. The vector to which the estimate is applied must itself satisfy the superspin and moment hypotheses. Radial localization preserves each of its ordinary constituents, which is enough for the corresponding ordinary-core estimates.

## Classical channel rigidity

There is also a useful quantitative angular consequence within a separated classical channel. Let $L=M+R_0$, where the internal angular matrix $M$ has skew values $\mu=(\mu_1,\mu_2,\mu_3,0)$ and $R_0$ is a simple rank-two orbital matrix with skew value $\ell$. Write the total skew values as $(A,b,c,d)$ and set $\nu=(b,c,d)$. Rank-two interlacing gives $\mu_i\ge\nu_i$.

Assume $c\ge\eta>0$ and $F(\mu)\le E_*$. Eliminating the third radius gives

$$
F(b,c,d)=\inf_{r_1,r_2>0}
\left[\frac{b^2}{2r_1}+\frac{c^2}{2r_2}+r_1r_2
+\sqrt2\,d\sqrt{r_1+r_2}\right].
$$

At a minimizing pair for $F(\mu)$, positivity bounds both radii between $\eta^2/(2E_*)$ and $2E_*^2/\eta^2$. Evaluate the objective with parameters $\nu$ at this same pair. It follows that

$$
F(\mu)-F(\nu)\ge m\|\mu-\nu\|_1,
\qquad
m=\min\left\{\frac{\eta^3}{2E_*^2},\frac{\sqrt2\eta}{\sqrt{E_*}}\right\}>0.
\tag{24}
$$

Also

$$
F(\mu)\ge F(\mu_1,\mu_2,0)
=3\,2^{-2/3}(\mu_1\mu_2)^{2/3},
$$

so $\mu_1\le M_*:=2E_*^{3/2}/(3\sqrt3\eta)$. Finally the singular-value trace inequality gives

$$
\begin{aligned}
2\sum_i\mu_i^2
=\|L-R_0\|_{\mathrm F}^2
&\ge2\left(A^2+b^2+c^2+d^2+\ell^2-2A\ell\right),\\
(\ell-A)^2
&\le\sum_i\mu_i^2-(b^2+c^2+d^2)
\le\frac{2M_*}{m}\,[F(\mu)-F(\nu)].
\end{aligned}
\tag{25}
$$

Thus classical channel energies tending to the minimal breakup coefficient force the internal angular values to tend to the dropped triple and the relative orbital angular value to tend to the largest total value. The internal excess is linear in the energy excess, while the orbital error has the displayed square-root bound. This is an angular matrix statement; an assertion about exact quantum orbital degree additionally needs the tensor-product selection argument or an appropriate semiclassical transfer.
