# SU(4) ground mixed current

Date: 2026-10-25. Batch: 104. Status: the actual radial ground cutoff source and ground tails control the double-ground part of the complete two-child current. Exact transport of either ground factor reduces its mixed current to the genuine remaining-child current plus a positive source. The transport source has a selected return even through the entire moving complementary child band; the two ground/low-continuous current sectors also have full selected product responses. The uncapped remaining-child current is kept, as are all opposite currents, physical cut Grams and original source metrics. The unit [entry](../ENTRY.md), current status and next step 5 were read in full.

## Original two-child equation

Keep the original physical field and both residuals:

\[
(H_4-z)u=F=Ar_a+I_{\rm phys}r_s,
\qquad
r_a=M_d^{-1}(\xi-j^\sharp f),
\qquad
r_s=\mathcal S_Af-jM_d^{-1}\xi.
\tag{1}
\]

For the literal \(22\) row write

\[
\begin{gathered}
h_i=H_2^{(i)}=D_i^2,\qquad
K=h_1+h_2+T_Y,\qquad
T_Y=-\tfrac12\Delta_Y,\quad Y\in\mathbb R^9,\\
m=\langle Y\rangle,\qquad
a=J_{22}^*\zeta_{22}u,\\
(K-z)a=S
=J_{22}^*\zeta_{22}F-\Delta_{22}a-\mathcal M_{22}^*g_{22}
+J_{22}^*[H_4,\zeta_{22}]u,\\
\|a\|_{\mathcal V^{\rm out}_{-1}}
+\|S\|_{\mathcal Y_0}\le CN.
\end{gathered}
\tag{2}
\]

The form observation is \((1,D_1,D_2,p_Y)\), with the full physical gauge-invariant child spaces, graded Clifford tensor product and center Clifford spectator. The literal coarse support bounds both child radii by \(Cm\), giving the outer critical norm from the original total norm. In the complete source, the model, fast and global forcing terms have their established positive placements. The original homogeneous localization current has its charge-dual weight-zero bound on the supplied critical field. This gives the stated weight-zero bound for the entire \(S\), without separating its selected inverse.

No original proper/probe column, source coisometry, frame, cut Gram, spectral cap or independent old residual is changed. All auxiliary cuts below act on this already extracted same field.

Choose proper total-physical-radius cutoffs
\[
\theta_i(X_i,Y)=\chi_i\!\left(\frac{|X_i|}{L_im^{\alpha_i}}\right),
\qquad 0<\alpha_i<1,\quad L_i\ge1,
\qquad \Theta=\theta_1\theta_2.
\]
Each \(\chi_i\) is smooth and real, with \(0\le\chi_i\le1\), one near zero and zero beyond a fixed larger radius. The exact complementary equations are
\[
(K-z)\Theta a=\Theta S+[K,\Theta]a,
\qquad
(K-z)(1-\Theta)a=(1-\Theta)S-[K,\Theta]a.
\]
The current \(\mathcal J=[K,\Theta]\) includes both child currents and the complete outer product rule. In particular it includes the mixed zeroth-order term from \(\Delta_Y(\theta_1\theta_2)\).

## Actual ground source input

Let \(G_i=\mathbf1_{\{0\}}(h_i)\) be the entire finite ground space, possibly zero. No existence, uniqueness or chosen ground vector is assumed. The [proper radial ground cutoff](su2-ground-radial-cutoff.md), equations (RC11)–(RC14), gives, for any fixed
\[
0<\mu_i<\tfrac92,\qquad 0<\kappa_i<\tfrac{13}2,
\]
the full physical bounds

\[
\boxed{
\begin{aligned}
\|(1-\theta_i)G_i\|&\le C m^{-\alpha_i\mu_i},\\
\|[h_i,\theta_i]G_i\|&\le C m^{-\alpha_i\kappa_i},\\
\|(\partial_Y^j\theta_i)G_i\|
&\le C m^{-j-\alpha_i\mu_i},\qquad j=1,2.
\end{aligned}
}
\tag{3}
\]

The first two bounds may be taken with uniform little-o tails, but the fixed strict-power bounds suffice here. The last line uses the same ground moment: every outer derivative of the cutoff is supported where \(|X_i|\asymp m^{\alpha_i}\), with size \(m^{-j}\). These bounds concern the complete physical child, not just its scalar retained section.

