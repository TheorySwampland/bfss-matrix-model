# Real filter background pole

Date: 2026-10-16. Batch: 050. Status: real energy filtering of the actual balanced compact frame creates an explicit source-visible compact eigenvector of its new compressed background at the old odd-core mean. The physical Hamiltonian is unchanged. The exact background pole, physical-source zero, parity relation, and two-step Schur cancellation are evaluated. A filtered version of the accepted bright frame remains bright at fixed nonreal energy but has zero limiting absorption and nonzero conservative part at a prescribed real energy. This rules out a polynomial-profile spectral-flow shortcut; it does not decide the original radial-bump width or physical positive point spectrum.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the exact [compact Clifford frame](compact-clifford-core-frame.md), its [parity identity](compact-core-parity-width.md), and the finite higher preparation and bright source in [compact frame boundary profile choice](compact-frame-boundary-profile-choice.md). The physical fixed-section estimate is [nonlinear stationary physical detector](nonlinear-stationary-physical-detector.md). No normal self-adjoint extension or substitute spectral model is used.

## Actual filtered frame

Use original physical energy units and write $H=EP_h$, $E=h^{-4/3}$. Fix the selected complete balanced compact frame and one normalized odd column $g_h$. Suppress $h$ temporarily and put

$$
m=\langle g,Hg\rangle,\qquad
s^2=\|(H-m)g\|^2>0,\qquad
k_g(z)=\langle g,(H-z)^{-1}g\rangle .
\tag{1}
$$

For the prepared fixed-profile family, $m=E+O(1)$ and $s^2\to\sigma^2>0$. The positivity is the actual compact leakage floor. All physical columns and their fixed differential images are smooth and compact.

For real $t$ with $|t-m|=O(1)$, apply $H-t$ to every raw column of this frame and renormalize each parity using its exact common moment. Its new odd column is

$$
f_t=\frac{(H-t)g}{n_t},\qquad
n_t^2=s^2+(m-t)^2>0 .
\tag{2}
$$

This is again an actual balanced complete frame, not a one-vector removal. The filter commutes with all physical charges, rotations, superspin matrix units, and the canonical-conjugation operator. In the positive-energy multiplicity representation it replaces the common seed by $(H-t)$ times that seed; the even profile is still $\sqrt H f_t/\sqrt{b_t}$, where $b_t=\langle f_t,Hf_t\rangle$. Orthogonality of all occupation and carrier slots remains exact. Both parities remain compact because the raw columns, including the filtered even columns, are given by the same denominator-cleared differential formulas.

For uniform high-energy estimates use the newly higher-prepared input from batch 049. Its centered powers through order three are controlled on the required fixed graph domains. No further preparation order is needed here. Thus the filter (2), including a center $t=m+d$ with fixed real $d$, has a nonzero limiting norm and a bounded first centered residual. The new frame retains the $O(h^{4/3})$ normalized quasimode and fixed graph bounds. This does not upgrade the unmodified first-order frame's higher centered moments.

## Exact real-energy response

Spectral calculus gives the whole physical response and its odd scalar compression:

$$
\begin{aligned}
(H-z)^{-1}f_t
&=\frac{g+(z-t)(H-z)^{-1}g}{n_t},\\
k_t(z):=\langle f_t,(H-z)^{-1}f_t\rangle
&=\frac{m+z-2t+(z-t)^2k_g(z)}{n_t^2}.
\end{aligned}
\tag{3}
$$

These formulas hold for the actual physical Hamiltonian. It is the same $H$ for every $t$.

Let $P_t=\mathbf1_{\{t\}}(H)$, allowing an existing physical atom. Dominated spectral convergence gives

$$
\begin{aligned}
(H-t-i\eta)^{-1}f_t
&\longrightarrow\frac{(I-P_t)g}{n_t}\quad\text{strongly},\\
k_t(t+i\eta)&\longrightarrow\frac{m-t}{n_t^2},
\qquad \eta\downarrow0.
\end{aligned}
\tag{4}
$$

