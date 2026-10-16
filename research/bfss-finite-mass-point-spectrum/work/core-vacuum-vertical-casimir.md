# The vacuum vertical Casimir and its actual source

## Result

The vertical term from [the actual angular transport identity](core-vacuum-angular-transport.md) can be reduced to the vacuum bundle itself. Let $\mathcal V_{\rm full}(a)$ denote the weighted expectation of $\frac12[q_{\rm full},[C_{\rm orb},q_{\rm full}]]$ on the actual vacuum representative, where $a=\theta^2$. Define the compressed orbit column and its Casimir by

$$
T^0=\Lambda^{\dagger/2}(P_0GP_0),\qquad
C_0=(T^0)^*T^0,
\qquad
\mathcal V_0(a)=\frac12\operatorname{Re}\langle\psi,
a[q^0,[C_0,q^0]]\psi\rangle.
\tag{1}
$$

Then the accepted actual bounds imply

$$
\boxed{\mathcal V_{\rm full}(a)=\mathcal V_0(a)+O(\sqrt h).}
\tag{2}
$$

The pseudoinverse in (1) is understood through the orbit columns. This reduction needs no derivative of the inertia or of its pseudoinverse.

There is a new exact source identity for the surviving term. With $F=q^0+\omega+h/2$, $r_h=(\mathscr D+F)\psi$, put

$$
\mathcal K=[T^0,F],\qquad
Z=hT^0\psi,\qquad \mathcal R=hT^0r_h.
\tag{3}
$$

The column $\mathcal K$ is uniformly bounded. The identity is

$$
\boxed{
\begin{aligned}
h\mathcal V_0(a)={}&-2\operatorname{Re}\langle a\mathcal K\psi,\mathscr DZ\rangle
+\operatorname{Re}\langle a\mathcal K\psi,\mathcal R\rangle\\
&-\operatorname{Re}\langle aZ,\mathcal K r_h\rangle
-\operatorname{Re}\langle(\mathscr Da)Z,\mathcal K\psi\rangle.
\end{aligned}
}
\tag{4}
$$

The last term is retained for a radial observation. The actual inputs give $Z=O(1)$, $\mathscr DZ=O(\sqrt h)$, and $\mathcal R=o(\sqrt h)$, but they do not yet make the right side of (4) $o(h)$. Thus (2)--(4) reduce the remaining problem to an actual source correlation, without proving its disappearance.

A uniform nonzero operator sign on a whole $q^0$ spectral band is unavailable for an algebraic reason: the compression of $[q^0,[C_0,q^0]]$ to any such band has zero trace. A one-sided sign would force that compression to vanish identically. An exact finite BFSS example below also shows that the full vertical operator can have both signs on the negative-endpoint vacuum fiber. In that example the bundle term is identically zero, so its full-space sign changes are active-mode crossings and are not an asymptotic counterexample to (2).

No actual low-energy counterpacket, sign for the surviving term, or $o(1)$ bound has been obtained. The seventieth-batch derivations below are pending independent review.

## Actual input and orbit column

We retain the notation and actual hypotheses of [the strong vacuum source](core-vacuum-angular-gap.md) and [the angular transport identity](core-vacuum-angular-transport.md):

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad
\delta=(Nd)^{-1/2}=hs,\quad s=\sqrt{d/N},\\
\eta=\sqrt{2U}/x^2,\quad \omega=\eta x^3,\quad
q_{\rm full}=\delta\mathcal J(A_n)/\eta,\quad
q^0=P_0q_{\rm full}P_0,\quad F=q^0+\omega+h/2.
\end{gathered}
\tag{5}
$$

All pairings use the logarithmic radial half-density, so $\mathscr D=h\partial_r$, $r=\log x$. The gauge generators $G_a$ contain no factor of $h$. The physical convention is $R_a\cdot\nabla_S\psi=iG_a\psi$, where $R$ is the orbit tangent map. Thus

$$
\Lambda=R^*R,\quad L_\Lambda=\Lambda^{\dagger/2},\quad
U_\Lambda=RL_\Lambda,\quad
P_{\rm vert}=U_\Lambda U_\Lambda^*.
\tag{6}
$$

