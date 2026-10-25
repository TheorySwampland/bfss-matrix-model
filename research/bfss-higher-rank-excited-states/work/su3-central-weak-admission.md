# SU(3) central weak admission

Date: 2026-10-25. Batch: 107. The remaining central weak source is not small as an operator on physical inputs. At every tested energy, the literal weak column admits an isometric physical input space of dimension at least \(2^{51}\), with error below \(1/8\). Its already defined central part has at least that many singular values above \(3/4\). This is an actual admission obstruction to discarding the weak source from its offset Gram. It is not a lower bound on the normalized resolvent response and does not identify the constructed input space with a complete radiation range.

The research [entry](../ENTRY.md) was read fully, together with the latest first next step in [status](../STATUS.md). The unchanged source and local band are those of [transmission spectral window](su3-transmission-spectral-window.md); the weak projection and central interval are those of [weak source localization](su3-weak-source-localization.md). The physical construction uses the accepted regular coefficient and cube geometry in [high energy return scale](su3-high-energy-return-scale.md), the compact correction in [complete singleton radiation](su3-complete-singleton-radiation.md), and the Gaussian normalization in [numerical regular charge graph](su3-numerical-regular-charge-graph.md). The commutator ratio is the globally Lipschitz function of [coercive observation reduction](su3-coercive-observation-return.md). No old coefficient estimate is recalculated. These deductions await independent review.

## Unchanged source

Write

\[
\begin{gathered}
p=1+M,\quad M\ge1,\quad E\in[M/2,M],\quad a_E=\sqrt E,\qquad
L=2^{4835}p,\quad \Omega=B_{2L},\quad D=H_\Omega^D,\\
s=2^{40}+8\log(2p),\qquad t=L^2/(2s),\qquad
\omega=\sqrt2s/L,\qquad w_M=4s\sqrt M/L,\\
A=\mathbf1_{\{\rho<L\}}\mathbf1_{\{\rho<R\}\cup\{q<a_M\}},\quad
R=2^{800}p,\quad a_M=2^{-388}\sqrt{\log(2p)/p}.
\end{gathered}
\tag{1}
\]

Here \(q=\kappa/\rho\) is \(4\)-Lipschitz and vanishes on commuting tuples. Keep exactly

\[
\begin{gathered}
\Pi=\mathbf1_{[(a_E-\omega)^2,(a_E+\omega)^2]}(D),\qquad
\Lambda=D|_{\operatorname{Ran}\Pi},\qquad J_\Omega=e_\Omega|_{\operatorname{Ran}\Pi},\\
F=f_{E,t}(\Lambda),\quad K=(\Lambda-E)/w_M,\quad
\mathcal R=\Pi r_\Omega A,\quad G_A=\mathcal R\mathcal R^*,\quad
W=KFG_AFK,\\
d_s=(16\sqrt s)^{-1},\quad
\pi_{\rm vis}=\mathbf1_{[d_s^2,\infty)}(W),\quad
\pi_{\rm weak}=1-\pi_{\rm vis},\quad
P_{\rm vis}=J_\Omega\pi_{\rm vis}J_\Omega^*,\\
\mathcal C=J_\Omega F\mathcal R,\qquad
\mathcal C_{\rm weak}=(1-P_{\rm vis})\mathcal C.
\end{gathered}
\tag{2}
\]

The complete physical band and all of its multiplicities remain in (2). The existing central source is

\[
\begin{gathered}
r_M=2^{14}+5\log(2p),\qquad
\Delta_M=4\sqrt{2sr_M/3}\,\sqrt M/L,\\
\mathcal C_0
=e_\Omega\mathbf1_{\{|D-E|\le\Delta_M\}}r_\Omega\mathcal C_{\rm weak},
\qquad
\|\mathcal C_{\rm weak}-\mathcal C_0\|
\le\epsilon_{\rm en}=2^{-23628}p^{-4}.
\end{gathered}
\tag{3}
\]

The last estimate is accepted from the localization input. Its spectral projector acts after the weak projection and is not commuted through it.

## Physical coefficient space

Set

\[
\ell=L/8,\qquad b_\square=L/64,\qquad
N=\left\lfloor\frac{\sqrt s}{2^{18}}\right\rfloor\ge4.
\tag{4}
\]

