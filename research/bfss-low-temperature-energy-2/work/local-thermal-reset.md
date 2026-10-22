# Local thermal reset

The Gibbs variational reset estimate can be localized without declaring a localized density to be a Gibbs state. A binary localization followed by a reset on one branch gives an admissible global trial state. Its additional costs are the ordinary IMS kinetic term and at most one binary entropy.

The result removes a formal obstacle in [fast thermal reset](fast-thermal-reset.md). The physical reset, its charge compatibility, and its moving-vacuum energy comparison remain hypotheses. No such full BFSS reset is asserted here. The [entry](../ENTRY.md) was read in full.

## Localization and replacement

Let \(\rho=Z^{-1}e^{-\beta H}\) be the actual Gibbs density on the physical Hilbert space, and assume the finite-energy and finite-entropy conditions used below. For BFSS, keep the original positive-mass singlet Hamiltonian. Choose a smooth real gauge-invariant angle \(\vartheta(X)\in[0,\pi/2]\), and set

\[
f=\sin\vartheta,\qquad g=\cos\vartheta,
\qquad f^2+g^2=1,
\qquad \eta=f\rho f,
\qquad p=\operatorname{Tr}\eta.
\tag{1}
\]

Both multipliers preserve physical singlets. The two-branch kinetic localization cost is exactly

\[
\mathcal I_\vartheta
=\operatorname{Tr}H(f\rho f+g\rho g-\rho)
=\frac1{2N}\left\langle
|\nabla f|^2+|\nabla g|^2\right\rangle_\rho
=\frac1{2N}\langle|\nabla\vartheta|^2\rangle_\rho.
\tag{2}
\]

This uses the original flat kinetic operator and the fact that all matrix-valued multiplication potentials commute with scalar \(f,g\). The usual positive-mass Gibbs cutoff argument justifies the identity for smooth bounded multipliers with the indicated finite gradient expectation.

Suppose a trace-preserving physical reset \(\mathcal R\) is defined on the first branch and produces a finite-energy density. Form the global trial state

\[
\sigma=\mathcal R(\eta)+g\rho g.
\tag{3}
\]

It has trace one. The reset must preserve the physical Hilbert space and any support condition needed for its energy comparison; these properties are not consequences of scalar localization.

For the tensor-vacuum reset, the branch has a specified identification with slow and fast factors, \(\mathcal R(\eta)=\eta_{\rm s}\otimes|0\rangle\langle0|\), where \(\eta_{\rm s}=\operatorname{Tr}_{\rm f}\eta\). Assume

\[
\operatorname{Tr}H\mathcal R(\eta)-\operatorname{Tr}H\eta
\le-(1-\varepsilon)\operatorname{Tr}(\eta K)
+2\operatorname{Tr}(\eta D_{\rm s}),
\qquad0\le\varepsilon<1,
\tag{4}
\]

where \(K\ge0\) is the fast excitation operator and \(D_{\rm s}\ge0\) is a slow operator whose finite expectation the reset preserves. The tensor form hypotheses in the earlier reset note imply (4). A scalar error \(D_{\rm s}=\Delta\) gives \(\operatorname{Tr}(\eta D_{\rm s})=p\Delta\). A moving-frame application must include its extra kinetic energy in (4), rather than importing only a frozen potential comparison.

Combining (2) and (4), with \(E_f=\operatorname{Tr}(\eta K)\), gives

\[
\operatorname{Tr}H\sigma-\operatorname{Tr}H\rho
\le\mathcal I_\vartheta-(1-\varepsilon)E_f
+2\operatorname{Tr}(\eta D_{\rm s}).
\tag{5}
\]

## Entropy cost

Write \(h_2(p)=-p\log p-(1-p)\log(1-p)\), with its continuous endpoint values. For \(0<p<1\), let \(\bar\eta=\eta/p\) and \(\bar\eta_1=g\rho g/(1-p)\). The localization map

\[
V\Phi=f\Phi\otimes|0\rangle+g\Phi\otimes|1\rangle
\]

is an isometry. Pinching its binary flag cannot decrease entropy, so

\[
S(\rho)
\le h_2(p)+pS(\bar\eta)+(1-p)S(\bar\eta_1).
\tag{6}
\]

Concavity of entropy applied to (3) gives

\[
S(\sigma)
\ge pS(\mathcal R(\bar\eta))+(1-p)S(\bar\eta_1).
\]

For a tensor-vacuum reset, subadditivity implies
\(S(\bar\eta)-S(\mathcal R(\bar\eta))\le S(\bar\eta_{\rm f})\). Therefore

\[
\boxed{
S(\sigma)-S(\rho)
\ge-pS(\bar\eta_{\rm f})-h_2(p).
}
\tag{7}
\]

The bound extends to \(p=0,1\) by the evident limiting interpretation. In particular, the flag cost never exceeds \(\log2\). No inverse probability of the localized region appears in the final estimate.

## Local excitation bound