Indeed $i\eta(H-t-i\eta)^{-1}g\to-P_tg$ strongly, and $f_t\perp P_tg$. No limiting absorption theorem or exclusion of physical eigenvalues is required.

Remove the entire new frame and denote its actual odd background and source by

$$
B_t=Q_tHQ_t\big|_{Q_t\mathscr H},\qquad
F_t=Q_tHf_t,
\qquad
\Sigma_t(z)=\langle F_t,(B_t-z)^{-1}F_t\rangle .
\tag{5}
$$

Its scalar Feshbach function is $\mathcal F_t(z)=b_t-z-\Sigma_t(z)=1/k_t(z)$. For $t\ne m$, (4) therefore evaluates

$$
\boxed{
\mathcal F_t(t+i0)=\frac{n_t^2}{m-t}\in\mathbb R\setminus\{0\},
\qquad
\lim_{\eta\downarrow0}\operatorname{Im}\Sigma_t(t+i\eta)=0 .
}
\tag{6}
$$

The limiting background response is also finite in $L^2$: use the exact whole-frame scalar identity

$$
(B_t-z)^{-1}F_t
=f_t-\frac{(H-z)^{-1}f_t}{k_t(z)}
\tag{7}
$$

and (4). Equation (6) is unconditionally zero limiting absorption. Where the established real outgoing boundary theorem applies regularly, it is zero radiation. Its conservative part is explicitly nonzero, so this real point is not a conservative zero.

## Compact background eigenvector at the mean

The exceptional filter center is $t=m$. Write

$$
f=\frac{(H-m)g}{s},\qquad
B_{\mathrm n}=B_m,\qquad F_{\mathrm n}=F_m .
\tag{8}
$$

The old odd column $g$ is orthogonal to the **entire** new frame. Its pairing with the corresponding new odd column is its centered mean divided by $s$, hence zero. Pairings with other odd slots vanish by the exact occupation and carrier identities, and pairings with even slots vanish by physical parity. Consequently

$$
\boxed{
B_{\mathrm n}g=mg,\qquad
\langle g,F_{\mathrm n}\rangle=s .
}
\tag{9}
$$

The first identity follows by compressing the exact equality $Hg=mg+sf$. The second follows by symmetry. Thus $m$ is an actual compactly supported background eigenvalue, and its coupling to the new core is nonzero. The same construction gives the whole old odd carrier block as a background eigenspace, of dimension $128\dim V_\kappa$. This is possible because the compressed background includes a finite-rank nonlocal term. It is not a compact eigenfunction of the unchanged local physical $H$.

There is an exact residue, including possible old physical point spectrum. Put

$$
a=\|\mathbf1_{\{m\}}(H)g\|^2<1 .
\tag{10}
$$

The strict inequality follows from $s>0$. Setting $w=z-m$ in (3) gives

$$
k_f(m+w)=\frac{w+w^2k_g(m+w)}{s^2},\qquad
\frac{k_f(m+i\eta)}{i\eta}\longrightarrow\frac{1-a}{s^2} .
\tag{11}
$$

Here $i\eta k_g(m+i\eta)\to-a$ by dominated convergence. The new background source measure $\mu_{\mathrm n}(\Omega)=\langle F_{\mathrm n},\mathbf1_\Omega(B_{\mathrm n})F_{\mathrm n}\rangle$ therefore satisfies

$$
\boxed{
\mu_{\mathrm n}(\{m\})
=\lim_{\eta\downarrow0}\eta\operatorname{Im}\Sigma_{\mathrm n}(m+i\eta)
=\frac{s^2}{1-a}\ge s^2 .
}
\tag{12}
$$

More precisely, combining (7), (11), and the strong limit in (4) gives

