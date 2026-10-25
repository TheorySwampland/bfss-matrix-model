# Batch 103

Date: 2026-10-25. The unit [entry](../ENTRY.md) was reread in full, and the preceding batch was classified as substantive progress. The original question remains whether the positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion is unresolved.** This batch supplies neither a new-rank positive eigenvalue nor a high-energy point exclusion.

The actual fifth-order residual now has an exact nonlinear frozen evolution theorem, a compact frozen spectral family, and a precise ground-to-valley response coefficient. A finite positive child window has a varying-outer-coordinate unitary average with its complete leakage retained. The physical SU(3) valley has an exact transmission equation, and shrinking SU(2) spectral bands control specified intermediate collision sources, including a genuine two-child SU(4) source. Each conclusion below states its remaining physical scope.

## Exact frozen evolution

The [frozen ground evolution](../work/binary-frozen-ground-evolution.md) concerns the complete self-adjoint form family

$$
H_\lambda=H_2+\lambda\mathcal M,
\qquad
\mathcal M=\frac14\bigl(|\nabla U|^2+V_F(\nabla U)\bigr),
\qquad \lambda>0.
$$

Its form domain is $D(H_2^{1/2})\cap D(|\nabla U|)$. The ground space $G$ lies in its operator domain because $\mathcal MG\in L^2$. Write

$$
S=(1-G)\mathcal MG,\qquad b=\|H_2^{-1/2}S\|<\infty,
\qquad A_0=G\mathcal MG.
$$

After adding $c=35/3$, let $A=A_0+cG$, $a=\|A\|$, and use scaled time $\tau=\lambda|t|$. A positive form-energy identity and the finite susceptibility give, for every unit ground input, the complete-complement bounds

$$
\|H_2^{1/2}(1-G)e^{-itH_\lambda}G\|
\le 2b\lambda(1+a\tau),
\qquad
\|(1-G)e^{-itH_\lambda}G\|
\le2b\sqrt{\lambda D(\tau)},
\quad D(\tau)=\tau+a\tau^2/2.
$$

The ground component differs from $e^{-i\lambda A_0t}G$ by at most $2b^2\lambda D(\tau)$. Thus the full evolution has error $O_T(\sqrt\lambda)$ for $|t|\le T/\lambda$, and its error tends to zero whenever $t=o(\lambda^{-3/2})$. This controls repeated transitions and the entire complementary diagonal perturbation. It is stronger in that respect than the earlier first-insertion statement, whose longer time exponent did not control the full evolution. With $\lambda=m^{-5}$, the new sufficient power range is $|t|\le m^k$, $k<15/2$.

The [response multiplier domain](../work/binary-response-force-domain.md) gives a separate actual-domain result. For $X_\kappa=(H_2+\kappa)^{-1}S$, weighted IMS and the polynomial elliptic identity yield

$$
\|\rho^{-3/2-\delta}\mathcal M X_\kappa\|
\le C_\delta\kappa^{-1}.
$$

A proper spatial cutoff and exact ground subtraction produce $Y_{\kappa,K}\in D(H_2)\cap D(\mathcal M)$ with

$$
\|\mathcal M Y_{\kappa,K}\|
\le C_\delta\kappa^{-1}K^{3/2+\delta},
$$

$$
\|H_2Y_{\kappa,K}-S\|
\le C\left[
\kappa^{(1+\nu)/2}+K^{-3/2+\delta}
+\kappa^{-1}K^{-2+\delta}\right],
\qquad 0<\nu<1/2.
$$

Taking $K=\kappa^{-1}$ preserves the strict regularized response rate. The compatible example $K=m^{7/8}$, $\kappa=m^{-7/8}$ stays in the proved physical cone. The seemingly natural choice $\kappa=m^{-5}$ would instead require $K=m^5$ by this construction and is not licensed there. The uncut multiplier domain and a full nonlinear removal in the parent Hamiltonian remain open.

## Frozen spectral interpretation

The new [frozen force spectrum](../work/binary-frozen-force-spectrum.md) proves compact resolvent for $H_2+\lambda\mathcal M$ at each fixed $\lambda>0$ on the complete physical child space. The exact force identity

