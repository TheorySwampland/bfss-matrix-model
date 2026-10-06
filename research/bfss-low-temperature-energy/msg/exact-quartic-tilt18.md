# Exact quartic tilt comparison

For the unchanged complete instrument, the source-inclusive weighted logarithmic heat difference between the affine Gram tangent and the exact quartic tilt is \(O(1)\), for either the original or the full separated physical reference. The exact tilted Gibbs blocks have a chosen-family pin moment \(O(\sqrt N)\). Retaining the positive tangent-pin label law transfers the complete \(O(\sqrt N)\) reference record. No unrestricted exact-tilt heat sum is normalized.

This is an independent derivation for the [label Gram task](label-gram-source-task18.md), including its exact-tilt caution. The [entry](../ENTRY.md), [problem](../input/problem.md), [weak Gram response](weak-gram-joint-response18.md), and actual instrument estimates in the [joint theorem](../work/joint-pinned-rank-comparison.md) were read. Every heat trace below is the genuine heat trace of the form restricted to the full physical Hilbert space. The separated form retains its full positive excess, mixed Yukawa remainder, and physical support.

## Input and source

Fix \(m>0\), \(\beta\in[\beta_-,\beta_+]\Subset(0,\infty)\), and \(N>n\ge2\). Write \(H=H_{N,m}\ge0\), \(Z=\operatorname{Tr}_{\rm phys}e^{-\beta H}\), \(\rho=e^{-\beta H}/Z\), and retain the actual complete law \(p_\xi\), branch states \(\sigma_\xi\), and forgotten state \(\bar\rho=\sum p_\xi\sigma_\xi\). All sums use this law and all occupied labels. Let

\[
\begin{gathered}
g=\kappa_0N^{-1/2},\qquad Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J),\qquad Y=F/N^2,\\
C_j=j/N\in\operatorname{Sym}_9(\mathbb R),\qquad c_r=r/N,\qquad \xi=(j,r),\\
U_{G,j}(0)=gN^2\|Q-C_j\|^2,\qquad U_{F,r}=\kappa_FN^2(Y-c_r)^2,\qquad U_\xi(0)=U_{G,j}(0)+U_{F,r}.
\end{gathered}
\tag{1}
\]

The norm is the Frobenius norm induced by the trace inner product on the 45-dimensional real symmetric matrix space; explicitly \(\|C\|^2=\operatorname{tr}(C^2)\). The lattice coordinates are orthonormal for this inner product. Existing input bounds are

\[
\begin{gathered}
J:=225/2,\qquad \sum p_\xi\langle N^2\|Q-C_j\|^2\rangle_{\sigma_\xi}\le J,\qquad
\sum p_\xi\langle N^2(Y-c_r)^2\rangle_{\sigma_\xi}\le5/2,\\
\langle(\operatorname{tr}Q)^2\rangle_\rho\le C_4,\qquad
0\le W_N=\operatorname{Tr}H\bar\rho-\operatorname{Tr}H\rho\le w_0+w_1\sqrt N,\\
H(p)+\delta S\ge0,\qquad \delta S=\sum p_\xi S(\sigma_\xi)-S(\rho).
\end{gathered}
\tag{2}
\]

All displayed entropies and their averages are finite, as are the actual averaged energies. The instrument preserves every integrable scalar multiplication observable. In particular it preserves \(w(Q)\), \(\|Q\|^2\), and \(R^4\).

Choose \(\diamond\in\{\mathrm{pin},\mathrm{sep}\}\). Let \(V^{\rm pin}=0\), while \(V^{\rm sep}=V_G+V_F\ge0\) is the full physical excess from the weak Gram response. Its actual mean satisfies

\[
\begin{gathered}
B^{\rm pin}=0,\qquad B^{\rm sep}=\operatorname{Tr}V^{\rm sep}\bar\rho
\le16\kappa_0C_4\sqrt N+C_Y\kappa_FC_R,\qquad C_Y=16\cdot213888/9,\\
\mathcal D_N=\mathcal Q_{\rm phys}(H)\cap\mathcal Q(R^4)
\end{gathered}
\tag{3}
\]

