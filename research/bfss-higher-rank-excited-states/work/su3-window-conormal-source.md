# SU(3) window conormal source

Date: 2026-10-25. Batch: 105. Status: a quantitative conormal bound for the actual filtered narrow-window source on the doubled capture ball, and a bound for its complete physical resolvent response. The complete local band and its multiplicity remain. The [entry](../ENTRY.md) was read fully. The Gaussian filter, actual wave locality and source placement from [transmission spectral window](su3-transmission-spectral-window.md) are accepted inputs; their response-compression argument is not repeated.

The conormal estimate below is tested on the actual source map. It is not a conormal lower bound or a bound for every normalized vector in the local spectral band. No exterior inverse is assumed.

## Actual ball and source

Keep the original parameters and complete physical operators:

\[
\begin{gathered}
p=1+M,\quad M\ge1,\quad E\in[M/2,M],\qquad
L=2^{4835}p,\quad S=2L,\quad \Omega=B_S,\\
s=2^{40}+8\log(2p),\qquad t=L^2/(2s),\qquad
\zeta=2^{-19500}\sqrt M\,p^{-5},\quad z=E+i\zeta,\\
D=H_\Omega^D,\qquad
c_E=f_{E,t}(D)\Pi_Er_\Omega A,\qquad
\mathcal C_E=e_\Omega c_E,\qquad
B_\Omega=\tfrac12\partial_n\big|_{\partial\Omega}.
\end{gathered}
\tag{1}
\]

Here \(A\) has support in \(B_L\), \(\|A\|\le1\), and \(\Pi_E\) is the entire actual window
\([(\sqrt E-\omega)^2,(\sqrt E+\omega)^2]\), with \(\omega=\sqrt2s/L\). In particular \(tE\ge s\), \(s>1\), and \(\omega<\sqrt E/2\). All gauge, ordinary, Clifford and child components are included.

The result will be
\(\|B_\Omega c_E\|\le2^{-30000}p^{-43/8}\), together with an actual full-response bound for the boundary source \(\operatorname{tr}_{\partial\Omega}^*B_\Omega c_E\). Norms of maps in this note are over all original physical source inputs.

## Full-ball upper conormal identity

For an arbitrary physical Dirichlet vector \(w\in D(D)\), put \(f=(D-E)w\), \(n=\|w\|\), \(r=\|f\|\), and \(k=\|\nabla w\|\). The literal coefficients satisfy \(V\ge0\), \(X\cdot\nabla V=4V\), \(X\cdot\nabla F=F\), and \(\|F(X)\|\le28S\) on the ball. Green's identity with \(X\cdot\nabla+36\), retaining the residual \(f\), gives

\[
\boxed{
\begin{aligned}
S\|B_\Omega w\|^2
&=E n^2-3\langle w,Vw\rangle-\tfrac32\langle w,Fw\rangle
-\operatorname{Re}\langle(X\cdot\nabla+35)w,f\rangle,\\
\|B_\Omega w\|^2
&\le(E/S+42)n^2+rk+(35/S)rn,\\
k^2&\le2(E+28S)n^2+2rn .
\end{aligned}}
\tag{2}
\]

For the first line, the boundary value of \((X\cdot\nabla+36)w\) is \(S\partial_nw\). The interior commutator is \(2T-4V-F\); substituting \(\langle T\rangle=En^2+\operatorname{Re}\langle w,f\rangle-\langle V\rangle-\langle F\rangle\) gives the displayed constant 35. The identity extends from smooth Dirichlet vectors by the actual bounded-ball elliptic domain. It is summed over the full Clifford carrier. Positivity of \(V\) removes the quartic term from the upper bound, so no estimate by \(S^4\) is used.

## Filter at the physical boundary

Write \(v=f_{E,t}(D)r_\Omega Ah\), with \(\|h\|=1\), and put
\[
\mathcal O=\{\rho>15L/8\}\cap\Omega,\qquad
\epsilon_{\rm loc}=e^{-49s/64}.
\]
The Gaussian wave representation is

\[
\begin{gathered}
f_{E,t}(D)=\int_{\mathbb R}k_t(\tau)\cos(\tau\sqrt D)\,d\tau,
\qquad
Df_{E,t}(D)=-\int_{\mathbb R}k_t''(\tau)\cos(\tau\sqrt D)\,d\tau,\\
k_t(\tau)=
\frac{2}{1+e^{-4tE}}\,
\frac{e^{-\tau^2/(4t)}}{\sqrt{4\pi t}}\cos(\tau\sqrt E).
\end{gathered}
\tag{3}
\]

