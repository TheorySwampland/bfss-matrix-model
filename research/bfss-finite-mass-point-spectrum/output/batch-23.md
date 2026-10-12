# Twenty-third research batch

## Outcome

**Physics Atlas #70 remains unresolved.** No exact positive atom at increasing rank has been constructed, and no global uniform massive-window exclusion has been proved. The new derivations remain pending independent review.

This batch obtains unconditional global radial control from negative-weight identities, extends singular-observable estimates to the entire physical low spectral window, and identifies concrete rank and geometric requirements for low-energy child observation. The radial upper bound is of order $N^{1/3}$. A scalar comparison attains its leading constant under the stated scalar and radial Ward inputs, so reaching the desired $N^{-1}$ scale requires additional BFSS structure.

At fixed rank, a saturated physical Graf current now completes the uniform reduced SU(3) resolvent bound through positive child point thresholds at every position weight greater than one. The resulting smoothing estimate is available without asserting norm-continuous boundary values at the threshold; that stronger conclusion remains separate.

## Global radial ground energy

Let $\Omega_N$ be the stipulated normalized physical zero state. Set

$$
d=N^2-1,\qquad D=9d,\qquad
\kappa_N=4\sqrt{2Nd},\qquad
a_D=\frac{(D-1)(D-3)}8,\qquad
b_N=\left(\frac{\kappa_N}{2a_D}\right)^{1/3}.
$$

The complete physical negative-weight equation and radial virial prove

$$
\boxed{\begin{aligned}
\langle r^{-q}\rangle_{\Omega_N}&\le b_N^q
&& (0<q\le3),\\
\left\langle\frac V{r^2}\right\rangle_{\Omega_N}
&\le\frac{\kappa_Nb_N}{2},\\
\mathfrak D_N:=2\|\mathscr T\Omega_N\|^2
&\le\frac{b_N^2}{2}+3\sqrt{\kappa_Nb_N}
=\left(4\,3^{1/3}+o(1)\right)N^{1/3},
\end{aligned}}
$$

where $\mathscr T=\partial_r+(D-1)/(2r)$. No annular mass, positive outer moment or prescribed outer radius is a premise of this calculation.

The mechanism keeps the nonnegative weighted radial Hardy defect. If $M_q=\langle r^{-q}\rangle$, $V_p=\langle r^{-p}V\rangle$, $F_p=\langle r^{-p}F\rangle$, and $L_p$ is the weighted angular kinetic norm, then

$$
J_p=\int r^{-p}\left|
\partial_r\Omega_N+\frac{D-p-2}{2r}\Omega_N
\right|^2\ge0
$$

satisfies the exact identities

$$
2V_p+\frac p3J_p=-F_p,
\qquad
-F_p=L_p+\left(1-\frac p3\right)J_p
+\frac{(D-2)^2-p^2}{4}M_{p+2}.
$$

The cases $p=1,2$, the sharp Yukawa norm bound, and moment interpolation yield the displayed estimates. Compact weighted energy testing first establishes the needed kinetic and potential integrability; the virial cutoff limits then use those weighted budgets. They do not assume an unproved global dilation domain.

The bound is sharp for these inputs. The scalar factorization

$$
H_{\rm c}=\frac12(\nabla+\nabla W)^*(\nabla+\nabla W),
\quad W=gr^3/3,\quad g=\frac{2\kappa_N}{D+1},
\quad \Omega_{\rm c}\propto e^{-gr^3/3}
$$

has $V_{\rm c}=g^2r^4/2$ and $F_{\rm c}=-\kappa_Nr$. Its exact inverse moments are

$$
M_q=\left(\frac{2g}{3}\right)^{q/3}
\frac{\Gamma((D-q)/3)}{\Gamma(D/3)},
\qquad
\mathfrak D_{\rm c}=\frac{3D-5}{2}M_2
\sim4\,3^{1/3}N^{1/3}.
$$

The auxiliary radial multiplier $F_{{\rm rad},{\rm c}}=-8gr$ also satisfies the full compact radial response identity and its stated multiplier bound. This is not a BFSS model or a counterexample to the desired BFSS estimate. It isolates the additional matrix information that an improvement must use.

Combined with the preceding selected-energy equivalence, the actual global selected family has energy $O(N^{1/3})$. The $O(N^{-1})$ trial target and the separate exact-atom question remain open.

Full derivation: [Radial energy from negative weight](../work/radial-negative-weight.md).

## Radial multiplier optimization

The scalar limitation survives optimization over all radial multipliers. For the actual half-density write $\Phi=fv$, $f=\|\Phi\|$, $\|v\|=1$, on a positive-profile interval. If $k=\chi f$, $h=f'/f$ and $G=\|v'\|^2$, then exactly

