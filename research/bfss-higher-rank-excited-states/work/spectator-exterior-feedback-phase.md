# Exterior feedback phase

This note derives an exact phase-delay identity for the complete exterior colligation. The phase is an artificial internal-feedback parameter. Its derivative is not identified here with differentiation in the physical BFSS energy, and the result does not close the exterior recurrence.

## Assumption

Let \(\mathcal H\) be the flux-normalized section Hilbert space with all \(44\) tangential variables and the entire Clifford fiber. Let \(U:\mathcal H\to\mathcal H\) be the exactly unitary wider-return model, and let
\[
E=\cos\Theta,\qquad F=\sin\Theta,\qquad \Theta=\Theta^*,
\qquad E^2+F^2=I.
\]
Set \(M=EUE\). The accepted escape input is
\[
\|M^{n_0}\|\le a,\qquad 0<a<1,\qquad c_0L\le n_0\le C_0L,
\tag{1}
\]
where \(a,c_0,C_0\) are independent of the semiclassical parameter. The present argument does not reprove (1).

The identities below are exact for this unitary model. A merely microlocally unitary realization requires its flux, chart, and localization remainders to be retained separately.

## Unitary completion

Use the three-port operator on \(\mathcal H^{\oplus3}\):
\[
\widehat U=
\begin{pmatrix}
EUE&EUF&F\\
-F&E&0\\
-FUE&-FUF&E
\end{pmatrix}.
\tag{2}
\]
It is exactly unitary, since
\[
\widehat U=
\begin{pmatrix}
E&0&F\\
0&I&0\\
-F&0&E
\end{pmatrix}
\begin{pmatrix}
U&0&0\\
0&I&0\\
0&0&I
\end{pmatrix}
\begin{pmatrix}
E&F&0\\
-F&E&0\\
0&0&I
\end{pmatrix}.
\]
With exterior space \(\mathcal G=\mathcal H\oplus\mathcal H\), write
\[
\widehat U=
\begin{pmatrix}
M&N\\
K&D
\end{pmatrix},
\quad
N=\begin{pmatrix}EUF&F\end{pmatrix},
\quad
K=\begin{pmatrix}-F\\-FUE\end{pmatrix},
\quad
D=\begin{pmatrix}E&0\\-FUF&E\end{pmatrix}.
\tag{3}
\]
In particular,
\[
MM^*+NN^*=I,\qquad M^*M+K^*K=I.
\tag{4}
\]
Both exterior ports are retained. A compression to a chosen physical input or output column is not, by itself, a unitary exterior scattering operator.

## Feedback identity

For \(z\) with \(I-zM\) invertible, define
\[
R_z=(I-zM)^{-1},\qquad B_z=R_zN,\qquad
S(z)=D+zKR_zN.
\tag{5}
\]
The factor \(z\) outside the resolvent is essential: the feedback relation is \(x_{\mathrm{in}}=z x_{\mathrm{out}}\). Indeed,
\[
\widehat U
\begin{pmatrix}
zB_zg\\g
\end{pmatrix}
=
\begin{pmatrix}
B_zg\\S(z)g
\end{pmatrix}.
\tag{6}
\]
Taking polarized inner products in (6) gives the exact optical kernel
\[
\boxed{
I-S(w)^*S(z)
=(1-\overline w z)B_w^*B_z.
}
\tag{7}
\]
The dual block identity is
\[
I-S(z)S(w)^*
=(1-z\overline w)KR_zR_w^*K^*.
\tag{8}
\]
Thus \(S(e^{it})\) is unitary on the complete exterior space.

The power estimate (1) holds uniformly after multiplying \(M\) by any unit complex number. Consequently, for \(|z|\le1\),
\[
R_z=
\bigl(I-(zM)^{n_0}\bigr)^{-1}
\sum_{k=0}^{n_0-1}z^kM^k,
\qquad
\|R_z\|\le\frac{n_0}{1-a}=O(L).
\tag{9}
\]
Moreover, (4) gives
\[
\sum_{k=0}^{n_0-1}M^kNN^*(M^*)^k
=I-M^{n_0}(M^*)^{n_0}\le I.
\]
Applying this row contraction to \((g,zg,\ldots,z^{n_0-1}g)\) yields
\[
\boxed{
\|B_z\|\le\frac{\sqrt{n_0}}{1-a}=O(\sqrt L),
\qquad |z|\le1.
}
\tag{10}
\]
The bound is uniform in the entire real feedback phase, not only near \(z=1\).

