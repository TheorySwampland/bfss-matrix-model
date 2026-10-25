# SU(3) Dirichlet correction tail

Date: 2026-10-25. Batch: 104. Status: a quantitative high-energy tail bound for the actual zero-trace correction in coherent physical transmission, including its exact boundary feedback. The Poisson lift and the complete child remain. The [entry](../ENTRY.md) was read fully. The common trace space, physical domains and transmission formulas of [joined valley transmission](su3-joined-valley-transmission.md) are accepted inputs. No truncated boundary inverse or Poisson fractional-regularity estimate is asserted.

## Actual coherent field

Keep the original \(p=1+M\), \(M\ge1\), \(E\in[M/2,M]\), \(z=E+i\zeta_M\), and the physical valley operator \(H_{\rm v}\). In particular \(0<\zeta_M\le1\). Let \(\Gamma:\mathcal V\to\mathcal G_p=\mathcal V/\mathcal V_D\) be the common trace quotient, and let \(P_0\) be its energy-orthogonal lift at \(-p\). For arbitrary physical \(F\in\mathcal H_{\rm v}\), set

\[
u=R_{\rm v}(z)F,\qquad
g=\Gamma u,\qquad
v_D=u-P_0g\in\mathcal V_D,\qquad
t=z+p .
\tag{1}
\]

Thus \(v_D\) is the actual zero-trace correction, and \(P_0g\) has the same common physical trace as \(u\). Neither is selected independently. Testing the equation against \(\mathcal V_D\) gives

\[
\boxed{\quad
v_D=R_D(z)\bigl(F+tP_0g\bigr).
\quad}
\tag{2}
\]

Equation (2) uses the original direct sum of temporary-wall operators. It includes the full binary metric, child, fermion carrier and every ordinary label.

The spectral theorem for the whole nonnegative \(H_{\rm v}\), followed by the contraction of the quotient map in the energy norm, gives the useful coherent bounds

\[
\boxed{
\zeta_M\|u\|_{\mathcal V,p}\le\sqrt{2p}\|F\|,
\qquad
\zeta_M\|g\|_{\mathcal G_p}\le\sqrt{2p}\|F\|,
\qquad
\zeta_M\|P_0g\|\le\sqrt2\|F\|.
}
\tag{3}
\]

Indeed, with \(x=\lambda-E\),
\[
\frac{\zeta_M^2(\lambda+p)}
{(\lambda-E)^2+\zeta_M^2}
\le E+p+\frac{\zeta_M}{2}\le2p .
\]
The last bound in (3) uses the paid lift norm \(\|P_0\|\le p^{-1/2}\). This argument estimates the actual coherent trace using the whole field. It does not insert a norm bound for \(\Lambda_p(z)^{-1}\).

## High-energy zero-trace tail

For \(K\ge2p\), use the full spectral projection of the actual Dirichlet operator,
\[
\Pi_>=\mathbf1_{(K,\infty)}(H_D),\qquad
\Pi_\le=I-\Pi_>,\qquad
v_>=\Pi_>v_D .
\]
Since \(\|\Pi_>R_D(z)\|\le(K-E)^{-1}\) and \(|t|\le2p\), (2)–(3) give

\[
\boxed{
\zeta_M\|v_>\|
\le\frac{\zeta_M+2\sqrt2p}{K-E}\|F\|
\le\frac{8p}{K}\|F\|.
}
\tag{4}
\]

There is no inverse-height factor in the last coefficient. The estimate includes arbitrary input sources and possible physical point branches. It is also valid after any output contraction.

The coherent compression

\[
u_K=P_0g+\Pi_\le v_D\in\mathcal V,
\qquad
\Gamma u_K=g,\qquad
\zeta_M\|u-u_K\|\le\frac{8p}{K}\|F\|
\tag{5}
\]

preserves the exact common trace. The projection in (5) is applied only to the zero-trace correction. In particular \(u_K\) is not \(\Pi_\le u\): the full Poisson lift remains and can contain high Dirichlet energies.

## Exact boundary feedback

To record what remains in the boundary equation, define the bounded partial expressions

\[
\begin{aligned}
\Lambda_{\le K}(z)
&=I-tP_0^*P_0-t^2P_0^*R_D(z)\Pi_\le P_0,\\
s_{\le K}(F)
&=P_0^*F+tP_0^*R_D(z)\Pi_\le F,\\
r_K(F)&=tP_0^*v_>.
\end{aligned}
\tag{6}
\]

The accepted full transmission equation and (2) imply, without approximation,

\[
\boxed{
\Lambda_{\le K}(z)g=s_{\le K}(F)+r_K(F),
\qquad
\zeta_Mp^{-1/2}\|r_K(F)\|_{\mathcal G_p}
\le\frac{16p}{K}\|F\|.
}
\tag{7}
\]

The bound follows from \(|t|\|P_0^*\|\le2\sqrt p\) and (4). Equations (5) and (7) quantify the high-energy contribution in a bulk-plus-boundary norm:
\[
\zeta_M\|u-u_K\|
+\zeta_Mp^{-1/2}\|r_K(F)\|_{\mathcal G_p}
\le\frac{24p}{K}\|F\|.
\tag{8}
\]

This retains the high-energy feedback with its actual coherent sign. It does not replace \(g\) by a solution of the equation with \(r_K\) deleted, and it makes no invertibility assertion for \(\Lambda_{\le K}(z)\).

For comparison, the bare high-energy self-energy also has the elementary bound

\[
\|\Lambda_{\le K}(z)-\Lambda_p(z)\|
\le\frac{|t|^2}{p(K-E)}
\le\frac{8p}{K}.
\tag{9}
\]

Using (9) in an inverse-difference identity could amplify it by two boundary inverse norms. The coherent estimates (4), (7) and (8) avoid that step. They concern the exact solution and its exact feedback.

## Original observation target

The accepted complete source operator is
\(\mathcal F_z=r_{\rm v}[A+N(z)A]\), with \(\|\mathcal F_z\|\le1+\epsilon_{\rm src}<2\). Write
\(\mathcal U_z=R_{\rm v}(z)\mathcal F_z\), \(\mathcal G_z=\Gamma\mathcal U_z\), and
\(\mathcal U_{K,z}=P_0\mathcal G_z+\Pi_\le(\mathcal U_z-P_0\mathcal G_z)\). At the explicit cutoff

\[
\boxed{
K=2^{7344}p^3,\qquad \tau=2^{-7337}p^{-2},
\qquad
\zeta_M\|\mathcal U_z-\mathcal U_{K,z}\|\le\frac{\tau}{8},
\qquad
\zeta_Mp^{-1/2}\|r_K\mathcal F_z\|\le\frac{\tau}{4}.
}
\tag{10}
\]

The operator norms here are over all original physical source inputs. Thus the bulk target \(\zeta_M\|\mathcal U_z\|\le\tau\) reduces to \(\zeta_M\|\mathcal U_{K,z}\|\le7\tau/8\), while the exact feedback in (7) remains available. The latter compressed-response estimate has not been proved.

The compression is not finite rank, does not delete a child point or continuous branch, and does not estimate \(\Pi_>P_0\). No bound for the high-energy projection of the entire physical field follows from (4) alone. The genuine gain is the uniform \(p/K\) control of the complete zero-trace tail and its coherent boundary feedback at the unchanged height, without treating the separate temporary-wall and boundary responses as independent errors.