is the common form domain of every positive pinned family used here. The ambient corner squares are restricted only after they are formed. No block factorization or lower-rank law is introduced.

Set

\[
\begin{gathered}
w(C)=\tfrac12[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)],\qquad
\mathsf LC=(\operatorname{tr}C)I-C,\\
\|\mathsf L\|=8,\qquad w(C)=\tfrac12\langle C,\mathsf LC\rangle,\qquad |w(C)|\le4\|C\|^2,\\
M_C=2C_4+225/4,\qquad M_L=64M_C,\qquad
\sum p_\xi\|C_j\|^2\le M_C,\qquad \sum p_\xi\|\mathsf LC_j\|^2\le M_L.
\end{gathered}
\tag{4}
\]

Indeed \(\mathsf L\) has eigenvalue eight on the trace line and minus one on its orthogonal complement. For the center bound use \(\|C_j\|^2\le2\|Q\|^2+2\|Q-C_j\|^2\), \(\|Q\|^2\le(\operatorname{tr}Q)^2\) for the positive Gram matrix, preservation, and \(N\ge2\). Thus no center fourth moment is assumed.

Fix a source band \(|h|\le b\), with \(b\ge0\), and take

\[
N\ge N_b:=\max\{2,\lceil(16b/\kappa_0)^2\rceil\}.
\tag{5}
\]

The finite prefix is outside the uniform tail theorem. Define

\[
\begin{gathered}
M_h=I-\frac{h}{2gN}\mathsf L,\qquad C_j(h)=M_hC_j,\qquad
U_{G,j}(h)=gN^2\|Q-C_j(h)\|^2,\\
P_\xi(h)=U_{G,j}(h)+U_{F,r}+V^\diamond,\qquad
D_j(h)=\frac{h^2}{4g}\|\mathsf LC_j\|^2,\\
G_j=N[\langle\mathsf LC_j,Q\rangle-w(C_j)],\qquad
s_j(h)=hNw(C_j)-D_j(h),\\
K_{\xi,\mathrm a}(h)=H+U_\xi(0)+V^\diamond+hG_j
=H+P_\xi(h)+s_j(h)I,\\
K_{\xi,\mathrm e}(h)=H+U_\xi(0)+V^\diamond+hNw(Q)
=H+P_\xi(h)+R_j(h)+s_j(h)I,\\
R_j(h)=hNw(Q-C_j).
\end{gathered}
\tag{6}
\]

The scalar follows by completing the square and using \(\langle\mathsf LC_j,C_j\rangle=2w(C_j)\). The exact identity \(G_j=N[w(Q)-w(Q-C_j)]\) proves the last equality. Both terms of \(s_j(h)\), including the order-\(\sqrt N\) square term, remain in every source-inclusive heat trace.

## Positive strength comparison

The smallest singular value of \(M_h\) is at least \(1-4b/(\kappa_0\sqrt N)\ge3/4\), hence at least \(1/2\). For any real symmetric \(q\),

\[
\|q-M_h(j/N)\|\ge\tfrac12\|M_h^{-1}q-j/N\|.
\tag{7}
\]

Applying the ordinary one-dimensional Gaussian lattice bound in each of the 45 coordinates proves the bound below. It uses invertibility of one common linear map, not arbitrary binwise translation. For \(\eta>0\), write

\[
\begin{gathered}
Z_{\xi,\eta}(h)=\operatorname{Tr}_{\rm phys}e^{-\beta(H+\eta P_\xi(h))},\qquad
\Gamma_{\xi,\eta}(h)=e^{-\beta(H+\eta P_\xi(h))}/Z_{\xi,\eta}(h),\\
\sum_\xi Z_{\xi,\eta}(h)\le e^{\ell_{\eta,N}}Z,\\
\ell_{\eta,N}=45\log\left(1+2\sqrt{\frac{\pi}{\beta\eta\kappa_0}}N^{1/4}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)\\
\le L_\eta+\frac{45}{4}\log N,\qquad
L_\eta=45\log\left(1+2\sqrt{\frac{\pi}{\beta_-\eta\kappa_0}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_F}}\right).
\end{gathered}
\tag{8}
\]