In an orthonormal Cartan basis, choose the center's two coordinate vectors in \(\mathbb R^9\) to be orthogonal and have equal length, with total radius \(3L/8=3\ell\). All three root lengths there equal that radius. Take an eighteen-dimensional cube of side \(b_\square\) about it. Its displacement from the center is at most \(\sqrt{18}L/128<L/30\); the root-length Lipschitz bound of two therefore gives every root length greater than \(L/4\), while \(r<L/2\). Thus its root ratios exceed \(1/2\), and its radial support lies in \(2\ell<r<4\ell\). Nonidentity Weyl images of the isotropic center have separation at least its radius, so these cubes are disjoint. Let \(\mathscr B_N\) be the span of all product Dirichlet sine modes whose eighteen indices lie between \(1\) and \(N\), zero extended outside the cube. This is a whole coefficient space of dimension \(N^{18}\); arbitrary linear combinations are allowed.

Choose a Cartan momentum \(\xi_E\) with \(|\xi_E|=\sqrt{2E}\). The complete positive eigenspace \(V_+(\xi_E)\) of the free charge symbol \(S(\xi_E)\) has dimension \(2^{15}\). Define

\[
\mathscr K_{M,E}=\mathscr B_N\otimes V_+(\xi_E),\qquad
d_{M,E}=\dim\mathscr K_{M,E}=2^{15}N^{18}\ge2^{51}.
\tag{5}
\]

Multiplication by \(e^{i\xi_E\cdot A}\), followed by the exact Weyl extension over the disjoint cubes and its normalization, defines an isometric coefficient map \(T:\mathscr K_{M,E}\to L^2(\mathbb R^{18};\mathscr F_{32})^W\). The free charge identity and the Dirichlet eigenvalue bound give the operator estimates

\[
\boxed{
\|(S-a_E)T\|
\le\frac{3\pi N}{b_\square}
=\frac{192\pi N}{L}
<\frac{2^{10}N}{L},\qquad
\|T\|_{L^2\to\mathcal V_S}\le2\sqrt p.
}
\tag{6}
\]

Indeed \(S^2=-\tfrac12\Delta_A\), so the squared error is at most one half of the Dirichlet gradient norm squared. This calculation holds for every mixture of the envelope modes and all \(2^{15}\) symbol eigenspinors. Zero extension is in the first-order domain; no second derivative at a cube face is invoked.

## Energy-shifted compact lift

The compact regular lift must be shifted at the tested charge energy. Its unshifted identity \(Q(J+Z)f-JSf=\mathcal Bf\) would leave the term \(-a_EZf\) in a charge residual. The coarse estimate for that term does not have the \(L^{-1}\) behavior required uniformly as \(M\to\infty\).

Fix one original self-adjoint physical charge \(Q\), with \(Q^2=H_3^{\rm phys}\), and its free Cartan charge \(S\). Use the accepted regular construction with \(\delta=1/16\) on the annulus \(\ell<r<5\ell\), all root ratios greater than \(\delta\), and fast radius less than one. Denote its isometric vacuum map by \(J_{\rm reg}\), and write

\[
P=J_{\rm reg}J_{\rm reg}^*,\quad P^\perp=1-P,\quad
B=P^\perp QJ_{\rm reg},\quad U=J_{\rm reg}^*QP^\perp,\quad
C=P^\perp QP^\perp,\quad
\Delta=J_{\rm reg}^*QJ_{\rm reg}-S.
\tag{7}
\]

The minimal complementary charge has the accepted gap \(\lambda_\ell=\sqrt\ell/16\), and \(\|w\|_{D(Q)}\le3\|Cw\|\). Since \(a_E\le\lambda_\ell/2\), the closed symmetric operator \(C_E=C-a_E\) obeys

\[
\|C_Ew\|\ge\frac{\sqrt\ell}{32}\|w\|,
\qquad
\|w\|_{D(Q)}\le6\|C_Ew\|.
\tag{8}
\]

Let \(G_E\) be its inverse on its closed range, extended by zero on \(\ker C_E^*\). Apply the same three nested compact collars to \(-G_EBf\). Their commutators are unchanged because the shift is scalar. The cokernel identity is now \(C_E(\xi v)=P^\perp[Q,\xi]v\) for \(v\in\ker C_E^*\); thus the cokernel is retained exactly as in the compact input. Replacing its gap by \(\sqrt\ell/32\) gives, for the trimmed correction \(Z_Ef\in\operatorname{Ran}P^\perp\),

\[
\begin{aligned}
\|Bf+C_EZ_Ef\|
&\le2^{60}\ell^{-3/2}\|Bf\|,\\
\|Z_Ef\|&\le2^5\ell^{-1/2}\|Bf\|,\qquad
\|Z_Ef\|_{D(Q)}\le8\|Bf\|.
\end{aligned}
\tag{9}
\]

For the first constant, the original collar expression is

\[
\frac{2^{16}}{\ell(\sqrt\ell/32)}
+3\left(\frac{2^{12}}{\sqrt\ell/32}\right)^3
<2^{60}\ell^{-3/2}.
\]

