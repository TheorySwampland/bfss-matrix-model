# Global compact source average

Date: 2026-10-16. Batch: 048. Status: finite positive compact-domain spectral sums bound the actual full-Hamiltonian compact-source inverse, its energy derivative, and the source-coupled finite matching solve. A spectral average has a comparison radius determined by its averaging width, independently of a smaller imaginary height. Physical eigenvalue poles are retained with their exact positive source residues. No spectral sum is numerically evaluated and no smallness of the measured response is inferred. The unit [entry](../ENTRY.md) was read in full.

The starting compact frame is [compact Clifford core frame](compact-clifford-core-frame.md), with the high-angular version when the fixed matching chart is used. The positive-window argument extends [compact source spectral window certificate](compact-source-spectral-window-certificate.md) to the full physical Hamiltonian, rather than its core-removed background. The matching bridge uses the actual fixed chart of [threshold conormal response](threshold-conormal-response.md) and the complete ordinary support of the selected exact superspin. It does not impose a nonlocal superspin projector as a local boundary condition.

## Actual full source

Write $H=H_3\ge0$ in physical energy and let $J_E:\mathbb C^m\to\mathscr H$ be the complete compact isometric frame at scale $E$. Its columns lie in one exact selected superspin and canonical-sign sector and obey

$$
J_E^*J_E=I_m,\qquad
\operatorname{supp}J_E\subset\{|X|\le r_E\},\qquad
r_E=C_*E^{1/4}.
\tag{1}
$$

Keep $E$ fixed when varying the spectral parameter. Define

$$
\begin{aligned}
\boldsymbol\nu_E(A)&=J_E^*\mathbf1_A(H)J_E,
&\boldsymbol\nu_E([0,\infty))&=I_m,\\
G_E(z)&=J_E^*(H-z)^{-1}J_E,
&\mathcal N_E(x,\eta)&=J_E^*[(H-x)^2+\eta^2]^{-1}J_E.
\end{aligned}
\tag{2}
$$

For $z=x+i\eta$, $\eta>0$, the exact identities are

$$
\boxed{
\operatorname{Im}G_E(z)=\eta\mathcal N_E(x,\eta),\qquad
\|(H-z)^{-1}J_E\|^2=\|\mathcal N_E(x,\eta)\|,\qquad
\|G_E'(z)\|\le\|\mathcal N_E(x,\eta)\|.
}
\tag{3}
$$

The last inequality is the Cauchy–Schwarz estimate for the pairing of $(H-\bar z)^{-1}J_E$ and $(H-z)^{-1}J_E$. Thus a positive matrix bound for $\mathcal N_E$ controls an actual inverse and derivative; no norm of a separate matching inverse is substituted into (3).

## Full-Hamiltonian finite spectral data

For $R>r_E$, restrict the nonnegative physical form to its exact-sector vectors supported in $\{|X|<R\}$, and take the Hilbert closure of that form domain as the compact-space Hilbert space. Denote the represented nonnegative operator by $H_{E,R}$ and its inclusion by $\iota_R$. The argument in the cited spectral-window certificate proves compact resolvent: on the ball,

$$
\tfrac12\|\nabla u\|^2\le q_H[u]+CR\|u\|^2,
\tag{4}
$$

and Rellich compactness applies in the finite physical fermion fiber. This supported form does not assert that radial multiplication preserves exact superspin. The columns $J_{E,R}=\iota_R^*J_E$ remain isometric, smooth, and compactly supported inside the ball.

The full physical wave speed is $1/\sqrt2$. Every fixed $H^jJ_E$ is still smooth, in the same exact sector, and supported in the original core ball. Until the wave reaches the boundary, the actual full wave solves the compact supported-form wave equation. Uniqueness gives

$$
\iota_R\cos(t\sqrt{H_{E,R}})J_{E,R}
=\cos(t\sqrt H)J_E,
\qquad |t|<\sqrt2(R-r_E).
\tag{5}
$$

No complementary block is removed in (4)–(5). In particular the finite spectral data below belong to the full physical operator in the selected sector.

For $x>0$ and $0<\delta\le x$, use the same positive even frequency Gaussian as the preceding certificate:

$$
g_{x,\delta}(\lambda)
=\exp\!\left[-\frac{(\sqrt\lambda-\sqrt x)^2}{2d_\delta^2}\right]
+\exp\!\left[-\frac{(\sqrt\lambda+\sqrt x)^2}{2d_\delta^2}\right],
\qquad d_\delta=\frac{\delta}{2\sqrt x}.
\tag{6}
$$

