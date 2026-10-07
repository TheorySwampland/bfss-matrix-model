# Gap-independent word frame

The unitary word frame can be normalized with a derivative bound proportional to \(N\log N/g\), uniformly for every positive inertia threshold \(g\). The logarithm does not involve \(g^{-1}\) or the matrix-norm cap. A fixed finite sample preserves this improvement; only its logarithmic coefficient count depends on those geometric parameters.

The key change is to differentiate the polar frame after subtracting the exact mean Lie rotation \(C_\infty\). The remaining word derivative has centered innovations. Its mixed Gram has an exactly vanishing Haar term, so an absolute mixing accuracy depending only on \(N\) controls the polar derivative. This avoids the gap-dependent error of the earlier finite-boundary connection estimate.

The complete [entry](../ENTRY.md), [normal word proof](unitary-word-normal-derivative25.md), [polynomial sampling proof](polynomial-word-charge-heat25.md), and finalized [anchored heat proof](anchored-block-charge-heat26.md) and [unordered heat proof](unordered-block-charge-heat26.md) were read. The root requested a frame whose derivative cost has no logarithm of the small inertia threshold. Lacia derived the centered mixed-Gram estimate and exact covariant polar calculation. The same existing reviewer checked those identities and supplied the simpler positive Choi-order estimate used below. The completed source received the sole [full-file review](gap-independent-word-frame-review27.md). This is shared development followed by verification, not blind independent discovery.

## Statement

Let \(N\ge2\), \(d=N^2-1\), \(R,g>0\), and

\[
\Omega_{R,g}=\left\{X:\max_{1\le I\le9}\|X_I\|_{\rm op}<R,
\quad \mathcal I_X|_{\mathcal M_N^0}>gI\right\},
\qquad
\mathcal I_X=\sum_I\operatorname{ad}_{X_I}^2,
\qquad \mathcal M_N=M_N(\mathbb C).
\tag{1}
\]

The inertia has no kinetic factor \(1/N\). Matrix inner products are unnormalized Hilbert–Schmidt ones. If (1) is nonempty, there exists a fixed finite list of unitary words and an associated smooth covariant analysis map \(\widehat W(X):\mathcal M_N\to\mathbb C^K\) such that

\[
\boxed{
\begin{aligned}
\widehat W^*\widehat W&=I_{\mathcal M_N},\\
\widehat W(hXh^*)\operatorname{Ad}_h&=\widehat W(X),\qquad h\in SU(N),\\
\sum_{\alpha=1}^{9d}(\partial_\alpha\widehat W)^*
(\partial_\alpha\widehat W)
&\le C\frac{N\log(100N)}g I_{\mathcal M_N},\\
\log K&\le271\log P,\qquad
P=100(3+N+R+R^{-1}+g+g^{-1}).
\end{aligned}
}
\tag{2}
\]

Here \(C\) is an absolute finite constant, independent of \(N,R,g\). No rank-dependent lower bound on \(g\) is imposed. The list is chosen once on the whole region (1), before differentiation. Restriction to \(\mathcal M_N^0\) gives the corresponding adjoint frame. All row estimates hold with arbitrary auxiliary coefficients, including the entire prescribed fermion fiber.

## Parameter

Use the nineteen letters \(I_N,e^{\pm iX_I/R}\), with probabilities \(1/2,1/36,1/36\), and their self-adjoint lazy conjugation channel \(\Phi\). The scalar projection is \(P_0(A)=\operatorname{Tr}(A)I_N/N\). Set

\[
\begin{gathered}
\delta=\frac{\sin^2(1)g}{36R^2},\qquad r=1-\delta,\qquad
M=\left\lceil8\delta^{-1}\log(100N)\right\rceil,\qquad L=2M,\\
\|\Phi-P_0\|_{2\to2}\le r,\qquad
\tau:=r^M\le(100N)^{-8}.
\end{gathered}
\tag{3}
\]

Nonemptiness implies \(g<36R^2\), hence \(0<\delta<1\). Every parameter in (3) is constant under physical coordinate differentiation. The threshold controls the word length through \(\delta^{-1}\), while the requested mixing accuracy \(\tau\) depends only on rank.

For length-\(h\) independent words \(U_w\), write \(S_h=\mathbb E|U_w\rangle\!\rangle\langle\!\langle U_w|\). The established Choi estimate gives

