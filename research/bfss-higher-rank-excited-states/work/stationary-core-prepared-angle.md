# Stationary core prepared angle

Date: 2026-10-16. Batch: 046. Status: a sharp principal-angle bound and a finite radiation-dependent perturbation bound for actual closed homogeneous core traces. The bound uses the complete current form and the original source column. It gives zero exact reach only for a preparation extended by zero to every other part of a closed cut; it does not give zero reach on the contact cap alone. The unit [ENTRY](../ENTRY.md) was reread in full.

The [homogeneous return-current calculation](homogeneous-contact-return-current.md) proves the exact closed-cut current identity, including the pole equation and every other face. This note derives a quantitative separation in a positive trace norm. It is stronger than merely observing that a positive-current vector is not neutral, and its constant is optimal using only the current coercivity of the prepared subspace.

## Closed trace

Use the physical sector and exact scaled equation of [the connected source realization](stationary-connected-source-realization.md). Let the complete cut be

$$
\partial D_h=\Gamma_c\cup\Gamma_r\Subset\Omega_i.
\tag{1}
$$

As in the return-current calculation, choose the side so that the reference positive normal on the contact cap is outward. The rest includes all other normal, lateral and fast faces. Equivalently the sign on the cap can be reversed consistently; none of the angle conclusions depends on this choice.

In physical density coordinates write $f=\gamma u$ and $w=p_nu$, where $p_n=2d_{h,n}/(ih)$ is the actual scaled conormal. Set

$$
\mathcal V(f,w)=\frac12\binom{f+w}{f-w},
\qquad
\mathfrak J=\begin{pmatrix}I&0\\0&-I\end{pmatrix}.
\tag{2}
$$

Then

$$
\langle\mathcal V(f,w),\mathfrak J\mathcal V(f,w)\rangle
=\operatorname{Re}\langle f,w\rangle,
\qquad
\|\mathcal V(f,w)\|^2=\frac12(\|f\|^2+\|w\|^2).
\tag{3}
$$

All finite columns below are smooth on the internal cut, so both entries belong to $L^2$. If a Sobolev trace norm is preferred, replace $(f,w)$ in (2) by $(Q^{1/2}f,Q^{-1/2}w)$ for a positive elliptic impedance $Q$; the current and proof are unchanged. All resulting Hilbert Grams must use that same choice. A partition of a smooth closed cut uses a squared partition of unity on both rows, including every transition region.

Keep the exact augmented conservative lift

$$
\widehat H=\begin{pmatrix}H_b&C^*\\ C&0\end{pmatrix},
\quad
G=Q_{\rm high}\widehat H Q_{\rm high}>0,
\quad
\mathcal L_H=\Pi-G^{-1}Q_{\rm high}\widehat H\Pi,
\quad
S=\mathcal L_H^*\widehat H\mathcal L_H,
\quad
\mathcal K=\ker S.
\tag{4}
$$

Here $\Pi$ contains every interior Dirichlet pole coordinate, while $Q_{\rm high}=1-\Pi$ is eliminated by its actual inverse. No high or complementary response is discarded. Let $\mathcal U_i(b,z)=P_i^{\rm reg}b+z$. For $y\in\mathcal K$, the full augmented equation gives $Cb=0$, so $\mathcal U_i\mathcal L_Hy$ is homogeneous throughout the interior.

Define its balanced complete trace by

$$
B_\Sigma y=\mathcal V\mathcal C_{\partial D_h}\mathcal U_i\mathcal L_Hy,
\qquad
G_\Sigma=B_\Sigma^*B_\Sigma.
\tag{5}
$$

The exact identity from the return-current calculation is

$$
B_\Sigma^*\mathfrak J B_\Sigma=0.
\tag{6}
$$

The already established injectivity of the complete contact trace implies $G_\Sigma>0$ on $\mathcal K$ when this space is nonzero. No new uniform lower bound for $G_\Sigma$ is assumed. The angle estimate below is independent of its smallest eigenvalue.

## Prepared subspace

Fix a finite-dimensional part of the original source coefficient space and retain its complete original column $S_{2,h}$. Its current Gram is the established positive matrix

$$
G_{2,h}=S_{2,h}^*J_cS_{2,h}>0.
\tag{7}
$$

Extend this cap pair by zero to $\Gamma_r$ only for the purpose of defining a comparison subspace. Denote its balanced column by $A_h=\mathcal V(S_{2,h},0)$ and set

$$
H_{2,h}=A_h^*A_h,
\qquad
\iota_h=A_hH_{2,h}^{-1/2},
\qquad
P_h^{\rm prep}=\iota_h\iota_h^*.
\tag{8}
$$

