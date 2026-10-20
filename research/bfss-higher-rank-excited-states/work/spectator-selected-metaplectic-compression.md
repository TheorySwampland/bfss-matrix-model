# Spectator selected metaplectic compression

Date: 2026-10-20. Batch: 066. Status: an exact selected-oscillator compression estimate for a full metaplectic transfer, including unrestricted complementary quantum data; the new result awaits independent review. The unit [ENTRY](../ENTRY.md) was read fully. The application uses the accepted [selected return cone](spectator-selected-return-cone.md). No unchanged coefficient, certificate, or proof is rerun.

## Result

Let \(X,\Xi=hD_X\) be \(d\) selected canonical pairs, and retain all remaining canonical pairs and the complete Clifford space. Use the oscillator convention

$$
N_{\rm sel}=\frac{|X|^2+|\Xi|^2}{h}=2n+d,
\qquad
P_M=\mathbf1_{N_{\rm sel}\le M},
\qquad
m=\left\lfloor\frac{M-d}{2}\right\rfloor .
\tag{1}
$$

Here \(n\) is the usual total number operator. Assume \(M\ge d\); otherwise \(P_M=0\). Every selected projector below is tensored with the identity on the complementary and Clifford factors.

Let \(U=\mu(S)\) be a metaplectic operator on the complete scalar Hilbert space. Fix its convention by writing the Heisenberg output position as

$$
U^*XU=LX+K\Xi+RZ_{\rm rest},
\qquad
A=LL^{\mathsf T}+KK^{\mathsf T}.
\tag{2}
$$

The input and output selected frames can differ; their identifications are included in \(S\). For every \(s>0\),

$$
\boxed{
\|P_MUP_M\|^2
\le
e^{s(2m+d/2)}
\det\!\left(I+\tanh^2(s/2)A\right)^{-1/2}.
}
\tag{3}
$$

There is no restriction on the complementary input state, its oscillator occupation, or its entanglement with the selected finite-dimensional range. A separate unitary Clifford transport leaves (3) unchanged.

If the selected position block satisfies

$$
\sigma_{\min}(L)\ge c e^{\beta T},
\qquad c,\beta>0,
\tag{4}
$$

then \(s=M^{-1}\) gives

$$
\boxed{
\begin{aligned}
\|P_MUP_M\|
&\le
\min\left\{
1,\,
e^{1/2}
\left[1+\left(\frac{ce^{\beta T}}{4M}\right)^2\right]^{-d/4}
\right\}\\
&\le
e^{1/2}\left(\frac{4M}{c}\right)^{d/2}
e^{-d\beta T/2}.
\end{aligned}
}
\tag{5}
$$

For the eighteen selected pairs this is

$$
\|P_MUP_M\|
\le e^{1/2}\left(\frac{4M}{c}\right)^9e^{-9\beta T}.
\tag{6}
$$

In particular, arbitrary complementary data cannot make a fixed selected ground-state or finite-oscillator return approach norm one along transfers satisfying (4) with \(T\to\infty\). Unitarity of the complete transfer is consistent with this loss under the selected output projection.

## Exact heat identity

Put \(a=\tanh(s/2)\). The oscillator heat factorization is

$$
e^{-sn}
=e^{sd/2}
e^{-a|X|^2/(2h)}
e^{-\sinh(s)|\Xi|^2/(2h)}
e^{-a|X|^2/(2h)}.
\tag{7}
$$

Since the middle factor is a positive contraction and \(P_M\le e^{sm}e^{-sn}\), this gives the bounded operator inequality

$$
P_M\le e^{s(m+d/2)}e^{-a|X|^2/h}.
\tag{8}
$$

For a selected Weyl displacement

$$
W(\eta)
=\exp\left[
\frac{i}{\sqrt h}
(\eta_X\cdot X+\eta_\Xi\cdot\Xi)
\right],
\qquad
|\eta|^2=|\eta_X|^2+|\eta_\Xi|^2,
\tag{9}
$$

write \(W(\eta)=D(\alpha)\) in creation and annihilation notation, so \(|\alpha|^2=|\eta|^2/2\). The exact identity

$$
e^{-sn/2}D(\alpha)e^{-sn/2}
=
e^{-a|\alpha|^2/2}
D\left(\frac{\alpha}{2\cosh(s/2)}\right)
e^{-sn}
D\left(\frac{\alpha}{2\cosh(s/2)}\right)
\tag{10}
$$

follows by commuting the creation and annihilation exponentials through \(e^{-sn/2}\). Both exterior displacement factors are unitary, and \(\|e^{-sn}\|=1\). Consequently

$$
\|e^{-sn/2}W(\eta)e^{-sn/2}\|
=e^{-a|\eta|^2/4}.
\tag{11}
$$

