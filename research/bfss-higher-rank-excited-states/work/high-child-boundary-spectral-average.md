# High-child boundary spectral average

Date: 2026-10-16. Batch: 047. Status: the full interacting high-child observation has a real-energy smooth spectral-amplitude estimate. A physical window of width $\Delta$ gains arbitrary powers when $\Delta\sqrt E\to\infty$ at an algebraic rate; a fixed-width Gaussian window gives $O(e^{-cE})$. The estimate uses the exact parent superspin sector and retains every complementary channel. A positive boundary intensity does not follow from this coherent estimate; a free propagation example establishes the limitation and the sharpness of its travel parameter.

The unit [ENTRY](../ENTRY.md) was read in full. The actual positive background, complete compact source, completed child projection, and physical extraction are those of [high-child interacting response](high-child-interacting-response.md). Its construction uses the [genuine child inner barrier](high-child-inner-barrier.md), [selected superspin threshold mesh](selected-superspin-threshold-mesh.md), and [completed core leakage floor](completed-core-leakage-floor.md). All energies and window widths below are in original physical units.

## Actual wave observation

Write $H=H_3\ge0$ and retain the complete compact frame $J_E$. Define

$$
\begin{gathered}
\Pi_E=J_EJ_E^*,\qquad Q_E=I-\Pi_E,\qquad
F_E=Q_EHJ_E,\qquad D_E=J_E^*HJ_E,\\
B_E=Q_EHQ_E\big|_{Q_E\mathscr H},\qquad
\widetilde B_E
=H-J_EF_E^*-F_EJ_E^*
=J_ED_EJ_E^*\oplus B_E\ge0 .
\end{gathered}
\tag{1}
$$

Both the frame and source are supported in $|X|\le r_E=C_*E^{1/4}$. The finite-rank correction in (1) has its two kernel variables in that ball. Finite propagation for the physical principal part $-\frac12\Delta_X$, followed by the wave Duhamel formula for that correction, therefore gives

$$
\operatorname{supp}\cos(t\sqrt{\widetilde B_E})F_E
\subset\{|X|\le r_E+v_*|t|\},\qquad
v_*=\frac1{\sqrt2}.
\tag{2}
$$

Also $\|\cos(t\sqrt{\widetilde B_E})F_E\|\le\|F_E\|$. The wave in (2) equals the background wave $\cos(t\sqrt{B_E})F_E$ because $F_E$ takes values in $Q_E\mathscr H$.

Use the actual covariant channel extraction $\Gamma$ and the completed child projection $\mathsf M_E$ from the interacting-response note. Normalize the bounded extraction to be a contraction and put

$$
\mathcal C_E
=P^{\mathrm{ch}}_{\kappa,\chi}
(\mathsf M_E\otimes I)\Gamma .
\tag{3}
$$

The projection $\mathsf M_E$ includes the whole physical Clifford and Spin(9) closure of the admitted child eigenmodules with first row $a\asymp E^{3/2}$. The completed eigenfunction barrier and the actual extraction geometry give fixed constants $\rho,c,C,C_{\mathrm{geo}}>0$ such that

$$
\|\mathsf M_E\mathbf1_{\{|B|\le\rho E\}}\|
\le Ce^{-cE^{3/2}},\qquad
\operatorname{supp}\Gamma\mathbf1_{\{|X|\le r\}}u
\subset\{|B|\le C_{\mathrm{geo}}(1+r)\}.
\tag{4}
$$

Choose a fixed $\tau>0$ small enough that
$C_{\mathrm{geo}}(1+r_E+v_*\tau E)\le\rho E$ for all sufficiently large $E$. Equations (2)–(4) prove the short-wave observation bound

$$
\boxed{
\|\mathcal C_E\cos(t\sqrt{B_E})F_E\|
\le \varepsilon_E\|F_E\|,
\qquad |t|\le T_E:=\tau E,\qquad
\varepsilon_E=Ce^{-cE^{3/2}} .
}
\tag{5}
$$

At all other times the contraction bound remains available. These are operator norms from the full compact-frame coefficient space.