Both integrals are operator-norm convergent. The second follows by integration by parts in the time kernel, so it imposes no derivative on the input \(Ah\). The physical wave speed is \(1/\sqrt2\). Since \(\operatorname{dist}(\mathcal O,B_L)=7L/8\), the localized cosine operator vanishes for \(|\tau|<T:=7\sqrt2L/8\).

Let \(g_t(\tau)=(4\pi t)^{-1/2}e^{-\tau^2/(4t)}\). Direct Gaussian integration gives
\[
\int_{|\tau|\ge T}g_t\le2\epsilon_{\rm loc},\quad
\int_{|\tau|\ge T}|\tau|g_t\le2\sqrt t\,\epsilon_{\rm loc},\quad
\int_{|\tau|\ge T}\tau^2g_t
\le(2\sqrt t\,T+4t)\epsilon_{\rm loc}.
\]
Differentiating the literal kernel in (3) then bounds its second-derivative tail by
\((4E+4\sqrt{E/t}+4/t+T/t^{3/2})\epsilon_{\rm loc}\).
Since \(T/\sqrt t<2\sqrt s\) and \(tE\ge s\), this is at most \(16p\epsilon_{\rm loc}\). Consequently,

\[
\boxed{
\|\mathbf1_{\mathcal O}v\|\le4\epsilon_{\rm loc},
\qquad
\|\mathbf1_{\mathcal O}Dv\|\le16p\epsilon_{\rm loc}.
}
\tag{4}
\]

This is a boundary-collar estimate for the actual operator. No free exterior equation or local spectral projection is commuted through \(A\).