Insert \(P_Me^{sn/2}\) on both sides of the sandwich. Its norm is at most \(e^{sm/2}\), hence

$$
\boxed{
\|P_MW(\eta)P_M\|
\le e^{sm}e^{-a|\eta|^2/4}.
}
\tag{12}
$$

## Compression proof

Let \(Y=U^*XU\). Its components commute, and the Gaussian Fourier formula gives

$$
e^{-a|Y|^2/h}
=(4\pi a)^{-d/2}
\int_{\mathbb R^d}
e^{-|k|^2/(4a)}
e^{ik\cdot Y/\sqrt h}\,dk.
\tag{13}
$$

For every \(k\), (2) factors the last exponential into a selected Weyl displacement with parameter

$$
\eta(k)=(L^{\mathsf T}k,K^{\mathsf T}k)
$$

and a complementary Weyl displacement. The factors act on different tensor factors, and the complementary factor has norm one. Equation (12) therefore implies

$$
\|P_Me^{ik\cdot Y/\sqrt h}P_M\|
\le e^{sm}e^{-a k^{\mathsf T}Ak/4}.
\tag{14}
$$

This is an operator norm bound on the full tensor product, so it also applies to entangled input data.

For a unit vector \(\psi\) in the range of \(P_M\), apply (8) at the output and then use (13)–(14):

$$
\begin{aligned}
\|P_MU\psi\|^2
&\le
e^{s(m+d/2)}
\langle\psi,e^{-a|Y|^2/h}\psi\rangle\\
&\le
e^{s(2m+d/2)}
(4\pi a)^{-d/2}
\int_{\mathbb R^d}
e^{-|k|^2/(4a)-a k^{\mathsf T}Ak/4}\,dk\\
&=
e^{s(2m+d/2)}
\det(I+a^2A)^{-1/2}.
\end{aligned}
\tag{15}
$$

Taking the supremum proves (3). To obtain (5), observe that

$$
2m+d/2\le M,\qquad
\tanh\left(\frac1{2M}\right)\ge\frac1{4M},
\qquad
A\ge c^2e^{2\beta T}I.
\tag{16}
$$

The first bound in (5) also uses that \(P_MUP_M\) is a contraction.

## Actual reference scope

Consider an actual scalar reference trajectory with

$$
b(t)=p_b(t)=0,\qquad
z(t)\in K',\qquad
|(c(t),p_c(t))|\le r_0
\quad (0\le t\le T),
\tag{17}
$$

where \(K'\) and \(r_0\) are inside the region of the [strict occupied cone](spectator-selected-return-cone.md#result). All seven spin-three coordinates and their momenta are allowed in (17).

Perpendicular parity makes the complete sixty-dimensional perpendicular variational space invariant along this reference. Its exact generator is

$$
A_b(z(t))+R_b(z(t),0,c(t),p_c(t)),
\qquad
\|R_b\|\le Cr_0^2.
\tag{18}
$$

The accepted cone inequality applies to this full variational block. In the occupied selected frames it yields, for every input selected unstable vector \(\xi_u\),

$$
q_{z(T)}(S_T\xi_u)
\ge e^{2\beta T}q_{z(0)}(\xi_u).
\tag{19}
$$

The form \(q_z\) is positive definite on the selected unstable bundle and negative definite on its complementary perpendicular bundle. Uniform equivalence of the adapted frames on the compact occupied support gives constants \(c_0,C_0>0\) with

$$
q_{z(0)}(\xi_u)\ge c_0|\xi_u|^2,
\qquad
q_{z(T)}(\xi)\le C_0|X(\xi)|^2.
\tag{20}
$$

Combining (19)–(20) proves (4), with \(c=(c_0/C_0)^{1/2}\). The argument includes mixing between the eighteen selected pairs and all twelve slow perpendicular pairs. The remaining fifteen occupied and spin-three pairs form the other invariant symplectic block of the full ninety-dimensional variational equation; no stability of that block is required. Thus the metaplectic estimate retains all forty-five configuration variables. The complete Hermitian Clifford transport along the reference is a separate unitary factor and requires no eigenspace projection.

For a transverse return section whose defining variables are complementary, the perpendicular return-time correction vanishes at \(b=p_b=0\). The same perpendicular block and estimate therefore apply to its linearized return whenever the entire intervening reference flight satisfies (17).

The requirement \(z(t)\in K'\) throughout the flight is explicit. Fixed normal radius alone supplies occupied retention only up to the accepted time \(c_Kr_0^{-2}\). Equations (3)–(6) concern the metaplectic variational transfer; they do not replace the actual quartic quantum return by that transfer. No assertion for a reference with nonzero slow perpendicular coordinates is made here.