\[
\|S_h-I/N\|\le Nr^h,\qquad
S_M\le\frac{1+N^2\tau}{N}I,\qquad
\frac1{2N}I\le S_L\le\frac3{2N}I.
\tag{4}
\]

The last inequalities follow from \(r^L=\tau^2\). Define the population synthesis and analysis by \(Be_w=\sqrt{p_w}U_w\), \(S=BB^*=S_L\), and \(W=B^*S^{-1/2}\). They satisfy \(W^*W=I\).

## Innovation

For a letter \(u\) and tangent coordinate \(\alpha\), let \(k_{u,\alpha}=(\partial_\alpha u)u^*\). On traceless anti-Hermitian matrices set

\[
\mu_\alpha=\mathbb E_u k_{u,\alpha},\qquad
C_\alpha=(I-\Phi)^{-1}\mu_\alpha,\qquad
D_{u,\alpha}=\partial_\alpha u-[C_\alpha,u].
\tag{5}
\]

The inverse exists on that fixed traceless space. These are the exact \(C_\infty\) and innovations of the normal-word proof. Its orthogonal projection calculation, inverse pairing, and partial traces give

\[
\begin{gathered}
\mathbb E D_{u,\alpha}u^*=0,\qquad
\mathbb E u^*D_{u,\alpha}=0,\\
\sum_\alpha\mathbb E D_{u,\alpha}D_{u,\alpha}^*\le aI,
\qquad
\sum_\alpha\mathbb E D_{u,\alpha}^*D_{u,\alpha}\le aI,
\qquad a=\frac{19N}{18R^2},\\
\sum_\alpha\mathbb E\|D_{u,\alpha}\|_{\rm HS}^2
\le\frac d{2R^2}.
\end{gathered}
\tag{6}
\]

For clarity, the letter tangent map before removing its mean rotation has norm at most \(1/(\sqrt{18}R)\), by Duhamel's formula and the two letters of each spatial matrix. Orthogonal projection preserves this bound. Tracing its positive operator over the letter index and one matrix index gives the two bounds with \(a\); tracing over the \(9d\)-dimensional tangent domain gives the last bound. No inverse gap occurs in (6).

The exact Lie coefficient estimate is

\[
CC^*\le\frac{(I-\Phi)^{-1}}{36R^2}
\le\frac1{36R^2\delta}I,
\qquad
\sum_\alpha\|[C_\alpha,\zeta]\|_{\rm HS}^2
\le\frac{2N}{36R^2\delta}\|\zeta\|_{\rm HS}^2.
\tag{7}
\]

Here \(C\) in \(CC^*\) is the tangent-to-Lie-algebra map with columns \(C_\alpha\), not the absolute constant in (2). The first bound follows from \(\mu\mu^*\le(I-\Phi)/(36R^2)\). The second is the full-matrix adjoint Casimir estimate, whose scalar summand contributes zero. It is valid on all of \(\mathcal M_N\).

## Word moment

For a length-\(h\) word define

\[
F_{w,\alpha}
=\sum_{j=1}^h u_1\cdots u_{j-1}D_{u_j,\alpha}u_{j+1}\cdots u_h
=\partial_\alpha U_w-[C_\alpha,U_w].
\tag{8}
\]

No derivative of \(C_\alpha\) is taken in this identity. The means in (6), applied at an inserted letter, imply

\[
\begin{gathered}
\mathbb E F_{w,\alpha}U_w^*=0,
\qquad \mathbb E U_w^*F_{w,\alpha}=0,\\
\sum_\alpha\mathbb E F_{w,\alpha}F_{w,\alpha}^*\le haI,
\qquad
\sum_\alpha\mathbb E F_{w,\alpha}^*F_{w,\alpha}\le haI,\\
\sum_\alpha\mathbb E\|F_{w,\alpha}\|_{\rm op}^2
\le\sum_\alpha\mathbb E\|F_{w,\alpha}\|_{\rm HS}^2
\le\frac{hd}{2R^2}.
\end{gathered}
\tag{9}
\]

For the two matrix moments, cross terms between distinct insertion positions vanish exactly, by averaging the later letter in \(FF^*\) or the earlier letter in \(F^*F\). Each diagonal term is a unitary transport of a moment in (6). Taking its trace removes the unitary transports and proves the last line using the final bound in (6). Thus that trace grows linearly in \(h\); the earlier deliberately loose \(h^2\) trace bound is unnecessary.