For the original pin, commuting spectral calculus for \(Q,Y\) and physical Golden–Thompson give this estimate. Positive form ordering removes \(\eta V^\diamond\) for the separated estimate. The auxiliary scaling of \(V^\diamond\) is only a proof device; the selected family always has its full coefficient one.

The actual mean \(\overline P(h)=\sum p_\xi\langle P_\xi(h)\rangle_{\sigma_\xi}\) has the uniform upper bound

\[
\begin{gathered}
\overline P(h)\le A_N^\diamond:=\frac{\kappa_0J}{\sqrt N}+\frac52\kappa_F
+b\sqrt{JM_L}+\frac{b^2M_L}{4\kappa_0}\sqrt N+B_*^\diamond,\\
B_*^{\rm pin}=0,\qquad B_*^{\rm sep}=16\kappa_0C_4\sqrt N+C_Y\kappa_FC_R.
\end{gathered}
\tag{9}
\]

To prove it, expand \(U_{G,j}(h)=U_{G,j}(0)+hN\langle\mathsf LC_j,Q-C_j\rangle+D_j(h)\), then apply Cauchy–Schwarz with the actual joint law and the pointer bound (2). The potentially signed cross term is at most \(b\sqrt{JM_L}\).

There is a separate reference moment in every positive-strength family:

\[
\sum p_\xi\langle P_\xi(h)\rangle_{\Gamma_{\xi,\eta}(h)}
\le \frac{2\ell_{\eta/2,N}}{\beta\eta}+\frac{2W_N}{\eta}+2\overline P(h).
\tag{10}
\]

Here and below the centers stay fixed while \(\eta\) varies. To prove (10), set \(F_\xi(\eta)=\log Z_{\xi,\eta}(h)\). The Gibbs variational inequality gives

\[
\begin{aligned}
\frac{\beta\eta}{2}\langle P_\xi(h)\rangle_{\Gamma_{\xi,\eta}(h)}
&\le F_\xi(\eta/2)-F_\xi(\eta),\\
\sum p_\xi F_\xi(\eta/2)&\le\log\sum Z_{\xi,\eta/2}(h)-H(p),\\
F_\xi(\eta)&\ge S(\sigma_\xi)-\beta\langle H+\eta P_\xi(h)\rangle_{\sigma_\xi}.
\end{aligned}
\tag{11}
\]

Average, apply (8), use \(\log Z=S(\rho)-\beta\langle H\rangle_\rho\), and discard the nonnegative \(H(p)+\delta S\). This proves (10) without an extra label-entropy loss. Individual logarithms have upper bound \(\log Z\) and integrable lower trial bounds before they are subtracted. Fixed-label Gibbs pin moments are finite because the positive Hamiltonian controls \(\eta P_\xi\) and has a heat trace at \(\beta/2\). These facts also justify the variational steps by positive truncation.

In particular a common bound throughout \(\eta\in[1/2,3/2]\) is

\[
\mathcal P_N^\diamond:=\frac{4\ell_{1/4,N}}{\beta}+4W_N+2A_N^\diamond=O(\sqrt N).
\tag{12}
\]

The positive tangent-pin label law is always

\[
r_\xi(h)=Z_{\xi,1}(h)/\mathcal Z_1(h),\qquad \mathcal Z_1(h)=\sum Z_{\xi,1}(h).
\tag{13}
\]

Its complete actual record satisfies

\[
\begin{aligned}
\mathfrak D_{\mathrm a}(h)
&:=D(p\Vert r(h))+\sum p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,1}(h))\\
&=\log\frac{\mathcal Z_1(h)}Z+\beta(W_N+\overline P(h))-H(p)-\delta S\\
&\le\mathcal C_{\mathrm a,N}^\diamond:=\ell_{1,N}+\beta(W_N+A_N^\diamond)=O(\sqrt N).
\end{aligned}
\tag{14}
\]

Finiteness follows before subtraction from the same actual trial, entropy, and positive heat estimates. This is the complete selected-family budget, including separation when selected.

