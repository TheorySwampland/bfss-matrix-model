# Propagation of the stopped positive band

## Result and scope

The remaining actual stopped band admits a threshold-uniform propagation criterion with two distinct source weights. The inverse-square threshold loss applies only to the averaged zeroth-order numerator. The divergence source needs one fewer radius power. Both numerators are formed from the original complete correction, and all continuous child spectrum remains present.

Let $\eta=\mathfrak F\Psi$ be the original analyzed coefficient, and retain

$$
(T_\alpha+B_\alpha)\eta=q\eta\Gamma_\alpha+s_\alpha,
\qquad T_\alpha=S_\alpha+D_\alpha,
\qquad H_s=S_\alpha^2,
\qquad H_f=D_\alpha^2=-\kappa\Delta_z,
\qquad g_\alpha=s_\alpha-B_\alpha\eta.
\tag{1}
$$

The canonical normalization is $\kappa=1/2$. Work first on any unchanged terminal product with a nonzero free-center space $\mathbb R^d$, $d\ge9$. The stopped Hamiltonian is the sum of every stopped factor on that product. Write

$$
P=\mathbf1_{(a,b)}(H_s),\qquad 0<a<b<\infty,
\qquad u=P\eta,\qquad f_\alpha=Pg_\alpha,
\qquad \zeta=(R^2+|z|^2)^{1/2},\quad R\ge1.
\tag{2}
$$

No spatial support is assigned to $u$ after projection. All scalar center weights commute with $P$ and the stopped operators.

Write $D_\alpha=-i\sum_{j=1}^dc_{\alpha j}\partial_{z_j}$ with constant self-adjoint free Clifford coefficients, and define

$$
\boxed{
F=\frac1{16}\sum_\alpha(S_\alpha+q\Gamma_\alpha^R)f_\alpha,
\qquad
G_j=\frac1{16}\sum_\alpha c_{\alpha j}f_\alpha.
}
\tag{3}
$$

The stopped operators in (3) act only on their bounded spectral band; $\|S_\alpha P\|\le\sqrt b$. Thus $F$ is defined on Hilbert sources without a stopped derivative of $g$. The new propagation conclusion is

$$
\boxed{
\|\zeta^{1/2}P\eta\|
\le C_{d,\kappa,R}\left[
\|P\eta\|+\|\zeta^{5/2}F\|
+\left(\sum_j\|\zeta^{3/2}G_j\|^2\right)^{1/2}
\right].
}
\tag{4}
$$

It holds when the displayed source norms are finite, with no exclusion of $H_s=q^2$, no child spectral-density assumption, and no point/continuous decomposition. The constant has no inverse distance from $q^2$ to the band or to a child threshold. A direct sum over the original terminal labels has the same conclusion with the maximum of the finitely many dimensional constants, rather than a label count. Labels with no free center contribute only a finite fixed-radius moment by the actual stopping support.

The complete source $s$ already has its accepted $\Omega^{5/2}$ norm. Therefore it supplies both norms in (4). The unresolved contribution in (4) is the original correction in the explicit combinations

$$
F_B=\frac1{16}\sum_\alpha(S_\alpha+q\Gamma_\alpha^R)P B_\alpha\eta,
\qquad
G_{B,j}=\frac1{16}\sum_\alpha c_{\alpha j}P B_\alpha\eta.
\tag{5}
$$

This is a more selective target than requiring $\zeta^{5/2}PB_\alpha\eta$ for every charge. It is not an assertion that either norm in (5) is already finite.

This is a forty-fifth-batch forward derivation, pending independent review. The entry was reread in full. The [forty-fourth-batch spectral reduction](stopped-weighted-energy.md), including its final actual combination (34), is accepted unchanged. The proof below uses the already established scalar division family from [Uniform division through an internal threshold](threshold-uniform-charge.md), equation (3), at its stated scope. No old proof is re-audited and no generic comparison counterexample is introduced.

## Exact divergence equation

The sharp projection $P$ commutes strongly with $T_\alpha$, $S_\alpha$, $D_\alpha$ and the right Clifford action. Consequently the exact projected charge equation is

