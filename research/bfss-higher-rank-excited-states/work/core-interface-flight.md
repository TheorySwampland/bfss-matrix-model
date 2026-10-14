# Core interface flight

Date: 2026-10-14. Batch: 038. Status: an actual uniform conormal bound along the smoothly filtered squeezed-core trajectory, an exact global/Dirichlet evolution comparison up to interface flight time, and a superalgebraic upper bound for the two-resolvent Gram on that family. These estimates evaluate the diagnostic from above; they do not determine an on-shell width or a conservative-kernel direction. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the fixed-profile transfer in [weighted quartic core operator](weighted-quartic-core-operator.md), the actual physical wave propagation and trace norm in [narrow-window core conormal](narrow-window-core-conormal.md), and the spectral Gram in [core radiation normal diagnostic](core-radiation-normal-diagnostic.md). Their unchanged constructions are used directly.

## Actual filtered family

Fix a normalized compact smooth equivariant profile $\phi$ in the inherited domain of $\mathcal K_4$, a real $\lambda$, and its allowed half-return sequence. The actual compactly supported physical transfer gives normalized $u_h$ with support in one fixed compact configuration set and

$$
e_h=1+h^{4/3}\lambda,
\qquad
\|(P_h-e_h)u_h\|
\le h^{4/3}(r_\phi+o(1)),
\qquad r_\phi=\|(\mathcal K_4-\lambda)\phi\|.
\tag{1}
$$

Fix $L>2r_\phi$ with a positive margin and put $w_h=Lh^{4/3}$. Let the matching interface be $\Sigma_R=\partial(R\Omega)$ for one fixed admissible smooth invariant shape, with $R$ large enough to contain the fixed support. The actual interior Dirichlet operator is $P_{h,D}$, and

$$
\begin{aligned}
Z_h&=\mathbf1_{[e_h-w_h,e_h+w_h]}(P_{h,D})\mathscr H_{\rm int},
\qquad D_h=P_{h,D}|_{Z_h},\\
a_h&=\chi\left(\frac{P_{h,D}-e_h}{w_h}\right)u_h,
\qquad a_h(t)=e^{-itD_h}a_h.
\end{aligned}
\tag{2}
$$

Here the fixed real smooth cutoff satisfies $0\le\chi\le1$, is supported in $(-1,1)$, and equals one on $[-1/2,1/2]$. The spectral estimate from (1) gives $\|a_h\|\ge c_0>0$ for small $h$, with $c_0$ depending on the fixed profile and the margin in $L$. All constants below may depend on that data, the fixed shape, and the fixed BFSS operator, but not on $h,R,t$ or the window dimension. The normalized family is $\bar a_h(t)=a_h(t)/\|a_h\|$.

No smallness of $r_\phi$ is assumed. In particular (1) uses the actual finite-profile transfer without presuming a real approximate eigenvalue or a self-adjoint completion of $\mathcal K_4$.

## Uniform flight estimate

There is a fixed $c>0$ such that, for every integer $N\ge1$,

$$
\boxed{
\|G_h\bar a_h(t)\|
\le C_N\left(1+\frac{w_hR}{h}\right)^{-N},
\qquad |t|\le c\frac Rh.
}
\tag{3}
$$

The norm on the left is the complete physical conormal norm, $\|C_{Z_h}^*\bar a_h(t)\|_{\beta_h^*}$. This applies to the whole Dirichlet trajectory, which remains in the retained window. It strengthens the earlier fixed-annulus estimate by using the actual interface radius.

There is also an actual global evolution comparison, with $J_h$ denoting zero extension:

$$
\boxed{
\|e^{-itP_h}J_h\bar a_h(0)-J_h\bar a_h(t)\|
\le C_N\left(1+\frac{w_hR}{h}\right)^{-N},
\qquad |t|\le c\frac Rh.
}
\tag{4}
$$