The map $U_\Lambda$ is a bounded partial isometry. It is used almost everywhere, including when the orbit rank varies. For a physical vacuum section $z$,

$$
\|hT^0z\|=\|hP_{\rm vert}\nabla^0z\|
\le\|h\nabla_Sz\|,
\qquad \nabla^0=P_0\nabla_S.
\tag{7}
$$

In particular (7) is an estimate on physical sections. It is not a uniform $L^2$ operator bound for $T^0$ on arbitrary fibers. The finite inactive Fock factor is retained in full, subject to the original physical constraint.

The actual representative obeys

$$
\begin{gathered}
\|\psi\|+\|h\nabla_S\psi\|=O(1),\quad
\|\mathscr D\psi\|+\|F\psi\|=O(\sqrt h),\quad
\|r_h\|=o(\sqrt h),\\
\|F\mathscr D\psi\|+\|Fr_h\|=O(h),\quad
\mathscr Dr_h=o(h),\quad
j_h[\mathscr D\psi]=o(h^2),\quad j_h[r_h]=O(h^2).
\end{gathered}
\tag{8}
$$

These are actual packet estimates, not assumptions on a radial profile. The full positive angular form, including the $H^{-1}$ completion, has

$$
J_h=h^2P_0(-\Delta_S)P_0+c_h^2P_0-(q^0+3h/2)^2,
\qquad c_h=9/2-h.
\tag{9}
$$

The enclosing cutoff and the fixed good-gap enlargement are as before. The inner nonnegative weight $a=\theta^2$ has bounded size and $\mathscr Da=O(h)$. A purely angular weight has $\mathscr Da=0$. Its angular derivatives do not enter the pointwise orbit identities below.

## Reduction to the vacuum bundle

Gauge covariance of the complete moving vacuum projection gives

$$
R_a\cdot\nabla^0F=i[P_0G_aP_0,F].
\tag{10}
$$

Consequently, with $\mathcal K=[T^0,F]$,

$$
P_{\rm vert}\nabla^0\psi=iU_\Lambda T^0\psi,
\qquad
P_{\rm vert}(\nabla^0F)=iU_\Lambda\mathcal K.
\tag{11}
$$

The columns on the right lie in the initial space of the partial isometry. In a stabilizer direction, the derivative of the equivariant endomorphism is zero, so the corresponding commutator vanishes. Equations (10)--(11) retain the connection on the moving vacuum bundle.

The exact bundle vertical square and current therefore satisfy

$$
\begin{aligned}
&\|P_{\rm vert}(\nabla^0F\,\psi)\|^2
+\operatorname{Re}\langle P_{\rm vert}\nabla^0\psi,
P_{\rm vert}[F,\nabla^0F]\psi\rangle\\
&\hspace{2em}=\|\mathcal K\psi\|^2
+\operatorname{Re}\langle T^0\psi,[F,\mathcal K]\psi\rangle
=\frac12\langle\psi,[F,[C_0,F]]\psi\rangle.
\end{aligned}
\tag{12}
$$

Since $\omega+h/2$ is scalar, the last double commutator equals the one with $q^0$ in (1). The accepted angular transport bounds imply

$$
\|\mathcal K\|_{\rm col}\le C,
\qquad \|[F,\mathcal K]/h\|_{\rm col}\le C.
\tag{13}
$$

In particular $\mathcal V_0(a)=O(1)$ on the actual packet by (7), (12), and (13).

For completeness, the actual comparison with the full vertical term uses three column bounds already established in the angular transport calculation:

$$
\begin{gathered}
\|((\nabla^0F)P_0-(\nabla_SF_{\rm full})P_0)_j\|_{\rm col}
\le C\sqrt h,\\
\|(C_j/h)-(P_0C^{\rm full}_jP_0/h)\|_{\rm col}
\le C\sqrt h,\\
\|h(1-P_0)\nabla_S\psi\|\le C\sqrt h,
\end{gathered}
\tag{14}
$$

