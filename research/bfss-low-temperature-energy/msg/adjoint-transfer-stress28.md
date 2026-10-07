# Adjoint transfer and cubic stress

The actual cubic kinetic stress has an exact decomposition containing the second energy-transfer moment of a quadratic adjoint insertion. Its first transfer moment is already \(O(N)\). The new unrestricted adjoint heat comparison controls a Laplace transform on the thermal interval, but does not upgrade that first moment to the required second moment. A finite spectral example proves the failure of this inference even with identical sector partition functions and bounded first moments in both orientations.

The [entry](../ENTRY.md), [problem](../input/problem.md), [full adjoint heat theorem](full-adjoint-charge-heat27.md), [cubic stress source](single-trace-stress-response18.md), [force reduction](../work/quartic-response-force.md), and [physical supercharge reduction](gibbs-stress19.md) fix the conventions and existing inputs. Lacia and the focused heat-insertion collaborator developed the transfer test; both checked the matrix decomposition below. The same collaborator performed the [sole complete source review](adjoint-transfer-stress-review28.md), including every displayed equation and cutoff argument. This is shared development followed by full verification. This note concerns the original full-singlet Gibbs state, complete fermion space, and actual adjoint multiplicity Hamiltonian. It does not assign a charged Gibbs weight to a singlet matrix element.

## Quadratic insertion

Let \(d=N^2-1\), \(\operatorname{Tr}t_at_b=\delta_{ab}\), \(P_0B=B-\operatorname{Tr}(B)I/N\), and \(p_I^a=-i\partial_{x_I^a}\). For each spatial flavor define the equivariant multiplication map and its real coefficient derivative by

\[
\begin{gathered}
A_I(X)=P_0(X_I^2):\mathcal H_s\longrightarrow\mathcal H_a,
\qquad S_I(Y)=DA_I[Y]=X_IY+YX_I-\frac2N\operatorname{Tr}(X_IY)I,\\
C_I(Y)=i[X_I,Y],\qquad
J_I=D(P_0X_I^3),\qquad D_I=x_I\cdot p_I .
\end{gathered}
\tag{1}
\]

The external factor of \(A_I\) is a single adjoint, with no carrier multiplicity in its trace. All original fermion components are acted on identically. The differential operator \(D_I\) is not asserted self-adjoint; its nonnegative square below is \(D_I^*D_I\).

For any traceless Hermitian \(Y\), direct matrix multiplication gives

\[
\begin{aligned}
\|S_IY\|^2
&=2\operatorname{Tr}(X_I^2Y^2)+2\operatorname{Tr}(X_IYX_IY)
-\frac4N[\operatorname{Tr}(X_IY)]^2,\\
\|C_IY\|^2
&=2\operatorname{Tr}(X_I^2Y^2)-2\operatorname{Tr}(X_IYX_IY),\\
\langle Y,J_IY\rangle
&=2\operatorname{Tr}(X_I^2Y^2)+\operatorname{Tr}(X_IYX_IY),\\
\boxed{J_I=\frac34S_I^*S_I+\frac14C_I^*C_I+\frac3N x_I\otimes x_I.}
\end{aligned}
\tag{2}
\]

The last equality is an equality of positive coefficient forms, extended complex linearly when acting on wavefunction derivatives. It retains the traceless projection term. Completeness of the basis also gives

\[
\Delta A_I=0,\qquad
\|DA_I\|_{\rm HS}^2=\frac{2(N^2-4)}N\operatorname{Tr}X_I^2,
\qquad
H_aA_I-A_IH_s=-\frac iN S_Ip_I .
\tag{3}
\]

For the derivative trace, use \(\sum_at_a^2=dI/N\), \(\sum_at_aX_It_a=-X_I/N\), and \(\sum_a[\operatorname{Tr}(X_It_a)]^2=\operatorname{Tr}X_I^2\). The first two unprojected derivative terms contribute \(2(N^2-2)\operatorname{Tr}X_I^2/N\); the trace projection subtracts \(4\operatorname{Tr}X_I^2/N\). The same completeness identity proves the harmonicity. The original scalar potential and the full signed Yukawa operator commute with the scalar entries of this external matrix multiplier, so only the prescribed kinetic coefficient \(1/(2N)\) enters the commutator.

## Actual transfer moment