$$
T_\alpha u=q u\Gamma_\alpha+f_\alpha.
\tag{6}
$$

Apply $T_\alpha$ distributionally and use the same equation after right multiplication by $\Gamma_\alpha$. Since $\Gamma_\alpha^2=1$ and right multiplication commutes with every left operator, this gives

$$
(H_s+H_f-q^2)u
=(T_\alpha+q\Gamma_\alpha^R)f_\alpha.
\tag{7}
$$

Averaging in $\alpha$ proves

$$
\boxed{
(H_s-\kappa\Delta_z-q^2)u
=F-i\sum_{j=1}^d\partial_{z_j}G_j.
}
\tag{8}
$$

Equation (8) is a distributional or charge-form-dual identity. It does not assert a Hilbert derivative of the source. The only stopped action is the bounded operator $S_\alpha P$ in (3).

## Uniform division of the two numerators

Take the direct integral of $H_s$ and Fourier transform only in $z$. On the stopped spectral fiber $H_s=\lambda$, equation (8) is

$$
(\kappa|\xi|^2+\lambda-q^2)\widehat u_\lambda
=\widehat F_\lambda+\sum_j\xi_j\widehat G_{j,\lambda}.
\tag{9}
$$

The accepted scalar regularized quotient $\mathcal Q_\delta$, with $\delta=\lambda-q^2$, satisfies uniformly for every real $\delta$

$$
\begin{aligned}
\|\mathcal Q_\delta v\|_{\dot H^{1/2}_\xi}
&\le C_{d,\kappa}\|v\|_{\dot H^{5/2}_\xi},\\
\|\mathcal Q_\delta(\xi_jv)\|_{\dot H^{1/2}_\xi}
&\le C_{d,\kappa}\|v\|_{\dot H^{3/2}_\xi}.
\end{aligned}
\tag{10}
$$

The second inequality is the scalar-component version of its linear Clifford numerator estimate: the same regularization is used, the off-shell multiplier has order minus one, and its annular numerator is a fixed smooth linear function times $v$. The endpoint Hardy and normal-division proof in the cited theorem is unchanged for a single coordinate $\xi_j$. In particular no separate shell trace cancellation of the two numerators is imposed.

For completeness, the solution identification needed in this application follows from the existence of the given $L^2$ vector. If $\delta<0$, the numerator in (9), localized to the nonzero sphere, has an $H^1$ normal trace under the displayed source regularity. Its quotient is $L^2$, so that total trace vanishes. The single linear regularized division therefore equals the actual quotient of the sum. If $\delta\ge0$, the denominator's zero set is empty or a single point, and identification holds almost everywhere. No nonzero Hilbert solution is supported on any of these zero sets in the free momentum variable.

Apply (10) to the sum in (9), use Cauchy–Schwarz in the finite index $j$, and integrate in $\lambda$. Position weights commute with the internal direct integral. Fourier homogeneous Sobolev norms are the corresponding position-weight norms, so

$$
\||z|^{1/2}u\|
\le C_{d,\kappa}\left[
\||z|^{5/2}F\|
+\left(\sum_j\||z|^{3/2}G_j\|^2\right)^{1/2}
\right].
\tag{11}
$$

Finally $\zeta\le R+|z|$ and $|z|\le\zeta$ turn (11) into (4), with the finite inner-radius term $R^{1/2}\|u\|$. This proves the criterion through the complete stopped spectral band, including every threshold and spectral type.

## Actual source accounting

The intrinsic contribution is controlled directly because $P$ commutes with $\zeta$ and $\zeta\le\Omega$:

$$
\|\zeta^{5/2}F_s\|
\le(\sqrt b+q)\|\Omega^{5/2}s\|_{\rm rms},
\qquad
\left(\sum_j\|\zeta^{3/2}G_{s,j}\|^2\right)^{1/2}
\le C_dR^{-1}\|\Omega^{5/2}s\|_{\rm rms}.
\tag{12}
$$

The original five-halves compatibility rows obey the same estimate. For the actual compressed local diagonal $W_\alpha\eta$, the accepted $\Omega^{7/4}$ bound gives the weaker of the two required norms:

