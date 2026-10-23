# Clustered Brownian minor

The exact Brownian representation of \(e^{uC/n}\), at a holonomy contained in an arc of length \(L<\pi\), admits an integrable positive majorant for its normalized spin trace and its fixed fermion-insertion numerators. Its expectation is bounded by \(\exp(K_L u n^2)\), uniformly in a temporal approximation. The estimate retains the Itô drift and remains valid when the pathwise spin trace vanishes.

This supplies a static white-noise counterpart of a denominator-free fermion-minor estimate. It does not bound a general exterior-tensor contraction after color-tree gluing, or the logarithm of the integrated trace.

The [entry](../ENTRY.md) was reread in full. The [clustered fermion calculation](clustered-fermion-tree.md) supplies the doubled quasifree representation and the exact Brownian identity. The [charge-edge estimate](effective-charge-edge.md) supplies \(0\le C\le240nd\), where \(d=n^2-1\). The deductions below await independent review.

## Doubled Clifford map

Write the original normalized Majoranas as \(\psi(f)\), with
\[
\{\psi(f),\psi(h)\}=(f,h)_{\mathrm{bil}}I.
\]
The bilinear form is the complexification of the real Euclidean one. For clustered \(g\), the normalized twisted functional
\[
\omega_g(X)=\frac{\operatorname{Tr}(U(g)X)}{\chi_F(g)}
\]
has a doubled-vacuum realization
\[
\omega_g(X)=\langle\Omega,\jmath_T(X)\Omega\rangle,
\qquad
\jmath_T(\psi(f))=\widetilde\psi(Tf),
\]
where
\[
T^{\mathsf T}T=I,\qquad
\|T\|^2\le s_L:=\sec(L/2).
\tag{1}
\]
The map \(\jmath_T\) is an algebra homomorphism because it preserves the bilinear CAR. It need not preserve adjoints.

For completeness, each complex mode with gauge phase \(e^{i\phi}\), \(|\phi|\le L\), is represented by
\[
\widetilde a=xc+yd^\dagger,\qquad
\widetilde b=xc^\dagger+yd,\qquad
x^2=\frac1{1+e^{i\phi}},\quad
y^2=\frac{e^{i\phi}}{1+e^{i\phi}}.
\]
In real coordinates the two columns are \((x,y)\) and \((x,-y)\) on disjoint Majorana pairs. Their bilinear squared norms are one and their Hermitian squared norms are \(\sec(\phi/2)\). Orthogonal real changes of basis give (1).

There is a useful matrix-norm estimate on each homogeneous Clifford degree. If \(A\) has pure exterior degree \(q\), then
\[
\boxed{\quad
\|\jmath_T^{(m)}(A)\|
\le(2\|T\|)^q\|A\|,
\quad m\ge1.
\quad}
\tag{2}
\]
Here \(A\) may have arbitrary finite matrix coefficients; the amplification dimension does not enter.

To prove (2), put \(c=\|T\|\) and
\[
R_\theta=\operatorname{Re}(e^{i\theta}T)
=\frac{e^{i\theta}T+e^{-i\theta}\overline T}{2}.
\]
This is a real map with \(\|R_\theta\|\le c\). A real contraction \(R\) induces a unital completely positive Clifford attenuation \(\Theta_R\), acting on exterior degree \(q\) as \(\Lambda^qR\). One construction embeds the original one-particle space by the real isometry \(f\mapsto Rf\oplus(1-R^{\mathsf T}R)^{1/2}f\), then takes the tracial conditional expectation over the auxiliary Clifford factor. Its matrix amplifications are contractions.

Extracting the highest Fourier coefficient gives, on degree \(q\),
\[
\jmath_T(A)
=(2c)^q\int_0^{2\pi}e^{-iq\theta}
\Theta_{R_\theta/c}(A)\,\frac{d\theta}{2\pi}.
\tag{3}
\]
Equation (2) follows. This Clifford attenuation is separate from an adjoint-color partial-trace map; no complete-boundedness assertion about the latter is used.

## Quadratic generator estimate