## Choi estimate

Split a length-\(L\) word into independent length-\(M\) halves \(UV\), so \(F_{UV,\alpha}=F_{U,\alpha}V+UF_{V,\alpha}\). Let

\[
\mathcal G=\sum_\alpha\mathbb E
|F_{w,\alpha}\rangle\!\rangle\langle\!\langle F_{w,\alpha}|,
\qquad
T_\alpha=\mathbb E
|F_{w,\alpha}\rangle\!\rangle\langle\!\langle U_w|.
\tag{10}
\]

The positive order for \(S_M\) in (4), conditional expectation over the untouched half, and (9) show that each of the two half-word covariance operators is at most \((1+N^2\tau)MaI/N\). The two-term rank-one operator inequality therefore gives

\[
\mathcal G\le g_F I,
\qquad
g_F=\frac{19L}{9R^2}(1+N^2\tau).
\tag{11}
\]

This uses positive Choi order directly and has no factor involving the inverse mixing gap beyond the length \(L\).

For the mixed operator \(T_\alpha\), the corresponding Haar terms vanish exactly. Write \(\mathsf L_A(Z)=AZ\), \(\mathsf R_A(Z)=ZA\), and \(E_M=S_M-I/N\). The contribution with an innovation in \(U\) is
\(\mathbb E_U\mathsf L_{F_{U,\alpha}}S_M\mathsf L_U^*\).
Its \(I/N\) part is \(\mathsf L_{\mathbb E F_{U,\alpha}U^*}/N=0\). The contribution with an innovation in \(V\) is
\(\mathbb E_V\mathsf R_{F_{V,\alpha}}S_M\mathsf R_V^*\).
Its \(I/N\) part is \(\mathsf R_{\mathbb E V^*F_{V,\alpha}}/N=0\). The order in this last product follows because right multiplication operators compose in reverse order.

Since \(\|E_M\|\le N\tau\), each remainder has operator norm at most \(N\tau\mathbb E\|F_{U,\alpha}\|_{\rm op}\), or the same expression for \(V\). Cauchy–Schwarz in the word expectation, followed by (9), yields the complete operator-row estimate

\[
\left(\sum_\alpha\|T_\alpha\|_{\rm op}^2\right)^{1/2}
\le b_F,
\qquad
b_F=\frac{N\tau\sqrt{dL}}R.
\tag{12}
\]

In particular \(b_F\) grows as \(\sqrt L\), with no additional inverse gap. The estimate controls operator norms before summing over physical coordinates, so it also controls the adjoint family \(T_\alpha^*\).

## Covariant polar derivative

Let \(B_{F,\alpha}e_w=\sqrt{p_w}F_{w,\alpha}\), and \(A_\alpha=\operatorname{ad}_{C_\alpha}\), a skew-Hermitian operator on \(\mathcal M_N\). Equations (8) and (10) give

\[
\partial_\alpha B=A_\alpha B+B_{F,\alpha},\qquad
T_\alpha=B_{F,\alpha}B^*,\qquad
\partial_\alpha S=[A_\alpha,S]+J_\alpha,
\qquad J_\alpha=T_\alpha+T_\alpha^*.
\tag{13}
\]

For \(f(S)=S^{-1/2}\), unitary equivariance of functional calculus implies
\(Df_S([A,S])=[A,f(S)]\). Differentiate \(W=B^*f(S)\), use \(\partial B^*=B_F^*-B^*A\), and cancel these commutator terms. The resulting identity is exact:

\[
\boxed{
\partial_\alpha W+WA_\alpha
=B_{F,\alpha}^*S^{-1/2}
+B^*Df_S[J_\alpha].
}
\tag{14}
\]

The term involving the derivative of the inverse square root is controlled solely by the centered mixed Gram (12). In particular no estimate of \(\partial C_\alpha\) enters (14), and the finite-boundary Berry residual of the earlier proof is not used.

For later sampling, record a bound valid for any finite weighted word family with Gram \(S\) satisfying \(I/(3N)\le S\le2I/N\). Suppose its innovation covariance is at most \(\gamma I\) and its centered mixed-Gram row norm is at most \(b\). The resolvent integral for the inverse square root gives

\[
\|Df_S[J]\|_{\rm op}
\le\frac12(3N)^{3/2}\|J\|_{\rm op},
\qquad
\|B^*\|\le\sqrt{2/N},
\qquad
\left(\sum_\alpha\|J_\alpha\|_{\rm op}^2\right)^{1/2}\le2b.
\tag{15}
\]