where $C=[F,\nabla^0F]$ and $C^{\rm full}=[F_{\rm full},\nabla_SF_{\rm full}]$. The force columns and $C^{\rm full}/h$ are uniformly bounded. Contracting every column with $P_{\rm vert}$ does not increase its norm. The difference of the force squares is therefore $O(\sqrt h)$; the current difference is bounded by the second and third estimates in (14), paired with the actual bounded column $h\nabla_S\psi$. This proves (2). More generally its error is bounded by

$$
C\sqrt h\left(
\|\theta\psi\|^2+
\|\theta\psi\|\,\|\theta h\nabla_S\psi\|
\right).
\tag{15}
$$

No derivative of $P_{\rm vert}$ or $a$ was used in this comparison. In particular a finite full-space sign example need not describe the surviving bundle term.

## Actual orbital source identity

The endomorphisms $T^0$ and $\mathcal K$ depend only on the angular variable. The scalar $\omega$ commutes with $T^0$, and $\mathscr D\mathcal K=0$. Therefore (3) gives the exact descendant relation

$$
(\mathscr D+F)Z=\mathcal R-h\mathcal K\psi.
\tag{16}
$$

Each component of $Z$ is gauge covariant. No component is treated as an independent physical state, and the scalar physical identity $Q_\alpha^2=L$ is not applied to it.

To prove (4), start with the middle expression in (12), multiply by $h$, and move the self-adjoint $F$ between the two factors. Since $F\psi=r_h-\mathscr D\psi$ and $FZ=\mathcal R-\mathscr DZ-h\mathcal K\psi$,

$$
\begin{aligned}
h\mathcal V_0(a)
={}&\operatorname{Re}\langle a\mathcal K\psi,\mathcal R\rangle
-\operatorname{Re}\langle a\mathcal K\psi,\mathscr DZ\rangle\\
&-\operatorname{Re}\langle aZ,\mathcal K r_h\rangle
+\operatorname{Re}\langle aZ,\mathcal K\mathscr D\psi\rangle.
\end{aligned}
\tag{17}
$$

The explicit $h\|\mathcal K\psi\|^2$ terms have canceled. Radial integration by parts in the last term of (17), using $\mathscr D\mathcal K=0$, gives (4). This calculation does not differentiate the inertia in an angular direction. For a general radial weight, the term containing $\mathscr Da$ can be $O(h)$ and cannot be omitted at the target scale.

All columns can be regularized first with

$$
L_{\Lambda,\epsilon}=\Lambda^{1/2}(\Lambda+\epsilon)^{-1}
\tag{18}
$$

in place of $L_\Lambda$. The Gauss bound (7) and the gradient interpretation (11) are uniform in $\epsilon$. Passing to the limit gives the displayed form identities. This avoids a uniform inverse-inertia assumption and does not require a bound for a derivative of the pseudoinverse.

The actual size of the source column is slightly better than a mere bounded native-form estimate. From (9), for either $z=r_h$ or $z=\mathscr D\psi$,

$$
\|h\nabla_Sz\|^2
\le j_h[z]+\|(q^0+3h/2)z\|^2
\le j_h[z]+2\|Fz\|^2+C\|z\|^2.
\tag{19}
$$

Equations (7)--(8) and (19) imply

$$
\boxed{
Z=O(1),\qquad
\mathscr DZ=O(\sqrt h),\qquad
\mathcal R=o(\sqrt h).
}
\tag{20}
$$

These are statements about the original actual source $r_h$ and its physical angular derivative. They do not divide the approximate $q^0$ eigenvalue equation by $h$.

The individual radial correlation in the first term of (4) is still only $O(\sqrt h)$ under these estimates. The two source correlations are $o(\sqrt h)$, and the radial-weight term is $O(h)$. Equation (13) already ensures that their complete combination is $O(h)$; the issue is to improve that combined cancellation to $o(h)$. The available strong descendant equation $\mathscr Dr_h=o(h)$ is only an $L^2$ statement. It does not imply $hT^0\mathscr Dr_h=o(h)$ or an equally strong orbital-form bound. Applying $T^0$ to that error would require precisely an additional source estimate.

Thus (4) identifies a concrete next target: control the actual correlation between the bounded column $\mathcal K\psi$ and the radial derivative of $Z$, together with the two orbital source terms and the displayed observation boundary. It is not sufficient to control the norm of $r_h$ alone.