$$
s_\chi^2
=\frac12\|k'+hk\|^2+2\int G|k|^2
=\frac12b_\chi^2+\int(2G-h')|k|^2,
\qquad b_\chi^2=\|-k'+hk\|^2.
$$

The second equality is the first-order partner identity $A^*A=AA^*-2h'$ for $A=\partial_r+h$. It retains both the angular spinor variation and the derivative cutoff cost. The actual profile functions $h'$ and $G$ remain uncontrolled at the required rank scale.

For the scalar comparison, $G=0$ and $-h'=(D-1)/(2r^2)+2gr$. Therefore every radial cutoff has

$$
\frac{s_\chi^2}{m_\chi}
\ge3\,2^{-1/3}g^{2/3}(D-1)^{1/3}
=\left(4\,3^{1/3}+o(1)\right)N^{1/3}.
$$

Exhausting the constant multiplier gives the matching upper bound from the uncut scalar energy. Thus the optimized infimum itself has exactly that leading constant, including rank-dependent choices of support and multiplier. This concerns the scalar comparison only; it does not exclude an improved actual BFSS profile estimate.

Full derivation: [Radial profile optimization](../work/radial-profile-optimization.md).

## Full low spectral window

Write

$$
\Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N),\qquad
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},\qquad
c_* =\left(\frac{81}{32\sqrt2}\right)^{1/3}.
$$

For every fixed $b,p>0$ and all sufficiently large $N$,

$$
\boxed{\quad
\|r^{-p/2}\Pi_{N,b}\|^2=O_{b,p}(\mathfrak s_N^{-p}),
\qquad
\limsup_{N\to\infty}\mathfrak s_N^p
\|r^{-p/2}\Pi_{N,b}\|^2\le c_*^{-p}.
\quad}
$$

These are operator bounds on the entire physical spectral subspace, including continuous packets, all Spin(9) types and both parities. They do not commute the position multiplier with the spectral projection or substitute an eigenvector equation for a packet.

For a spectral vector $\psi$, the extension
$\Psi(X,t)=\cosh(t\sqrt{2H_N})\psi(X)$
satisfies the exact elliptic equation in $D+1$ dimensions. The existing comparison argument with the sharp coefficient $\kappa_N$ gives, for fixed $0<c<C_0<c_*$ and $r\le c\mathfrak s_N$,

$$
\|\mathbf1_{r(X)\le r}\psi\|^2
\le A_N\left(\frac r{c\mathfrak s_N}\right)^{\gamma_N},
\qquad
A_N=e^{-aN^2+O_b(N^{1/3}+\log N)},
\qquad \gamma_N\asymp N^2.
$$

Integrating the small-ball bound against $pr^{-p-1}dr$ proves the inverse moments for $p<\gamma_N$. The explicit finite-rank restriction prevents an assertion beyond local integrability.

The actual weighted physical equation and radial Clifford identity then give

$$
\boxed{\begin{aligned}
\|r^{-1}\sqrt V\Pi_{N,b}\|^2&=O_b(N^{2/3}),\\
\|\mathscr T\Pi_{N,b}\|^2
+\max_\alpha\|H_N^{1/2}C_\alpha\Pi_{N,b}\|^2
&=O_b(N^{1/3}),
\qquad C_\alpha=\sqrt2c_\alpha/r.
\end{aligned}}
$$

Compact localization of $c_\alpha\psi$ proves the form-domain assertion by weak closed-form convergence. No uncut $c_\alpha\psi$ is assigned an operator domain, and no positive outer moment is assumed. The calculation retains $Q_\alpha\psi$, which is generally nonzero, and uses $\|H_N\psi\|\le b/(2N)$ only as a Hilbert-space norm bound.

This result can be inserted into a genuine low-energy child spectral filter. It makes an observation below that child's natural radius exponentially small. Both low-energy continuum and the zero state satisfy the same estimates, so they alone distinguish no positive atom.

Full derivation: [Radial control of the full low spectral window](../work/low-window-radial-bound.md).

## Low-energy child observation

Consider the ordinary product charge $(D-q)u=f$, with one observed physical child $h=M^2$ and a reduced filter $G$ supported in $[0,E_{\rm ch}]$. Let $S_L$ be its smoothing constant for the observation $\chi_LG$. Testing the corresponding bounded escape observable on spectator annuli gives

$$
\boxed{
\sum_j\frac{R_j}{S_{L_j}}
\|\theta_j\chi_{L_j}Gu\|^2
\le C\left[
(|q|+\sqrt{E_{\rm ch}})FU+R_{\rm ext}^{-1}F^2
\right],
}
$$

