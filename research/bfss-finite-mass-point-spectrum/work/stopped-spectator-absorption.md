# Absorption of the weighted spectator current

## Result and scope

This forty-fifth-batch forward calculation retains the exact moving-floor radial quadratic form instead of the unspecified spectator constant in [Weighted assembly](stopped-weighted-assembly.md). The entry was reread in full. The completed weighted angular and assembly theorems are used without audit. Only this new note is written; a focused helper supplies the numerical radial-square calculation.

For the original fixed radial core profile $w_0=\rho_0^2$, define the explicit functional

$$
K_3(w_0)=\sup_{1<t<2}t^3[-w_0'(t)].
\tag{1}
$$

The forward estimate below gives a certified spectator margin whenever $K_3(w_0)\le26$. With $X_L=\|\sqrt{h_L}\eta\|^2$, it proves $q^2X_L/4+\mathcal Z_{\rm sharp}^L\le K_NE_s^L[\eta]+C_{N,R,q}M^2$, uniformly in $L$, with $\mathcal Z_{\rm sharp}^L\ge0$. The frozen aperture remains exactly $\delta=(8\sqrt N)^{-1}$. The proof retains the actual radial auxiliary coefficients, stopped interacting charges, moving-floor differential, and every original fast/suffix map.

The recorded construction specifies its radial pair only by its smoothness, partition, and support axioms. An explicit smooth pair satisfying all those axioms and $K_3<26$ is given below. This instantiates that previously unspecified profile choice. The result for an independently fixed numerical profile is conditional on its own bound (1); no equality of coefficient vectors for two different numerical profiles is asserted.

## Exact moving-floor coefficient

Use the notation of [Radial redistribution](stopped-geometric-current.md): the marked surviving coordinates are $(y,z)$, their radius is $r_v$, and all outside coordinates are $s$. Set

$$
R_c^2=R^2+\delta^2|s|^2,\qquad
t=r_v/R_c,\qquad
k(t)=-w_0'(t)\ge0,
\qquad
b=\frac{k(t)}{r_vR_c},\qquad
\beta=b\delta^2t^2.
\tag{2}
$$

The exact covector remains $dw=-b(y\cdot dy+z\cdot dz)+\beta s\cdot ds$. Its outside radial factor satisfies the numerical identity

$$
\boxed{
\frac{\beta^2|s|^2}{b}
=\delta^2 k(t)t^3\frac{\delta^2|s|^2}{R_c^2}
\le\delta^2K_3(w_0).
}
\tag{3}
$$

At $b=0$, the ratio is its zero extension. There is no profile-derivative constant hidden in (3).

Let $v$ be a canonical forced coefficient, with $T_\alpha v=qv\Gamma_\alpha+g_\alpha$, and let $F_z$ dilate its marked free coordinates. Write $O_\alpha$ for the complete outside canonical charge and $C_{s,\alpha}=c_\alpha(s)$. The fixed Clifford normalization gives $\|C_{s,\alpha}\|=\sqrt\kappa|s|$ and $\{O_\alpha,C_{s,\alpha}\}=2\kappa A_s$. Put $Z=\|\sqrt b F_zv\|$. The leading outside term in the descendant radial current is

$$
-\kappa\operatorname{Re}\langle A_sv,\beta F_zv\rangle
=-\operatorname{Re}\langle O_\alpha v,\beta C_{s,\alpha}F_zv\rangle
+\mathcal R_{s,\alpha}.
\tag{4}
$$

The remainder retains the scalar derivative terms from both $[O_\alpha,\beta]$ and $[F_z,\beta]$. In particular the exact real identity underlying (4) is

$$
\begin{aligned}
2\kappa\operatorname{Re}\langle A_sv,\beta F_zv\rangle
={}&2\operatorname{Re}\langle O_\alpha v,\beta C_{s,\alpha}F_zv\rangle\\
&+\operatorname{Re}\langle C_{s,\alpha}v,[O_\alpha,\beta]F_zv\rangle
+\operatorname{Re}\langle[F_z,\beta]C_{s,\alpha}v,O_\alpha v\rangle.
\end{aligned}
\tag{5}
$$

The analogous formula for the marked stopped cross retains $[S_\alpha,b]$ and $[F_z,b]$. These derivatives contribute only the already permitted inverse-radius remainders, not an additional leading coefficient in (3).

By (3), normalized charge averaging and Cauchy–Schwarz give exactly

$$
\left|\frac1{16}\sum_\alpha
\operatorname{Re}\langle O_\alpha v,\beta C_{s,\alpha}F_zv\rangle\right|
\le\sqrt\kappa\,\delta\sqrt{K_3}\,E_o[v]^{1/2}Z.
\tag{6}
$$

No rank, coordinate-count, or factor of sixteen is introduced. Completing this cross against one half of the positive radial square gives

$$
\kappa Z^2-\sqrt\kappa\,\delta\sqrt{K_3}\,E_o[v]^{1/2}Z
\ge\frac\kappa2Z^2-\frac{\delta^2K_3}{2}E_o[v].
\tag{7}
$$

The charge and source allocations below keep this explicit coefficient when applying the form to the actual weighted coefficient.

## Admissible numerical profile

The original profile axioms are those in [Ancestor-adapted frame](ancestor-adapted-frame.md): real smooth $\rho_0,\rho_1$ with $\rho_0^2+\rho_1^2=1$, $\rho_1=0$ below $1$, and $\rho_1=1$ above $2$. The radial sign theorem uses a nonincreasing $w_0=\rho_0^2$. No numerical function or upper slope was specified in those records.

Take $m(s)=c_m\exp[-1/(1-64s^2)]$ for $|s|<1/8$ and zero otherwise, where $c_m>0$ is chosen so that $\int m=1$. This is a nonnegative normalized $C_c^\infty$ mollifier supported in $[-1/8,1/8]$. Define

$$
f(t)=2\bigl(\mathbf1_{[5/4,7/4]}*m\bigr)(t),
\qquad
\theta(t)=\frac\pi2\int_{-\infty}^t f(u)\,du,
\qquad
\rho_0(t)=\cos\theta(t),\quad \rho_1(t)=\sin\theta(t).
\tag{8}
$$

Then $f\ge0$, $\int f=1$, $\|f\|_\infty\le2$, and $\operatorname{supp}f\subset[9/8,15/8]$. Hence $\theta$ is smooth, nondecreasing, equal to zero near and below $1$, and equal to $\pi/2$ near and above $2$. Both radial functions are nonnegative and smooth, including across their constant regions; their squared sum is exactly one. All fixed profile derivatives are finite and independent of rank.

Moreover,

$$
0\le-w_0'(t)=\sin(2\theta(t))\theta'(t)\le\pi,
\qquad
\boxed{K_3(w_0)\le8\pi<26.}
\tag{9}
$$

This uses only $t\le2$ on the transition. The support is strictly inside the previously permitted transition interval, so every original plateau, enlarged collar, and fixed fast gate remains applicable. The old scalar profile budgets, including their finite higher derivatives and Glaeser estimates, hold for this pair with fixed numerical constants. Since all previously retained rank/floor constants permit dependence on those fixed profile norms, their polynomial dependence on rank is unchanged.

Equations (8)--(9) specialize the radial parameter in the same original map formulas and in every stage of their source/reconstruction recurrence. The aperture, root partition, fast section, fast gate, auxiliary collar formulas, and deterministic stopping rule are unchanged. This is not a comparison between two analyzed coefficient arrays; the construction can be instantiated with (8) from its first stage. For a separate frame whose radial pair had already been fixed numerically, only the conditional statement with (1) applies until that pair's functional is checked.

## Numerical radial-square allocation

Define the favorable canonical radial form with the descendant-current convention by

$$
\mathcal R(v)
=-\frac q{16}\sum_\alpha
\operatorname{Re}\langle v\Gamma_\alpha,J_{w,\alpha}v\rangle,
\qquad J_{w,\alpha}=\tfrac12\{c_\alpha(dw),F_z\}.
\tag{10}
$$

The exact Ward expansion supplies $\kappa Z^2$, the marked stopped cross, and the negative outside cross (4). The latter's leading part consumes at most $\kappa Z^2/2$ by (7), with outside cost exactly $\delta^2K_3E_o[v]/2$.

Allocate another $\kappa Z^2/4$ to the marked stopped cross, the source pairing, and all scalar derivative terms that are linear in $Z$. Their costs are $C_\rho E_s[v]+C_\rho\|g\|_{\rm rms}^2+C_\rho R^{-2}\|v\|^2$, with finite constants depending on this fixed allocation. In particular (5) retains both derivative terms. Its second-line contribution is bounded by $C_\rho\delta^2R^{-1}\|v\|Z$, and the last term is bounded by $C_\rho\delta R^{-1}\|v\|E_o[v]^{1/2}$. The marked versions cost $C_\rho R^{-1}\|v\|Z$ and $C_\rho R^{-1}\|v\|E_s[v]^{1/2}$.

The remaining Clifford commutator has the exact source reduction $[D_z,c(dw)]=[T,c(dw)]-[S+O,c(dw)]$. Its expectation costs only $C_\rho R^{-1}\|v\|(E_s[v]^{1/2}+E_o[v]^{1/2}+\|g\|)$. Give all remaining outside-energy Young terms together the budget $\delta^2E_o[v]$, putting their complementary factors into $C_{\rho,\delta}R^{-2}\|v\|^2$. This choice does not enlarge the coefficient of the leading cross in (7). The marked and source terms use their already allowed budgets.

The resulting fully numerical leading estimate is

$$
\boxed{
\mathcal R(v)
\ge\frac\kappa4Z^2-C_\rho E_s[v]
-\delta^2\left(\frac{K_3}{2}+1\right)E_o[v]
-C_{\rho,\delta}\left(R^{-2}\|v\|^2+\|g\|_{\rm rms}^2\right).
}
\tag{11}
$$

All constants left unspecified in (11) multiply the permitted stopped energy, a small floor term, or the source. The nonvanishing outside coefficient is explicit. In particular, under $K_3\le26$,

$$
\frac{K_3}{2}+1\le14.
\tag{12}
$$

## Actual weighted coefficient and outside stopped charge

Return to the unchanged radial coefficient $\xi_{k,\sigma}=\mathcal F b_\sigma u=\mathcal F_0\beta_\sigma u$ of the weighted-assembly note, with $0<\sigma<1/4$. Put

$$
h=h_L(\Omega),\qquad r_L=\sqrt h,\qquad
v_{k,L}=r_L\xi_{k,\sigma},\qquad X_L=\|r_L\eta\|^2.
\tag{13}
$$

The completed actual transport and source statements give

$$
\begin{aligned}
\|v_{k,L}\|^2&\le X_L+C_{N,R}M^2,\\
T'v_{k,L}&=qv_{k,L}\Gamma+g_{k,L},\\
\|g_{k,L}\|_{\rm rms}
&\le\frac{P_N\sigma^{-3/2}}R\sqrt{X_L}
+C_{N,R,q,\sigma}M,\\
\|T'n_{k,L}\|_{\rm rms}
&\le\frac{P_N\sigma^{-4}}R\sqrt{X_L}
+C_{N,R,q,\sigma}M,\\
n_{k,L}&=r_L(\xi_{k,\sigma}-b_{\sigma,f}\eta_{{\rm ext},k}).
\end{aligned}
\tag{14}
$$

These are the original post-extraction coefficients, not an analysis of a weighted physical eigenstate. The leading norm constant is one because $\mathcal F_0\beta_\sigma$ contracts the monotone weight $h$ and the prefix weighted norm differs from the final actual one by a uniformly finite term.

Split the outside charge in the canonical product of $v_{k,L}$ as $O=S_o+D_o$, retaining every outside stopped interacting charge in $S_o$ and every outside free coordinate in $D_o$. The unweighted graded form gives exactly

$$
E_o[v_{k,L}]=E_{o,s}[v_{k,L}]+E_{o,f}[v_{k,L}].
\tag{15}
$$

There is no assumption of an exact split after inserting a nonconstant weight. Instead, transfer the outside stopped part using the actual graph mismatch in (14):

$$
S_ov_{k,L}
=b_{\sigma,f}S_o(r_L\eta_{{\rm ext},k})
-ic_{o,s}(db_{\sigma,f})r_L\eta_{{\rm ext},k}
+S_on_{k,L}.
\tag{16}
$$

The scalar derivative budget and the canonical sum of squares bound the last two terms. The derivative of $r_L$ costs at most $C M/\sqrt R$ on the original actual coefficient. Therefore

$$
E_{o,s}[v_{k,L}]
\le C\sigma^{-2}E_{o,s}^{\eta,L}
+P_N\sigma^{-8}R^{-2}X_L+C_{N,R,q,\sigma}M^2.
\tag{17}
$$

For completeness, the weighted outside stopped subset is controlled by the complete actual stopped energy up to a uniformly finite error. If $S=S_o+S_v$, graded anticommutation gives

$$
2\operatorname{Re}\langle S_o\eta,hS_v\eta\rangle
=\langle\eta,([S_o,h]S_v+[S_v,h]S_o)\eta\rangle.
\tag{18}
$$

Since $|dh|\le1$, this is bounded by $C M E_{\rm can}[\eta]^{1/2}$, independently of $L$. Consequently summing (17) over the at most $N$ original insertions costs at most $K_{N,\sigma}E_s^L[\eta]$ plus $P_N\sigma^{-8}R^{-2}X_L+C M^2$. The second term is made arbitrarily small relative to $q^2X_L$ by the polynomial floor. No outside interacting gradient has been substituted for a charge.

For the remaining outside *free* part, the exact product rule and Young's inequality give

$$
\begin{aligned}
E_{o,f}[v_{k,L}]
&\le\frac87 E_{o,f}^L[\xi_{k,\sigma}]
+8\|c_{o,f}(dr_L)\xi_{k,\sigma}\|_{\rm rms}^2,\\
E_{o,f}^L[\xi]&=\frac1{16}\sum_\alpha
\|r_LD_{o,\alpha}\xi\|^2.
\end{aligned}
\tag{19}
$$

The last squared norm is uniformly bounded by $C R^{-1}M^2$. Combining (12) and (19) makes the weighted free spectator coefficient at most $14(8/7)=16$.

The positive square in (11) also survives the weight derivative: on the radial transition $bh\le C_\rho\delta^{-2}/\Omega$, and $F_z(r_L\xi)=r_LF_z\xi-i(z\cdot\nabla r_L)\xi$. Hence a fixed numerical half of that square returns to $\|\sqrt{bh}F_z\xi\|^2$, with uniformly finite loss. The marked stopped transfer, radial slot comparison, and weighted source terms are precisely the completed ones in the weighted-assembly note. They add only a polynomial stopped-energy cost and an arbitrarily small multiple of $q^2X_L$ after choosing $\sigma$ and the floor.

Thus the sharper radial current has, on every original insertion, the form

$$
\boxed{
\mathcal J_{{\rm rad},k}^L
\ge\frac\kappa8\|\sqrt{b_kh}\,F_{v(k)}\xi_{k,\sigma}\|^2
-K_{N,\sigma}E_s^L[\eta]
-16\delta^2E_{o,f}^L[\xi_{k,\sigma}]
-\epsilon_kq^2X_L-C_{N,R,q,\sigma,\epsilon_k}M^2.
}
\tag{20}
$$

The displayed stopped term is a convenient whole-coefficient bound; summation only enlarges its polynomial. The small parameters $\epsilon_k$ include the original small radial-profile region and the new stopped-transfer floor term. Every outside stopped term has been retained and transferred, not discarded.

## Certified absorption margin

Insert (20) in the completed current assembly, retaining the same angular theorem, canonical coercivity, diagonal estimate, and uniformly finite ancestor/outside current comparison. Choose the existing auxiliary parameters and polynomial floor so that the total weighted-mass error and diagonal free-energy loss have the numerical budgets used in that assembly. Its final algebra now gives

$$
\boxed{
E_f^L[\eta]+\mathcal Z_{\rm sharp}^L
\le K_{\rm sharp,N}E_s^L[\eta]+\mathcal S_{\rm sharp}^L
+C_{N,R,q}M^2,
\qquad
\mathcal S_{\rm sharp}^L=32\delta^2\sum_kE_{o,f}^L[\xi_{k,\sigma}].
}
\tag{21}
$$

Here $\mathcal Z_{\rm sharp}^L\ge0$ includes the surviving radial squares and the canonical positive radial term. The factor $32$ is twice the local $16$ in (20), because the corrected escape identity contains $2J_B$. Equation (21) is a sharper bound on the original current. It does not claim that the earlier bookkeeping quantity with an arbitrarily enlarged unspecified $C_r$ is itself smaller than $\mathcal S_{\rm sharp}^L$.

The free spectator energy in (21) has a numerical norm bound. From (14), canonical positivity, and the product rule in (19),

$$
\|r_LD_o\xi_{k,\sigma}\|_{\rm rms}
\le\left(q+\frac{P_N\sigma^{-3/2}}R\right)\sqrt{X_L}
+C_{N,R,q,\sigma}M.
\tag{22}
$$

Enlarge the polynomial floor so that $P_N\sigma^{-3/2}/(qR)\le1/8$. Young's inequality with parameter $1/8$ gives

$$
E_{o,f}^L[\xi_{k,\sigma}]
\le\left(\frac98\right)^3q^2X_L+C_{N,R,q,\sigma}M^2
\le\frac32q^2X_L+C_{N,R,q,\sigma}M^2.
\tag{23}
$$

There are at most $N-1$ original insertion stages. At the unchanged $\delta^2=1/(64N)$, equations (21)--(23) therefore give the certified margin

$$
\boxed{
\mathcal S_{\rm sharp}^L
\le\frac34q^2X_L+C_{N,R,q}M^2.
}
\tag{24}
$$

All inequalities are uniform in $L$. Increasing the floor was used only to control terms with an explicit inverse radius; the nonvanishing coefficient $3/4$ comes from the exact profile functional, square allocation, and frozen aperture.

Finally use the accepted actual weighted identity $q^2X_L=E_s^L+E_f^L+O(M^2)$. Equations (21) and (24) imply both

$$
\boxed{
\begin{aligned}
\frac14E_f^L+\mathcal Z_{\rm sharp}^L
&\le\left(K_{\rm sharp,N}+\frac34\right)E_s^L+C_{N,R,q}M^2,\\
\frac14q^2X_L+\mathcal Z_{\rm sharp}^L
&\le(K_{\rm sharp,N}+1)E_s^L+C_{N,R,q}M^2.
\end{aligned}
}
\tag{25}
$$

This is the desired actual spectator absorption. It proves the complete weighted free/stopped comparison and a strictly positive weighted-mass coefficient without a weighted stopped-energy upper bound.

## Remaining positive stopped band

The accepted [Stopped weighted energy](stopped-weighted-energy.md) now reduces the remaining condition to one actual positive spectral band. Let $K=K_{\rm sharp,N}+1$, $c_*=(16/15)^{1/2}$, $\zeta=(R^2+|z|^2)^{1/2}$, and $w_L=L\zeta/(L+\zeta)$. For any fixed $\varepsilon>0$, put

$$
a=\frac{q^2}{8Kc_*},\qquad b=q^2+\varepsilon,
\qquad P_{a,b}=\mathbf1_{(a,b)}(H_s).
\tag{26}
$$

The original stopping support and the proved excess-energy estimate give

$$
E_s^L[\eta]
\le c_*aX_L+c_*b\|\sqrt{w_L}P_{a,b}\eta\|^2
+C_{N,R,q,\varepsilon}M^2.
\tag{27}
$$

Substitute (27) into the second line of (25). The low stopped spectrum consumes exactly $q^2X_L/8$. Therefore

$$
\boxed{
\frac18q^2X_L+\mathcal Z_{\rm sharp}^L
\le Kc_*b\|\sqrt{w_L}P_{a,b}\eta\|^2
+C_{N,R,q,\varepsilon}M^2.
}
\tag{28}
$$

In particular, the single remaining sufficient moment condition is

$$
\|\zeta^{1/2}\mathbf1_{(a,b)}(H_s)\eta\|<\infty.
\tag{29}
$$

No separate spectator moment is now required for the profile specialization (8), or for any independently fixed admissible profile satisfying $K_3\le26$. The band in (29) is the spectral band of the actual sum of stopped Hamiltonians; it may contain continuous spectrum and is not identified with a positive child eigenvalue. Its moment has not been established here. Thus spectator absorption is completed, while the dynamical positive-band moment and the original finite-mass point-spectrum question remain unresolved. The new derivation is pending independent review.