## Spectral sign criterion

At a fixed configuration, the inactive fiber is finite dimensional. Let $E$ be any spectral projection of $q^0$, and choose a $q^0$ eigenbasis with eigenvalues $\lambda_j$. The matrix of the bundle double commutator is

$$
\left(\frac12[q^0,[C_0,q^0]]\right)_{jk}
=-\frac12(\lambda_j-\lambda_k)^2(C_0)_{jk}.
\tag{21}
$$

In particular

$$
\operatorname{tr}\!\left(E\frac12[q^0,[C_0,q^0]]E\right)=0.
\tag{22}
$$

If this compressed operator has either one-sided sign, it must be zero. Equivalently, $EC_0E$ must commute with $q^0$ restricted to $E$. The criterion also holds in a common invariant physical stabilizer sector. It retains every inactive occupation state in that sector.

This rules out a nonzero uniform sign theorem on an entire negative $q^0$ band. It does not rule out a sign or cancellation selected by the actual differential equations, nor prove that $[C_0,q^0]$ is nonzero on the actual occupied channel. Those are distinct questions. The source identity (4) is one way to address the actual selection without postulating a bandwise operator sign.

## Exact finite BFSS channel

There is a concrete full-space sign obstruction which also illustrates why (2) matters. Take $N=2$, $t_a=\sigma_a/\sqrt2$, and the real bracket $[t_a,t_b]=\sqrt2\epsilon_{abc}t_c$. Choose

$$
n_1=t_1/\sqrt2,\qquad
n_2=t_2/\sqrt3,\qquad
n_3=t_3/\sqrt6,\qquad n_i=0\quad(i>3).
\tag{23}
$$

Writing the three positive coefficients as $a_i$, this configuration has

$$
\eta^2=\frac{11}{12},\qquad
\Lambda=\operatorname{diag}(1,4/3,5/3),\qquad
\lambda_{\min}(H)=1-\frac3{\sqrt{11}}>0.
\tag{24}
$$

Thus the active CAR vacuum and the ordinary inertia inverse are well defined. Choose the first three real gamma matrices as

$$
\begin{gathered}
\gamma_1=X\otimes I_2\otimes I_4,\quad
\gamma_2=Z_2\otimes I_2\otimes I_4,\quad
\gamma_3=J_2\otimes J_2\otimes I_4,\\
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
Z_2=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\end{gathered}
\tag{25}
$$

They extend to a real $Cl_9$ representation. The other gamma matrices do not enter this calculation. All relevant $48$-dimensional one-particle matrices reduce to $12$-dimensional blocks tensored with $I_4$.

Define the active frame and its inactive complement by

$$
\begin{gathered}
A=\sum_{i=1}^3a_i\operatorname{ad}_{t_i}\otimes\gamma_i,
\qquad
E=\begin{pmatrix}a_1\gamma_1\\a_2\gamma_2\\a_3\gamma_3\end{pmatrix},
\qquad B=-\frac s2AE,\quad V=B/\eta,\\
W_f=[E\ V],\quad
\Pi=I-W_f(W_f^{\mathsf T}W_f)^{-1}W_f^{\mathsf T},\\
J_W=W_f\begin{pmatrix}0&-I\\I&0\end{pmatrix}
(W_f^{\mathsf T}W_f)^{-1}W_f^{\mathsf T}.
\end{gathered}
\tag{26}
$$

Exact block matrix multiplication gives

$$
(\Pi A\Pi)^2=-\Pi/2,\qquad
J_W^2=-(I-\Pi),\qquad
J_\pm=J_W\pm\sqrt2\,\Pi A\Pi.
\tag{27}
$$

The two $J_\pm$ are orthogonal complex structures. Their Gaussian states have covariance $I+iJ_\pm$ and belong to the actual negative-endpoint active vacuum $P_0$. For $\mathcal V=\frac12[q_{\rm full},[C_{\rm orb},q_{\rm full}]]$, their exact values are

| Gaussian state | $q^0$ eigenvalue | $\langle\mathcal V\rangle$ |
| --- | --- | --- |
| $J_+$ | $-140/33+4\sqrt{11}/11$ | $32/5445-56\sqrt{11}/1089<0$ |
| $J_-$ | $-140/33-4\sqrt{11}/11$ | $32/5445+56\sqrt{11}/1089>0$ |