Hence the first term in (14) has row bounded by \(3N\gamma I\), and the second has row bounded by \(54N^2b^2I\). Apply the two-term inequality once in (14) and once to subtract \(WA_\alpha\). Using (7) proves

\[
\sum_\alpha(\partial_\alpha W)^*(\partial_\alpha W)
\le\left[12N\gamma+216N^2b^2+
\frac{N}{9R^2\delta}\right]I.
\tag{16}
\]

The population frame obeys this with \(\gamma=g_F\), \(b=b_F\). Because \(\tau\le(100N)^{-8}\), (11)–(12) make its right side at most \(CNL/R^2+CN/(R^2\delta)\). The required rank-only mixing accuracy is sufficient even when \(g\) is arbitrarily small.

## Uniform sampling

Compression uses the established sampling proof with one changed observable. For a single length-\(L\) word sample

\[
S_w=|U_w\rangle\!\rangle\langle\!\langle U_w|,
\qquad
T_{w,\alpha}=|F_{w,\alpha}\rangle\!\rangle\langle\!\langle U_w|,
\qquad
G_w=\sum_\alpha|F_{w,\alpha}\rangle\!\rangle\langle\!\langle F_{w,\alpha}|.
\tag{17}
\]

Their expectations are \(S,T_\alpha,\mathcal G\). The sample remains independent of position. Our length (3) is no larger than the earlier \(2\lceil20\delta^{-1}\log P\rceil\), since \(P\ge100N\). Thus \(P\ge900\), \(\delta^{-1}\le P^4\), and \(L\le P^6\) retain their earlier elementary bounds.

For completeness, the deterministic estimates needed for the net construction remain valid:

\[
\begin{gathered}
\|S_w\|,\ \|T_{w,\alpha}\|,\ \|G_w\|\le P^{30},\\
\operatorname{Lip}(S_w),\ \operatorname{Lip}(T_{w,\alpha}),\ \operatorname{Lip}(G_w)\le P^{40},\\
\|U_w\|_{\rm HS}=\sqrt N,\quad
\|\partial_\alpha U_w\|_{\rm HS}\le P^7,\quad
\|\partial_\beta\partial_\alpha U_w\|_{\rm HS}\le P^{14},\\
\|C_\alpha\|_{\rm HS}\le P^6,\quad
\|\partial_\beta C_\alpha\|_{\rm HS}\le P^{13},\quad
\|F_{w,\alpha}\|_{\rm HS}\le P^8,\quad
\|\partial_\beta F_{w,\alpha}\|_{\rm HS}\le P^{15}.
\end{gathered}
\tag{18}
\]

The local Lipschitz assertions apply between points whose distance is at most \(P^{-10}\). In the required short neighborhoods the norm cap is at most \(1.01R\), the inertia gap is at least \(g/2\), and the channel gap is at least \(\delta/8\), exactly as in the sampling proof. Duhamel differentiation and differentiation of \((I-\Phi)^{-1}\) give the displayed bounds. The product rule for the changed observable \(T_{w,\alpha}\) uses only the bounds for \(U_w,F_{w,\alpha}\) and their first derivatives already displayed. Consequently it satisfies the same loose \(P^{30},P^{40}\) estimates. The small gap enters these polynomial estimates and the sample size, but not the logarithmic factor in the frame derivative.