Gibbs minimality gives
\(0\le\operatorname{Tr}H(\sigma-\rho)-\beta^{-1}[S(\sigma)-S(\rho)]\).
Using (5) and (7),

\[
(1-\varepsilon)E_f
\le\mathcal I_\vartheta+2\operatorname{Tr}(\eta D_{\rm s})
+\beta^{-1}\{pS(\bar\eta_{\rm f})+h_2(p)\}.
\tag{8}
\]

If \(Z_K(t)=\operatorname{Tr}_{\rm f}e^{-tK}<\infty\), fast relative entropy gives

\[
pS(\bar\eta_{\rm f})\le tE_f+p\log Z_K(t).
\]

Taking \(t=\beta(1-\varepsilon)/2\) proves

\[
\boxed{
\operatorname{Tr}(\eta K)
\le\frac{2\mathcal I_\vartheta+4\operatorname{Tr}(\eta D_{\rm s})}
{1-\varepsilon}
+\frac{2}{\beta(1-\varepsilon)}
\left[h_2(p)+p\log Z_K\!\left(\frac{\beta(1-\varepsilon)}2\right)\right].
}
\tag{9}
\]

This is a bound for a localization of the actual Gibbs density. Its proof uses the global trial state (3); it never applies Gibbs minimality directly to \(\bar\eta\).

For a distance cutoff of fixed transition width \(\ell\), choose the angle so that \(|\nabla\vartheta|\le C/\ell\). Then

\[
\frac{\mathcal I_\vartheta}{N^2}\le\frac{C}{N^3\ell^2},
\qquad
\frac{h_2(p)}{N^2}\le\frac{\log2}{N^2}.
\tag{10}
\]

If the fast excitation spectrum has \(M\le cN^2\) boson–fermion pairs with frequencies at least \(R\), (9) and the earlier oscillator entropy bound yield

\[
\frac{\operatorname{Tr}(\eta K)}{N^2}
\le C_\varepsilon\frac{\operatorname{Tr}(\eta D_{\rm s})}{N^2}
+\frac{C_\varepsilon}{N^3\ell^2}
+\frac{C_{\beta,\varepsilon}}{N^2}
+C_{\beta,\varepsilon,c}\,p\,
\log\coth\!\left(\frac{\beta(1-\varepsilon)R}{4}\right).
\tag{11}
\]

Thus a decaying reset energy cost would give a decaying localized excitation density, with localization costs that vanish when rank is taken first. The comparison error in (4) remains the necessary input.

## Charge-compatible version

For a physical charge decomposition
\(\mathcal H_{\rm phys}=\bigoplus_q\mathcal H_{{\rm s},q}\otimes\mathcal H_{{\rm f},-q}\), use the charge-compatible reset of the earlier note. It first pinches the charge sectors and then resets to a matching fast ground state. Set

\[
p_q=\operatorname{Tr}(P_q\eta),\qquad
K_{\rm ex}=\bigoplus_q(K_q-E_q),\qquad
Z_q^{\rm ex}(t)=\operatorname{Tr}_{\mathcal H_{{\rm f},-q}}
e^{-t(K_q-E_q)}.
\]

Assume (4) with \(K_{\rm ex}\) and a charge-preserved slow error. Charge pinching can only increase entropy. The same argument gives

\[
\boxed{
\operatorname{Tr}(\eta K_{\rm ex})
\le\frac{2\mathcal I_\vartheta+4\operatorname{Tr}(\eta D_{\rm s})}
{1-\varepsilon}
+\frac{2}{\beta(1-\varepsilon)}
\left[h_2(p)+\sum_qp_q
\log Z_q^{\rm ex}\!\left(\frac{\beta(1-\varepsilon)}2\right)\right].
}
\tag{12}
\]

As before, countable-sector statements require the finite conditional entropies or a justified limiting truncation. The mandatory energy \(\sum_qp_qE_q\) is not bounded by (12). Nor is the charge-sector excitation trace automatically exponentially small in a one-particle gap: the boson–fermion exchange resonance can lie close to a charged-sector ground energy.

## Conditional thermal reset

The same binary argument also localizes the relative-entropy estimate in [charge preserving Gibbs reset](charge-preserving-gibbs-reset.md). This avoids using the potentially large relative entropy of the normalized branch against the global Gibbs density.

Suppose the branch admits that note's fixed tensor and charge description, with \(H=K+H_{\rm s}+V\). For \(p>0\), put \(\bar\eta=\eta/p\), and let \(\mathcal R_t\bar\eta\) replace the fast state in each charge sector by its Gibbs state at inverse temperature \(\beta t\), preserving the unnormalized slow charge marginal. Define

\[
E=\operatorname{Tr}(\eta K),\qquad
\kappa_t(\eta)=\operatorname{Tr}(K\mathcal R_t\eta),\qquad
d_t(\eta)=pD(\bar\eta\Vert\mathcal R_t\bar\eta).
\tag{13}
\]