Thus $\iota_h$ is a Hilbert isometry. This Hilbert normalization does not alter the physical source or its original coefficient extractor. In particular it is not a replacement of $\Gamma_{2,h}$ by least squares.

The exact current compression is

$$
J_{2,h}^{\rm bal}=\iota_h^*\mathfrak J\iota_h
=H_{2,h}^{-1/2}G_{2,h}H_{2,h}^{-1/2},
\qquad
c_h=\lambda_{\min}(J_{2,h}^{\rm bal})\in(0,1].
\tag{9}
$$

This is a concrete finite matrix formed from the original two-row column. The upper bound follows from $\|\mathfrak J\|=1$. On any chart with the established uniform source-current lower bound and a uniform complete source trace bound, $c_h\ge c_*>0$. At fixed $h$, positivity alone suffices for all following statements.

## Sharp angle

Put

$$
\theta_c^2=\frac{1+\sqrt{1-c^2}}2,
\qquad
\delta_c^2=1-\theta_c^2
=\frac{1-\sqrt{1-c^2}}2.
\tag{10}
$$

For every neutral vector $x$, meaning $\langle x,\mathfrak Jx\rangle=0$, and every unit vector $v\in\operatorname{Ran}\iota_h$, one has

$$
|\langle v,x\rangle|\le\theta_{c_h}\|x\|.
\tag{11}
$$

Indeed decompose into the two spectral spaces of $\mathfrak J$. Neutrality gives $\|x_+\|=\|x_-\|=\|x\|/\sqrt2$. If $j=\langle v,\mathfrak Jv\rangle\ge c_h$, then $\|v_\pm\|^2=(1\pm j)/2$. Cauchy--Schwarz in each sign gives

$$
|\langle v,x\rangle|
\le\frac{\sqrt{1+j}+\sqrt{1-j}}2\|x\|
=\theta_j\|x\|
\le\theta_{c_h}\|x\|.
\tag{12}
$$

Taking the supremum over $v$ and then substituting (5) proves the actual finite Gram inequalities

$$
\boxed{
B_\Sigma^*P_h^{\rm prep}B_\Sigma\le\theta_{c_h}^2G_\Sigma,
\qquad
B_\Sigma^*(I-P_h^{\rm prep})B_\Sigma\ge\delta_{c_h}^2G_\Sigma.
}
\tag{13}
$$

In particular, the normalized cross Gram obeys

$$
\boxed{
\|\iota_h^*B_\Sigma G_\Sigma^{-1/2}\|\le\theta_{c_h}<1.
}
\tag{14}
$$

Every principal cosine between the actual conservative closed-trace subspace and the prepared subspace is bounded by this explicit number. No entry of an unknown reachability Gram has been assumed positive to obtain (13).

The bound is sharp for current information alone. In $\mathbb C^2$ with $\mathfrak J=\operatorname{diag}(1,-1)$, take the unit prepared vector

$$
v_c=\binom{\sqrt{(1+c)/2}}{\sqrt{(1-c)/2}},
\qquad
x_0=\frac1{\sqrt2}\binom{1}{1}.
\tag{15}
$$

The second vector is neutral and $\langle v_c,x_0\rangle=\theta_c$. A stronger universal constant therefore requires additional information about the actual core traces.

## Closed reach and approximation

Equation (13) proves

$$
\operatorname{Ran}B_\Sigma\cap\operatorname{Ran}\iota_h=\{0\},
\qquad
\ker\bigl(B_\Sigma^*(I-P_h^{\rm prep})B_\Sigma\bigr)=\{0\}
\quad\text{on }\mathcal K.
\tag{16}
$$