This is an $L^2$ statement for the exact global BFSS evolution. It does not keep the trajectory near the compact orbit; the interior on the right contains the entire large ball and its valley region. Radiation can travel within that interior long before it reaches the chosen interface.

## Fourier localization

The auxiliary wave equation for either physical operator has speed $h/\sqrt2$. For $e\in[1/2,3/2]$, $0<w\le1/4$, and $k=0,1$, use the even multiplier

$$
g_{k,t}(s)=s^{2k}e^{-its^2}\chi\left(\frac{s^2-e}{w}\right).
\tag{5}
$$

Its support consists of two intervals of length $O(w)$, with $|s|<2$. If $|\tau|\ge A$ and $|t|\le A/16$, the Fourier phase has derivative

$$
|\tau-2ts|\ge\tfrac34|\tau|.
\tag{6}
$$

After rescaling either support interval to fixed length, integration by parts in this nonstationary phase gives

$$
|\widehat g_{k,t}(\tau)|
\le C_{k,N}w(1+w|\tau|)^{-N-1},
\qquad
\int_{|\tau|\ge A}|\widehat g_{k,t}(\tau)|\,d\tau
\le C_{k,N}(1+wA)^{-N}.
\tag{7}
$$

The constants are uniform in $t$ under the stated condition: the only higher phase derivative is $2t$, and $|t|/|\tau|$ stays bounded away from the stationary regime. There is no estimate here for $t$ much larger than the arrival scale $A$.

The cosine functional calculus and finite wave speed now show, for a bounded cutoff $\zeta_R$ at distance at least $c_1R$ from $\operatorname{supp}u_h$,

$$
\|\zeta_R P_{h,D}^{,k}a_h(t)\|
\le C_{k,N}\|\zeta_R\|_\infty
\left(1+\frac{w_hR}{h}\right)^{-N},
\qquad |t|\le c\frac Rh.
\tag{8}
$$

All short-wave-time contributions vanish exactly. The remaining cosine operators have norm at most one by physical nonnegativity. Dirichlet reflections cannot shorten the first propagation distance.

For (4), define the global filtered vector

$$
\alpha_h=\chi\left(\frac{P_h-e_h}{w_h}\right)u_h.
\tag{9}
$$

For wave times smaller than the distance from $\operatorname{supp}u_h$ to $\Sigma_R$ divided by $h/\sqrt2$, the global and zero-extended Dirichlet wave solutions agree. Applying (7) to their difference gives both

$$
\|\alpha_h-J_ha_h\|\le C_N(1+w_hR/h)^{-N},
$$

$$
\|e^{-itP_h}\alpha_h-J_ha_h(t)\|
\le C_N(1+w_hR/h)^{-N}
\tag{10}
$$

on the flight interval. Unitarity of the global evolution and the first inequality prove (4). This argument does not apply a global operator-domain identity to the zero extension of a Dirichlet eigenvector.

## Physical trace estimate

Choose an invariant radial cutoff $\rho_R$ that vanishes on a fixed inner fraction of $R\Omega$ and is one near $\Sigma_R$, with derivatives $O(R^{-1})$ and $O(R^{-2})$. Put $\epsilon_N=(1+w_hR/h)^{-N}$. Equation (8) and the physical IMS identity imply

$$
\|\rho_Ra_h(t)\|_{\mathscr V_h}\le C_N\epsilon_N,
\qquad \|v\|_{\mathscr V_h}^2=q_{P_h}[v]+\|v\|^2.
\tag{11}
$$

To estimate the graph norm, insert another invariant cutoff equal to one on $\operatorname{supp}\nabla\rho_R$. On its annulus, the actual quartic term is nonnegative and the actual linear fermion term satisfies $hV_F\ge-C hR$. A second IMS estimate therefore gives

$$
\|h\nabla a_h(t)\|_{L^2(\operatorname{supp}\nabla\rho_R)}
\le C_N\sqrt{1+hR}\,\epsilon_N.
\tag{12}
$$

The apparently growing fermion constant is harmless in the operator commutator:

$$
\begin{aligned}
\|[P_h,\rho_R]a_h(t)\|
&\le C_N\left[\frac hR\sqrt{1+hR}+\frac{h^2}{R^2}\right]\epsilon_N\\
&\le C_N\epsilon_N \qquad(0<h\le1,\ R\ge1).
\end{aligned}
\tag{13}
$$

Thus $\|P_{h,D}(\rho_Ra_h(t))\|\le C_N\epsilon_N$ with no growing interface constant. Since $a_h(t)$ and $\rho_Ra_h(t)$ have the same conormal, Green's identity against a physical trace extension $e_b$ gives

$$
\begin{aligned}
|\langle b,C_{Z_h}^*a_h(t)\rangle|
&=|q_{P_h}(e_b,\rho_Ra_h(t))
-\langle(e_b)_{\rm int},P_{h,D}(\rho_Ra_h(t))\rangle|\\
&\le C_N\|e_b\|_{\mathscr V_h}\epsilon_N.
\end{aligned}
\tag{14}
$$

Taking the infimum defining $\beta_h$ and dividing by the fixed norm lower bound proves (3). The argument controls a genuine conormal through a graph norm; it does not replace a normal derivative by a spatial $L^2$ tail.

## Evaluated normal-operator bound

Keep the full retained space $Z_h$ in the background decomposition. Its actual measure obeys $\Omega_h([0,\infty))=G_h^*G_h$. For the positive two-resolvent diagnostic,

$$
\mathcal D_{\eta,h}(e)
=6\eta^3 Z_{\eta,h}(e)^*Z_{\eta,h}(e),
\quad
Z_{\eta,h}=(B_{0,h}-e-i\eta)^{-1}
(B_{0,h}-e-2i\eta)^{-1}V_h,
\tag{15}
$$

the scalar spectral multiplier gives the uniform operator estimate

$$
0\preceq\mathcal D_{\eta,h}(e)
\preceq\frac5\eta G_h^*G_h,
\qquad e\in[1/2,3/2],\quad0<\eta\le1.
\tag{16}
$$

Indeed with $x=s-e$, its multiplier is $6\eta^3(s+1)/[(x^2+\eta^2)(x^2+4\eta^2)]$. Use $s+1\le5/2+|x|$: the constant part is at most $15/(4\eta)$ and the $|x|$ part is at most $3/4\le3/(4\eta)$. The number 5 in (16) is a harmless uniform enlargement.

Combining (3) and (16) evaluates this actual BFSS quantity from above:

$$
\boxed{\begin{aligned}
\langle\bar a_h(t),\mathcal D_{\eta,h}(e)\bar a_h(t)\rangle
&\le\frac{C_N}{\eta}\left(1+\frac{w_hR}{h}\right)^{-2N},\\
\|Z_{\eta,h}(e)\bar a_h(t)\|
&\le\frac{C_N}{\eta^2}\left(1+\frac{w_hR}{h}\right)^{-N}.
\end{aligned}}
\tag{17}
$$

For the current admissible family $R\ge c_2h^{-1}$, one has $w_hR/h\ge c_3h^{-2/3}$. Hence, for every fixed $p>0$ and every $M$, the left side of the first line in (17) is at most $C_{M,p}h^M$, uniformly for $h^p\le\eta\le1$, $e\in[1/2,3/2]$, and the stated flight interval. Thus the polynomial-resolution Gram on this actual source has a zero asymptotic expansion to every algebraic order. This says nothing about whether its exact value is zero or is nonzero beyond all algebraic orders.

There is a related real-axis bound requiring no local differentiability or absence of singular background measure. For a fixed $t$ and any regular matching interval $I\subset[1/2,3/2]$, the coupling measure identity gives

$$
\int_I\|W_h(e)\bar a_h(t)\|^2\,de
\le\frac{5\pi}{2}\|G_h\bar a_h(t)\|^2
\le C_N(1+w_hR/h)^{-2N}.
\tag{18}
$$