## Exact heat comparison

For the fixed \(h\), put

\[
\begin{gathered}
\varepsilon=\frac{4|h|}{gN},\qquad r=2\varepsilon\le\tfrac12,\qquad
d_j=2\varepsilon D_j(h),\\
|R_j(h)|\le\varepsilon U_{G,j}(0),\qquad
U_{G,j}(0)\le2U_{G,j}(h)+2D_j(h),\\
|R_j(h)|\le rP_\xi(h)+d_jI,\qquad
\overline d:=\sum p_\xi d_j\le\frac{2|h|^3M_L}{\kappa_0^2}.
\end{gathered}
\tag{15}
\]

The second inequality is the norm-square bound for \(Q-C_j=(Q-C_j(h))-(h/(2gN))\mathsf LC_j\). Therefore, as closed forms on the same full physical domain,

\[
H+(1-r)P_\xi(h)-d_jI
\le K_{\xi,\mathrm e}(h)-s_j(h)I
\le H+(1+r)P_\xi(h)+d_jI.
\tag{16}
\]

Since \(r\le1/2<1\), the middle form is closed, semibounded, and has domain \(\mathcal D_N\). Its heat trace at every positive inverse temperature is finite by the lower form bound. Denote its normalized Gibbs state by \(\Gamma_{\xi,\mathrm e}(h)\). The same state normalizes \(e^{-\beta K_{\xi,\mathrm e}(h)}\), so the source scalar is still present in the unnormalized heat.

Let \(Z_{\xi,\mathrm a}^{\rm src}(h)=e^{-\beta s_j(h)}Z_{\xi,1}(h)\) and \(Z_{\xi,\mathrm e}^{\rm src}(h)=\operatorname{Tr}_{\rm phys}e^{-\beta K_{\xi,\mathrm e}(h)}\). The form sandwich and Gibbs variational inequality imply

\[
\begin{aligned}
F_\xi(1+r)-\beta d_j
&\le\log Z_{\xi,\mathrm e}^{\rm src}(h)+\beta s_j(h)
\le F_\xi(1-r)+\beta d_j,\\
F_\xi(1-r)-F_\xi(1)
&\le\beta r\langle P_\xi(h)\rangle_{\Gamma_{\xi,1-r}(h)},\\
F_\xi(1)-F_\xi(1+r)
&\le\beta r\langle P_\xi(h)\rangle_{\Gamma_{\xi,1}(h)}.
\end{aligned}
\tag{17}
\]

Convexity of \(F_\xi\) gives \(\langle P_\xi\rangle_{\Gamma_{\xi,1-r}}\ge\langle P_\xi\rangle_{\Gamma_{\xi,1}}\). Thus the absolute difference, and not only its signed mean, obeys

\[
\begin{gathered}
\sum p_\xi\left|\log Z_{\xi,\mathrm e}^{\rm src}(h)-\log Z_{\xi,\mathrm a}^{\rm src}(h)\right|
\le\mathcal H_N^\diamond(h):=\beta\left(r\mathcal P_N^\diamond+\overline d\right)=O(1),\\
\Psi_{\mathrm e}(h):=\sum p_\xi\log Z_{\xi,\mathrm e}^{\rm src}(h),\qquad
\Psi_{\mathrm a}(h):=\sum p_\xi[F_\xi(1)-\beta s_j(h)],\\
|\Psi_{\mathrm e}(h)-\Psi_{\mathrm a}(h)|\le\mathcal H_N^\diamond(h).
\end{gathered}
\tag{18}
\]

All source-inclusive pressures are finite: the positive-pin logarithms were controlled before subtraction, \(\sum p_\xi|s_j(h)|<\infty\) uses only (4), and (18) is an absolute summability estimate. No sum of \(e^{\beta d_j}Z_{\xi,1-r}\) is taken. Such a sum is not supplied by the argument and need not be finite.

For an explicit uniform constant, write \(A_N^\diamond=a_0N^{-1/2}+a_1+a_2\sqrt N\), with the coefficients specified in (9), and set