Thus the exact prepared reach projector for the whole closed trace is zero. This conclusion concerns the specified preparation whose trace on every other face was set to zero. It does not identify the cap-only reach projector in [the earlier reachable Gram](contact-core-reachable-gram.md#prepared-reach).

Taking the adjoint in (14) also gives the quantitative approximation obstruction

$$
\boxed{
\inf_{y\in\mathcal K}\|\iota_ha-B_\Sigma y\|
\ge\delta_{c_h}\|a\|.
}
\tag{17}
$$

For a family with $c_h\ge c_*>0$, a nonzero normalized prepared vector cannot be approximated in the full closed trace norm with error tending to zero. In particular a claimed $o(h^{13/3})$ full closed-trace comparison to its one-cap zero extension is impossible. This says nothing adverse about the actual selected local field: its order-one transmitted component is present on the rest of the cut.

When the chosen full current frame places the reference preparation entirely in the positive spectral space of $\mathfrak J$, $c_h=1$ and both constants are $1/\sqrt2$. The first Gram in (13) is then at most one half of the total Gram. Such an adapted equivalent norm can be chosen for any uniformly positive finite preparation. Its positive projection is injective, and the subspace is the graph of a map $L$ on its positive projection with $\|L\|^2\le(1-c_h)/(1+c_h)<1$. Extend $L$ by zero on the orthogonal complement of that projection. With $A_L=(I-L^*L)^{-1/2}$ and $D_L=(I-LL^*)^{-1/2}$, the explicit change is

$$
U_L=\begin{pmatrix}A_L&L^*D_L\\ LA_L&D_L\end{pmatrix},
\qquad U_L^*\mathfrak J U_L=\mathfrak J.
\tag{17a}
$$

The inverse $U_L^{-1}$ sends the graph to the positive spectral space. Both operator norms are bounded in terms of $c_h^{-1}$; thus this is a uniformly equivalent norm when $c_h\ge c_*>0$. The value $1/\sqrt2$ refers to this declared norm, not automatically to an arbitrary unmodified physical trace norm.

## Selected source perturbation

For the selected exact realization, retain the complete incoming pair $\widehat S_{5,h}=S_{2,h}+e_h$ with $\Gamma_{2,h}e_h=0$ and $\|e_h\|=O(h^3)$. The return-current calculation proves

$$
\widehat S_{5,h}^*J_c\widehat S_{5,h}
=G_{2,h}+e_h^*J_ce_h=G_{2,h}+O(h^6).
\tag{18}
$$

Its zero extension remains a positive prepared subspace for small $h$. Apply (8)--(17) with its actual Hilbert Gram and actual current Gram. In the original fixed Hilbert norm the new coercivity differs from (9) by $O(h^3)$ when the finite source Gram is uniformly conditioned; the current error alone is quadratic, whereas the positive Hilbert Gram can have a linear cross term.

In the adapted frame of the preceding paragraph, current orthogonality also gives Hilbert orthogonality between $S_{2,h}$ and $e_h$. Denote the selected column's Hilbert and current Grams in that frame by $\widehat H_h$ and $\widehat G_h$. They differ by

$$
\widehat H_h-\widehat G_h
=2e_{h,-}^*e_{h,-}=O(h^6),
\tag{19}
$$

so the new $c_h$ is $1-O(h^6)$ and $\theta_{c_h}^2=\tfrac12+O(h^3)$. Both exact Cauchy rows and the arbitrary-phase $O(h^{9/2})$ part of $e_h$ are included. This does not assert that the selected field has zero rest-cut trace.

## Radiation-dependent perturbation

There is also an exact finite inequality for the outgoing lift on $\ker A$. Retain the established identities

$$
T=(I-iK_{\rm rad})^{-1}F,
\quad
\mathcal L=\mathcal L_H+iG^{-1}Q_{\rm high}R^*T,
\quad
A=S+T^*K_{\rm rad}T.
\tag{20}
$$

Let $B_{H,\Sigma}$ and $B_{+,\Sigma}$ be the balanced complete interior trace of $\mathcal U_i\mathcal L_H$ and $\mathcal U_i\mathcal L$, respectively, on the full finite matching space. Set

$$
C_\Sigma=\mathcal V\mathcal C_{\partial D_h}\mathcal U_i(G^{-1}Q_{\rm high}R^*,0),
\quad
D_S=S^\dagger T^*K_{\rm rad},
\quad
E_\Sigma=iC_\Sigma-B_{H,\Sigma}D_S.
\tag{21}
$$

With $P_0$ the orthogonal projection onto $\mathcal K$, direct substitution, as in the cap identity of [the reachable Gram](contact-core-reachable-gram.md#full-contact-pullback), gives

$$
x=P_0x-D_STx,
\qquad
B_{+,\Sigma}x=B_\Sigma P_0x+E_\Sigma Tx,
\qquad x\in\ker A.
\tag{22}
$$

Suppose the complete trace is written $B_{+,\Sigma}x=\iota_ha+r$. Equations (17) and (22) yield

$$
\boxed{
\delta_{c_h}\|a\|
\le\|r\|+\|E_\Sigma\|\,\|Tx\|,
\qquad x\in\ker A.
}
\tag{23}
$$

This is a derived finite bound, including the conservative spectral pseudoinverse, the actual high inverse and all pole columns. It uses no inverse of the full outgoing matching matrix. If $E_\Sigma=0$, (23) is read without division. Its constants need not be uniform in energy.

Equation (23) can certify radiation only after the complete omitted trace $r$ is controlled below its left side. The local $h^{13/3}$ observation supplies no such control: on a closed cut contained in its domain of homogeneity, the actual local preparation has an order-one completion on the other faces and its whole trace is neutral. Thus neither (13) nor (23) turns the local observation into a global radiation minor. They instead specify a sharp obstruction to discarding that completion and an explicit finite bound for any proposed comparison that keeps it.