Here the unnormalized positive window is convenient:

$$
W_E(x,\delta)=J_E^*g_{x,\delta}(H)J_E.
\tag{7}
$$

Let $\lambda_a,P_a$ be the discrete spectral resolution of $H_{E,R}$. For $L>0$, define the finite positive matrix

$$
\begin{aligned}
\widehat W_{E,R,L}(x,\delta)
&=\sum_{\lambda_a\in\mathcal W_{x,\delta,L}}
g_{x,\delta}(\lambda_a)J_{E,R}^*P_aJ_{E,R},\\
\mathcal W_{x,\delta,L}
&=\left[(\sqrt x-Ld_\delta)_+^2,(\sqrt x+Ld_\delta)^2\right].
\end{aligned}
\tag{8}
$$

Every degenerate eigenspace in that window is included in full. Gaussian wave integration in (5), followed by the positive omitted-spectrum bound, gives

$$
\boxed{
-\varepsilon_{R,L}(x,\delta)I_m
\preceq W_E(x,\delta)-\widehat W_{E,R,L}(x,\delta)
\preceq\varepsilon_{R,L}(x,\delta)I_m,
}
\tag{9}
$$

where a usable explicit error is

$$
\varepsilon_{R,L}(x,\delta)
=4\operatorname{erfc}\!\left(\frac{\delta(R-r_E)}{2\sqrt x}\right)
+2e^{-L^2/2}.
\tag{10}
$$

The first term is the wave tail and the second is the discarded discrete spectral tail. Equation (9) concerns exact finite spectral data; certified numerical data would require their own integration and spectral errors. The estimate is independent of the number of channel openings and of their spacing.

## Pointwise inverse from dyadic windows

Suppose $0<\eta\le x/8$. Set

$$
\Delta_j=2^j\eta,\qquad
K=\left\lceil\log_2\frac{x}{4\eta}\right\rceil,
\qquad x/4\le\Delta_K<x/2.
\tag{11}
$$

For $\lambda\in I_j=[x-\Delta_j,x+\Delta_j]$, the first Gaussian in $g_{x,2\Delta_j}$ is at least $e^{-1/2}$: indeed $|\sqrt\lambda-\sqrt x|\le\Delta_j/\sqrt x$. Positivity therefore gives

$$
\boldsymbol\nu_E(I_j)\preceq e^{1/2}W_E(x,2\Delta_j).
\tag{12}
$$

On $I_0$ the inverse-square multiplier is at most $\eta^{-2}$. On $I_j\setminus I_{j-1}$ it is at most $4\Delta_j^{-2}$, and outside $I_K$ it is at most $\Delta_K^{-2}$. Enlarging each shell to its full interval preserves an upper bound. Combining (9) and (12) proves the finite-data estimate

$$
\boxed{\begin{aligned}
0\preceq\mathcal N_E(x,\eta)&\preceq\mathcal B_{E,R,L}(x,\eta),\\
\mathcal B_{E,R,L}
&=e^{1/2}\eta^{-2}\bigl[\widehat W_0+\varepsilon_0I_m\bigr]\\
&\quad+4e^{1/2}\sum_{j=1}^K\Delta_j^{-2}
\bigl[\widehat W_j+\varepsilon_jI_m\bigr]
+\Delta_K^{-2}I_m,
\end{aligned}}
\tag{13}
$$

where $\widehat W_j=\widehat W_{E,R,L}(x,2\Delta_j)$ and $\varepsilon_j=\varepsilon_{R,L}(x,2\Delta_j)$. In particular (3) gives

$$
\operatorname{Im}G_E(x+i\eta)\preceq\eta\mathcal B_{E,R,L},
\qquad
\|(H-x-i\eta)^{-1}J_E\|^2,\ \|G_E'(x+i\eta)\|
\le\|\mathcal B_{E,R,L}\|.
\tag{14}
$$

These are bounds for the actual globally coupled source. They do not invert an approximate self-energy and do not divide by the smallest singular value of a finite matching matrix. The full positive spectral measure supplies all lower channels, threshold channels, and physical atoms.

One common compact radius and one $L$ suffice for every term. Since the coefficients in (13) have sum at most $7/(3\eta^2)$ before the common $e^{1/2}$ factor, the error contributed by (10) is at most

$$
C\eta^{-2}\left[
e^{-\eta^2(R-r_E)^2/x}+e^{-L^2/2}\right].
\tag{15}
$$