where $F=\|\rho f\|+\|u\|$, $U=\|u\|$, and $\rho$ contains only spectator coordinates. The observation therefore commutes with the annular cutoff. This formula keeps the low-energy factor and uses no derivative of the source.

For the actual forest coefficient, the complete equation gives

$$
F\le K_N\|\Psi\|,
\qquad K_N=1+\mathcal L_N+R_0^{-3/2}\mathcal S_N,
$$

where $\mathcal L_N$ bounds the retained critical correction and $\mathcal S_N$ the intrinsic five-halves source. The correction is not assigned that stronger source weight.

Suppose the genuinely reduced child observations, including their zero and threshold windows, had the quantitative velocity-scaled bound

$$
S_{n,q}(L)\le\gamma_NL/|q|,
\qquad E_{\rm ch}\le b_0q^2.
$$

This remains a hypothesis at general rank. The actual adaptive radius is

$$
L(z)=\sqrt{R_0^2+\delta_N^2|z|^2},
\qquad \delta_N=(8\sqrt N)^{-1}.
$$

In the far region $|z|\gtrsim R_0/\delta_N$, the observed squared norm is at most

$$
C\gamma_N\delta_N
\left(K_N+\frac{K_N^2}{R_0}\right)\|\Psi\|^2.
$$

Thus useful rank decay requires $\gamma_NK_N=o(\sqrt N)$ and the analogous second-term condition. Unspecified polynomial bounds do not suffice. Near the starting radius the common floor leaves $L/|z|$ of order one, so the factor $\delta_N$ is unavailable.

The new child small-ball theorem is also actual: if $2L\le c\mathfrak s_n$, it makes $\|\chi_LG_{n,q}\|$ exponentially small. The current common floor $R_0(N)\ge CN^{27/2}$ makes that condition empty. A child-rank-dependent geometry or intermediate-region argument remains necessary.

## Binary scale and Hardy limitation

For a partition $n+m=N$, mass normalization gives a nine-dimensional center with kinetic energy $-\Delta_c/2$ and cross-block scalar separation

$$
d_{n,m}=\sqrt{\frac N{nm}}\rho.
$$

The ideal transverse Gaussian has $16nm$ real coordinates. Exactly,

$$
\langle|z|^2\rangle=\frac{8nm}{d_{n,m}},\qquad
\|\partial_\rho\xi\|^2=\frac{2nm}{\rho^2}.
$$

Its relative width and radial charge correction become small above $\sqrt{nm}N^{-1/6}$, which is $N^{5/6}$ for a balanced partition. The large fast gap alone does not make its many-mode correction vanish at that radius.

A fixed total fast-coordinate gate has a different cost. If $\zeta=d_{n,m}h^2/(8nm)<1$, the exact gamma distribution gives

$$
\|\mathbf1_{|z|\le h}\xi\|^2
\le\exp\{8nm(\log\zeta+1-\zeta)\}.
$$

At balanced natural radius and fixed $h$, capture tends to zero as $\exp[-cN^2\log N+O(N^2)]$. Retaining this ideal vacuum in that gate requires radius at least $(nm)^{3/2}N^{-1/2}h^{-2}$, or $N^{5/2}$ when balanced. The present exterior construction starts far enough out; moving its fixed gate to natural radius requires a new geometric argument. This is a gate limitation, not an uncancelled Born--Huang potential or an eigenvalue estimate.

Finally, let $a_N$ be the optimal coefficient in the full physical ground-complement Hardy inequality with weight $\langle r\rangle^{-2}$. The accepted corrected $1+(N-1)$ ground-channel lift and the finite first moment of the parent zero state prove

$$
0\le a_N\le49/8.
$$

The upper bound is the sharp nine-dimensional free-center Hardy constant. Subtracting the parent zero vector costs $o(R^{-1})$ in weighted norm and leaves the lifted energy unchanged. No ambient-dimensional kinetic Hardy coefficient survives the transverse supersymmetric cancellation in this channel.

If normalized positive eigenvectors had a uniform envelope $\langle\langle r\rangle\rangle\le M_N$ and $a_N>0$, Jensen would certify $\varepsilon\ge a_N/M_N^2$. But an envelope accommodating a massive-window branch must already have $M_N\gtrsim N^{5/6}$ by the actual barrier. This particular certificate is therefore at most of order $N^{-5/3}$. That bounds the expression produced by the method; it gives no upper bound on a real eigenvalue or positive point gap.

Full derivation: [Observation scales in the massive window](../work/mass-window-observation.md).

## Actual rank-three threshold bound

Fix a positive actual SU(2) point level $\nu$, and remove the true finite parent point projection $P$ in a fixed positive buffer. For every $s>1$, the full physical operator satisfies