To pass from (4) to a conormal, use the original smooth switch \(h_0\), with \(|h_0'|\le3\), \(|h_0''|\le12\), and set
\[
\xi=h_0(16\rho/L-30),\qquad
\eta=h_0(32\rho/L-62).
\]
Then \(\xi=1\) on the support of \(\eta\), \(\eta=1\) near \(\partial\Omega\), and
\(|\nabla\xi|\le48/L\), \(|\nabla\eta|\le96/L\), \(|\Delta\eta|\le2^{15}/L^2\).
The physical localization identity, \(V\ge0\), and \(F\ge-28S\) give
\[
\|\nabla(\xi v)\|^2
\le2\|\xi v\|\,\|\xi Dv\|
+56S\|\xi v\|^2+\||\nabla\xi|v\|^2
\le2^{11}S\epsilon_{\rm loc}^2 .
\]
For \(w=\eta v\), both literal cutoff terms remain:
\((D-E)w=\eta(D-E)v-\nabla\eta\cdot\nabla v-\frac12\Delta\eta\,v\).
The displayed bounds and the original value of \(L\) give

\[
\|w\|\le4\epsilon_{\rm loc},\qquad
\|\nabla w\|\le2^7\sqrt S\,\epsilon_{\rm loc},\qquad
\|(D-E)w\|\le2^5p\,\epsilon_{\rm loc}.
\tag{5}
\]

Since \(B_\Omega w=B_\Omega v\), inserting (5) into (2) proves

\[
\|B_\Omega f_{E,t}(D)r_\Omega A\|
\le2^7p^{1/2}S^{1/4}\epsilon_{\rm loc}.
\tag{6}
\]

## Complete narrow band

The off-window term must also be controlled in a graph norm, rather than only in mass. The actual Gaussian filter obeys

\[
\|(1-\Pi_E)f_{E,t}(D)\|\le2e^{-s},
\qquad
\|D(1-\Pi_E)f_{E,t}(D)\|\le4p e^{-s}.
\tag{7}
\]

For the second bound, write \(x=\sqrt\lambda-\sqrt E\). On \(x\ge\omega\), \((\sqrt E+x)^2e^{-tx^2}\) is decreasing because \(tx(\sqrt E+x)\ge1\), and its endpoint is at most \(3E e^{-s}\). On \(x\le-\omega\), the first Gaussian costs at most \(Ee^{-s}\). The reflected Gaussian satisfies
\(\lambda e^{-t(\sqrt\lambda+\sqrt E)^2}\le(et)^{-1}e^{-tE}\le Ee^{-s}\).
The denominator of the filter is at least one. These bounds prove (7) on the complete spectral complement.

For \(y=(1-\Pi_E)f_{E,t}(D)r_\Omega Ah\), (7) gives \(\|y\|\le2e^{-s}\), \(\|(D-E)y\|\le8pe^{-s}\), and, by (2), \(\|\nabla y\|\le32\sqrt S e^{-s}\). A further use of the upper conormal bound in (2) yields
\(\|B_\Omega y\|\le32p^{1/2}S^{1/4}e^{-s}\).
Combining this with (6) proves the source-tested result

\[
\boxed{
\|B_\Omega c_E\|
\le2^8p^{1/2}(2L)^{1/4}e^{-49s/64}
\le2^{-30000}p^{-43/8}
\le2^{-10500}\zeta .
}
\tag{8}
\]

Indeed, the polynomial factor is \(2^{1217}p^{3/4}\), while
\(e^{-49s/64}=e^{-49\cdot2^{34}}(2p)^{-49/8}\).
The numerical constant in (8) is deliberately much weaker than this expression. The entire \(\Pi_E\), including all its multiplicities, remains in \(c_E\).

## Actual boundary-source response

Let \(\mathcal V_{H,p}=D(H^{1/2})\) carry the full physical norm
\(\|u\|_{\mathcal V_{H,p}}^2=q_H[u]+p\|u\|^2\).
The trace on the sphere \(\Sigma=\partial B_S\) has an explicit bound in this norm:

\[
\boxed{\quad
\|\operatorname{tr}_\Sigma u\|_{L^2(\Sigma)}
\le32\sqrt{S/p}\,\|u\|_{\mathcal V_{H,p}}
=2^{2423}\|u\|_{\mathcal V_{H,p}} .
\quad}
\tag{9}
\]

Here is a local proof that pays the large radius. Choose a radial multiplier equal to one on \(S-1\le\rho\le S\), supported in \(S-2<\rho<S+1\), with derivative at most three. The physical charge product rule gives \(q_H[\eta_1u]\le2q_H[u]+9\|u\|^2\). Since \(V\ge0\) and \(\|F\|\le28(S+1)\) on this collar,
\(\|\nabla(\eta_1u)\|^2\le4q_H[u]+128S\|u\|^2\).
The one-dimensional radial trace inequality and \((S/(S-1))^{71}<2\) give
\(\|\operatorname{tr}_\Sigma u\|^2\le4(\|\eta_1u\|^2+\|\nabla(\eta_1u)\|^2)\le2^{10}(S/p)\|u\|_{\mathcal V_{H,p}}^2\), proving (9). No unweighted global kinetic bound is assumed.

Define the actual distributional boundary source
\(\mathcal B_E=\operatorname{tr}_\Sigma^*B_\Omega c_E\).
Equations (8)–(9) and the full physical spectral theorem imply

\[
\boxed{
\|\mathcal B_E\|_{\mathcal H\to\mathcal V_{H,p}^*}
\le2^{-27000}p^{-43/8},
\qquad
\|\zeta R_H(z)\mathcal B_E\|_{\mathcal H\to\mathcal H}
\le2^{-26999}p^{-39/8}\le2^{-7498}\zeta.
}
\tag{10}
\]

For the second estimate,
\(\zeta\|R_H(z)\|_{\mathcal V_{H,p}^*\to\mathcal H}
\le\sqrt{2p}\), from the scalar spectral bound
\(\zeta^2(\lambda+p)/|\lambda-z|^2\le2p\).
The final inequality uses \(p^{1/8}/\sqrt M\le2^{1/8}\) for \(M\ge1\). Thus (10) controls the complete physical response of this conormal source, including every point and continuous branch. Its coefficient is far below the existing amplitude target \(2^{-7337}p^{-2}\). No interior or exterior transmission inverse is estimated separately.

The exact zero-extension identity is
\[
(H-z)\mathcal C_E
=e_\Omega(D-z)c_E+\mathcal B_E
\quad\text{in }\mathcal V_{H,p}^* .
\tag{11}
\]
The result pays the full second term of (11). It does not bound the remaining volume spectral residual after the coherent response, does not make \(B_\Omega\Pi_E\) small, and does not imply a conormal injection on the whole narrow band. In particular, the desired observation \(\mathcal C_E^*B_\zeta(E)\mathcal C_E\) remains unresolved. The new component is the explicitly small conormal source and its actual full resolvent response for the literal filtered source placement.