The source lies in the selected exact physical parent superspin $\kappa$ and canonical sign $\chi$, and (1) preserves that sector. Support propagation is proved on the full physical space before restricting to this sector. The finite-radius map $\Gamma$ need not exactly intertwine the parent and channel superspin projectors. The completed child projection commutes with the channel projector in (3), which is what (4)–(5) require. No ordinary parent type replaces $\kappa$, and no lower channel is removed from $B_E$.

## Smooth real-energy window

Fix $\psi\in C_c^\infty(\mathbb R)$ and constants $0<c_0<C_0$. There exists $\delta_0>0$, depending only on $c_0$ and the support of $\psi$, such that, uniformly for

$$
c_0E\le x\le C_0E,\qquad 0<\Delta\le\delta_0E,
\tag{6}
$$

the whole energy support of $\psi((\lambda-x)/\Delta)$ lies strictly above zero. For every integer $N\ge0$,

$$
\boxed{
\left\|\mathcal C_E
\psi\!\left(\frac{B_E-x}{\Delta}\right)F_E\right\|
\le C_{\psi,N}
\left[e^{-cE^{3/2}}
+(1+\Delta\sqrt E)^{-N}\right]\|F_E\| .
}
\tag{7}
$$

The constants are independent of $E,x,\Delta$ in (6). In particular, a fixed physical width gives an arbitrary inverse power of $E$. More generally, if $\Delta=E^{-M}$ with $0\le M<1/2$, the second term is bounded by $C_{\psi,N}E^{-N(1/2-M)}$. The theorem does not give a vanishing bound at $\Delta\asymp E^{-1/2}$.

To prove (7), introduce the even wave-frequency multiplier

$$
m_{x,\Delta}(\omega)
=\psi\!\left(\frac{\omega^2-x}{\Delta}\right),
\qquad
\widehat m(t)=\int_{\mathbb R}e^{-it\omega}m(\omega)\,d\omega .
\tag{8}
$$

The following estimates express its physical wave-time width:

$$
\|\widehat m_{x,\Delta}\|_{L^1(\mathbb R)}
\le C_\psi,\qquad
\int_{|t|>T}|\widehat m_{x,\Delta}(t)|\,dt
\le C_{\psi,N}
\left(1+\frac{\Delta T}{\sqrt E}\right)^{-N}.
\tag{9}
$$

Here is a uniform scaling proof, including arbitrarily small positive $\Delta$. Put $d=\Delta/\sqrt x$ and $\theta=\Delta/x$. The two supports of (8) are centered at $\pm\sqrt x$ and have width comparable to $d$. On the positive support use $\omega=\sqrt x+du$, giving the profile $\psi(2u+\theta u^2)$. Choose $\delta_0$ smaller if necessary. A fixed smooth cutoff in $u$, equal to one on this support, then produces a profile $a_\theta$ with compact support in one fixed interval and with every $C^k$ norm bounded uniformly in $0<\theta\le\delta_0/c_0$. The cutoff excludes the other quadratic root. Reflection gives exactly

$$
\begin{aligned}
m_{x,\Delta}(\omega)
&=a_\theta\!\left(\frac{\omega-\sqrt x}{d}\right)
+a_\theta\!\left(\frac{-\omega-\sqrt x}{d}\right),\\
\widehat m_{x,\Delta}(t)
&=d e^{-it\sqrt x}\widehat a_\theta(dt)
+d e^{it\sqrt x}\widehat a_\theta(-dt).
\end{aligned}
\tag{10}
$$

Uniform integration by parts gives uniform Schwartz bounds for $\widehat a_\theta$. Changing variables $s=dt$ proves (9), since $x\asymp E$. This also shows that the constants do not deteriorate when the spectral window shrinks.

Fourier inversion and evenness give the norm-convergent formula on the finite-dimensional source space

$$
\psi\!\left(\frac{B_E-x}{\Delta}\right)F_E
=\frac1{2\pi}\int_{\mathbb R}
\widehat m_{x,\Delta}(t)\cos(t\sqrt{B_E})F_E\,dt .
\tag{11}
$$

Split (11) at $|t|=T_E$. On the inner interval apply (5); on the outer interval apply the contraction bound and (9). Since $\Delta T_E/\sqrt E=\tau\Delta\sqrt E$, this proves (7). The spectral theorem is applied to the full interacting $B_E$ throughout.