The Hamiltonian source in (3) is stronger than a generic charge-form current. Its proof uses the actual radial derivative and the twenty-seven-dimensional physical radial Laplacian. In the present source slot it is reflected exactly:
\[
G_i[h_i,\theta_i]=-([h_i,\theta_i]G_i)^*.
\]
Here the right side means the negative adjoint of the entire map \([h_i,\theta_i]G_i\). Thus no derivative of the unknown field is required for this child-current term. The ground itself satisfies \(D_iG_i=0\).

## Ground factor transported through its cut

Focus first on child one and retain the complete other product
\[
K_1=h_2+T_Y,
\qquad v_1=G_1a,
\qquad e_1=G_1(\theta_1-1)a.
\]
These vectors still take values in the full finite \(G_1\) module tensored with the physical second child and the outer space. Since \(G_1\) commutes with \(K\),
\[
(K_1-z)v_1=G_1S.
\]
The ground tail in (3), including the differentiated outer cutoff, gives

\[
\boxed{
\|e_1\|_{\mathcal V^{1,\rm out}_{\alpha_1\mu_1-1}}
\le CN.
}
\tag{4}
\]

Indeed \(D_2\) commutes with the first-child ground tail map. For the outer derivative retain
\[
p_Ye_1
=G_1(\theta_1-1)p_Ya-iG_1(\partial_Y\theta_1)a.
\]
The first term costs \(m^{-\alpha_1\mu_1}\) against the critical graph; the second is one outer power stronger. There is no child-one charge output. This proves (4) for the full remaining-child form.

Set
\[
U_1=G_1[K,\theta_1]a.
\]
The reflected Hamiltonian source in (3) costs \(m^{-\alpha_1\kappa_1}\) against the critical Hilbert component. The outer current is exactly
\[
G_1[T_Y,\theta_1]a
=-G_1(\nabla_Y\theta_1)\cdot\nabla_Ya
-\tfrac12G_1(\Delta_Y\theta_1)a.
\]
Its first term has weight \(\alpha_1\mu_1\), and its second has the stronger weight \(1+\alpha_1\mu_1\). Consequently

\[
\boxed{
\|U_1\|_{L^2_{\sigma_1}({\rm out})}\le CN,
\qquad
\sigma_1=\min\{\alpha_1\kappa_1-1,\alpha_1\mu_1\}.
}
\tag{5}
\]

This is a Hilbert source bound and hence also the indicated form-dual bound. The exact equation of the transported tail is
\[
(K_1-z)e_1=G_1(\theta_1-1)S+U_1.
\]
It keeps the entire source \(S\), including the original global residual metrics. No unproved boundary inverse of that complete right side is needed to establish the direct field bound (4).

## Double-ground current

Project the complete current onto \(G_{12}=G_1G_2\). Its child-one term is reflected onto \([h_1,\theta_1]G_1\), while the other factor \(G_2\theta_2\) stays bounded. The child-two term is symmetric. In the outer current each first derivative of \(\Theta\) carries at least one annular ground tail. The mixed second derivative carries both tails and is stronger. Thus

\[
\boxed{
\|G_{12}\mathcal J a\|_{L^2_{\sigma_{GG}}({\rm out})}
\le CN,
\qquad
\sigma_{GG}
=\min_{i=1,2}\{\alpha_i\kappa_i-1,\alpha_i\mu_i\}.
}
\tag{6}
\]

The child output is exactly the whole finite ground module. Since the original total energy window is a positive compact interval, the remaining inverse is the genuine positive-energy free \(T_9\) inverse. For \(1/2<t<1\), choose \(s\) with \(1/2<s<\min\{t,\sigma_{GG}\}\). The strict free form LAP then gives

\[
\boxed{
\sigma_{GG}>\tfrac12
\quad\Longrightarrow\quad
(K-z)^{-1}G_{12}\mathcal J:
\mathcal V^{\rm out}_{-1}\longrightarrow
\mathcal V^{\rm out}_{-t}
\text{ bounded and norm continuous on each selected side}.
}
\tag{7}
\]