$$
\left(\sum_j\|\zeta^{3/2}G_{W,j}\|^2\right)^{1/2}
\le C_dR^{-1/4}\|\Omega^{7/4}W\eta\|_{\rm rms}.
\tag{13}
$$

It does not by itself give $\|\zeta^{5/2}F_W\|$. The two different source roles in (12)–(13) must therefore remain separate. Likewise the proved critical bound $\|\Omega B_\alpha\eta\|<\infty$ does not establish either stronger correction norm in (5).

Combining (4) with the actual spectral-band reduction in [Stopped weighted energy](stopped-weighted-energy.md), equation (34), controls its band term if (5) has the specified norms. For the simultaneous [spectator-absorption theorem](stopped-spectator-absorption.md), with the explicit admissible radial profile or any fixed profile satisfying its numerical functional bound, equation (28) leaves that band moment as the sole sufficient input. The source norms in (5) would therefore give the first total-radius moment for that instantiated forest. For a separately fixed profile without a certified absorption margin, the earlier independent spectator budget remains; the source criterion itself does not supply that margin.

## Actual scalar connection at a threshold

There is a concrete cancellation for the original scalar geometric row on a fixed canonical product. It uses the vanishing first stopped-coordinate jet of the actual spectral-cut weights. It is stronger than a bound on the diagonal threshold compression: the input below is the full actual coefficient, including its component outside the selected threshold.

Let $a(y,z)$ be the real Hilbert-space-valued scalar column of the actual spectral-cut construction restricted to a fixed block embedding. Its label space may include the original continuous cut parameter. On the exterior with a fixed smooth inner completion, the accepted [spectral-cut frame](spectral-cut-frame.md), equations (21)–(23), gives

$$
\|a\|\le1,\qquad
\|D^ja\|\le C_j\zeta^{-j}\quad(j=1,2,3),
\qquad D_ya(0,z)=0.
\tag{14}
$$

The last identity holds because each stopped variation is traceless in its block. The scalar cut count and determinant, normalization and axis weights all have zero first derivative in those directions at a block-scalar configuration. A scalar factor from a smooth radius cutoff also has zero stopped first jet there. The fixed inner completion only changes finite constants.

Let $T_\alpha$ act diagonally in this scalar label space. Define the actual same-product scalar connection

$$
\begin{aligned}
\beta&=da\,a^*-a\,da^*,\\
C_\alpha&=-i c_\alpha(\beta)
=[T_\alpha,a]a^*+a[T_\alpha,a]^*,\\
a_\infty(z)&=a(0,z),\qquad
\beta_\infty=d_za_\infty\,a_\infty^*
-a_\infty d_za_\infty^*,\qquad
C_{\alpha,\infty}=-i c_{\alpha,f}(\beta_\infty).
\end{aligned}
\tag{15}
$$

This section concerns precisely (15), before a comparison with the contractive fast-extracted forest correction. It does not equate (15) with the full $B_\alpha$ between different terminal products.

Take an actual child threshold projection $E$ with

$$
H_sE=q^2E,\qquad [E,S_\alpha]=0,\qquad
A_{3/2}=\|\langle y\rangle^{3/2}E\|<\infty.
\tag{16}
$$

The projection acts identically on scalar labels and free centers. The assumption is a genuine child point-moment hypothesis. It may be used for a fixed invariant point sector with this known moment; it is not asserted for the whole positive stopped band or for every possible threshold space. All sixteen charges must preserve the selected sector if their average is used below.

For each charge put

$$
\Pi_{\alpha,+}=\frac12\left(E+q^{-1}S_\alpha\Gamma_\alpha^R E\right).
\tag{17}
$$

This is an orthogonal projection, and $S_\alpha\Pi_{\alpha,+}=q\Gamma_\alpha^R\Pi_{\alpha,+}$. It selects alignment with the right charge on the threshold sector. Free Clifford coefficients interchange the two alignment signs.

The new actual-input identity is

$$
\boxed{
\Pi_{\alpha,+}(C_\alpha-C_{\alpha,\infty})\eta
=-i\sum_j\partial_{z_j}J_{\alpha j}+R_\alpha,
}
\tag{18}
$$

