# Hyperbolic profile log bound

Date: 2026-10-14. Batch: 039. Status: a proved uniform logarithmic lower bound for the frozen transverse operator, valid for entangled vector-valued profiles, and a conditional consequence for expanding cone tubes. The unit [ENTRY](../ENTRY.md) was reread fully. The explicit quadratic operator in [flat core channel obstruction](flat-core-channel-obstruction.md#transverse-operator) is an accepted input. No inverted-quartic extension or additional spectral hypothesis is used.

## Result

Let $\mathcal Q$ be the actual frozen 41-coordinate operator

$$
\begin{aligned}
\mathcal Q={}&
\left(-\frac\mu2|D_{z_c}|^2+\frac{12}{5}|z_c|^2\right)
+\left(\frac12|D_{z_o}|^2-6\mu|z_o|^2\right)\\
&-\left(\frac{3\mu}{4}|D_{z_a}|^2+\frac4{35}|z_a|^2\right)
+\frac12|D_{z_d}|^2+\frac14|D_{z_b}|^2,
\end{aligned}
\tag{1}
$$

with the natural quadratic realization described in the accepted input. All Clifford components, compact angular variables, and any passive radial-profile variables are retained. Choose any one of the three inverted $c$ factors. Define its positive harmonic number operator by

$$
N_j=\frac12\left(
\sqrt{\frac{24}{5\mu}}\,z_{c,j}^2
+\sqrt{\frac{5\mu}{24}}\,D_{z_{c,j}}^2-1
\right).
\tag{2}
$$

This has spectrum $0,1,2,\ldots$. For every unit $\Phi\in D(\mathcal Q)$ with finite form expectation

$$
E_j=\langle\Phi,N_j\Phi\rangle<\infty
\tag{3}
$$

and every real $\nu$, the following explicit bound holds:

$$
\boxed{\qquad
\|(\mathcal Q-\nu)\Phi\|
\ge
\frac{\omega_c}{2\log\!\bigl(8\pi(2E_j+1)\bigr)},
\qquad \omega_c=\sqrt{\frac{24\mu}{5}}.
\qquad}
\tag{4}
$$

In particular this is a bound of the requested form $c/[1+\log(2+E_j)]$, uniformly in the real center. It also bounds the optimally centered standard deviation $\inf_{\nu\in\mathbb R}\|(\mathcal Q-\nu)\Phi\|$. The squared variance is bounded by the square of the right-hand side.

No tensor-product assumption on $\Phi$ is made. The chosen factor may be arbitrarily entangled with all forty other transverse coordinates, the finite Clifford fiber, and the base variables. The proof does not assume that the separate factor energies have bounded variances or even that $\Phi$ belongs separately to their operator domains; only the full $D(\mathcal Q)$ and the one positive form moment (3) are used.

## Dilation quadrature

For the selected factor put $a=\mu$, $b=24/5$, and $\omega_c=\sqrt{ab}$. In canonical scaled coordinates

$$
q=(b/a)^{1/4}z_{c,j},\qquad
p=(a/b)^{1/4}D_{z_{c,j}},\qquad [q,p]=i,
\tag{5}
$$

its Hamiltonian is $\omega_c(q^2-p^2)/2$. The real symplectic rotation

$$
x=\frac{q+p}{\sqrt2},\qquad
d=\frac{p-q}{\sqrt2},\qquad [x,d]=i
\tag{6}
$$

turns it into

$$
-\omega_c A_x,\qquad
A_x=\frac12(xD_x+D_xx)
=-i\left(x\partial_x+\frac12\right).
\tag{7}
$$

Moreover $x^2+d^2=q^2+p^2$, so the ordinary oscillator number $(x^2+D_x^2-1)/2$ pulls back to exactly (2). The metaplectic transformation therefore gives a Hilbert-space representation

$$
\mathcal Q=-\omega_c A_x\otimes I+I\otimes B
\quad\text{on }L^2(\mathbb R_x;\mathscr H_{\mathrm{rest}}),
\tag{8}
$$

where $B$ is the natural quadratic generator on the remaining factors, tensored with the passive fiber and base variables. Its unitary group is the product of their explicit quadratic, Fourier, oscillator, and dilation evolutions. The sum in (8) means the generator of this product group; it does not impose separate operator-domain conditions on an entangled vector.

The dilation flow itself is explicit:

$$
e^{it\omega_c A_x}f(x)
=e^{\omega_ct/2}f(e^{\omega_ct}x).
\tag{9}
$$

Thus the full evolution factorizes as the dilation in (9) and the unitary $e^{-itB}$ on $\mathscr H_{\mathrm{rest}}$. All coordinates run over their complete real lines. No boundary condition at a finite or infinite endpoint is being selected.

## Hilbert-valued overlap estimate

Write the transformed state as $\Psi(x)\in\mathscr H_{\mathrm{rest}}$ and set

$$
X=\|x\Psi\|^2,\qquad
P=\|\partial_x\Psi\|^2,\qquad
X+P=2E_j+1,
\qquad \|\Psi\|=1.
\tag{10}
$$

The finite moment assumption places $\Psi$ in the vector-valued Sobolev space $H^1$ and gives its finite position moment. For $f(x)=\|\Psi(x)\|_{\mathscr H_{\mathrm{rest}}}$, the weak derivative satisfies $|f'|\le\|\Psi'\|$ almost everywhere. The elementary one-dimensional Sobolev estimate gives

$$
\|\Psi\|_{L^\infty(\mathscr H_{\mathrm{rest}})}^2
\le2\|\Psi\|_{L^2}\|\Psi'\|_{L^2}
=2\sqrt P.
\tag{11}
$$

For any $\alpha>0$, weighted Cauchy–Schwarz gives

$$
\|\Psi\|_{L^1(\mathscr H_{\mathrm{rest}})}^2
\le\left(\int_{\mathbb R}\frac{dx}{\alpha^2+x^2}\right)
\int_{\mathbb R}(\alpha^2+x^2)\|\Psi(x)\|^2dx
=\frac\pi\alpha(\alpha^2+X).
\tag{12}
$$

Here $X>0$ for a nonzero $L^2$ function. Choosing $\alpha=\sqrt X$ and combining (11)–(12) yields

$$
\begin{aligned}
\|\Psi\|_{L^1}\|\Psi\|_{L^\infty}
&\le2\sqrt\pi\,(XP)^{1/4}\\
&\le\sqrt{2\pi}\,\sqrt{X+P}
=\sqrt{2\pi(2E_j+1)}.
\end{aligned}
\tag{13}
$$

The estimate is independent of the dimension or internal structure of $\mathscr H_{\mathrm{rest}}$.

For $t\ge0$, insert (9) into the autocorrelation and change variable to $y=e^{\omega_ct}x$. Pointwise unitarity of $e^{-itB}$ then gives

$$
\begin{aligned}
\left|\langle\Psi,e^{-it\mathcal Q}\Psi\rangle\right|
&\le e^{-\omega_ct/2}
\int_{\mathbb R}
\|\Psi(e^{-\omega_ct}y)\|\,\|\Psi(y)\|\,dy\\
&\le e^{-\omega_ct/2}\|\Psi\|_{L^\infty}\|\Psi\|_{L^1}.
\end{aligned}
\tag{14}
$$

The modulus is even in $t$, so (13) proves the all-time estimate

$$
\boxed{\quad
\left|\langle\Phi,e^{-it\mathcal Q}\Phi\rangle\right|
\le\min\left\{1,
\sqrt{2\pi(2E_j+1)}\,e^{-\omega_c|t|/2}\right\}.
\quad}
\tag{15}
$$

This step is why entanglement cannot cancel the argument: the remaining evolution is an arbitrary unitary inside the pointwise Hilbert-space pairing and drops out of its norm bound.

## Variance estimate

Let $\delta=\|(\mathcal Q-\nu)\Phi\|$. The full unitary evolution and the spectral phase satisfy the Duhamel estimate

$$
\|e^{-it\mathcal Q}\Phi-e^{-it\nu}\Phi\|
\le |t|\delta.
\tag{16}
$$

This follows by integrating the derivative of $e^{it\nu}e^{-it\mathcal Q}\Phi$ and using only $\Phi\in D(\mathcal Q)$. Therefore

$$
\left|\langle\Phi,e^{-it\mathcal Q}\Phi\rangle
-e^{-it\nu}\right|\le |t|\delta.
\tag{17}
$$

At the positive time

$$
t_E=\frac1{\omega_c}\log\!\bigl(8\pi(2E_j+1)\bigr),
\tag{18}
$$

equation (15) bounds the autocorrelation modulus by $1/2$. Equation (17) consequently implies $t_E\delta\ge1/2$, proving (4).

For comparison, the proposed Hermite-projection route also works. If $P_M$ projects onto number levels $0,\ldots,M-1$, the same $L^1$ and $L^\infty$ estimates on its range give

$$
\|P_Me^{it\omega_cA_x}P_M\|
\le C M^{1/2}e^{-\omega_c|t|/2},
\qquad
\|(I-P_M)\Psi\|^2\le E_j/M.
\tag{19}
$$

Taking $M$ a sufficiently large fixed multiple of $E_j+1$ and $t$ proportional to $\log M$ gives the same conclusion. The direct Hilbert-valued estimate (15) avoids a cutoff and its tail error altogether.

## Covariance

The proof holds on the full tensor Hilbert space before any covariance restriction, so it holds for every inherited equivariant profile. It does not require the observable $N_j$ or a projector $P_M$ to preserve that subspace.

If a chosen single $c$ coordinate is described only on the body-frame cover of the finite-isotropy normal bundle, (2) is interpreted on that cover with the normalized base measure. An invariant formulation uses

$$
N_c=\sum_{j=1}^3N_j,
\qquad E_c=\langle\Phi,N_c\Phi\rangle.
\tag{20}
$$

This sum is invariant under the orthogonal action on the three shape-normal coordinates. Since each $N_j\ge0$, $E_j\le E_c$, and the weaker but intrinsic bound

$$
\|(\mathcal Q-\nu)\Phi\|
\ge\frac{\omega_c}{2\log\!\bigl(8\pi(2E_c+1)\bigr)}
\tag{21}
$$

follows. Clifford entanglement, the finite isotropy, Spin(6), canonical-conjugation sign, and half-return covariance cannot lower the variance below this value.

## Exponential moment cost

Rearranging (4) gives the necessary positive-energy cost

$$
\boxed{\qquad
E_j\ge\frac1{16\pi}
\exp\!\left(\frac{\omega_c}{2\delta}\right)-\frac12,
\qquad \delta=\|(\mathcal Q-\nu)\Phi\|>0.
\qquad}
\tag{22}
$$

The bound applies separately to every inverted $c$ factor. Thus continuous-spectrum profiles with small variance must carry an exponentially large position-plus-momentum moment in each such canonical pair. Position support alone would not detect this cost; the number observable includes both quadratures.

If a family has $E_j(R)\le C(1+R)^p$ for fixed $C,p$, then

$$
\inf_{\nu\in\mathbb R}\|(\mathcal Q-\nu)\Phi_R\|
\ge\frac{c_{C,p}}{1+\log(2+R)}.
\tag{23}
$$

For an actual cone-tube insertion $I_R$, suppose its varying-profile remainder has been bounded by

$$
\|\mathcal K_4I_R\Phi_R-RI_R\mathcal Q\Phi_R\|
\le\epsilon_R,
\qquad \|\Phi_R\|=1,
\tag{24}
$$

with the insertion isometric on the stated profiles. Then for every real $\lambda_R$, the reverse triangle inequality gives the concrete bound

$$
\| (\mathcal K_4-\lambda_R)I_R\Phi_R\|
\ge
\frac{R\omega_c}{2\log\!\bigl(8\pi(2E_j(R)+1)\bigr)}
-\epsilon_R.
\tag{25}
$$

Polynomial moment control together with $\epsilon_R=o(R/\log R)$ therefore rules out bounded residual, in particular residual tending to zero, for this tube family. If one has the stronger remainder $\epsilon_R=o(1)$ and seeks a residual $o(1)$, (24) forces $\delta_R:=\|(\mathcal Q-\lambda_R/R)\Phi_R\|=o(1/R)$ and hence, by (22), a moment growing faster than $\exp(cR)$ for every fixed $c$.

The existing fixed-profile estimate alone does not prove (24) at the needed scale for varying profiles. A claim excluding **all** polynomially controlled tubes must still bound their actual geometric, higher-quartic, and fermionic remainder. Large uncontrolled remainder terms could cancel a leading frozen residual; this note does not silently exclude that possibility. What is now proved is the uniform frozen bound (4) and the exact implication (25), with no unestimated dependence on the other forty normal variables or the Clifford fiber.