For $x\asymp E$, $\eta=E^{-m}$, and desired error $E^{-N}$ in (13), one may take

$$
R-r_E=A_{m,N}E^{m+1/2}\sqrt{\log E},
\qquad L=B_{m,N}\sqrt{\log E}.
\tag{16}
$$

Only $O(\log(E/\eta))$ Gaussian windows occur. Their positive sums remain unevaluated quantities; (16) bounds the comparison error, not the size of the actual source inverse.

## Energy average

An energy average allows a different use of the same data. Let

$$
I=[x-\Delta,x+\Delta],\qquad 0<\Delta\le x/4,
\qquad 0<\eta\le\Delta,
$$

and define the positive integrated source response

$$
\mathcal Q_E(I,\eta)
=\frac1\pi\int_I\operatorname{Im}G_E(t+i\eta)\,dt
=\frac1\pi\int_I\eta\mathcal N_E(t,\eta)\,dt.
\tag{17}
$$

The spectral theorem gives its exact multiplier

$$
\begin{aligned}
\mathcal Q_E(I,\eta)
&=\int\omega_{I,\eta}(\lambda)\,d\boldsymbol\nu_E(\lambda),\\
\omega_{I,\eta}(\lambda)
&=\frac1\pi\left[
\arctan\frac{x+\Delta-\lambda}{\eta}
-\arctan\frac{x-\Delta-\lambda}{\eta}\right].
\end{aligned}
\tag{18}
$$

This weight lies between zero and one. If $|\lambda-x|>2\Delta$, every $t\in I$ has $|\lambda-t|>\Delta$, so $\omega_{I,\eta}(\lambda)\le2\eta/(\pi\Delta)$. On $[x-2\Delta,x+2\Delta]$, the Gaussian $g_{x,4\Delta}$ is at least $e^{-1/2}$. Consequently

$$
\boxed{
0\preceq\mathcal Q_E(I,\eta)
\preceq e^{1/2}\left[
\widehat W_{E,R,L}(x,4\Delta)
+\varepsilon_{R,L}(x,4\Delta)I_m\right]
+\frac{2\eta}{\pi\Delta}I_m.
}
\tag{19}
$$

Thus an average of width $\Delta$ uses a compact radius $R-r_E=O(\sqrt E\,\Delta^{-1}\sqrt{\log E})$ for algebraic accuracy, even if $\eta$ is arbitrarily smaller. At the actual child-threshold mesh width $\Delta=E^{-1/2}$ this is $O(E\sqrt{\log E})$, independently of a further decrease of $\eta$. The unnormalized inverse-square average is $\pi\mathcal Q_E/\eta$; its unavoidable $\eta^{-1}$ factor has not been removed.

For example, for every coefficient vector $v$,

$$
\int_I\|(H-t-i\eta)^{-1}J_Ev\|^2\,dt
=\frac\pi\eta\langle v,\mathcal Q_E(I,\eta)v\rangle.
\tag{20}
$$

The same right side bounds the integral of $|\langle v,G_E'(t+i\eta)v\rangle|$. For the operator norm integrated over energy one may use the trace of (19), with the explicit source-coordinate dimension $m$; no retained-channel dimension enters. Formula (20) is stronger than inserting a separate pointwise bound at each energy because the comparison radius is tied to $\Delta$.

## Pole and spectral mass

If $p>0$ is a physical eigenvalue, write

$$
A_{p,E}=J_E^*P_{\{p\}}(H)J_E\succeq0.
\tag{21}
$$

Its contribution to the three actual source quantities is exactly

$$
\frac{A_{p,E}}{p-z}\quad\text{in }G_E(z),\qquad
\frac{A_{p,E}}{(p-x)^2+\eta^2}\quad\text{in }\mathcal N_E(x,\eta),
\qquad
\omega_{I,\eta}(p)A_{p,E}\quad\text{in }\mathcal Q_E(I,\eta).
\tag{22}
$$

All remaining spectral contributions are still present in (13) and (19). In an admitted fixed matching chart, the established finite-pole expansion identifies the local list of such poles and a continuous regular response. The inequalities themselves require no pole spacing and remain valid without using that refinement.

At an atom,

$$
\lim_{\eta\downarrow0}\eta\operatorname{Im}G_E(p+i\eta)
=\lim_{\eta\downarrow0}\eta^2\mathcal N_E(p,\eta)=A_{p,E}.
\tag{23}
$$

The positive Gaussian data also give a direct residue enclosure,