The accepted bounds \(\|Bf\|\le2^{88}\ell^{-1}\|f\|_{\mathcal V_S}\), \(\|\Delta f\|\le2^{88}\ell^{-5/2}\|f\|_{\mathcal V_S}\), and \(\|Uw\|\le2^{88}\ell^{-3/2}\|Qw\|\) now yield

\[
\boxed{
\begin{aligned}
\|Z_Ef\|&\le2^{96}\ell^{-3/2}\|f\|_{\mathcal V_S},\\
(Q-a_E)(J_{\rm reg}+Z_E)f
&=J_{\rm reg}(S-a_E)f+\mathcal E_Ef,\\
\|\mathcal E_Ef\|&\le2^{188}\ell^{-5/2}\|f\|_{\mathcal V_S}.
\end{aligned}
}
\tag{10}
\]

The exact remainder is \(J_{\rm reg}(\Delta f+UZ_Ef)+(Bf+C_EZ_Ef)\). The three coefficients are bounded by \(2^{88}\), \(2^{179}\), and \(2^{148}\), respectively. No derivative of this remainder and no second application of the charge is used.

The correction has the same support as the compact input: \(3\ell/2<r<9\ell/2\), root ratios greater than \(3\delta/2\), and fast radius less than \(15/16\). Its physical support is strictly inside \(B_L\), and hence is compactly contained in \(\Omega\).

Put \(U_0=(J_{\rm reg}+Z_E)T\) and normalize its Gram on the coefficient space:

\[
U_{M,E}=U_0(U_0^*U_0)^{-1/2},\qquad
U_{M,E}^*U_{M,E}=1.
\tag{11}
\]

This is well defined because \(J_{\rm reg}^*Z_E=0\) gives \(U_0^*U_0=1+T^*Z_E^*Z_ET\ge1\). The normalization contracts the coefficient space and preserves support. Equations (6) and (10), with \(\ell=2^{4832}p\), prove

\[
\boxed{
\|(Q-a_E)U_{M,E}\|\le\varepsilon,
\qquad
\varepsilon=\frac{2^{11}N}{L}
\le\frac{2^{-7}\sqrt s}{L}.
}
\tag{12}
\]

For example the extra term in (10) is at most \(2^{189}\sqrt p\,\ell^{-5/2}<2^{-100}/L\), leaving ample margin in (12).

## Admission by the original valley observation

Every commuting foot has \(q=0\), so \(q(A+Y)\le4|Y|\). On the coefficient support, the least fast frequency is at least \(m=\ell/8\). The normalized cut product Gaussian has

\[
\int e^{m|Y|^2/2}|\chi_A(Y)|^2\,dY\le2^{25}.
\tag{13}
\]

Here the uncut product has forty-eight real coordinates and contributes at most \(2^{24}\); the fixed cutoff normalization costs at most two at this radius. The physical half-density has already been included in \(J_{\rm reg}\). Thus, uniformly over all coefficient mixtures,

\[
\begin{aligned}
\|(1-A)J_{\rm reg}T\|
&\le2^{13}\exp(-m a_M^2/64)\\
&\le2^{13}\exp\bigl(-2^{4047}\log(2p)\bigr),\\
\|Z_ET\|&\le2^{97}\sqrt p\,\ell^{-3/2}
=2^{-7151}p^{-1}.
\end{aligned}
\tag{14}
\]

No derivative of \(A\) is taken. The correction's entire norm pays its possible failure of the low-commutator condition. Since all supports lie in \(B_L\), (11)--(14) imply the actual admission estimate

\[
\boxed{\alpha:=\|(1-A)U_{M,E}\|\le2^{-200}.}
\tag{15}
\]

## Minimal charge and the weak projection

The charge estimate (12) is converted to local spectral information without asserting an \(L^2\) Hamiltonian residual. Let \(Q_{\min}\) be the original charge with minimal closure in \(\Omega\), so \(D=Q_{\min}^*Q_{\min}\). The compactly supported range of \(r_\Omega U_{M,E}\) belongs to both charge domains, and the two actions agree there. The doubled operator

\[
\mathbb Q=
\begin{pmatrix}0&Q_{\min}^*\\Q_{\min}&0\end{pmatrix}
\quad\hbox{on }D(Q_{\min})\oplus D(Q_{\min}^*)
\tag{16}
\]

is self-adjoint. Its square has \(D\) as its first block; its second block is not identified with \(D\). On the column \(V=(r_\Omega U_{M,E},r_\Omega U_{M,E})/\sqrt2\), one has \(\|(\mathbb Q-a_E)V\|\le\varepsilon\).