where the coefficient on the right has the uniform weighted bounds

$$
\boxed{
\left(\sum_j\|\zeta^{3/2}J_{\alpha j}\|^2\right)^{1/2}
\le C A_{3/2}\|\eta\|,
\qquad
\|\zeta^{5/2}R_\alpha\|
\le C A_{3/2}\bigl(\|\eta\|+\|\zeta g_\alpha\|\bigr).
}
\tag{19}
$$

The same remainder also satisfies the non-aligned row estimate

$$
\boxed{
\|\zeta^{3/2}E(C_\alpha-C_{\alpha,\infty})\eta\|
\le C A_{3/2}(R^{-1/2}+R^{-1})\|\eta\|.
}
\tag{20}
$$

Constants depend on the fixed scalar derivative budgets and dimensions but not the number of scalar labels. Equations (18)–(20) use the full forced equation with $g=s-B\eta$. In particular no component $(1-E)\eta$ is discarded.

## Homotopy of the stopped scalar row

Regard $\beta_y$ as an operator-valued one-form in $y$, with $z$ a parameter. Set

$$
\Phi(y,z)=\int_0^1\sum_i y_i\beta_{y_i}(ty,z)\,dt,
\qquad
\mathcal R_i(y,z)=\int_0^1 t\sum_j y_j
\bigl(\partial_{y_j}\beta_{y_i}-\partial_{y_i}\beta_{y_j}\bigr)(ty,z)\,dt.
\tag{21}
$$

Direct differentiation under the integral gives the exact radial homotopy identity

$$
\beta_y=d_y\Phi+\mathcal R.
\tag{22}
$$

Indeed differentiating $\Phi$ in $y_i$ and integrating the derivative of $t\beta_{y_i}(ty,z)$ leaves precisely the antisymmetric derivative displayed in (21). No gauge or flatness of the matrix-valued connection is assumed.

The derivative budgets in (14) imply

$$
\begin{aligned}
\|d_ya\|&\le C\min\{|y|\zeta^{-2},\zeta^{-1}\},\\
\|\beta_y\|&\le C\min\{|y|\zeta^{-2},\zeta^{-1}\},\\
\|d_y\beta_y\|_{\rm antisym}
&\le C\min\{|y|^2\zeta^{-4},\zeta^{-2}\}.
\end{aligned}
\tag{23}
$$

For the last line differentiate $\beta_i=(\partial_i a)a^*-a(\partial_i a)^*$. The second derivatives cancel in $\partial_j\beta_i-\partial_i\beta_j$, leaving twice the antisymmetric outer product of $\partial_i a$ and $\partial_j a$. Its operator norm is bounded by a constant times $\|d_ya\|^2$. This argument applies directly in the original label Hilbert space; it does not sum entrywise norms over labels.

Similarly $D_y\beta_z(0,z)=0$, obtained by differentiating $D_ya(0,z)=0$ in $z$. The third derivative budget in (14) gives $\|D_y^2\beta_z\|\le C\zeta^{-3}$. Using (21)–(23) and Taylor's theorem therefore yields

$$
\begin{aligned}
\|\Phi\|&\le C\min\{|y|^2\zeta^{-2},|y|\zeta^{-1}\},\\
\|D_z\Phi\|&\le C\min\{|y|^2\zeta^{-3},|y|\zeta^{-2}\},\\
\|\mathcal R\|&\le C\min\{|y|^3\zeta^{-4},|y|\zeta^{-2}\},\\
\|\beta_z-\beta_\infty\|&\le C\min\{|y|^2\zeta^{-3},\zeta^{-1}\}.
\end{aligned}
\tag{24}
$$

The first two inequalities use respectively $\beta_y$ and $D_z\beta_y$, whose zero stopped jet and derivative budgets give the corresponding two alternatives. The last inequality also uses the global $O(\zeta^{-1})$ bound on both terms. Taking the intermediate power in each minimum proves

$$
\boxed{
\|\Phi\|\le C|y|^{3/2}\zeta^{-3/2},
\qquad
\|D_z\Phi\|+\|\mathcal R\|+\|\beta_z-\beta_\infty\|
\le C|y|^{3/2}\zeta^{-5/2}.
}
\tag{25}
$$