\[
\begin{gathered}
C_P^\diamond=\frac{4L_{1/4}+45}{\beta_-}+4(w_0+w_1)+2(a_0+a_1+a_2),\\
\mathcal P_N^\diamond\le C_P^\diamond\sqrt N,\qquad
\mathcal H_N^\diamond(h)\le\beta_+\left(\frac{8b}{\kappa_0}C_P^\diamond+\frac{2b^3M_L}{\kappa_0^2}\right).
\end{gathered}
\tag{19}
\]

Here \(\log N\le\sqrt N\) and \(N\ge2\) suffice. The constants depend only on the stated fixed parameters and established moments.

## Exact reference moment and record

The exact family needs its own moment estimate; the tangent moment is not transferred without proof. Put \(\theta=(1-r)/2\in[1/4,1/2]\) and \(L_\xi=K_{\xi,\mathrm e}(h)-s_j(h)I\). The lower bound in (16) gives

\[
L_\xi-\theta P_\xi(h)\ge H+\theta P_\xi(h)-d_jI.
\tag{20}
\]

The exact Gibbs variational inequality and the actual branch trial imply

\[
\begin{aligned}
\beta\theta\langle P_\xi(h)\rangle_{\Gamma_{\xi,\mathrm e}(h)}
&\le\log\operatorname{Tr}_{\rm phys}e^{-\beta(L_\xi-\theta P_\xi(h))}
-\log\operatorname{Tr}_{\rm phys}e^{-\beta L_\xi}\\
&\le F_\xi(\theta)+\beta d_j-S(\sigma_\xi)
+\beta\langle H+P_\xi(h)+R_j(h)\rangle_{\sigma_\xi}.
\end{aligned}
\tag{21}
\]

Each moment is finite: \(L_\xi+d_j\ge(1-r)P_\xi(h)\ge0\) and the exact heat at \(\beta/2\) is finite. Moreover the actual remainder has the sharper bound

\[
\left|\sum p_\xi\langle R_j(h)\rangle_{\sigma_\xi}\right|
\le\sum p_\xi\langle |R_j(h)|\rangle_{\sigma_\xi}
\le\frac{4|h|J}{N}=\frac{450|h|}{N}.
\tag{22}
\]

Average (21), apply the unshifted positive heat sum to \(F_\xi(\theta)\), and then average the scalar \(d_j\) separately. The entropy terms cancel as in (11). This proves

\[
\begin{gathered}
\sum p_\xi\langle P_\xi(h)\rangle_{\Gamma_{\xi,\mathrm e}(h)}
\le\frac1\theta\left[\frac{\ell_{\theta,N}}\beta+W_N+\overline P(h)+\overline d+\frac{450|h|}{N}\right]
\le\mathcal E_N^\diamond,\\
\mathcal E_N^\diamond:=4\left[\frac{\ell_{1/4,N}}\beta+W_N+A_N^\diamond
+\frac{2b^3M_L}{\kappa_0^2}+\frac{450b}{N}\right]=O(\sqrt N).
\end{gathered}
\tag{23}
\]

Thus the exact family is controlled by a positive forward-strength comparison. An unrestricted backward-pin partition sum never appears.

Retain exactly the positive tangent law \(r(h)\) in (13), and use it with the exact Gibbs blocks. This is a normalized classical-quantum reference. Its actual record has the finite identity

\[
\begin{aligned}
\mathfrak D_{\mathrm e}(h)
&:=D(p\Vert r(h))+\sum p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm e}(h))\\
&=\mathfrak D_{\mathrm a}(h)
+\beta\sum p_\xi\langle R_j(h)\rangle_{\sigma_\xi}
+\Psi_{\mathrm e}(h)-\Psi_{\mathrm a}(h),\\
0\le\mathfrak D_{\mathrm e}(h)
&\le\mathcal C_{\mathrm e,N}^\diamond(h)
:=\mathcal C_{\mathrm a,N}^\diamond+\frac{450\beta|h|}{N}+\mathcal H_N^\diamond(h)
=O(\sqrt N).
\end{aligned}
\tag{24}
\]