$$
\frac14|\nabla U|^2=|B|^2U+3\det\left(\sum_i B_iB_i^{\mathsf T}\right)
$$

and a sixteen-normal-coordinate oscillator estimate imply

$$
H_2+\lambda\mathcal M
\ge \frac29\sqrt\lambda\,|B|^2
-192\lambda^{-1/2}-C-\frac{16}{9}\sqrt\lambda-\frac{64}{3}\lambda.
$$

The spatial tail bound and local Rellich compactness prove the assertion without replacing the physical child by a commuting model. Put $d=\operatorname{rank}G$ and let $\mu_j$ be the eigenvalues of $A_0$. Compactness of the scaled form balls gives a norm resolvent limit onto $G$, and hence

$$
\frac{e_j(\lambda)}\lambda\longrightarrow\mu_j\quad(1\le j\le d),
\qquad
\frac{e_{d+1}(\lambda)}\lambda\longrightarrow+\infty.
$$

The low finite-rank projection converges in norm to $G$. Since the established ground matrix obeys $A_0\ge\delta_0G$, $\delta_0=659/8-19\sqrt{13}>0$, the frozen bottom is at least $\delta_0\lambda/2$ for sufficiently small $\lambda$ when $d>0$. If $d=0$, the bottom divided by $\lambda$ diverges instead.

Conservation of the same scaled form gives uniform, all-time frozen bounds on $|B|\psi$, $\nabla U\,\psi$, $\nabla\psi$ and $\sqrt U\,\psi$ for ground initial data. The low projection $\Pi_\lambda$ also gives

$$
\sup_t\|(1-G)e^{-itH_\lambda}G\|
\le2\|\Pi_\lambda-G\|\longrightarrow0.
$$

Interpolation and the ordinary form identity extend this qualitative all-time leakage convergence to every strict spatial weight below one and to the ordinary first kinetic/potential graph. It has no stated rate. The explicit comparison with the phase $e^{-i\lambda A_0t}G$ retains the preceding sufficient time range; an $o(\lambda)$ eigenvalue error cannot be ignored at arbitrary times. Higher weighted derivative control for the actual parent reconstruction is still missing.

Actual scalar-section trial states also give

$$
e_{d+1}(\lambda)\le C\lambda^{2/5}.
$$

They balance child kinetic energy $L^{-2}$ against $\lambda L^3$, so $L=\lambda^{-1/5}$. At $\lambda=m^{-5}$ this is child radius $m$ and energy $m^{-2}$. That radius is outside the proved $m^{7/8}$ ground preparation, and that energy is the outer kinetic scale of a width-$m$ packet. Frozen discreteness therefore supplies no physical higher-rank eigenvalue or gap that dominates outer motion.

## Ground tail and zero response

The [ground force valley response](../work/su2-ground-force-valley-response.md) computes the actual scalar fast-section compression, with its density and fermion contribution:

$$
J^*\mathcal MJ
=\bigl(4\sqrt2\,r^3+32+35\sqrt2\,r^{-3}\bigr)I+O(r^{-\infty}).
$$

The scalar force contributes the constant $64$ and the Yukawa part contributes $-32$. The complete output $\mathcal MJ$ is retained; the compression is not an operator replacement on arbitrary child fields.

The actual ground equation has a well-defined singlet tail amplitude $\mathsf A\psi$:

$$
J^*\psi=\mathsf A\psi\,r^{-9}\Xi
+o(r^{-19/2+\epsilon}),
$$

where $\Xi$ is the unique normalized degree-two singlet angular vector. A radial Green identity on the actual weak source proves existence of this coefficient. If $\mathsf A\psi=0$, the same moment-zero identity bootstraps every polynomial ground moment. Nonvanishing of $\mathsf A$ has not been proved; rapid decay alone is not identified with a zero vector.

For $S\psi=(1-G)\mathcal M\psi$, the existing weighted reduced resolvent has a zero limit $u_0$. Its actual slow component obeys

$$
J^*u_0=\frac{4\sqrt2}{15}\mathsf A\psi\,\kappa(r)r^{-4}\Xi+v_1,
\qquad v_1\in Z_q\quad(q<0),
$$