$$
\boxed{
A_{p,E}\preceq
\frac{\widehat W_{E,R,L}(p,\delta)
+\varepsilon_{R,L}(p,\delta)I_m}
{1+e^{-8p^2/\delta^2}}.
}
\tag{24}
$$

Indeed its denominator is exactly $g_{p,\delta}(p)$ and every other contribution to the true window is positive. If $\delta\downarrow0$, $R$ and $L$ can be increased so the error vanishes, and $W_E(p,\delta)\to A_{p,E}$ by dominated convergence. A finite-width window can include narrow continuous mass; (24) does not identify that mass as an atom.

Likewise (18) gives

$$
\lim_{\eta\downarrow0}\mathcal Q_E(I,\eta)
=\boldsymbol\nu_E((x-\Delta,x+\Delta))
+\tfrac12\boldsymbol\nu_E(\{x-\Delta,x+\Delta\}).
\tag{25}
$$

Thus (19) is also a finite-data upper certificate for the actual spectral mass of an interval crossing any number of child thresholds. The endpoint half-weights and every interior eigenvalue residue remain explicit.

## Actual matching source row

Use the high-angular compact frame whose complete ordinary support has third row greater than four. On a fixed energy neighborhood use the established frozen augmented matching chart, with all interior pole coordinates retained. Denote its coordinate map, finite matrix, and Poisson reconstruction by $\mathfrak J_\Sigma$, $M_\Sigma(z)$, and $\Psi_z$. Its reference resolvent has zero coordinates. For the actual compact source, the exact finite equation is therefore

$$
\boxed{
y_E(z):=\mathfrak J_\Sigma(H-z)^{-1}J_E
=M_\Sigma(z)^{-1}b_E(z),
\qquad b_E(z)=\Psi_{\bar z}^*J_E.
}
\tag{26}
$$

This is the actual incoming source row. The product on the right is not replaced by a bound for $M_\Sigma^{-1}$ on unrelated coordinate vectors. The chart is constructed on the complete ordinary support; the full physical solution in (26) stays in the selected exact superspin by commutation with $H$.

Choose the interface collar outside the support in (1), with ambient radius comparable to $R_\Sigma$. Then $u=(H-z)^{-1}J_Ev$ solves $(H-z)u=0$ in that collar. The BFSS potential has $V_4\ge0$ and fermion matrix $V_F\ge-CR_\Sigma$ there. The cutoff IMS identity consequently gives

$$
\|u\|_{H^1(\text{smaller collar})}
\le C_\Sigma(1+x+R_\Sigma)^{1/2}\|u\|_{L^2},
\tag{27}
$$

where $C_\Sigma$ includes the fixed collar-cutoff derivative. This local estimate is applied in the full physical space and does not need the cutoff to preserve exact superspin. The trace theorem controls the boundary coordinates, and the retained interior spectral coordinates are orthogonal $L^2$ projections. Thus

$$
\boxed{
\|M_\Sigma(x+i\eta)^{-1}b_E(x+i\eta)\|^2
\le C_\Sigma(1+x+R_\Sigma)\|\mathcal N_E(x,\eta)\|
\le C_\Sigma(1+x+R_\Sigma)\|\mathcal B_{E,R,L}(x,\eta)\|.
}
\tag{28}
$$

The constants use the actual fixed chart and its coordinate normalization. In particular they are not declared uniform for arbitrary growing interface geometries. There is no inverse matching singular value on the right side.

For this matching average, require $I$ to lie inside the fixed chart's valid energy neighborhood, with the same interface, retained interior window, and boundary cutoff throughout. The spectral average (17)–(25) itself has no such chart restriction. For a fixed coefficient vector $v$, averaging the same collar estimate over $I$ gives

$$
\boxed{
\int_I\|M_\Sigma(t+i\eta)^{-1}b_E(t+i\eta)v\|^2\,dt
\le\frac{\pi C_\Sigma(1+x+\Delta+R_\Sigma)}{\eta}
\langle v,\mathcal Q_E(I,\eta)v\rangle.
}
\tag{29}
$$

Equation (19) supplies the finite positive spectral data for (29). Equations (26)–(29) connect the compact source certificate to the actual global matching solve, including all interacting channels and the complete interior pole augmentation. They bound a source-coupled inverse at positive height and its energy average. They do not bound the naked matching inverse, remove a physical pole, or establish a nonzero radiation minor. Determining whether the certified positive sums are small, large, or contain visible atoms still requires information about their actual spectral data.