The first actual-state correction is \(O(N^{-1})\); the weighted heat correction is \(O(1)\). The law \(p\), branch states, and physical support remain unchanged. The law \(r(h)\) is not replaced by a normalized exact tilted heat sum, for either sign of \(h\).

For completeness, the fixed-law tangent and exact Gibbs families are close in relative entropy in both directions. With \(\mathcal Q_{\mathrm a,h}=\bigoplus p_\xi\Gamma_{\xi,1}(h)\) and \(\mathcal Q_{\mathrm e,h}=\bigoplus p_\xi\Gamma_{\xi,\mathrm e}(h)\), direct Gibbs identities and (15), (18), (23) give

\[
\begin{gathered}
D(\mathcal Q_{\mathrm a,h}\Vert\mathcal Q_{\mathrm e,h})\le2\mathcal H_N^\diamond(h)=O(1),\\
D(\mathcal Q_{\mathrm e,h}\Vert\mathcal Q_{\mathrm a,h})
\le\mathcal H_N^\diamond(h)+\beta(r\mathcal E_N^\diamond+\overline d)=O(1).
\end{gathered}
\tag{25}
\]

These are separate exact Gibbs comparisons, not a relative-entropy triangle inequality.

## Finite exact source step

One can also compare two exact tilted Gibbs families directly. The countable first derivative requires its own dominator. Choose any \(b'>b\) and, only for this differentiation argument, enlarge the rank threshold to \(N\ge N_{b'}\). For each label set