These are global bounds in $y$ at each fixed $z$; no support preservation under $E$ is used.

## Forced cancellation in the aligned row

The stopped multiplication part of $S_\alpha$ commutes with $\Phi$, since $\Phi$ is a scalar label matrix. Its differential symbol therefore gives

$$
[S_\alpha,\Phi]=-ic_{\alpha,s}(d_y\Phi).
\tag{26}
$$

Use the complete canonical equation $S_\alpha\eta=q\eta\Gamma_\alpha+g_\alpha-D_\alpha\eta$ and the alignment identity from (17). Their $q$ terms cancel exactly:

$$
\begin{aligned}
\Pi_{\alpha,+}[S_\alpha,\Phi]\eta
&=\Pi_{\alpha,+}\Phi D_\alpha\eta
-\Pi_{\alpha,+}\Phi g_\alpha\\
&=-i\sum_j\partial_{z_j}
\bigl(\Pi_{\alpha,+}\Phi c_{\alpha j}\eta\bigr)
+i\sum_j\Pi_{\alpha,+}(\partial_{z_j}\Phi)c_{\alpha j}\eta
-\Pi_{\alpha,+}\Phi g_\alpha.
\end{aligned}
\tag{27}
$$

Define

$$
\begin{aligned}
J_{\alpha j}&=\Pi_{\alpha,+}\Phi c_{\alpha j}\eta,\\
R_\alpha&=
 i\sum_j\Pi_{\alpha,+}(\partial_{z_j}\Phi)c_{\alpha j}\eta
-\Pi_{\alpha,+}\Phi g_\alpha
-i\Pi_{\alpha,+}c_{\alpha,s}(\mathcal R)\eta
-i\Pi_{\alpha,+}c_{\alpha,f}(\beta_z-\beta_\infty)\eta.
\end{aligned}
\tag{28}
$$

Equations (15), (22), (26) and (27) prove (18).

Here is the row estimate used in (19). If a scalar label multiplier $m(y,z)$ has $\|m(y,z)\|\le C|y|^{3/2}\zeta^{-p}$, then adjointness and (16) give

$$
\|E m(\cdot,z)\|\le C A_{3/2}\zeta^{-p}.
\tag{29}
$$

The same estimate holds with $\Pi_{\alpha,+}$ and with a fixed free or stopped Clifford symbol next to $m$; the Clifford coefficient commutes with $|y|$, and its norm is fixed. Formula (25) bounds every term in (28). In the source term, $\zeta^{5/2}\Pi_{\alpha,+}\Phi g_\alpha$ is bounded by $CA_{3/2}\zeta g_\alpha$, using the extra full source power that is actually available. This proves (19).

For (20), the stopped one-form itself obeys $\|\beta_y\|\le C|y|\zeta^{-2}$ by (23), while the free difference has the last bound in (25). Since $\||y|E\|\le A_{3/2}$, the same adjoint row argument gives

$$
\|E(C_\alpha-C_{\alpha,\infty})(\cdot,z)\|
\le CA_{3/2}(\zeta^{-2}+\zeta^{-5/2}).
\tag{30}
$$

Multiplying by $\zeta^{3/2}$ proves (20).

All identities above have a distributional interpretation with only the original charge graph of $\eta$. One may first cut off $\Phi$ smoothly in $|y|\le K$, use the ordinary bounded multiplier product rule on the charge core, and then pass to the limit in the projected rows. The bound $\|\Phi\|\le C|y|\zeta^{-1}$ and the moment in (16) make $\Phi^*\Pi_{\alpha,+}$ an admissible Hilbert test row. Its stopped commutator is bounded on that range by (23)–(24) and the same moment. The cutoff commutator has coefficient $O(K^{-1})\Phi$ on $|y|\asymp K$, hence its projected norm tends to zero by the finite child moment. The weak free divergence in (27) is kept as a divergence throughout. Neither $D_\alpha g_\alpha$ nor an unweighted ordinary stopped gradient is introduced.

## Match to the threshold numerator

On the threshold range,

