# Actual transverse charge and diffuse constraint transport

## Result

The surviving transverse charge row in the [angular-response identity](core-diffuse-angular-response.md) is now identified with the actual charge of the constraint image, with an error tending to zero. The previously uncontrolled term $B Q_\alpha w$, where $B=\Phi+2U$, is $O(h^{5/4})$. This holds for the actual global and native Dirichlet packets; it does not assume that a Dirichlet charge preserves a spectral interval.

The constraint image also has a norm lower bound of order $\sqrt h$ whenever the diffuse observation is nonvanishing. Its normalized version is captured in a fixed energy interval of order $h$ for the same actual Hamiltonian. A weak equation relates it to the actual radial mean image and gives a quantitative comparison of their spectral measures. The two images occupy the same spectral components with a prescribed energy weight, rather than supplying two independent families of states.

Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},
\qquad \delta=hs,\qquad
U=s^2v,\qquad B=\Phi+2U.
\tag{1}
$$

The observation remains

$$
w=G\chi u,\qquad G=\beta(s\mu(\omega)/M_0),\qquad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3}.
\tag{2}
$$

Here $\chi$ is fixed and compactly supported in the interior annulus $x_-<x<x_+$, $M_0\ge2$ is fixed, and $L$ is the original global physical operator or its native full Dirichlet realization. The normalized Cartesian radius is $x=|y|$. Write $n=\|w\|$.

With the complete row $\mathbf K_2=(h^{-1}[Q_\alpha,B]w)_\alpha$ from the preceding note, the first main conclusion is

$$
\boxed{
\left\|\left(\frac{Q_\alpha(Bw)}h\right)_\alpha-\mathbf K_2\right\|
\le Ch^{1/4},\qquad
\left\|\left(\frac{B Q_\alpha(Bw)}h\right)_\alpha\right\|
\le C\sqrt h.
}
\tag{3}
$$

For the actual radial mean and constraint images, define

$$
m=xG\chi Du,\qquad
v_h=h^{-1/2}m,\qquad z_h=h^{-1/2}Bw,
\qquad D=h\partial_x,\qquad \mathsf A=L/h.
\tag{4}
$$

The derivative $D$ is in radial half-density coordinates. The same coordinates will be used only for the accepted radial identities; all charge and spectral assertions refer to the original physical realization. The second main conclusion is

$$
\boxed{
\|(1+\mathsf A)^{-1/2}(\mathsf A v_h+6z_h)\|
\le Ch^{1/4}.
}
\tag{5}
$$

The expression in parentheses is a form-dual vector. In particular (5) imposes no operator-domain condition on the Lipschitz frequency cutoff. It gives, for every bounded Borel function $F$, including one depending on rank,

$$
\boxed{
\left|
\left\langle z_h,\frac{F(\mathsf A)}{1+\mathsf A}z_h\right\rangle
-\frac1{36}
\left\langle v_h,\frac{\mathsf A^2F(\mathsf A)}{1+\mathsf A}v_h\right\rangle
\right|
\le C\|F\|_\infty h^{1/4}.
}
\tag{6}
$$

These are fifty-third-batch direct derivations, pending independent review. They close the actual-image interpretation of the transverse charge response and establish norm-retaining spectral transport. They do not prove that the diffuse observation has positive probability, that its remaining transverse gradient is small, or that the original positive point-spectrum problem has a definite answer.

## Supported physical constraint

The useful new input is an estimate for any compact physical form vector $z$, with no spectral hypothesis. Suppose its support lies in a fixed annulus and satisfies $s\|A(y)\|\le M$. Put $n_z=\|z\|$ and $e_z=q_L[z]$. Then

$$
\boxed{
q_L[Bz]\le C(e_z+h^2n_z^2),\qquad
\|Bz\|^2\le C(n_z\sqrt{e_z}+hn_z^2).
}
\tag{7}
$$

Constants depend on the fixed radius and frequency bounds. No lower bound on $n_z$, or on a ratio involving it, is needed.