The strict radial exponents permit this condition whenever both \(\alpha_i>3/13\): choose \(\kappa_i<13/2\) close enough that \(\alpha_i\kappa_i>3/2\), and then \(\mu_i<9/2\) with \(\alpha_i\mu_i>1/2\). This threshold is for the stated current alone, not for the rest of the complete physical source.

## Exact mixed current reduction

The identity
\[
G_1\Theta a=\theta_2v_1+\theta_2e_1
\]
is literal: only cutoffs on different child factors are interchanged. Apply the complete remaining-product equation and use the equation for \(e_1\). The source terms containing \(S\) cancel exactly, leaving

\[
\boxed{
\begin{aligned}
G_1\mathcal J a
&=[K_1,\theta_2]v_1+T_1,\\
T_1&=\theta_2U_1+[K_1,\theta_2]e_1.
\end{aligned}
}
\tag{8}
\]

This formulation keeps all mixed outer terms. In particular the derivative of \(e_1\) in its second term includes \(G_1\partial_Y\theta_1\,a\); its contribution is part of the original product current. No isolated derivative is discarded when writing (8).

Multiplication by \(\theta_2\) preserves the source space in (5). The child derivative in \([K_1,\theta_2]e_1\) costs \(m^{-\alpha_2}\) against (4), while the outer derivative is stronger. The charge-form product rule therefore yields

\[
\boxed{
\|T_1\|_{\mathcal Y^{1,\rm out}_{\tau_1}}\le CN,
\qquad
\tau_1
=\min\{\alpha_1\kappa_1-1,
\alpha_1\mu_1+\alpha_2-1\}.
}
\tag{9}
\]

All scalar and zeroth-order companions are included. Swapping the two child labels defines \(K_2=h_1+T_Y\), \(v_2=G_2a\), \(e_2\), \(U_2\), \(T_2\), and
\[
\tau_2
=\min\{\alpha_2\kappa_2-1,
\alpha_2\mu_2+\alpha_1-1\}.
\]
These are actual source exponents for the two ground transports; they are not assigned to the remaining currents \([K_i,\theta_j]v_i\).

## Ground and low continuous sector

Choose the same kind of constant annular cap as in batch 103, now on the remaining child. For a bounded-overlap outer partition \(\sum_R\pi_R=1\), put

\[
\begin{gathered}
Q_{2,R}=\chi\!\left(h_2/(\varepsilon_{2,0}R^{-2\nu_2})\right)(1-G_2),\\
C_{2,R}=(1-G_2)
\left[1-\chi\!\left(h_2/(\varepsilon_{2,0}R^{-2\nu_2})\right)\right],\\
1=G_2+Q_{2,R}+C_{2,R}.
\end{gathered}
\tag{10}
\]

The low cap lies below the positive child gap and keeps the outer on-shell energy in a positive compact interval. These factors are applied after the actual annular current. They are not passed through \(\theta_2\). The notation \(Q_{1,R},C_{1,R}\) is symmetric.

The first term of (8) is a genuine current on the critical field \(v_1\), supported where the second child radius is comparable to \(m^{\alpha_2}\). The source-width theorem in [shrinking child band gain](su4-shrinking-child-band-gain.md), equations (8)–(12), applies to this actual current with nine free spectators: its proof uses the positive outer energy and is unchanged by the finite first-ground module. Put
\[
b_2=2-\delta_2,\qquad 0<\delta_2<\tfrac12,
\qquad s_{Q,2}=b_2(\nu_2-\alpha_2)+\alpha_2-1.
\]
Its capped source has outer weight \(s_{Q,2}\). The second term of (8), capped in the same literal annular slots, preserves the positive source exponent \(\tau_1\): a bounded child spectral multiplier commutes with both remaining graph generators and the outer weight. Hence

\[
\boxed{
\begin{aligned}
&\left\|\sum_R G_1Q_{2,R}\pi_R\mathcal J a\right\|
_{\mathcal Y^{\rm out}_{s_{GQ}}}\le CN,
\qquad s_{GQ}=\min\{s_{Q,2},\tau_1\},\\
&s_{GQ}>\tfrac12
\quad\Longrightarrow\quad
(K-z)^{-1}\sum_RG_1Q_{2,R}\pi_R\mathcal J:
\mathcal V^{\rm out}_{-1}\to\mathcal V^{\rm out}_{-t},
\quad \tfrac12<t<1,
\end{aligned}
}
\tag{11}
\]