$$
(S_\alpha+q\Gamma_\alpha^R)E
=2q\Gamma_\alpha^R\Pi_{\alpha,+}.
\tag{31}
$$

Consequently the averaged zeroth-order numerator from the scalar remainder has the exact representation

$$
\begin{aligned}
F_{C-C_\infty}
&=\frac1{16}\sum_\alpha(S_\alpha+q\Gamma_\alpha^R)
 E(C_\alpha-C_{\alpha,\infty})\eta\\
&=-i\sum_j\partial_{z_j}\mathcal J_j+\mathcal R,\\
\mathcal J_j&=\frac{2q}{16}\sum_\alpha\Gamma_\alpha^R J_{\alpha j},
\qquad
\mathcal R=\frac{2q}{16}\sum_\alpha\Gamma_\alpha^R R_\alpha.
\end{aligned}
\tag{32}
$$

Equations (19)–(20) show that $\mathcal J$ has the $\zeta^{3/2}$ weight, $\mathcal R$ has the $\zeta^{5/2}$ weight, and the ordinary divergence numerator $G_{C-C_\infty}$ also has its $\zeta^{3/2}$ weight. Thus (32) can be inserted directly into (8): its divergence is combined with the existing $G$ before uniform division. The complete same-product scalar remainder satisfies the two-source propagation criterion at a true threshold, even when its raw resonant source was not known to have a five-halves norm.

This is an actual geometric cancellation using the zero child jet and the actual forced equation. Its input is not restricted to the threshold, and it includes scalar coupling from every other child spectral sector. The one-power norm of $g=s-B\eta$ used in (19) was already proved before any first moment, so this substitution is not circular.

The leading $C_{\alpha,\infty}$ remains. When one has the exact same-product scalar frame and its compatible range, that pure center connection is removed by the existing scalar synthesis identity; no small inverse-radius coefficient is needed. For the actual forest, the fast compression, the Gram compatibility row and the coupling between distinct terminal products must be compared before that identity can be used. The present result does not perform that comparison or discard those rows.

The condition (16) also separates this point-threshold mechanism from the surviving continuous child band. A bounded positive spectral interval of $H_s$ has not been shown to possess a bounded child-position moment, and no such property is inferred from finite propagation of a smooth energy filter. Consequently (18)–(32) close a specific scalar threshold remainder, not the full continuous band in (4). The actual band first moment remains unresolved.

## Transport continuation

The forty-sixth-batch [resonant transport theorem](stopped-resonant-transport.md) proves a one-power canonical source for the original collared bare row and gives the complete later-Clifford correction with weights $3/2$ and $5/2$. It removes the low-cut replacement loss from this chain and retains the full correction and Gram defect. The first-cut geometry, diagonal/interterminal comparison and continuous stopped-band conclusion required here remain open.

The [forty-seventh-batch first-cut source reduction](stopped-first-cut-source.md) eliminates the redundant decoration connection on the actual compatible coefficient and proves the required $F_{5/2}$ and $G_{3/2}$ bounds for the discard from an admissible output-side stopped-child refinement. The argument retains continuous stopped spectrum and all internal thresholds, with the output spectral projection kept on its original side. The actual kernels, phases and diagonal terms between distinct first cuts still require comparison before the complete correction meets this propagation criterion.

The [forty-eighth-batch cross-cut comparison](stopped-cross-cut-kernel.md) establishes the actual common-kernel and original-phase comparison on admissible same-axis three-block overlaps, and closes the common-plateau diagonal mismatch with the required weighted source bounds. It also closes the finite-fermion color-alignment error between different axes. The remaining internal orbital variables, scalar transition terms and coverage by the original admissible refinements remain open, so the full stopped-band criterion is not yet established.

The [forty-ninth-batch common refinement](stopped-common-refinement.md) establishes actual fixed-radius auxiliary common coverage, the bounded-right-module three-halves reconstruction bound, and insertion of both endpoint extractions with the required source weights. On matching-leaf blocks it also derives an orbital current with an $\Omega^3$ weight and closes its internal divergence after stopped-band filtering. Retained products of different dimensions, the original free-center current, and the remaining phase, scalar and diagonal comparison remain open.