All three quantities vanish for \(p=0\). Assume the reset is physical, trace preserving, and finite energy on this branch, and that the Hamiltonian decomposition includes its full moving-frame energy if one is used. The entropy proof preceding (7), before applying subadditivity, gives

\[
S(\sigma)-S(\rho)
\ge p\{S(\mathcal R_t\bar\eta)-S(\bar\eta)\}-h_2(p),
\qquad \sigma=\mathcal R_t\eta+g\rho g.
\]

Combining this inequality with (2) and Gibbs minimality yields

\[
p\{F_H(\bar\eta)-F_H(\mathcal R_t\bar\eta)\}
\le\mathcal I_\vartheta+\beta^{-1}h_2(p).
\]

The exact conditional free-energy identity in the companion note then proves

\[
\boxed{
(1-t)\{E-\kappa_t(\eta)\}+\beta^{-1}d_t(\eta)
\le\operatorname{Tr}V(\mathcal R_t\eta-\eta)
+\mathcal I_\vartheta+\beta^{-1}h_2(p).
}
\tag{14}
\]

Thus the localization adds only its IMS and binary entropy costs to the physical reset inequality. Equation (14) concerns the actual branch \(f\rho f\), including its fast-charge coherences. No probability denominator appears.

If \(\mathord\pm V\le\varepsilon K+C/r^2\), where \(C\ge0\) is a reset-preserved slow operator and \(r>0\) is a fixed fast separation, (14) gives

\[
\boxed{
(1-t-\varepsilon)E+\beta^{-1}d_t(\eta)
\le(1-t+\varepsilon)\kappa_t(\eta)
+\frac{2\operatorname{Tr}(\eta C)}{r^2}
+\mathcal I_\vartheta+\beta^{-1}h_2(p).
}
\tag{15}
\]

At \(t=1\), combine (15) with the charge-uniform oscillator generating-function bound from the companion note. For its balanced pair, with \(L=N_{\rm exc}-|G|\ge0\), the result is

\[
\boxed{
\begin{aligned}
\operatorname{Tr}(\eta L)\le{}&
\frac{2\varepsilon}{r}\{E+\kappa_1(\eta)\}
+\frac{4\operatorname{Tr}(\eta C)}{r^3}
+\frac{2\mathcal I_\vartheta}{r}\\
&+\frac{2h_2(p)}{\beta r}
+\frac{8p e^{-\beta r}}{\beta r}.
\end{aligned}
}
\tag{16}
\]

This controls surplus occupation in an actual localized Gibbs density, while retaining the mandatory \(\operatorname{Tr}(\eta|G|)\). If the reset kills the interaction expectation and the form bound holds for every \(\varepsilon>0\) with \(C=C_*/\varepsilon\), optimize (14) directly to obtain

\[
d_1(\eta)
\le\frac{2\beta}{r}\sqrt{E\operatorname{Tr}(\eta C_*)}
+\beta\mathcal I_\vartheta+h_2(p).
\tag{17}
\]

The first two terms on the right side of (16) can then be replaced by \(4\sqrt{E\operatorname{Tr}(\eta C_*)}/r^2\). These statements require the actual reset energy comparison; a frozen fiber formula does not establish it for a quantum slow coordinate.

For a whole fast collection with neutral slow variables, use the joint-neutral generating function in [thermal source transfer](thermal-source-transfer.md). If it has \(M\) balanced pairs with fixed gaps at least \(R\), the same localized entropy gives

\[
\operatorname{Tr}(\eta\mathcal N)
\le\frac2{\beta R}\left[
d_1(\eta)+2pM\log\coth\!\left(\frac{\beta R}{4}\right)\right].
\tag{18}
\]

There is no charge floor for this whole neutral collection. Individual roots can still carry opposite compensating charges. In a fully abelian BFSS chart the retained Cartan variables are residual-Cartan neutral, so this is the relevant charge structure, conditional on a controlled physical moving reset.

The subsequent [moving-fast entropy theorem](moving-fast-reset.md) permits a coordinate-dependent \(K(x)\) and averages its log partition function against the actual slow marginal. The [abelian spectral comparison](abelian-vacuum-compression.md) supplies a complete physical reset energy bound on its separated chart. The [macroblock vacuum compression](macroblock-vacuum-compression.md) now extends the complete kinetic and interaction comparison to arbitrary block ranks, with no fast tube or longitudinal-width bound. Its error retains \(R^{-3}(2T_Y+V_{{\rm int},1})\) and requires the slow marginal to have residual singlet support. A merely invariant charged slow density does not satisfy that support condition, so charge compatibility and actual-state coverage remain open.

These results resolve the localized-density issue while keeping the remaining physical charge and geometry issues explicit. Moreover, [coherent current witnesses](occupation-current-obstruction.md) show that occupation or reset-entropy density alone cannot control the complete center current. A full BFSS argument also needs its actual coherent correlation estimate. The original thermal proposition remains unresolved.