Let \(B_\ell=B_{Ia}\), with \(\ell=(I,a)\), be the original Hermitian quadratic generators, and put
\[
C=\sum_\ell B_\ell^2,\qquad
\widetilde B_\ell=\jmath_T(B_\ell),\qquad
\widetilde C=\sum_\ell\widetilde B_\ell^2.
\]
Each \(B_\ell\) has pure exterior degree two. Applying (2) to the row and column matrices of generators yields
\[
\begin{aligned}
\|[\widetilde B_\ell]_{\mathrm{row}}\|,
\ \|[\widetilde B_\ell]_{\mathrm{col}}\|
&\le4s_L\sqrt{240nd},\\
\left\|\sum_\ell\widetilde B_\ell^\dagger\widetilde B_\ell\right\|,
\ \left\|\sum_\ell\widetilde B_\ell\widetilde B_\ell^\dagger\right\|,
\ \|\widetilde C\|
&\le3840s_L^2nd.
\end{aligned}
\tag{4}
\]
The last estimate for \(\widetilde C\) follows by multiplying the row and column matrices. It does not assume that \(\widetilde C\) is Hermitian.

## Itô evolution

The original finite-Fock process satisfies
\[
d\mathcal U_t
=\sqrt{\frac2n}\sum_\ell B_\ell\mathcal U_t\,dW_\ell(t)
+\frac Cn\mathcal U_t\,dt,
\qquad \mathcal U_0=I.
\tag{5}
\]
This is the Itô form of the Stratonovich process in the clustered-fermion note, and
\(\mathbb E\mathcal U_u=e^{uC/n}\).
Its doubled image satisfies
\[
d\widetilde{\mathcal U}_t
=\sum_\ell L_\ell\widetilde{\mathcal U}_t\,dW_\ell(t)
+Q\widetilde{\mathcal U}_t\,dt,
\quad
L_\ell=\sqrt{\frac2n}\widetilde B_\ell,
\quad Q=\frac{\widetilde C}{n}.
\tag{6}
\]
In particular the drift has not been discarded or replaced by an \(L^2\) norm of white noise.

Set
\[
\kappa_L=15360s_L^2.
\]
Equation (4) gives
\[
2\|Q\|+
\max\left\{
\left\|\sum_\ell L_\ell^\dagger L_\ell\right\|,
\left\|\sum_\ell L_\ell L_\ell^\dagger\right\|
\right\}
\le\kappa_Ld.
\tag{7}
\]
Itô's formula and Grönwall's inequality imply, for every deterministic vector \(v\),
\[
\mathbb E\|\widetilde{\mathcal U}_u v\|^2
\le e^{\kappa_Ldu}\|v\|^2.
\tag{8}
\]
For the adjoint-side weight, the positive map equation for
\(X_t=\mathbb E(\widetilde{\mathcal U}_t\widetilde{\mathcal U}_t^\dagger)\) gives
\[
X_t'=QX_t+X_tQ^\dagger
+\sum_\ell L_\ell X_tL_\ell^\dagger,\qquad X_0=I.
\]
The scalar multiple \(e^{\kappa_Ldt}I\) is a supersolution by (7), so
\[
\mathbb E\|\widetilde{\mathcal U}_u^\dagger v\|^2
\le e^{\kappa_Ldu}\|v\|^2.
\tag{9}
\]

These estimates have a cutoff-uniform increment realization. For any deterministic partition with step lengths \(h_j\), let
\[
\widetilde{\mathcal U}^{(\pi)}_{j+1}
=e^{Qh_j}\left(I+\sum_\ell L_\ell\Delta W_{\ell,j}\right)
\widetilde{\mathcal U}^{(\pi)}_j.
\tag{10}
\]
Conditioning on the past, the mean-square vector bound for one step is at most
\[
e^{2\|Q\|h_j}
\left(1+h_j\left\|\sum_\ell L_\ell^\dagger L_\ell\right\|\right)
\le e^{\kappa_Ldh_j}.
\]
The positive-map estimate on \(X_j\) uses \(\sum L_\ell L_\ell^\dagger\) in the same way. Thus (8)–(9) hold for every partition, with unchanged constants. The finite-dimensional exponential-Euler scheme converges in mean square to (6) as the mesh tends to zero. The approximation need not lie in the spin group at finite mesh; the limiting process is the actual spin evolution (5).