Fix positive scalar mass and \(\beta\) in a compact positive interval. Let \(H_su_s=E_su_s\), \(H_av_a=E_av_a\), and \(p_s=e^{-\beta E_s}/Z_s\), with full orthonormal eigenbases. Define

\[
Q_{j,I}=\sum_{s,a}p_s
|\langle v_a,A_Iu_s\rangle|^2(E_a-E_s)^j,
\qquad j=0,1,2.
\tag{4}
\]

These are singlet-weighted transfer moments through the actual adjoint spectrum. The first-order moment \(Q_{1,I}\) is a signed spectral integral; its absolute convergence follows from the finite zeroth and second moments established below. The product rule, the original eigenvector equation, and (3) give

\[
\boxed{\begin{aligned}
Q_{0,I}&=\langle\|P_0X_I^2\|^2\rangle_s<\infty,\\
Q_{1,I}&=\frac1{2N}\langle\|DA_I\|_{\rm HS}^2\rangle_s
=\frac{N^2-4}{N^2}\langle\operatorname{Tr}X_I^2\rangle_s
=O_{m,I}(N),\\
Q_{2,I}&=\frac1{N^2}\langle p_IS_I^*S_Ip_I\rangle_s<\infty.
\end{aligned}}
\tag{5}
\]

The first-moment identity is the multiplication IMS identity applied componentwise and summed before physical restriction. In particular it does not use thermal stationarity of an individual charged component. At \(N=2\), \(P_0X_I^2=0\), consistently with the factor \(N^2-4\).

Here is the cutoff justification for every raw quadratic insertion in (3)–(5). The established radial fourth moment and the weighted derivative estimate recorded before (5) in the [force reduction](../work/quartic-response-force.md) are

\[
\langle R^4\rangle_s=O_{m,I}(N^2),\qquad
\mathcal P_1:=\sum_sp_s\int R^2|\nabla u_s|^2
=O_{m,I}(N^4)<\infty,
\qquad R^2=\sum_I\operatorname{Tr}X_I^2.
\tag{6}
\]

Choose a smooth compactly supported radial cutoff \(\chi(R/L)\), equal to one near zero, and set \(A_{I,L}=\chi(R/L)A_I\). Local elliptic regularity and compact multiplication give the commutator identity on each \(u_s\). Its error relative to \(-iS_Ip_I/N\) consists of the removed tail of that expression, a first-order term \(A_I\nabla\chi\cdot\nabla/N\), and the zeroth-order terms \((A_I\Delta\chi+2\nabla\chi\cdot\nabla A_I)/(2N)\). On the escaping cutoff annulus the first-order coefficient has norm at most \(C_NR\), and the zeroth-order coefficient is bounded by \(C_N\). Thus (6) and the probability tail imply convergence of the commutators in the sum of squared norms weighted by \(p_s\). Also \(A_{I,L}u_s\to A_Iu_s\) in \(L^2\). For each eigenvector separately, closedness of \(H_a\) now proves \(A_Iu_s\in\mathcal D(H_a)\) and (3). Spectral completeness and Tonelli give the final line of (5). The cutoff IMS identity converges because its derivative density is bounded by \(C_NR^2\), giving the middle line. This argument assumes no improved weighted derivative order and invokes no cyclicity of an unbounded trace.

## Stress decomposition

The [cubic stress source, (8), (13)](single-trace-stress-response18.md) defines the finite nonnegative thermal form \(K_3=N^{-1}\sum_Ip_IJ_Ip_I\). Substitution of (2) and (5) proves

\[
\boxed{
\langle K_3\rangle_s
=\frac{3N}{4}\sum_IQ_{2,I}
+\frac1{4N}\sum_I\langle p_IC_I^*C_Ip_I\rangle_s
+\frac3{N^2}\sum_I\langle D_I^*D_I\rangle_s.
}
\tag{7}
\]

Every term is nonnegative. The angular expression means the norm square of the coefficient map \(C_Ip_I\), with coordinates placed before momentum. It is not the square of a full operator commutator of matrix-valued \(X_I\) and \(P_I\), which would introduce an unrelated contact term.

Equation (6) already bounds the last term of (7) by \(3\mathcal P_1/N^2=O(N^2)\). The known \(\langle K_3\rangle=O(N^3)\) gives only \(\sum_IQ_{2,I}=O(N^2)\); a stress bound of order \(N^2\) would require \(\sum_IQ_{2,I}=O(N)\) and the angular term of order \(N^2\). The first transfer moment in (5) already has the desired \(O(N)\) rank order for a transfer estimate. Gauss constrains the sum of the nine color angular generators, together with the full fermion generator. It does not replace the displayed sum of their nine squared norms by the square of their sum.