with bounded and operator-norm continuous selected limits. The entire ground/low-continuous current is controlled, not just its active ground-child piece. The source in the first line has a common fixed low second-child envelope. Resolving that energy leaves the true positive-energy \(T_9\) form inverse, exactly as in the proved low-child theorem.

The symmetric condition \(\min\{s_{Q,1},\tau_2\}>1/2\) controls the whole low-continuous/ground current. The incoming and outgoing signs use the same source estimate; neither sign is imposed independently on an unknown remainder.

## Moving complementary child retained

The companion [ground unrestricted child return](su4-ground-unrestricted-child-return.md) proves, for any nonnegative physical remaining child \(A\), the full product theorem
\[
(A+T_9-z)^{-1}_\pm:
\mathcal Y^{\rm out}_\sigma\longrightarrow
\mathcal V^{\rm out}_{-t},
\qquad \tfrac12<t<1,\quad \sigma>2-t,
\]
with operator-norm continuous selected limits. The strict source weight pays the outer zero-energy fiber as well as all other child energies. No child threshold trace or free-position replacement is involved.

The source operator
\[
\mathcal C_{2,\nu}T_1
:=\sum_R C_{2,R}\pi_RT_1
\]
preserves the source weight \(\tau_1\). To check the domain, localize a complete graph-dual representation of \(T_1\); each constant annular \(C_{2,R}\) commutes with \(D_2,p_Y\), preserves the outer support and has uniformly bounded norm. The derivative terms of the partition remain in the representation. Consequently

\[
\boxed{
\tau_1>2-t
\quad\Longrightarrow\quad
(K_1-z)^{-1}_\pm\mathcal C_{2,\nu}T_1
\in\mathcal V^{1,\rm out}_{-t},
\qquad
\|\cdot\|\le CN,
}
\tag{12}
\]

with the corresponding bounded and norm-continuous operator. This includes all child energies above the moving cutoff, every retained positive point, and the outer zero-energy fibers. It does not use a fixed high-child gap. The symmetric statement holds for \(T_2\).

For the complete complementary current the exact nonreal identity is

\[
\boxed{
\begin{aligned}
&(K-z)^{-1}\sum_RG_1C_{2,R}\pi_R\mathcal J a\\
&\quad=(K_1-z)^{-1}
\sum_RC_{2,R}\pi_R[K_1,\theta_2]v_1
+(K_1-z)^{-1}\mathcal C_{2,\nu}T_1.
\end{aligned}
}
\tag{13}
\]

The natural ground embedding on the right is understood. The second term now has the selected domain (12). The first term remains the actual reduced-current response from \(v_1=G_1a\), with its inherited nonreal realization. Its raw source only has the outer placement \(\mathcal Y_{\alpha_2-1}^{1,\rm out}\); (12) is not applied to it. The broad complement is therefore advanced by an exact controlled transport, not declared closed. This distinction is unchanged if an original adjacent child projection is retained in every source slot.

## Exact paired source and field passage

Ground projection of the complete interior equation gives
\[
(K_1-z)G_1\Theta a
=G_1\Theta S+G_1\mathcal J a.
\]
Using (8), this is exactly the equation of
\[
G_1\Theta a=\theta_2v_1+\theta_2e_1,
\]
where the first term has complete source
\(\theta_2G_1S+[K_1,\theta_2]v_1\). The second has its own entire source

\[
\boxed{
(K_1-z)(\theta_2e_1)
=\theta_2G_1(\theta_1-1)S+T_1.
}
\tag{14}
\]

The right side is kept together in this identity. The direct field estimate (4), followed by multiplication by \(\theta_2\), already makes the passage error regular whenever \(\alpha_1\mu_1\ge1-t\). It does not assign separate selected domains to every term of (14).

The complementary original field has current \(-\mathcal J a\). Applying the same ground projection, same annular partition and same \(G,Q,C\) factors makes every term in (8), (11) and (13) occur with the opposite sign there. Thus these currents cancel before a reconstruction or inverse is estimated. The complete forcing \(S\), its original Grams and both global residuals remain in each paired equation. No source is replaced by a freely chosen lower-rank forcing.