\[
\begin{gathered}
E_\xi=\langle H\rangle_{\sigma_\xi},\quad u_\xi^0=\langle U_\xi(0)\rangle_{\sigma_\xi},\quad
v_\xi=\langle V^\diamond\rangle_{\sigma_\xi},\quad
D_j^*=\frac{(b')^2}{4g}\|\mathsf LC_j\|^2,\\
\varepsilon_* =\frac{4b'}{gN},\qquad d_j^*=2\varepsilon_*D_j^*,\\
M_\xi=\frac4\beta[\log Z]_++4E_\xi+(8+4\varepsilon_*)u_\xi^0
+4v_\xi+8D_j^*+4d_j^*,\qquad \sum p_\xi M_\xi<\infty.
\end{gathered}
\tag{26}
\]

Repeating (21) at the fixed subtraction strength \(1/4\), with upper bound \(\log Z+\beta d_j^*\), and discarding \(S(\sigma_\xi)\ge0\), gives \(\langle P_\xi(h)\rangle_{\Gamma_{\xi,\mathrm e}(h)}\le M_\xi\) uniformly on \(|h|\le b'\). The estimates used are \(P_\xi(h)\le2U_\xi(0)+V^\diamond+2D_j^*\) and \(|R_j(h)|\le\varepsilon_*U_{G,j}(0)\). Consequently

\[
\left|\langle Nw(Q)\rangle_{\Gamma_{\xi,\mathrm e}(h)}\right|
\le\frac{16}{gN}(M_\xi+D_j^*)+8N\|C_j\|^2.
\tag{27}
\]

This follows from \(|w(Q)|\le4\|Q\|^2\le8\|Q-C_j\|^2+8\|C_j\|^2\) and \(U_{G,j}(0)\le2P_\xi(h)+2D_j^*\). The right-hand side is summable with \(p\) at every fixed rank. The common-domain Gibbs first derivative exists on the larger open source band, and (27) permits countable differentiation of the finite pressure; equivalently one may integrate the individual first derivatives against this dominator. No second derivative or square of the insertion is used.

Put \(T=Nw(Q)\), \(\mu_L=\sum p_\xi\|\mathsf LC_j\|^2\le M_L\), and \(\overline D_b=b^2M_L/(4g)\). Decompose its exact reference expectation as

\[
\begin{gathered}
\sum p_\xi\langle T\rangle_{\Gamma_{\xi,\mathrm e}(h)}
=N\sum p_\xi w(C_j)-\frac{h\mu_L}{2g}+e(h)+t(h),\\
e(h)=N\sum p_\xi\langle\langle\mathsf LC_j,Q-C_j(h)\rangle\rangle_{\Gamma_{\xi,\mathrm e}(h)},\qquad
|e(h)|\le\sqrt{\frac{M_L\mathcal E_N^\diamond}{g}},\\
t(h)=\sum p_\xi\langle Nw(Q-C_j)\rangle_{\Gamma_{\xi,\mathrm e}(h)},\qquad
|t(h)|\le\mathcal R_N^\diamond:=\frac{8}{gN}(\mathcal E_N^\diamond+\overline D_b)=O(1).
\end{gathered}
\tag{28}
\]

The error \(e(h)\) uses Cauchy–Schwarz once across the actual law and once in each state; it involves only the second center moment and the chosen exact pin moment. Equation (15) gives the remainder bound without division by \(h\), so it also holds at \(h=0\).

For \(h_t=h_0+t\Delta h\) in the source band, the finite Gibbs Bregman identity and (28) yield

\[
\begin{aligned}
D(\mathcal Q_{\mathrm e,h_0}\Vert\mathcal Q_{\mathrm e,h_1})
&=\Psi_{\mathrm e}(h_1)-\Psi_{\mathrm e}(h_0)-\Delta h\,\Psi_{\mathrm e}'(h_0)\\
&=\frac{\beta(\Delta h)^2\mu_L}{4g}
+\beta\Delta h\int_0^1[e(h_0)-e(h_t)+t(h_0)-t(h_t)]\,dt\\
&\le\frac{\beta(\Delta h)^2M_L}{4g}
+2\beta|\Delta h|\sqrt{\frac{M_L\mathcal E_N^\diamond}{g}}
+2\beta|\Delta h|\mathcal R_N^\diamond
=O(\sqrt N).
\end{aligned}
\tag{29}
\]

Reversing the segment gives the same bound. The quadratic scalar drift is explicit. This is a finite first-derivative comparison; it does not assert a uniform second-derivative estimate under only second center moments.

## Actual pressure and remaining contribution

Let \(A_{\mathrm e}(h)=\sum p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm e}(h))\). The finite actual Gibbs identities and preservation of \(w(Q)\) give the exact formula

\[
\begin{gathered}
\Psi_{\mathrm e}(h_1)-\Psi_{\mathrm e}(h_0)
=-\beta\Delta h\,N\langle w(Q)\rangle_\rho
+A_{\mathrm e}(h_1)-A_{\mathrm e}(h_0),\\
0\le A_{\mathrm e}(h)\le\mathfrak D_{\mathrm e}(h)\le\mathcal C_{\mathrm e,N}^\diamond(h),\\
-\mathcal C_{\mathrm e,N}^\diamond(h_0)
\le A_{\mathrm e}(h_1)-A_{\mathrm e}(h_0)
\le\mathcal C_{\mathrm e,N}^\diamond(h_1).
\end{gathered}
\tag{30}
\]

This first-order contribution is exactly the bracket-Gram quartic \(N\langle w(Q)\rangle_\rho\); the \(450/N\) tangent error is absent from (30). Its value is retained and is not bounded away as an auxiliary error. The absolute endpoint remainder is at most the larger endpoint budget, not their sum.

For fixed deletion \(k=N-n\), division by \(d_n=n^2-1\asymp_k N^2\) makes the \(O(1)\) heat replacement allowance \(O_k(N^{-2})\), and the complete record and finite source allowance \(O_k(N^{-3/2})\). These are summable comparison costs. The complete separated record already includes its input cost, and is not added to the original record a second time.

The original commutator interaction term in the physical rank defect is still present. The true boundary modular, charged heat/carrier, interaction, overlap, and retained first-order pressure terms still require a combined estimate. Neither this exact tilt nor the summable auxiliary allowances establish the full pressure limit, energy limit, regulator removal, or low-temperature coefficient.

## Review status

The complete derivation, including all thirty numbered equations, passed an [independent full-file review](exact-quartic-tilt-review18.md). A separate focused audit of equations (26)–(30) also passed. The assembling agent independently read and rederived all thirty equations without finding a correction. No existing source, frozen weak-Gram batch, status, journal, or commit was changed.