For \(g(x)=f_{E,t}(x^2)\), the accepted explicit filter gives \(g(a_E)=1\) and \(\sup|g'|<2\sqrt t\). Let \(\chi(x)=\mathbf1_{\{||x|-a_E|\le\omega\}}\). Since \(\omega\sqrt t=\sqrt s\ge1\),

\[
|1-g(x)\chi(x)|\le2\sqrt t\,|x-a_E|,
\qquad
|(x^2-E)\chi(x)|\le(2a_E+\omega)|x-a_E|.
\tag{17}
\]

Spectral calculus for (16), followed by extraction of its first block, gives

\[
\begin{aligned}
\|(f_{E,t}(D)\Pi-1)r_\Omega U_{M,E}\|
&\le\frac{2L}{\sqrt s}\varepsilon,\\
\|K\Pi r_\Omega U_{M,E}\|
&\le\frac{\sqrt2(2a_E+\omega)}{w_M}\varepsilon.
\end{aligned}
\tag{18}
\]

In particular (18) is valid for the zero-extended Dirichlet envelope modes; it does not square their charge residual.

The source Gram is kept in its literal order. The spectral inequality \(\pi_{\rm vis}\le d_s^{-2}W\), with \(\|\mathcal R\|\le1\) and \(\|F\|\le9/8\), implies

\[
\begin{aligned}
\|P_{\rm vis}U_{M,E}\|
&\le d_s^{-1}
\|\mathcal R^*FK\Pi r_\Omega U_{M,E}\|\\
&\le\frac{18\sqrt2\sqrt s(2a_E+\omega)}{w_M}\varepsilon
\le\frac{13L}{\sqrt s}\varepsilon.
\end{aligned}
\tag{19}
\]

The final inequality uses \(a_E\le\sqrt M\) and \(\omega/a_E<1/64\). No lower bound on \(G_A\) and no commutation of \(G_A\), \(K\), or either weak/visible projection appears.

The original observation loss (15) and (18) give \(\|\mathcal C U_{M,E}-U_{M,E}\|\le(9/8)\alpha+2L\varepsilon/\sqrt s\). Finally use the exact identity

\[
\mathcal C_{\rm weak}U_{M,E}-U_{M,E}
=(1-P_{\rm vis})(\mathcal C U_{M,E}-U_{M,E})
-P_{\rm vis}U_{M,E}.
\]

The resulting actual operator estimate is

\[
\boxed{
\|\mathcal C_{\rm weak}U_{M,E}-U_{M,E}\|
\le\frac98\alpha+\frac{15L}{\sqrt s}\varepsilon
\le\frac98\,2^{-200}+\frac{15}{128}
<\frac18.
}
\tag{20}
\]

## Central admission obstruction

Since \(U_{M,E}\) is an isometry, (20) gives a lower singular-value bound on the entire constructed input space, not just one selected vector:

\[
\boxed{
\|\mathcal C_{\rm weak}U_{M,E}v\|\ge\frac78\|v\|,
\qquad
\|\mathcal C_0U_{M,E}v\|\ge\frac34\|v\|,
\qquad v\in\mathscr K_{M,E}.
}
\tag{21}
\]

The second inequality uses only the already accepted tail in (3). Consequently \(\mathcal C_{\rm weak}\) has at least \(d_{M,E}=2^{15}N^{18}\) singular values at least \(7/8\), and \(\mathcal C_0\) has at least that many singular values at least \(3/4\). In particular the actual central Dirichlet interval contains at least \(d_{M,E}\ge2^{51}\) states counted with multiplicity. The full band was retained throughout; this count follows from injectivity of the constructed admission map rather than from an assumed local spectral density.

Equations (20)--(21) rule out replacing the remaining central weak source by a small source-norm error. They also rule out that proposed conclusion uniformly in growing energy: \(N=\lfloor\sqrt s/2^{18}\rfloor\) grows with \(M\). Exact levels at \(\Lambda=E\) are allowed throughout, as is arbitrary mixing with them by the original source Gram.

This result does not give a lower bound on \(\|\zeta(H-E-i\zeta)^{-1}\mathcal C_0\|\) at the unchanged height. The charge width in (12) is much larger than that height, and an admitted source can still have a small normalized response after propagation. The regular geometric construction also does not establish that these compact inputs lie in the already constructed singleton radiation range. Both points require the actual physical propagation or incidence argument.

For the joined valley problem the source remains literally \(b\mathcal C_{\rm weak}+\mathcal N\mathcal C_{\rm weak}\), and likewise after the central projector. Its full transmission cancellation is not replaced by a separate bound on either summand. The binary child spectrum, other ordinary labels, all unknown point branches and the complementary physical input space remain unrestricted. The unresolved task is therefore to control the full response on this substantial admitted central space and its complement, rather than to infer their small admission from the weak offset Gram.