Outside a particular finite chart the same statement uses the absolutely continuous coupling density defined by the global measure. The source vector is held fixed during this integral. Neither (17) nor (18) provides a pointwise bound at a specified conservative root without additional information on the background energy dependence.

## Original energy and limitation

Under the exact dilation,

$$
E=h^{-4/3},\qquad R_{\rm phys}=E^{1/4}R,
\qquad T=t/E,
\qquad E w_h=L.
\tag{19}
$$

Consequently the physical flight time and localization parameter are

$$
\boxed{
T_{\rm fl}=\frac{R_{\rm phys}}{\sqrt E},
\qquad |T|\le cT_{\rm fl},
\qquad \frac{w_hR}{h}=L T_{\rm fl}.
}
\tag{20}
$$

The conormal in (3) is the matching form divided by $E$, measured with the physical extension norm $(E^{-1}q_{H_3}[v]+\|v\|^2)^{1/2}$ and the induced trace identification. The undivided conormal in that same trace norm has an extra factor $E$. At physical imaginary energy $\varepsilon=E\eta$, the diagnostic satisfies

$$
\mathcal D^{\rm phys}_{\varepsilon}(Ee)
=E\mathcal D_{\varepsilon/E,h}(e),
\qquad
\langle\bar a_h,\mathcal D^{\rm phys}_{\varepsilon}(Ee)\bar a_h\rangle
\le\frac{C_NE^2}{\varepsilon}(1+L T_{\rm fl})^{-2N}.
\tag{21}
$$

At the smallest presently used scaled radius $R\asymp h^{-1}$, $R_{\rm phys}\asymp E$ and $T_{\rm fl}\asymp E^{1/2}$. At the sufficient exterior matching radius $R_{\rm phys}\asymp E^6$, $T_{\rm fl}\asymp E^{11/2}$. Both give superalgebraic conormal and diagnostic estimates, including at a fixed $O(1)$ original-energy resolution. These are locality estimates relative to a distant interface. The effective quartic operator acts on the $O(1)$ original-energy and time scale; its fixed-profile transfer does not provide an evolution theorem up to $T_{\rm fl}$, and none was used above.

Two further distinctions prevent interpreting these estimates as an eigenvalue result. First, the actual constrained background $B_{0,h}$ itself does not inherit locality directly. For $v$ in its operator domain, its form identity in the full physical space is

$$
P_hv=B_{0,h}v+J_hV_h^*v.
\tag{22}
$$

The second term enforces orthogonality to the retained core and is generally supported throughout its interior. Finite propagation was applied to $P_h$ and $P_{h,D}$, not presumed for this constrained background.

Second, the filtered vector combines interior energies. A conservative-kernel vector need not coincide with it. If a normalized such vector $b_h$ obeyed $\|b_h-\bar a_h(t)\|\le\delta_h^{\rm ker}$ in this fixed full-window decomposition, the accepted $\|G_h\|\le\sqrt{3/2}$ would give only

$$
\langle b_h,\mathcal D_{\eta,h}(e)b_h\rangle
\le\frac5\eta\left[C_N(1+w_hR/h)^{-N}
+\sqrt{3/2}\,\delta_h^{\rm ker}\right]^2.
\tag{23}
$$

There is no established bound for $\delta_h^{\rm ker}$. Replacing the full window by a one-dimensional core would also change its coupling measure and cannot preserve (17) without recalculating the omitted core mixing.

Finally, the known positive complete-conormal floor for an exact pole is exponentially small in $1+R^3/h$; at the sufficient physical matching radius it is $c h^{98/3}e^{-C h^{-24}}$. The algebraic estimates above do not compare with that floor, and it concerns a different, exact-pole direction. Finite-order quartic transfer, charge-domain information, and the present flight estimates therefore resolve neither a positive on-shell term nor exact cancellation at a conservative root. What they establish is the precise beyond-all-algebraic-order scale of this diagnostic on the actual smoothly filtered squeezed-core family.