In particular this passage does not identify \(v_1\) with an independently chosen outgoing solution of \(h_2+T_9\). Its actual equation is \((K_1-z)v_1=G_1S\), inherited from (2). The remaining response in (13) continues to depend on this same field.

## Ground cut Gram

On the complete ground module retain the actual auxiliary Gram
\[
\Gamma_i(Y)=G_i\theta_i^2G_i.
\]
Its defect is positive and has two tail factors:

\[
\boxed{
0\le G_i-\Gamma_i\le G_i,
\qquad
\|G_i-\Gamma_i\|\le C m^{-2\alpha_i\mu_i},
\qquad
\|\partial_Y^j\Gamma_i\|
\le C m^{-j-2\alpha_i\mu_i},\quad j=1,2.
}
\tag{15}
\]

The value bound follows from the quadratic form of \(G_i(1-\theta_i^2)G_i\). Each differentiated term is supported on the annulus and pairs two complete ground tails; the coefficients cost \(m^{-j}\). These are norm bounds on the full finite ground space, not only diagonal expectations.

For sufficiently large \(m\), \(\Gamma_i\) is invertible on its ground module and its exact positive inverse square root differs from the identity by \(O(m^{-2\alpha_i\mu_i})\). Its first two derivatives retain the bounds in (15), by bounded functional calculus around the positive identity. If the auxiliary cut ground column is normalized, these exact Gram factors and their derivatives must therefore remain in the column. In particular a matrix-valued connection is not declared zero. A fixed bounded outer core retains the actual finite Gram instead of this asymptotic inverse construction.

Equation (15) supplies a controlled ground part of the cut transport; it is not permission to replace an original full source Gram, a cross-channel entry, or \(M_d\) by the identity. The direct passage error (4) has one ground-tail power, while (15) has two; those rates are not interchanged.

## Concrete sector gain and retained equation

One common admissible choice is
\[
\alpha_1=\alpha_2=\tfrac35,\qquad
\mu_1=\mu_2=4,\qquad
\kappa_1=\kappa_2=6,\qquad
t=\tfrac45.
\]
It gives
\[
\sigma_{GG}=\tfrac{12}5,\qquad
\tau_1=\tau_2=2>2-t=\tfrac65.
\]
For \(b_1=b_2=7/4\), \(\nu_1=\nu_2=6/5\), the remaining low-current source exponent is \(s_{Q,i}=13/20>1/2\). Hence the double-ground and both ground/low-continuous current sectors have full selected regular output. The ground transport errors also have selected regular output throughout both moving complementary sectors, by (12).

Together with the accepted double-continuous result, this controls four entries of the exact annular \((G_1+Q_{1,R}+C_{1,R})(G_2+Q_{2,R}+C_{2,R})\) current decomposition. The two entries with one ground and one \(C\) factor are reduced by (13) to their actual single remaining-child currents plus controlled errors. Entries with \(Q_1C_2\), \(C_1Q_2\), or \(C_1C_2\) are not given a new estimate here.

All statements begin on the actual nonreal physical cores. The source operators just proved are bounded on the stated critical input. Strong convergence of that input gives strong convergence of their positively weighted sources and, through the selected inverse, of the regular responses. Weak critical convergence gives weak selected responses using the reflected bounds. Complete field equations additionally retain the established convergence requirements on the entire original source \(S\). No weak-to-strong inference is made.

The untouched deeper row still has

\[
\boxed{
\begin{aligned}
K_{31}&=H_3+T_9,\qquad a_{31}=J_{31}^*\zeta_{31}u,\\
(K_{31}-z)a_{31}
&=J_{31}^*\zeta_{31}F-\Delta_{31}a_{31}
-\mathcal M_{31}^*g_{31}+J_{31}^*[H_4,\zeta_{31}]u.
\end{aligned}
}
\tag{16}
\]

Although the companion positive-source product theorem allows an arbitrary nonnegative child, no such stronger source placement has been supplied for all terms of (16). No SU(3) threshold density, ground trace, scalar replacement or complete \(31\) closure is assumed. Original common-refinement Jacobi, density and Clifford maps keep their literal positions; any ground projection transported across one still requires its exact comparison. The remaining reduced moving-complement currents and the full joined global extraction remain open.