with the complete fast response in $L^2$. The coefficient uses $K(r^{-4}\Xi)=15r^{-6}\Xi$. Consequently

$$
\boxed{u_0\in L^2\quad\Longleftrightarrow\quad\mathsf A\psi=0.}
$$

If the amplitude is nonzero, the squared norm inside a proper radius $L$ is $(32/225)\|\mathsf A\psi\|^2L+o(L)$. If it vanishes, the reduced resolvents converge strongly in $L^2$; otherwise their $L^2$ norms diverge. No power law in the imaginary height is asserted. This locates the precise obstruction to an unregularized Hilbert-space ground response without assuming that obstruction is nonzero.

## Positive window with outer motion

The [positive window outer average](../work/binary-positive-window-outer-average.md) turns the previous finite-time child average into a genuine varying-coordinate unitary. For a finite complete positive point window $P$ above $24^{4/3}$, define

$$
B_\tau=\frac1\tau\int_0^\tau(\tau-s)e^{isH_2}P\mathcal MP e^{-isH_2}\,ds,
\qquad
i[H_2,B_\tau]=A_\tau-P\mathcal MP.
$$

Here $A_\tau\ge\beta_\tau P>0$ after the established explicit averaging time, and $\|B_\tau\|\le\tau\|P\mathcal MP\|/2$, without an inverse level spacing. Let $a_R(C)$ be the actual $m(C)^{-5}$ coefficient on the source annulus, with a nonnegative smooth extension. Conjugating by $e^{ia_RB_\tau}$ gives the exact center kinetic square

$$
\frac12\bigl(p_C+B_\tau\nabla a_R\bigr)^2.
$$

Both derivatives of $a_R$ and the connection square remain. The child remainder is bounded by $C_W\tau a_R^2$. With $Q=1-P$, the averaged multiplier has the full form bound

$$
\mathcal M+A_\tau-P\mathcal MP
\ge\frac{\beta_\tau}{2}P
-\left(\frac{32}{3}+\frac{2\|Q\mathcal MP\|^2}{\beta_\tau}\right)Q.
$$

The existing positive-Gram graph and the window's actual Schwartz range then give a normalized physical annular source identity. It keeps the entire $a_RQ\mathcal MP$ output and has error $O(R^{-6})+O(\tau R^{-10})$. For bounded-carrier profiles and $\tau=o(R)$, the positive transported-energy shift of order $R^{-5}$ exceeds the center-current error of order $\tau R^{-6}$. This is a one-time comparison. Neither preservation of the window nor a small leakage condition under coupled dynamics follows.

## Actual valley transmission

The [joined valley transmission](../work/su3-joined-valley-transmission.md) specifies an interface inside the genuine binary/regular overlap of the single physical Dirichlet valley. The core and both exterior pieces retain the original Hamiltonian and complete child. Their shared trace space is the quotient of the original valley form domain by its zero-interface-trace subspace.

Let $P_0$ be the energy-normalized Poisson lift at $-p$, and $R_D(z)$ the direct sum of the three actual temporary-wall inverses. The exact transmission operator and reconstruction are

$$
P(z)=[I+(z+p)R_D(z)]P_0,
\qquad \Lambda_p(z)=I-(z+p)P_0^*P(z),
$$

$$
R_{\rm v}(z)F
=R_D(z)F+P(z)\Lambda_p(z)^{-1}P(\bar z)^*F.
$$

The boundary forcing contains no derivative of the unknown field. The two opposite conormal currents cancel before taking norms. The boundary optical identity retains the exact positive response, but the unconditional inverse bound still has the full $1/\zeta$ loss.

The companion [coherent shape connection](../work/su3-coherent-shape-connection.md) shows the same cancellation in the actual redundant chart row. It retains the IMS multiplier and the first-order connection. An incompatible row pair has a residual $T_\theta v$, where $v$ is its exact mismatch, with weak source bound $\|T_\theta v\|_{\mathcal Y_L^*}\le2^{78}L^{-1}\|v\|$. The additional coordinate-identification estimate is local in the stated low-$q$ test space and introduces no sharp boundary cut.