The calculation can be reproduced with finite matrix algebra and Wick contraction. With $T_a=\operatorname{ad}_{t_a}\otimes I$, $B_a=[T_a,A]$, $D_a=[A,B_a]$, and $W=\Lambda^{-1}$, the exact operator is

$$
\mathcal V=\frac{\delta^2}{\eta^2}\sum_{a,b}W_{ab}
\left(\mathcal J(B_a)\mathcal J(B_b)
-\frac12\{\mathcal J(T_a),\mathcal J(D_b)\}\right).
\tag{28}
$$

For $C=I+iJ_\pm$ and $\mathcal J(S)=-ic^{\mathsf T}Sc/4$,

$$
\begin{gathered}
m(S)=-\frac i4\operatorname{tr}(S^{\mathsf T}C),\\
\langle\mathcal J(S)\mathcal J(T)\rangle
=m(S)m(T)+\frac18\operatorname{tr}(S^{\mathsf T}CTC^{\mathsf T}).
\end{gathered}
\tag{29}
$$

When using the $12$-dimensional block, the mean is multiplied by $4$ and the covariance trace term is multiplied by $4$ to recover the full representation. Equations (23)--(29) give the displayed radical values by exact arithmetic. The corresponding mixed Gaussian trace on the vacuum fiber is $32/5445$; it is not zero.

The decisive limitation of this example is also exact:

$$
[\Pi A\Pi,\Pi T_a\Pi]=0\quad(a=1,2,3),
\qquad [q^0,P_0G_aP_0]=0,
\qquad [q^0,C_0]=0.
\tag{30}
$$

Hence the bundle vertical operator vanishes identically in this family. The opposite signs in the table come entirely from active-mode crossings of the full operator. They disprove a universal full-space sign even after endpoint-vacuum compression, but do not disprove an actual $o(1)$ result, do not produce a surviving bundle counterchannel, and do not construct a low-energy BFSS packet.

More generally the full operator in (28) is pure Clifford degree four: the scalar contractions of its two terms cancel. It is therefore traceless on the full Fock fiber. A color-invariant Gaussian polarization $I_{\rm color}\otimes\gamma_1\gamma_2$ gives a state $v$ with $G_av=0$, while the noncommuting SU(2) triple gives a nonzero adjoint pair in $q_{\rm full}v$. Thus $\langle v,\mathcal Vv\rangle=\langle q_{\rm full}v,C_{\rm orb}q_{\rm full}v\rangle>0$, and tracelessness supplies a negative direction. The explicit endpoint example above is stronger as a finite fiber statement, but has the active-crossing limitation just described.

## Remaining source question

The horizontal current bound from [the inertia-source interface](core-vacuum-inertia-source.md) remains available on its actual defect boundary. This batch adds neither another scalar forbidden strip nor an assumption that the horizontal kinetic remainder vanishes throughout the surviving region.

For the vertical term, (2) removes active crossings at the actual scale, (22) identifies the obstruction to a nonzero uniform bandwise sign, and (4) gives a source identity using bounded orbit columns. A sufficient and equivalent remaining target, under (2), is that the complete right side of (4) be $o(h)$ for the inner observations required by the angular positive identity. Proving this requires an additional actual correlation estimate or orbital-form source equation. The existing $L^2$ relation $\mathscr Dr_h=o(h)$ and the approximate eigenvalue relation $F\psi=O(\sqrt h)$ do not provide it.

The main unresolved possibility is an actual source selection that makes the Casimir coupling vanish, or a new identity coupling that source to the positive transverse force square. No unselected inactive channel, Gauss term, radial observation boundary, or inverse-inertia cost has been discarded in reaching this formulation.

## Seventy-first-batch continuation

The seventy-first batch proves native bounds for the orbit-force row and column, dimension-uniform radial compression, actual phase-curvature reduction and an angular Ward identity. The relevant radial overlap tends to one; the conditional positive variance has not been transferred at order h. The complete vertical little-oh estimate remains. See [orbit correlation](core-vacuum-orbit-correlation.md).