## Dwell and absorption

Differentiate (7) at \(w=z=e^{it}\). The complete exterior phase-delay form is
\[
\boxed{
Q_{\mathrm{ph}}(t)
:=-iS(e^{it})^*\partial_tS(e^{it})
=B_{e^{it}}^*B_{e^{it}},
\qquad
0\le Q_{\mathrm{ph}}(t)\le CL\,I.
}
\tag{11}
\]
For exterior data \(g\), its quadratic form is exactly the squared norm of the internally circulating amplitude \(B_{e^{it}}g\). At \(t=0\),
\[
Q_{\mathrm{ph}}(0)=(RN)^*(RN),\qquad R=(I-M)^{-1}.
\]
This is a positive artificial phase-dwell observable. No choice of Clifford polarization or tangential mode is made.

For an absorptive feedback phase \(z=e^{it-\sigma}\), \(\sigma\ge0\), (7) becomes
\[
\boxed{
I-S(z)^*S(z)
=(1-e^{-2\sigma})B_z^*B_z.
}
\tag{12}
\]
Therefore
\[
0\le I-S(z)^*S(z)
\le C(1-e^{-2\sigma})L\,I.
\tag{13}
\]
For small \(\sigma\), the lost exterior flux measures the internal dwell form to first order:
\[
\left.\partial_\sigma
\bigl(I-S(e^{it-\sigma})^*S(e^{it-\sigma})\bigr)
\right|_{\sigma=0}
=2Q_{\mathrm{ph}}(t).
\tag{14}
\]

## Phase regularity

For \(|z|=|w|=1\), unitarity and (7) imply
\[
\boxed{
\|S(z)-S(w)\|
\le |z-w|\,\|B_w\|\,\|B_z\|
\le CL|z-w|.
}
\tag{15}
\]
Thus a phase interval of size \(o(L^{-1})\) cannot produce an order-one change in the complete exterior operator norm.

There is also a uniform pole-free neighborhood of the unit circle. Put
\[
\rho=a^{-1/(2n_0)}=1+\Theta(L^{-1}).
\]
For \(|z|\le\rho\),
\[
\|(zM)^{n_0}\|\le\sqrt a<1.
\]
The finite-block factorization in (9) therefore continues \(R_z\) analytically to this disk, with
\[
\|R_z\|\le CL,\qquad \|R_zN\|\le C\sqrt L.
\tag{16}
\]
In the complex phase variable \(z=e^{i\zeta}\), this contains a strip
\[
\operatorname{Im}\zeta>-c/L
\]
for a fixed \(c>0\). If an additional compactness hypothesis supplies a meromorphic continuation, its transfer poles lie outside this pole-free region. This is a statement about the artificial feedback phase; it is not a physical-energy resonance-free strip.

## Localized sum rule

The block contraction implies \(M^j\to0\) in operator norm. Expanding \(B_{e^{it}}\) in its norm-convergent Fourier series and using (4) gives
\[
\begin{aligned}
\frac1{2\pi}\int_0^{2\pi}
B_{e^{it}}B_{e^{it}}^*\,dt
&=\sum_{k=0}^{\infty}M^kNN^*(M^*)^k\\
&=I_{\mathcal H}.
\end{aligned}
\tag{17}
\]
In particular, for every positive trace-class operator \(T\) on the full internal section space,
\[
\boxed{
\frac1{2\pi}\int_0^{2\pi}
\operatorname{Tr}_{\mathcal G}
\bigl(B_{e^{it}}^*T B_{e^{it}}\bigr)\,dt
=\operatorname{Tr}_{\mathcal H}T.
}
\tag{18}
\]
This localized sum rule is meaningful in the full \(44\)-variable space. Taking an unlocalized trace of \(I_{\mathcal H}\), or of the phase-delay form, would generally be infinite.

The result retains the entire exterior input. It acts on the already constructed flux trace space and introduces no change to the minimal operator domain or new trace theorem. Converting the phase-dwell form to an actual energy delay requires an energy-dependent flux-normalized return family and its one-flight time form; bounding a physical exterior feedback loop requires further exterior information.