$$
\boxed{
\mathbf1_{\{m\}}(B_{\mathrm n})F_{\mathrm n}
=\frac{s}{1-a}\bigl(g-\mathbf1_{\{m\}}(H)g\bigr) .
}
\tag{13}
$$

Its squared norm is (12). Any original physical eigencomponent is orthogonal to the filtered core and has zero pairing with $F_{\mathrm n}$. It has not been excluded from the Hamiltonian.

The physical scalar response in (11) has a zero at $m$, while its reciprocal has a pole. In meromorphic notation its leading coefficient is
$\mathcal F_f(z)\sim s^2/[(1-a)(z-m)]$. Equations (11)–(13) require only vertical spectral limits; a Laurent continuation is asserted only where the established continuation is available. Calling this a conservative crossing would divide through precisely the background pole that must be retained.

## Both parity blocks

The old even profile is $g_{\mathrm E}=\sqrt H g/\sqrt m$, with mean

$$
m_{\mathrm E}=\langle g_{\mathrm E},Hg_{\mathrm E}\rangle
=m+\frac{s^2}{m} .
\tag{14}
$$

Filtering the full frame by $H-t$ applies the same construction to this even profile. Its compulsory compact-background pole occurs at $t=m_{\mathrm E}$, while the odd one occurs at $t=m$.

Equivalently, the exact new parity identity gives, at the filter energy where the denominators are nonzero,

$$
\begin{aligned}
\mathcal F_{\mathrm O,t}(t+i0)&=\frac{n_t^2}{m-t},\\
\mathcal F_{\mathrm E,t}(t+i0)
&=\frac{b_t\,n_t^2}{s^2+m(m-t)} .
\end{aligned}
\tag{15}
$$

Both numerators are positive. Thus each block is real and nonzero at its regular filter point, and its change of sign across its own exceptional center occurs through a pole. In the prepared high-energy family the two pole centers differ by $s^2/m=O(E^{-1})$ in original energy. Their existence supplies no physical spectral flow: $H$ itself has not changed.

## Cancellation in the original background

The pole calculation also imposes an exact constraint on the original background, before this filter. Work in one odd multiplicity slot; the exact identities tensor with the full odd coefficient identity. Decompose it using the orthonormal vectors $g,f$ from (8), and let

$$
\begin{gathered}
Q_2=I-|g\rangle\langle g|-|f\rangle\langle f|,\qquad
C=Q_2HQ_2\big|_{Q_2\mathscr H},\\
b=\langle f,Hf\rangle,\qquad
v=Q_2Hf,\qquad
\sigma_C(z)=\langle v,(C-z)^{-1}v\rangle .
\end{gathered}
\tag{16}
$$

All compressions are actual closed form restrictions and all coupling vectors are compact. Since $Hg=mg+sf$, the exact block operator is

$$
H=\begin{pmatrix}
m&s&0\\
s&b&v^*\\
0&v&C
\end{pmatrix},\qquad
B_g=\begin{pmatrix}b&v^*\\v&C\end{pmatrix},\qquad
B_{\mathrm n}=m\oplus C .
\tag{17}
$$

The finite-rank off-diagonal terms are bounded, so these are operator-domain statements, not just formal block products. Removal of the even and other odd core slots causes no extra coupling in this reducing multiplicity slot.

The original odd background response $\Sigma_g$ has source $sf=(H-m)g$. Exact elimination now yields

$$
\boxed{
\Sigma_{\mathrm n}(z)=\frac{s^2}{m-z}+\sigma_C(z),\qquad
\Sigma_g(z)=\frac{s^2}{b-z-\sigma_C(z)} .
}
\tag{18}
$$

In particular the manufactured compact pole is a separate term in the new response. It does not force a pole or a conservative zero in the original response. The remaining quantity is the actual two-vector-complement source measure
$\mu_C(\Omega)=\langle v,\mathbf1_\Omega(C)v\rangle$, with all physical channels retained.

Comparing its atom in (18) with the evaluated atom (12) gives the exact original-source relation