To prove this, specialize the accepted [frequency-dependent charge commutator](core-balanced-kinetic.md#frequency-dependent-double-commutator) to $a=M/s$. The [balanced force bound](core-balanced-force.md) supplies the scalar part of $B$. For each charge the retained estimate is

$$
\|[Q_\alpha,B]z\|^2
\le C\bigl(h^2n_z^2+h^{3/2}n_z\sqrt{e_z}
+h^{3/2}e_z\bigr).
\tag{8}
$$

The mixed term is at most $C(h^2n_z^2+he_z)$. Since $B$ is a bounded multiplier on this support, the product identity $Q_\alpha(Bz)=B Q_\alpha z+[Q_\alpha,B]z$ proves the first part of (7).

For the second part use the radial notation

$$
\Phi=xf,\qquad U=x^4V,\qquad
\mathcal C=f+2x^3V,\qquad B=x\mathcal C,\qquad
q_\alpha=D-K_\alpha,\qquad b_\alpha^2=2V.
\tag{9}
$$

The exact [constraint pairing](core-constraint-image.md#exact-weighted-charge-pairing), now applied to the arbitrary compact input $z$, is

$$
\begin{aligned}
2\|\mathcal C z\|^2-2h\operatorname{Re}\langle\mathcal C z,b_\alpha z\rangle
={}&-\operatorname{Re}\langle q_\alpha(Bz),b_\alpha z\rangle\\
&-\operatorname{Re}\langle b_\alpha Bz,q_\alpha z\rangle.
\end{aligned}
\tag{10}
$$

The potential $V$ is bounded on the stated support, so $b_\alpha$ is bounded there. Put $Y=\|\mathcal C z\|$ and use the first part of (7). Equation (10) gives

$$
Y^2\le C n_z\sqrt{e_z}+Chn_z^2
+CY\sqrt{e_z}+Chn_zY.
\tag{11}
$$

Young's inequality yields $Y^2\le C(n_z\sqrt{e_z}+e_z+hn_z^2)$. If $e_z\le n_z^2$, the $e_z$ term is absorbed by $n_z\sqrt{e_z}$. Otherwise boundedness of $B$ gives the desired estimate directly. The equivalence of $\|Bz\|$ and $Y$ on the fixed annulus proves (7).

## Actual original charge image

The input $Q_\alpha u$ is not assigned a Dirichlet boundary condition. Instead form the actual compact vector

$$
\zeta_\alpha=G\chi Q_\alpha u.
\tag{12}
$$

Interior regularity and the first weak derivative of $G$ make $\zeta_\alpha$ a physical form vector. Using the same charge twice, in the interior, gives

$$
Q_\alpha\zeta_\alpha
=G\chi Lu+[Q_\alpha,G\chi]Q_\alpha u,
\qquad
\|\zeta_\alpha\|\le C\sqrt\varepsilon,
\qquad
q_L[\zeta_\alpha]
\le C(\varepsilon^2+h^2s^2\varepsilon)=O(h^{19/6}).
\tag{13}
$$

The charge product uses only $|\nabla(G\chi)|\le Cs$. It is valid for either original realization. In particular $Q_\alpha u$ need not lie in the domain of the native Hamiltonian.

An initial application of (7), with $\|\zeta_\alpha\|=O(h^{5/6})$, gives

$$
\|B\zeta_\alpha\|\le Ch^{29/24}.
\tag{14}
$$

Apply this same estimate on a fixed enclosing radius and frequency observation that equals one near the support and derivative support of $G\chi$. This permits a second, sharper estimate without circularity. Expand

$$
Q_\alpha(B\zeta_\alpha)
=BG\chi Lu+B[Q_\alpha,G\chi]Q_\alpha u
+[Q_\alpha,B]\zeta_\alpha.
\tag{15}
$$

For the first term, $Lu$ is in the same actual original spectral interval. The accepted balanced constraint estimate therefore gives $\|BG\chi Lu\|\le C\sqrt h\,\varepsilon=O(h^{13/6})$. Move $B$ through the scalar charge commutator in the second term and use (14) on the enclosing observation. Its main term is $O(hs\,h^{29/24})=O(h^{47/24})$. The Clifford coefficient commutator costs at most $Ch\delta\|A\|\,|\nabla(G\chi)|\,\|Q_\alpha u\|$ and is smaller. Finally (8), retaining its three terms rather than its coarse graph consequence, gives
$\|[Q_\alpha,B]\zeta_\alpha\|=O(h^{11/6})$. Consequently

$$
q_L[B\zeta_\alpha]\le Ch^{11/3}.
\tag{16}
$$

Return to the exact pairing (10), with input $\zeta_\alpha$ and with (16) in its first charge term. It gives

$$
\|\mathcal C\zeta_\alpha\|^2
\le Ch^{8/3}
+C(h^{19/12}+h^{11/6})\|\mathcal C\zeta_\alpha\|,
\qquad
\boxed{\ \|B\zeta_\alpha\|\le Ch^{4/3}.\ }
\tag{17}
$$

This second estimate uses the initial bound only on an enclosing observation inside (15). It does not bootstrap an unavailable charge norm of an error.

For the original observed charge, expand $Q_\alpha w=\zeta_\alpha+[Q_\alpha,G\chi]u$. On the enclosing observation the accepted $B$-constraint norm is $O(\sqrt h)$. Moving $B$ through the Clifford multiplier gives

$$
\|B[Q_\alpha,G\chi]u\|
\le Chs\sqrt h+Ch\delta\|A\|s
\le Ch^{5/4}.
\tag{18}
$$

Equations (17)–(18) prove

$$
\boxed{\ \|B Q_\alpha w\|\le Ch^{5/4}.\ }
\tag{19}
$$

The argument retains the original $Lu$ term and works before any charge is projected into an output spectral interval. This is the step that was missing when the preceding commutator row could only be distinguished from the actual descendant charge.

## Transverse energy of the actual image

Put $r_\alpha=Q_\alpha(Bw)/h$ and $\mathbf r=(r_\alpha)_\alpha$. Equation (19) proves the first part of (3). Since the accepted [constraint-image energy estimate](core-diffuse-angular-response.md#actual-constraint-image) is $q_L[Bw]\le Ch^2$, both complete rows are bounded. Hence

$$
\frac{q_L[Bw]}{h^2}
=\frac1{16}\|\mathbf K_2\|^2+O(h^{1/4}).
\tag{20}
$$

Use the preceding notation

$$
R_2=\langle w,x^2w\rangle,\qquad
\phi=\langle w,\Phi w\rangle,\qquad
\upsilon=\langle w,Uw\rangle,
\qquad R_\alpha=c(E(y)e_\alpha).
\tag{21}
$$

The projection $\perp$ is the real Hilbert-space projection off $i(R_\alpha w)_\alpha$ for a charge row and off $(y_jw)_j$ for a gradient column. The exact radial response of $\mathbf K_2$ now gives

$$
\boxed{
\frac{q_L[Bw]}{h^2}
=\frac{(\phi-4\upsilon)^2}{R_2}
+\frac1{16}\|\mathbf K_2^\perp\|^2+O(h^{1/4}).
}
\tag{22}
$$

Thus the transverse response is the actual image energy above its forced radial contribution. For $w=0$ the quotient is defined as zero. The exact signed angular relation from the preceding note becomes the actual-image relation

$$
\boxed{
h^2s^2\bigl(\langle w,\mathscr A w\rangle+\mathcal C_F[w]\bigr)
=\|\bigl(\nabla B\,w\bigr)^\perp\|^2
-\frac1{16}\|\mathbf r^\perp\|^2+O(h^{1/4}).
}
\tag{23}
$$

This identifies the remaining charge response with a definite physical descendant. It does not make the transverse gradient small or give that signed angular form a universal sign.

## Retained constraint on the descendant

Apply (7) to $Bw$, using its accepted norm $O(\sqrt h)$ and energy $O(h^2)$. This gives

$$
\|B^2w\|\le Ch^{3/4},\qquad q_L[B^2w]\le Ch^2.
\tag{24}
$$

The same estimate applied to $m$ in (4), whose norm and energy have these same orders, gives

$$
\|Bv_h\|+\|Bz_h\|\le Ch^{1/4}.
\tag{25}
$$

The actual first charge has a stronger constraint. First apply (7) to $B\zeta_\alpha$ using (16)–(17):

$$
\|B^2\zeta_\alpha\|\le Ch^{19/12}.
\tag{26}
$$

On an enclosing original observation (24) also holds. Move $B^2$ through $[Q_\alpha,G\chi]$; its principal term has norm at most $Chs\,h^{3/4}=Ch^{3/2}$, while the Clifford coefficient commutator is smaller. Together with (26),

$$
\|B^2Q_\alpha w\|\le Ch^{3/2}.
\tag{27}
$$

There are two other terms in the exact identity

$$
B Q_\alpha(Bw)
=B^2Q_\alpha w+[Q_\alpha,B]Bw
+[B,[Q_\alpha,B]]w.
\tag{28}
$$

Equation (8) with input $Bw$ bounds the middle term by $Ch^{3/2}$. Since $[\Phi,U]=0$, Jacobi gives

$$
[B,[Q_\alpha,B]]
=[\Phi,[Q_\alpha,\Phi]]+4[\Phi,[Q_\alpha,U]].
\tag{29}
$$

The accepted balanced double commutator bounds the first term on $w$ by $Ch^{3/2}$. The other term is a Clifford multiplier with norm at most $Ch\delta\|A\|\,\|\nabla U\,w\|=O(h^2)$. Equations (27)–(29) prove the second part of (3). They also directly give

$$
\|B\mathbf K_2\|\le C\sqrt h.
\tag{30}
$$

Thus both the constraint image and its actual first charge inherit the joint multiplication constraint. Under nonvanishing observation each $r_\alpha$ has norm bounded above and below, by the accepted matching-order energy bounds for $Bw$. No form-energy bound for $r_\alpha$, and no iteration through an unregularized second charge, follows here.

## Norm retention

The lower norm follows from an accepted exact radial identity on the same observation, without the new charge bootstrap. The [small-frequency radial uncertainty](core-configuration-frequency.md#radial-mean-on-the-observed-region) gives

$$
2\operatorname{Re}\langle Dw,\mathcal Cw\rangle
=-6h\|x\sqrt Vw\|^2,
\qquad \|Dw\|\le C\sqrt h,
\qquad
\|x\sqrt Vw\|^2\ge cn^2-Ce^{-c\sqrt{Nd}}.
\tag{31}
$$

Since $x\ge x_->0$, this implies $\|Bw\|\ge c\sqrt h\,n^2-Ce^{-c\sqrt{Nd}}$. Conversely the accepted upper bound $\|\mathcal Cw\|\le C\sqrt h$ in the same identity gives a lower bound for $\|Dw\|$. Subtract $hG\chi'u$ from $Dw$ and multiply by $x$. Therefore the normalized images in (4) obey

$$
\boxed{
c n^2-C\sqrt h\le\|v_h\|,\ \|z_h\|\le C.
}
\tag{32}
$$

Their form energies at scale $h$ are bounded. In fact the accepted mean-charge equation, with radial cutoff $x\chi$, and its scalar frequency-cutoff product give

$$
Q_\alpha m=-3h x^2G\chi t_\alpha u+O(h^{5/4}),
\qquad t_\alpha^2=2V,
\qquad
q_{\mathsf A}[v_h]=18\upsilon+O(h^{1/4}),
\qquad q_{\mathsf A}[z_h]\le C.
\tag{33}
$$

Here $q_{\mathsf A}[v_h]=q_L[m]/h^2$. The lower bounds in (32) do not assert that $n$ itself stays positive. They do remove normalization ambiguity once such an observation premise is supplied.

## Weak mean source

Take the smooth radial mean $m_0=x\chi Du$ before the frequency observation. The accepted [strong mean source](core-polar-variance.md#strong-mean-source), with radial cutoff $x\chi$, says

$$
Lm_0+6hB\chi u=\rho_0,
\qquad \|\rho_0\|\le Ch^2,
\qquad \|m_0\|\le C\sqrt h,
\qquad q_L[m_0]\le Ch^2.
\tag{34}
$$

Multiply by $G$ in the form sense. For a physical form test vector $\eta$, the difference of the two quadratic pairings is

$$
q_L(\eta,Gm_0)-q_L(G\eta,m_0)
=\langle Q_\alpha\eta,[Q_\alpha,G]m_0\rangle
-\langle[Q_\alpha,G]\eta,Q_\alpha m_0\rangle.
\tag{35}
$$

For the dual norm associated with $q_L+h\|\cdot\|^2$, equations (34)–(35) give

$$
\begin{aligned}
\|(L+h)^{-1/2}(Lm+6hBw)\|
&\le C\bigl(hs\|m_0\|+hs\,h^{-1/2}\sqrt{q_L[m_0]}
+h^{-1/2}\|\rho_0\|\bigr)\\
&\le Ch^{5/4}.
\end{aligned}
\tag{36}
$$

This notation denotes the bounded dual functional when $Lm$ is not an $L^2$ vector. Dividing the residual by $h^{3/2}$ and using $(1+\mathsf A)^{-1/2}=\sqrt h(L+h)^{-1/2}$ proves (5). Only first derivatives of $G$ appear.

Let $e_h=(1+\mathsf A)^{-1/2}(\mathsf A v_h+6z_h)$. Then

$$
\mathsf A(1+\mathsf A)^{-1/2}v_h
=-6(1+\mathsf A)^{-1/2}z_h+e_h,
\qquad \|e_h\|\le Ch^{1/4}.
\tag{37}
$$

Both displayed main vectors are uniformly bounded: the first uses the form bound in (33). Pairing (37) against any bounded $F(\mathsf A)$ proves (6). The expression involving $\mathsf A^2/(1+\mathsf A)$ there is the quadratic form defined by the left main vector in (37), so no second operator-domain moment is assumed.

## Actual spectral interval

Let $P_I=\mathbf1_I(\mathsf A)$. The accepted radial charge edge, with cutoff $x\chi$, expresses $m_0$ as a charge of a bounded radial Clifford image, plus a term involving $Q_\alpha u$ and an $O(h)$ scalar cutoff term. Multiplying by $G$ adds only $[Q_\alpha,G]$ of norm $O(hs)$. Actual charge-form duality therefore gives

$$
\|P_{[0,\ell]}v_h\|
\le C\sqrt\ell+Ch^{1/4},\qquad 0<\ell\le1.
\tag{38}
$$

This is the localized version of equation (20) of the [radial Clifford source](core-polar-variance.md#radial-clifford-source). It moves a symmetric charge onto a vector in the native spectral range; it does not move the spectral projection through that charge.

Project (5) onto $[0,\ell]$ and use (38). Then

$$
\|P_{[0,\ell]}z_h\|
\le\frac\ell6\|P_{[0,\ell]}v_h\|
+C\sqrt{1+\ell}\,h^{1/4}
\le C\ell^{3/2}+Ch^{1/4}.
\tag{39}
$$

For the upper tail, $q_{\mathsf A}[z_h]\le C$ gives $\|P_{(R,\infty)}z_h\|^2\le C/R$. Equation (37) improves the mean image's upper tail, including its energy. For $R\ge1$,

$$
\begin{aligned}
\|\mathsf A^{1/2}P_{(R,\infty)}v_h\|
&\le C\|(1+\mathsf A)^{-1/2}P_{(R,\infty)}z_h\|
+C\|e_h\|\\
&\le C/R+Ch^{1/4}.
\end{aligned}
\tag{40}
$$

Consequently the absolute two-sided capture bounds are

$$
\boxed{
\begin{aligned}
\|P_{[0,\ell]}v_h\|^2+\|P_{(R,\infty)}v_h\|^2
&\le C(\ell+R^{-3}+h^{1/2}),\\
\|P_{[0,\ell]}z_h\|^2+\|P_{(R,\infty)}z_h\|^2
&\le C(\ell^3+R^{-1}+h^{1/2}),\\
\|\mathsf A^{1/2}P_{(R,\infty)}v_h\|^2
&\le C(R^{-2}+h^{1/2}).
\end{aligned}
}
\tag{41}
$$

If $\liminf\|w\|>0$, (32) permits division by the respective image norms. Choosing $\ell$ small and $R$ large gives relative capture of both images in the same actual interval $[\ell h,Rh]$, with any prescribed fixed loss for sufficiently large rank. The last line also shows that the mean image's leading energy in (33) cannot escape to energies much larger than $h$.

For every Borel set $I\subset[0,R]$, the stronger vector relation behind the spectral comparison is

$$
\boxed{
\|P_I(z_h+\mathsf A v_h/6)\|
\le C\sqrt{1+R}\,h^{1/4}.
}
\tag{42}
$$

On an interval bounded away from zero, this compares their actual spectral components in both directions. In the native Dirichlet case one can read (42) on full eigenspaces, including degeneracy. In the global case it is a statement about spectral projections and measures; it asserts no discrete decomposition.

There is a conditional dimension consequence with no additional spectral construction. If a linear subspace of the original packet obeys $\|G\chi u\|\ge b\|u\|$ for all its vectors and one fixed $b>0$, choose $\ell,R$ in (41) using that $b$. The linear map $h^{-1/2}\mathbf1_{[\ell h,Rh]}(L)BG\chi$ is then bounded below on that subspace for large rank. It is injective into the actual output band. This transports any eventual dimension estimate; it does not bound that output dimension and does not count the mean and constraint images twice.

## Remaining obstruction and source

The transverse charge term has a concrete actual image, a retained multiplication constraint and an identified spectral relation. Its counterpart in (23), the transverse gradient column, still lacks a coercive comparison that would exclude the original packet. The observation probability remains unproved. The charge images $r_\alpha$ have bounded norm and inherited constraint, but their form energies have not been bounded here. Likewise (41) proves tightness of the mean image's energy and of the constraint image's norm, not tightness of the latter's energy. These distinctions prevent an unsupported iteration or a state-count conclusion.

All estimates start on compact physical smooth sections and extend by the accepted form approximation. The original packet has the needed fixed-rank interior regularity. Lipschitz frequency cuts use only first weak derivatives. Charge identities on $\zeta_\alpha$ and the dual calculations use compact interior inputs, never a fabricated Dirichlet condition on $Q_\alpha u$. No orbit and curl terms have been added as independent ordinary kinetic energies.

The derivation uses only accepted notes in this research unit. One existing helper supplied the charge bootstrap and spectral-tail refinements. The parallel negative-descendant route shared the compact same-charge-square interface in (13); its endpoint hypotheses are not used here. No external source, numerical research calculation, other research unit, linked partner derivation, excluded batch material or forum post was used. Unchanged accepted proofs were not independently re-audited.

## Fifty-fourth-batch continuation

The fifty-fourth-batch [charge-band theorem](core-diffuse-charge-band.md) retains a nonzero actual charge component with a compact polarized witness and regularizes it using the original Hamiltonian resolvent. The resulting common-source row has bounded form energy, a controlled energy tail, and a real spectral/form Gram. The raw charge form bound, useful observation probability and output-band upper count remain separate questions.