## Denominator-free numerator

Define the positive random weights
\[
R_u^+=\|\widetilde{\mathcal U}_u\Omega\|,
\qquad
R_u^-=\|\widetilde{\mathcal U}_u^\dagger\Omega\|.
\]
Equations (8)–(9) prove
\[
\boxed{\quad
\mathbb E(R_u^\pm)^2\le e^{\kappa_Ldu},
\qquad
\mathbb ER_u^\pm\le e^{\kappa_Ldu/2}.
\quad}
\tag{11}
\]
In particular the actual normalized spin character obeys the pointwise and integrated bounds
\[
\left|\omega_g(\mathcal U_u)\right|
\le\min\{R_u^+,R_u^-\},
\qquad
\boxed{\quad
\mathbb E\left|\omega_g(\mathcal U_u)\right|
\le\exp\!\left[7680s_L^2du\right].
\quad}
\tag{12}
\]
The normalization is the actual free twisted character \(\chi_F(g)\), not the full Fock dimension. There is no source-independent \(\exp(cn^2)\) normalization cost.

More generally, for deterministic one-particle vectors \(f_1,\ldots,f_r\), define the actual insertion numerators
\[
\begin{aligned}
\mathcal M_r^+(f_1,\ldots,f_r)
&=\omega_g(\psi(f_1)\cdots\psi(f_r)\mathcal U_u),\\
\mathcal M_r^-(f_1,\ldots,f_r)
&=\omega_g(\mathcal U_u\psi(f_1)\cdots\psi(f_r)).
\end{aligned}
\]
The linear-field estimate
\(\|\widetilde\psi(Tf)\|\le\sqrt{s_L}\|f\|\) gives, simultaneously for every such tuple,
\[
\boxed{\quad
|\mathcal M_r^\pm(f_1,\ldots,f_r)|
\le s_L^{r/2}R_u^\pm\prod_{j=1}^r\|f_j\|,
\qquad
\mathbb E|\mathcal M_r^\pm|
\le s_L^{r/2}e^{\kappa_Ldu/2}\prod_j\|f_j\|.
\quad}
\tag{13}
\]
The same bound holds after normalized antisymmetrization of the field product.

Where \(\omega_g(\mathcal U_u)\ne0\), the normalized functional obtained by inserting the Gaussian spin evolution is quasifree, so its even correlations have the usual Pfaffian form. Equation (13) bounds the complete numerator, including the spin trace multiplying that Pfaffian. At a zero of the spin trace, the original finite-Fock numerator defines its continuation directly. No inverse monodromy or normalized correlation function is required there.

For deterministic insertion times, the evolution can instead be split into independent Brownian increments with a bounded doubled field inserted at each time. Applying (8) conditionally between insertions gives the same expectation bound in (13), with \(u\) the total elapsed time. This statement is a fixed-insertion estimate; the single common weights \(R_u^\pm\) in (13) apply to the displayed endpoint insertions.

## Scope of the gain

The estimates prove an actual \(\exp(K_Lun^2)\) integrability bound for the white-noise spin factor and fixed field-insertion numerators, with a temporal approximation that retains its Itô drift. They avoid applying the smooth-path quantity \(\int\operatorname{Tr}Y(t)^2\,dt\) to a Brownian derivative.

They also avoid a separate unsuitable endpoint estimate. If one applies a quadratic Carleman bound directly to \((1+G_g)^{-1}G_g(T_u-I)\), the resulting weight is exponential in \(\|T_u-I\|_{\mathrm{HS}}^2\). Already a scalar multiplicative Brownian evolution has lognormal tails for which such a weight has infinite expectation. Thus that particular finite-matrix majorant cannot supply cutoff-uniform Brownian integrability.

Equation (13) controls products of specified linear fields, or tests on decomposable field wedges. It does not assert a bound for an arbitrary exterior tensor contracted with a color tree. Summing those tests can lose rank factors; a bound for a general compound tensor does not by itself preserve connectedness. Nor does (12) control cancellation in \(\mathbb E\omega_g(\mathcal U_u)\) from below or prove a zero-free disk. The rank-uniform connected estimate remains a separate problem.