This is a necessary-component diagnostic for bounding the entire positive stress. The alternative signed target \(\langle K_3-B_3\rangle=O(N^2)\), retained in the earlier cubic source, could allow cancellations with the quartic-force term \(B_3\). Equation (7) supplies no bound or obstruction for such a cancellation.

## Heat insertion test

For any bounded operator \(A:\mathcal H_s\to\mathcal H_a\), put \(r=Z_a/Z_s\) and

\[
\begin{aligned}
F_A(t)
&=Z_s^{-1}\operatorname{Tr}_s
\left(e^{-(\beta-t)H_s}A^*e^{-tH_a}A\right)\\
&=\sum_{s,a}p_s|A_{as}|^2e^{-t(E_a-E_s)},
\qquad 0\le t\le\beta,\\
x&=F_A(0)=\langle A^*A\rangle_s,\qquad
F_A(\beta)=r y,\qquad y=\langle AA^*\rangle_a .
\end{aligned}
\tag{8}
\]

Write \(d\nu_A(\omega)=\sum_{s,a}p_s|A_{as}|^2\,d\delta_{E_a-E_s}(\omega)\) for this positive transfer measure. The endpoint traces are finite, and scalar Hölder applied to the positive spectral sum gives its interior finiteness and

\[
F_A(t)\le x^{1-t/\beta}(ry)^{t/\beta}
\le\|A\|^2e^{t\log r/\beta}.
\tag{9}
\]

If \(x>0\) and the first absolute transfer moment is finite, Jensen for the normalized measure in (8) yields

\[
\boxed{
\beta Q_1(A)\ge x\log\frac{x}{ry},
\qquad Q_2(A)=\int\omega^2\,d\nu_A(\omega).
}
\tag{10}
\]

When justified as a right derivative, the second quantity is \(F_A''(0)\); its spectral definition remains valid as a nonnegative extended integral without that justification. The new estimate \(-C\le\log r\le CN^{3/2}\log(100N)\) therefore supplies a lower first-work bound and an upper Laplace bound on the thermal interval. Large positive transfers are exponentially suppressed inside that interval. No upper second-moment bound follows by differentiating (9). For the raw quadratic insertion, (8)–(10) can first be applied to \(A_{I,L}\); no uniform operator norm or charged fourth-radius moment is assumed when removing this cutoff.

## Spectral witness

For \(L\ge1\), take two identical two-dimensional Hamiltonians and a bounded insertion,

\[
H_s=H_a=\begin{pmatrix}0&0\\0&L\end{pmatrix},
\qquad
A=\frac{I+L^{-1/2}\sigma_x}{1+L^{-1/2}}.
\tag{11}
\]

Then \(\|A\|=1\), \(Z_a=Z_s\) at every positive inverse temperature, and the insertion is self-adjoint under the displayed identification of the two spaces. If \(p_0,p_L\) are the common Gibbs weights, both orientations have

\[
\begin{aligned}
x=y&=\frac{1+L^{-1}}{(1+L^{-1/2})^2}\in[1/2,1],\\
0\le Q_{1,s}=Q_{1,a}
&=\frac{p_0-p_L}{(1+L^{-1/2})^2}\le1,\\
Q_{2,s}=Q_{2,a}
&=\frac{L}{(1+L^{-1/2})^2}\ge\frac L4.
\end{aligned}
\tag{12}
\]

The actual mean energies \(Lp_L\) stay bounded and tend to zero as \(L\to\infty\), uniformly on a compact positive temperature interval. Thus exact equality of the heat traces, bounded insertion norm and masses, bounded actual sector mean energies, and bounded first moments in both orientations still permit an arbitrarily large second transfer moment. This example tests only the inference from those data. It is not a BFSS example and does not satisfy or refute the additional BFSS commutator structure.

The bounded investigation therefore closes the proposed use of the unrestricted adjoint heat gap by itself to bound the quadratic transfer moment. Equations (5) and (7) identify an explicit original-Hamiltonian quantity for any stronger insertion estimate. They do not control the combined leading rank defect, produce a rank amplification inequality, improve the single-trace fourth moment, or establish any prescribed thermal limit.