At the unchanged active height $\zeta=2^{-19500}\sqrt M\,p^{-5}$, the remaining sufficient observation bound is now explicitly

$$
\zeta\left\|R_D(z)\mathcal F_z
+P(z)\Lambda_p(z)^{-1}P(\bar z)^*\mathcal F_z\right\|
\le2^{-7337}p^{-2},
$$

where $\mathcal F_z$ includes the complete previously controlled cutoff source and the original compact observation input. **This bound is unproved.** The temporary-wall and boundary terms must remain coherent, including near an artificial wall pole. Existence of the transmission inverse or smallness of the cutoff source does not establish it.

## Shrinking collision band

The [shrinking child band gain](../work/su4-shrinking-child-band-gain.md) integrates the actual threshold spectral density across its width. With $b=2-\delta$, $0<\delta<1/2$, it gives

$$
\|\chi_L\chi(H_2/\varepsilon)(1-G)\|
\le C\min\{1,(L\sqrt\varepsilon)^b\},
$$

including physical charge endpoints. For the actual extracted critical field and moving band $\varepsilon(m)=\varepsilon_0m^{-2\nu}$, the observed component at $r\le Cm^\theta$ has regular outer weight $-t$ if $b(\nu-\theta)\ge1-t$. The example $\theta=9/10$, $\nu=11/10$, $t=4/5$, $b=7/4$ reaches previously uncovered intermediate output scales, with its precise spectral complement retained.

For a literal intermediate current at $r\asymp m^\alpha$, its supported charge-dual coefficients cost $m^{1-\alpha}$. Applying the cap in the source slot gives positive source weight up to

$$
\sigma_*=b(\nu-\alpha)+\alpha-1.
$$

If $\sigma_*>1/2$, the actual $H_2+T_{18}$ response has full regular product form, with no child observation cutoff. The child spectral resolution leaves a uniformly positive free outer energy. This applies to the capped component of the exact source; it does not commute a spatial cutoff through a child inverse.

The genuine two-child extension uses the complete $K_{22}=H_2^{(1)}+H_2^{(2)}+T_9$ and the full current $[K_{22},\theta_1\theta_2]a_{22}$. Its loss is $\ell=1-\min_i\alpha_i$, while the two spectral gains add:

$$
\sigma_{22,*}=\sum_{i=1}^2 b_i(\nu_i-\alpha_i)-\ell.
$$

When this exceeds $1/2$ and the sum of the two low-band ceilings is below the fixed positive outer energy, the doubly continuous capped source has a full selected $22$ form response. For $b_i=7/4$, $(\alpha_1,\alpha_2)=(3/5,7/10)$ and $(\nu_1,\nu_2)=(9/10,1)$, it equals $13/20$. All eight other entries of $(G_1+Q_1+C_1)(G_2+Q_2+C_2)$ remain explicit, and both opposite current companions are retained.

The [moving cap source](../work/su4-moving-child-cap-source.md) separately proves the exact cap commutator and selected source reconstruction. It retains both terms of $[T_Y,P_\nu]$, their transition-band support, the entire original source, and the distinction between a dyadic source cap and a dyadic field cap. The broad moving complementary band, the mixed/ground $22$ entries and the full $31$ row remain. No SU(3) threshold trace has been imported into that row.

## Remaining problem

The frozen model now has both nonlinear dynamics and a precise spectral interpretation. The next physical task is to propagate the required weighted reconstruction domain while the outer coordinate moves, or to obtain another genuine coupled spectral consequence. The ground amplitude map must be tested for injectivity or nonvanishing without assuming it. Positive-window leakage remains to be propagated. The coherent valley response still needs its observation estimate, and the shrinking-band collision estimates leave their stated complements in the full equations.

Nine new research notes and the report/status updates form this analytic batch. It contains no new numerical calculation. Scoped source checks cover the new derivations and changed summaries; unchanged calculations and certificates were not rerun. All delegated work finished. No independent review or partner/forum consultation was commissioned, and no other unit's research was used or staged. The deductions await independent review. The original assertion remains unresolved and the exploration goal remains active.