$$
\boxed{
\mu_C(\{m\})=\frac{s^2a}{1-a},\qquad
a=\frac{\mu_C(\{m\})}{s^2+\mu_C(\{m\})}
\le\frac{\|v\|^2}{s^2+\|v\|^2} .
}
\tag{19}
$$

Thus an original physical eigencomponent visible to $g$ at its mean requires an additional source-visible atom of $C$ at exactly that energy. The compulsory compact eigenvector in (9) alone accounts only for the term $s^2$ in (12). It does not establish that additional atom.

Every quantity in the finite-$h$ bound (19) is an actual compact BFSS integral. For the newly higher-prepared family, the fixed normal transfer evaluates

$$
s_h^2=\sigma^2+O(h^{1/3}),\qquad
\|v_h\|^2=\tau^2+O(h^{1/3}),\qquad
\tau^2=\frac{m_4}{\sigma^2}-\sigma^2-\frac{m_3^2}{\sigma^4}>0,
\tag{20}
$$

with the selected centered normal integrals used in [compact source window lower bound](compact-source-window-lower-bound.md). Hence its visible physical atom at the core mean has weight at most $\tau^2/(\sigma^2+\tau^2)+O(h^{1/3})<1$ uniformly for small $h$. This is a residue constraint for this prepared family. No bounded fourth centered moment is inferred for the unmodified earlier frame, and no atom is excluded by (19) or (20).

## Fixed-height brightness with a real nonzero conservative part

Choose the pre-filter seed to be the accepted bright compact profile, and use the finite higher preparation already described. On a fixed profile it changes the original prepared column by $O(h^{1/3})$ in $L^2$. At fixed nonreal $w_h=E+z_0$, $\operatorname{Im}z_0=\eta_0>0$, the whole resolvent bound makes this response change $O(h^{1/3})$, smaller than the accepted $h^{1/6}$ fixed-section lower bound. Thus the higher-prepared bright column still has

$$
\|D_{\delta,h}(H-w_h)^{-1}g_h\|\ge c h^{1/6},
\qquad D_{\delta,h}g_h=O(h^\infty) .
\tag{21}
$$

For any bounded real offset $t_h-m_h$, formula (3) gives

$$
\|D_{\delta,h}(H-w_h)^{-1}f_{t_h}\|
\ge\frac{|w_h-t_h|}{n_{t_h}}c h^{1/6}-O(h^\infty).
\tag{22}
$$

The norms $n_{t_h}$ have positive uniform upper and lower bounds, and $|w_h-t_h|\ge\eta_0$. Applying (7) and $|k_{t_h}(w_h)|\le\eta_0^{-1}$ then preserves a positive multiple of $h^{1/6}$ for the actual new background response to $F_{t_h}$ as well. The same finite-sector and whole-frame qualifications as in the bright theorem remain in force.

Now take the explicit real point $t_h=m_h+1$. Equations (6) and (15) evaluate

$$
\boxed{
\mathcal F_{\mathrm O,t_h}(t_h+i0)=-(s_h^2+1),\qquad
\lim_{\eta\downarrow0}\operatorname{Im}\Sigma_{t_h}(t_h+i\eta)=0 .
}
\tag{23}
$$

The even block is also finite and nonzero for all sufficiently large $E$, since its exceptional displacement is only $s_h^2/m_h$. Thus this actual filtered compact frame retains the proved positive fixed-height physical excursion, but its prescribed real filter point has zero limiting absorption and a conservative part bounded away from zero. Choosing $t_h=m_h$ instead gives the compact background pole (12). Neither operation manufactures a radiating conservative zero or changes the physical spectrum.

The unresolved real-energy input is still the actual remaining response in (18), or the originally fixed profile's coupling to it. The explicit source and background calculations here rule out interpreting polynomial parameter dependence, a fixed-height bright response, or the forced compressed-background pole as that missing physical spectral information.