In normalized energy $b=B_E/E$ the window width is $\delta=\Delta/E$, so the large parameter in (7) is $\delta E^{3/2}=\delta h^{-2}$. The physical window $E^{-1/2}$ is again the normalized threshold scale $h^2$.

For a window with rapidly decaying spectral tails, the same proof has an explicit exponential version. Define the even wave-frequency Gaussian

$$
G_{x,\Delta}(\omega)
=\exp\!\left[-\frac{(\omega-\sqrt x)^2}{2d^2}\right]
+\exp\!\left[-\frac{(\omega+\sqrt x)^2}{2d^2}\right],
\qquad d=\frac{\Delta}{2\sqrt x}.
\tag{11a}
$$

On the positive energy spectrum, $G_{x,\Delta}(\sqrt{B_E})$ is centered at $x$ with physical energy width comparable to $\Delta$ in (6). Its wave Fourier transform is $2\sqrt{2\pi}\,d\,e^{-d^2t^2/2}\cos(t\sqrt x)$. Therefore its Fourier $L^1$ norm divided by $2\pi$ is at most two, and its corresponding tail beyond $T$ is at most $2e^{-d^2T^2/2}$. The exact full-background consequence is

$$
\boxed{
\|\mathcal C_E G_{x,\Delta}(\sqrt{B_E})F_E\|
\le C\left[e^{-cE^{3/2}}+e^{-c\Delta^2E}\right]\|F_E\|.
}
\tag{11b}
$$

At fixed physical width this real-axis Gaussian amplitude is $O(e^{-cE})$. The window has spectral tails rather than compact support, and the positive-intensity distinction below still applies.

## Boundary interpretation

Let $P_{B_E}$ be the spectral measure of $B_E$. The left side of (7) is the coherent spectral amplitude

$$
\mathcal A_{E,\psi}(x,\Delta)
=\int_{\mathbb R}
\psi\!\left(\frac{\lambda-x}{\Delta}\right)
\mathcal C_E\,dP_{B_E}(\lambda)\,F_E .
\tag{12}
$$

The integral is defined by bounded spectral calculus, or by its scalar matrix coefficients. It requires neither an absolutely continuous spectral measure nor pointwise limiting absorption. Equivalently,

$$
\begin{aligned}
\mathcal A_{E,\psi}(x,\Delta)
=\lim_{\eta\downarrow0}\frac1{2\pi i}
\int_{\mathbb R}
\psi\!\left(\frac{\lambda-x}{\Delta}\right)\mathcal C_E
\big[&(B_E-\lambda-i\eta)^{-1}\\
&-(B_E-\lambda+i\eta)^{-1}\big]F_E\,d\lambda .
\end{aligned}
\tag{13}
$$

This limit holds in operator norm: the scalar multiplier on the right is the Poisson convolution of the smooth compactly supported window, which converges uniformly to that window. Thus (7) is a genuine smooth real-axis boundary statement, with no positive imaginary regulator left in it.

It is an amplitude statement. Its square contains a double spectral integral,

$$
\mathcal A_{E,\psi}^*\mathcal A_{E,\psi}
=\iint
\overline{\psi\!\left(\frac{\lambda-x}{\Delta}\right)}
\psi\!\left(\frac{\mu-x}{\Delta}\right)
F_E^*\,dP_{B_E}(\lambda)\,
\mathcal C_E^*\mathcal C_E\,
dP_{B_E}(\mu)\,F_E .
\tag{14}
$$

The observation $\mathcal C_E^*\mathcal C_E$ need not commute with $B_E$. Coherent cancellation in (14) cannot be replaced by a positive single-energy channel density.

## Positive-intensity obstruction

For a nonnegative self-adjoint $B$, a contraction $C$, and a source vector $f$, set

$$
I_{C,f}(\lambda,\eta)
=\eta\|C(B-\lambda-i\eta)^{-1}f\|^2.
\tag{15}
$$

The exact identity $\operatorname{Im}\langle f,(B-\lambda-i\eta)^{-1}f\rangle
=\eta\|(B-\lambda-i\eta)^{-1}f\|^2$ gives a positive upper bound for (15), but does not turn (15) itself into the Poisson transform of a fixed spectral measure. Its integrated form is instead

$$
\boxed{
\int_{\mathbb R} I_{C,f}(\lambda,\eta)\,d\lambda
=2\pi\eta\int_0^\infty
e^{-2\eta t}\|Ce^{-itB}f\|^2\,dt .
}
\tag{16}
$$