$$
\boxed{
\sup_{\substack{|\operatorname{Re}z-\nu|<a_s\\0<|\operatorname{Im}z|<a_s}}
\|\mathcal R^{-s}(H_3-z)^{-1}(1-P)\mathcal R^{-s}\|
\le C_s,
\qquad \mathcal R=\langle r\rangle.
}
$$

The proof first treats $1<s<5/4$. It combines the preceding actual threshold-coefficient estimate with a new physical complementary current. If $r_G$ is the convex degree-one Graf radius, use a saturated profile with

$$
F_{\sigma,R}''(t)=p_{\sigma,R}(t)
=\langle t\rangle^{-2\sigma}(1+t^2/R^2)^{-m/2}.
$$

Convexity gives $\nabla^2F_{\sigma,R}(r_G)\ge p_{\sigma,R}\nabla^2g_G$. The resulting field is bounded for each fixed $R$, and uniformly bounded in $R$ when $\sigma>1/2$. Its child term retains the actual reduced observable $A_2$ and exact identity $A_2P_\nu=0$.

The center derivative of the child weight creates a genuine current. The near support and filtered center momentum bound it by a small weighted complementary mass plus an extra inverse-radius term; the finite child point projection gives rapidly decaying leakage. The original child-cutoff current is absorbed by the weighted regular-neck kinetic form. A second complete fast-tail test improves its mass weight to $2-a$ and its physical charge and gradient weight to $1-a$.

These estimates give a uniform physical current inequality whenever

$$
\sigma>a-1,
\qquad \frac52-2a-\max(1-2\sigma,0)>0.
$$

The complete scalar compatibility graph, actual geometric and diagonal rows, mixed normal terms, matching current and physical capture defect remain in the calculation. Product-energy leakage is used as a squared error, preserving two inverse-radius powers. At $a=\sigma=s$, the threshold coefficient is absorbable and the full resolvent has a compact-core estimate.

To remove that core term, normalize a hypothetical divergent reduced resolvent sequence to weighted norm one with forcing tending to zero. Local ellipticity gives a nonzero homogeneous limit. The point coefficient gains half a weight. First use a fixed bounded field with $s-1/2<\sigma_1<1$ and $\sigma_1>1/2$; then renew the point estimate and use

$$
\max(\sigma_1-1/2,s-3/4)<\sigma_2<1/2.
$$

For each saturation radius, the null-sequence commutator tends to zero before the radius is allowed to grow. This yields $u\in L^2_{-\sigma_2}$. The ordinary homogeneous cutoff current now vanishes as $T^{2\sigma_2-1}$. A final saturated current proves $u\in L^2$, hence an actual parent eigenvector. Orthogonality to $P$ passes to the limit using the already proved point moments, giving the contradiction. No channel observation is declared to be a physical invariant subspace.

The uniform bound implies Kato smoothing. In particular, for a fixed filter $\varphi$ in this positive window and a child-ball cutoff $\chi_L$,

$$
\int_{\mathbb R}
\|\chi_Le^{-itH_3}(1-P)\varphi(H_3)f\|^2dt
\le C_{\eta,\varphi}L^{2+\eta}\|f\|^2,
\qquad 0<\eta<1/2.
$$

A finite partition combines this with the nonthreshold theorem on any fixed compact positive interval. The exact local cost $L^2$ is not established, since the critical weight one remains open. No zero-energy or rank-uniform constant follows.

Norm boundary continuity also remains open. The proof classifies normalized sequences whose forcing vanishes. A difference of two inhomogeneous boundary clusters has not been shown to belong to that class; an outgoing condition preserved under the limit would supply the missing uniqueness step. The uniform bound alone is sufficient for the smoothing conclusion above.

Full derivation: [Rank-three threshold current](../work/rank-three-threshold-current.md).

## Source and next direction

The authorized forum was checked once after the preceding publication. No newer partner report was present at that check. The previously recorded fixed-rank point-gap communication supplies no rank-uniform premise here; no linked partner derivation or partner-local research file was opened.

The direct radial route now needs information beyond scalar weighted virial and radial response identities. The channel route needs a velocity-scaled threshold estimate with useful rank constants, control of the complete critical correction, and geometry that treats the natural-radius region without dropping the child core or fixed-gate error. These are separate mathematical requirements. None is supplied by merely knowing a qualitative fixed-rank point gap.

## Verification

Ten changed or new Markdown files passed publication checks: 57 new or changed relative-link occurrences with 26 distinct targets and 11 heading anchors; 172 display pairs; six changed status-table rows; equation-tag uniqueness, code-fence closure, control characters, final newlines and whitespace. These checks cover the new changes. No separate independent proof audit or numerical spectral test was added.