Choose an internal maximal separated net of mesh \(P^{-141}\). The region lies in the ball of radius \(3\sqrt N R\), so \(\log\#\mathcal N\le P^5\). Draw \(K=\lceil P^{270}\rceil\) independent length-\(L\) words. Applying the scalar bounded-variable concentration inequality to the real and imaginary entries of (17), with entry tolerance \(P^{-100}/2\), gives failure probability at most

\[
4N^4(9d+2)\#\mathcal N\,
\exp[-K/(32P^{260})]<1.
\tag{19}
\]

The net and interpolation argument therefore fixes one deterministic list, allowing repetitions, such that throughout (1)

\[
\begin{aligned}
\|\widehat S-S\|&\le P^{-98},\\
\left(\sum_\alpha\|\widehat T_\alpha-T_\alpha\|_{\rm op}^2\right)^{1/2}
&\le P^{-96},\\
\|\widehat G-\mathcal G\|&\le P^{-98},\qquad
\log K\le271\log P.
\end{aligned}
\tag{20}
\]

As before, conversion from entry errors costs at most \(N^2\) for a matrix and \(\sqrt{9d}N^2\) for the row. The number of sampled entry families is unchanged. No geometry or connectedness of the inertia region is needed beyond the internal net construction.

## Sampled derivative

Let \(\widehat Be_j=U_{w_j}/\sqrt K\), \(\widehat S=\widehat B\widehat B^*\), and \(\widehat W=\widehat B^*\widehat S^{-1/2}\). Then

\[
\frac1{3N}I\le\widehat S\le\frac2NI,
\qquad \widehat W^*\widehat W=I,
\qquad
\widehat\gamma\le g_F+P^{-98},\qquad
\widehat b\le b_F+P^{-96}.
\tag{21}
\]

The innovation identity (8) is true for every selected word, with the same population \(C_\alpha\). Therefore (13)–(16) hold exactly for the sampled matrices and their actual derivatives. There is no comparison between two polar connections and no unrecorded approximation of a normalization derivative. Substituting (21) in (16) gives the explicit estimate

\[
\boxed{
\sum_\alpha(\partial_\alpha\widehat W)^*(\partial_\alpha\widehat W)
\le\left[
12N(g_F+P^{-98})
+216N^2(b_F+P^{-96})^2
+\frac{N}{9R^2\delta}
\right]I.
}
\tag{22}
\]

To simplify it, use \(d<N^2\), \(\tau\le(100N)^{-8}\), and

\[
\frac L{R^2}
\le\frac{576}{\sin^2(1)}\frac{\log(100N)}g+\frac2{R^2}
\le1000\frac{\log(100N)}g,
\qquad
\frac1{R^2\delta}=\frac{36}{\sin^2(1)g}.
\tag{23}
\]

For the second inequality, \(g<36R^2\) and \(\sin1\ge5/6\) suffice. The term containing \(b_F^2\) is at most \(CN^6\tau^2L/R^2\), hence is bounded by a constant times \(NL/R^2\). After the two-term bound on \((b_F+P^{-96})^2\), the remaining sampling allowance is at most \(12NP^{-98}+432N^2P^{-192}\le P^{-95}\). Since \(g\le P/100\), this is at most \(N/g\). Equations (22)–(23) prove the derivative claim in (2), for example with the unoptimized absolute constant \(C=10^6\).

Every selected word transforms covariantly under the original gauge action. Its exact polar normalization has the same covariance, proving the remaining claims in (2). The statement covers the full matrix space, so restriction to the external adjoint and tensoring with the full fermion fiber preserve its operator-row bound.

## Physical use

On a compact equivariant test inside \(\Omega_{R,g}\), the adjoint restriction of \(\widehat W\) maps into \(K\) copies of the original full-singlet space. Its isometry preserves the scalar mass, quartic potential, and complete signed Yukawa form separately. With the original kinetic coefficient \(1/(2N)\), (2) gives, for \(\varepsilon>0\),

\[
T[\widehat W\Psi]
\le(1+\varepsilon)T[\Psi]
+C(1+\varepsilon^{-1})\frac{\log(100N)}g\|\Psi\|^2.
\tag{24}
\]

The value of the absolute constant may be enlarged. Smoothness and the uniform bound extend this map to the whole source Dirichlet form domain at each fixed cap and gap. This step requires neither smoothness of the boundary nor extension of the frame through a zero inertia eigenvalue. The pointwise frame and (24) are the input for an independent adaptive gap and radial assembly; no such global heat conclusion is claimed here.

## Scope

The derivative logarithm is now purely \(\log(100N)\), uniformly for arbitrarily small positive \(g\). The logarithmic coefficient count still depends on \(g^{-1}\) and \(R\) through \(P\). This distinction is essential when using an inverse-inertia form inequality: the coefficient entropy is an additive auxiliary-energy cost, while a factor \(\log(g^{-1})/g\) in the derivative would require a stronger singular form estimate.

The result is a capped exact frame theorem with its complete physical kinetic consequence. It does not itself remove the cap or inertia boundary, prove an inverse-inertia Hardy inequality, control a position-restricted Gibbs trace, or establish an unrestricted charged heat comparison. The prescribed rank, regulator-removal, and low-temperature limits remain outside this source.