Indeed $(B-\lambda-i\eta)^{-1}f
=i\int_0^\infty e^{it\lambda-\eta t}e^{-itB}f\,dt$, and Hilbert-space Plancherel proves (16). Thus this positive energy integral is a long-time Abel observation of the Schrödinger evolution. The short wave-time estimate (5) does not control it.

A concrete example also rules out deriving positive boundary suppression after a smooth energy average from the propagation input alone. Take

$$
B=-\frac12\frac{d^2}{dy^2}\quad\text{on }L^2(\mathbb R),\qquad
0\ne f\in C_c^\infty((-r_0,r_0)),\qquad
C_R=\mathbf1_{\{|y|>R\}},\quad R>r_0 .
\tag{17}
$$

The wave observation is exactly zero for $|t|<\sqrt2(R-r_0)$. For $z=\lambda+i\eta$ let $k=\sqrt{2z}$ with $\operatorname{Im}k>0$. The resolvent kernel is

$$
(B-z)^{-1}(y,y')
=\frac i k e^{ik|y-y'|}.
\tag{18}
$$

For $\lambda$ in any compact subset of $(0,\infty)$, this kernel makes the resolvent applied to $f$ uniformly bounded on $|y|\le R$ as $\eta\downarrow0$. Hence

$$
\lim_{\eta\downarrow0}I_{C_R,f}(\lambda,\eta)
=\operatorname{Im}\langle f,(B-\lambda-i0)^{-1}f\rangle
=\pi\frac{|\widehat f(\sqrt{2\lambda})|^2+
|\widehat f(-\sqrt{2\lambda})|^2}{\sqrt{2\lambda}},
\tag{19}
$$

where $\widehat f(k)=(2\pi)^{-1/2}\int e^{-iky}f(y)\,dy$. The convergence is uniform on such compact energy intervals. Therefore every smooth compactly supported energy weight there has the same boundary integral for the distant detector as for the full source spectral density. In particular a nonnegative weight can give a strictly positive result independent of how large the fixed radius $R$ is.

The same example shows sharpness at the physical mesh scale. Fix $g\in C_c^\infty((-r_0,r_0))$ with $\|g\|=1$ and $\int g\ne0$, and set

$$
f_E(y)=e^{i\sqrt{2E}\,y}g(y),\qquad
R_E=E,\qquad
\eta=sE^{-1/2},
\tag{20}
$$

where $s>0$ is fixed. If $k=a+ib=\sqrt{2(E+i\eta)}$, direct integration of (18) over the two exterior half-lines gives

$$
I_{C_{R_E},f_E}(E,\eta)
=\frac{a}{2|k|^2}\,e^{-2bE}
\left(
\left|\int e^{-iky}f_E(y)\,dy\right|^2+
\left|\int e^{iky}f_E(y)\,dy\right|^2
\right).
\tag{21}
$$

Here $ab=\eta$. Consequently

$$
\boxed{
\lim_{E\to\infty}\sqrt E\,
I_{C_{R_E},f_E}(E,sE^{-1/2})
=\frac{|\int g(y)\,dy|^2}{2\sqrt2}\,e^{-\sqrt2s}>0.
}
\tag{22}
$$

For any positive $\eta_E=o(E^{-1/2})$ the same limit holds with the exponential replaced by one. The source remains compactly supported with norm one and the wave delay is of order $E$. Its positive observation still has only an algebraic size at and below the mesh height. This example is an obstruction to a deduction from wave travel and positivity alone; it is not an identification of the BFSS high-child detector or of a BFSS boundary coefficient.

The actual BFSS advance is (7), equivalently (12)–(13), for the full interacting source in the exact selected superspin sector. Suppression of the positive high-child boundary intensity, a pointwise limiting absorption estimate, or outgoing continuation still needs additional control of the actual long-time or induced-source dynamics, including every lower channel.

The separate [compact source spectral window certificate](compact-source-spectral-window-certificate.md) reaches the actual positive core source measure by a different comparison: it retains the response inside a growing compact domain in the exact selected sector and bounds the missing wave-time tail. Its discrete spectral enclosure remains accurate at or below the mesh scale, but does not assert that the retained positive density is small.
