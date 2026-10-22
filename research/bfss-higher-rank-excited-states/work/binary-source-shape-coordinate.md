# Binary source shape coordinate

Date: 2026-10-22. Batch: 078. Status: the first two coefficients of the actual triangle normal potential determine the local shape variables \(R,C^2\) exactly. Their centered Gram on the original Gaussian/odd-Hermite profile has two quantitatively different scales, \(h^{4/3}\) and \(h^{8/3}\). This identifies a concrete shape-observation algebra and its conditioning cost. It does not assert that the physical source-plus-range module generates those multipliers or covers the full point kernel.

The unit [ENTRY](../ENTRY.md) was read in full. The potential is the actual one retained in [source potential return](binary-source-potential-return.md), and the profile is the unchanged one in [fixed-type crossing packet](fixed-type-crossing-packet.md). The full source remains the fixed ordered map of [source family point coupling](binary-source-family-point-coupling.md), in the original \((\Lambda,C)=((6,6,6,0),-1)\) sector. The finite coefficient and Gaussian moment calculations below are new; no old certificate was rerun.

## Actual potential coefficient

Let

$$
a=\frac{R}{\sqrt2}+\sqrt{\frac32}\,C,\qquad
b=\frac{R}{\sqrt2}-\sqrt{\frac32}\,C,\qquad
a,b>0.
\tag{1}
$$

The complete scalar triangle splitting has the convergent local expansion

$$
\begin{aligned}
\delta(R,C,s)
&=\sqrt{a^2+\frac32s^2}
+\sqrt{b^2+\frac32s^2}-a-b\\
&=\alpha_1(R,C)s^2+\alpha_2(R,C)s^4+O(s^6),\\
\alpha_1&=\frac34\left(\frac1a+\frac1b\right),\qquad
\alpha_2=-\frac9{32}\left(\frac1{a^3}+\frac1{b^3}\right).
\end{aligned}
\tag{2}
$$

The expansion is uniform with differentiated bounds on a compact regular chart with \(a,b\) bounded away from zero and \((3/2)s^2<\min(a^2,b^2)\) by a fixed margin. Both coefficients are actual shape multipliers in the retained scalar expression, rather than independently chosen probe functions.

Put

$$
u=\frac43\alpha_1=\frac1a+\frac1b,\qquad
v=-\frac{32}{9}\alpha_2=\frac1{a^3}+\frac1{b^3},\qquad
p=\frac{u^3-v}{3u}.
\tag{3}
$$

Elementary symmetric identities give the exact inverse

$$
\boxed{
p=\frac1{ab}>0,\qquad
R=\frac{u}{\sqrt2\,p},\qquad
C^2=\frac16\left(\frac{u^2}{p^2}-\frac4p\right).
}
\tag{4}
$$

Thus \(\alpha_1,\alpha_2\) determine the shape up to the actual \(C\mapsto-C\) reflection. They cannot distinguish the two signs of \(C\), and no such claim is needed for the original fixed odd scalar envelope.

There is a quantitative nonsingularity statement on the reflected quotient. With \(t=C^2\) and \(q=ab=(R^2-3t)/2\),

$$
\boxed{
\det\frac{\partial(\alpha_1,\alpha_2)}{\partial(R,t)}
=\frac{243R}{128q^4}>0.
}
\tag{5}
$$

For a direct derivation, write \(S=a+b\). Then \(u=S/q\), \(v=S^3/q^3-3S/q^2\), and
\(\det\partial(u,v)/\partial(S,q)=3S/q^4\).
Combining the two constant coefficient factors in (3) with
\(\det\partial(S,q)/\partial(R,t)=-3\sqrt2/2\)
gives (5).

At the original central shape \(R_0=\sqrt2a_0,C=0\), the determinant is
\(243\sqrt2/(128a_0^7)\).
The corresponding Jacobian in \((R,C)\) has an additional factor \(2C\) and vanishes at the symmetric shape. This is the geometric reason that the second small shape direction is quadratic in \(C\). Inverse constants retain the positive root lengths; they are not uniform when a root separation collapses or the contact scale grows.

## Higher scalar coefficient

The entire scalar Taylor tower contains no additional independent shape coordinate. Let
\(m_k=a^{-k}+b^{-k}\).
With \(u,p\) from (3),

$$
m_0=2,\qquad m_1=u,\qquad
m_k=u\,m_{k-1}-p\,m_{k-2}.
\tag{6}
$$

The actual coefficient of \(s^{2j}\) is

$$
\alpha_j=\binom{1/2}{j}\left(\frac32\right)^j m_{2j-1}.
\tag{7}
$$

For example \(m_3=v\) and
\(m_5=u^5-5pu^3+5p^2u\).
Equations (3), (6)--(7) express every scalar coefficient as a rational function of \(\alpha_1,\alpha_2\), with denominators bounded away from zero on a fixed compact regular chart.

This concerns the scalar normal potential only. It does not eliminate any higher occupation, Clifford component or global binary threshold from the full physical equation.

## Original Gaussian Gram

Keep the original width \(\sigma=h^{2/3}\), the even \(R-R_0\) Gaussian and the first odd \(C\)-Hermite factor. Write the uncut product and the actual normalized profile as

$$
g^0(R,C)=\varphi_0^\sigma(R-R_0)\varphi_1^\sigma(C),
\qquad g=n_g^{-1}\theta g^0,\qquad \|g\|=1.
\tag{8}
$$

Here \(\theta\) is the original fixed regular-chart cutoff and \(n_g\) its old normalization. All rational-coefficient Grams below use this actual \(g\); uncut Gaussian moments are used only to evaluate its finite Taylor expansion. Let

$$
A_0=\alpha_1(R_0,0)=\frac3{2a_0},\qquad
B_0=\alpha_2(R_0,0)=-\frac9{16a_0^3},
\qquad
F_1=\frac{\alpha_1}{A_0}-1,\qquad
F_2=\frac{\alpha_2}{B_0}-3\frac{\alpha_1}{A_0}+2.
\tag{9}
$$

The first-order \(R\) variation cancels in \(F_2\). Denote expectation in the actual normalized \(|g|^2\) measure by brackets, and set
\(\widetilde F_j=F_j-\langle F_j\rangle_g\).
The finite Gram of the two centered actual coefficient columns is

$$
\mathfrak G_{ij}
=\langle\widetilde F_i g,\widetilde F_jg\rangle.
\tag{10}
$$

To evaluate its first nonzero terms, put
\(x=R-R_0\), \(\epsilon=\sigma/(\sqrt2a_0)\),
\(X=x/\sigma\), \(Y=C/\sigma\).
In the uncut product measure, the independent normalized variables have the exact moments

$$
\begin{gathered}
\langle X^2\rangle=\frac12,\quad
\langle X^4\rangle=\frac34,\qquad
\langle Y^2\rangle=\frac32,\quad
\langle Y^4\rangle=\frac{15}{4},\\
A_2=X^2+3Y^2,\qquad
A_3=X^3+9XY^2,\\
\langle A_2\rangle=5,\qquad
\operatorname{Var}(A_2)=14,\qquad
\langle XA_3\rangle=\frac{15}{2}.
\end{gathered}
\tag{11}
$$

The actual rational functions in (9) expand as

$$
F_1=-\epsilon X+\epsilon^2A_2-\epsilon^3A_3+O(\epsilon^4),
\qquad
F_2=3\epsilon^2A_2-7\epsilon^3A_3+O(\epsilon^4).
\tag{12}
$$

Centering and keeping the parity cancellations gives the new finite calculation

$$
\boxed{
\begin{aligned}
\mathfrak G_{11}
&=\frac{\sigma^2}{4a_0^2}
+\frac{29\sigma^4}{4a_0^4}
+O(\sigma^6/a_0^6),\\
\mathfrak G_{12}
&=\frac{189\sigma^4}{8a_0^4}
+O(\sigma^6/a_0^6),\\
\mathfrak G_{22}
&=\frac{63\sigma^4}{2a_0^4}
+O(\sigma^6/a_0^6),\\
\det\mathfrak G
&=\frac{63\sigma^6}{8a_0^6}
+O(\sigma^8/a_0^8).
\end{aligned}
}
\tag{13}
$$

For example, the three dimensionless fourth-order coefficients are
\[
\operatorname{Var}(A_2)+2\langle XA_3\rangle=29,\qquad
3\operatorname{Var}(A_2)+7\langle XA_3\rangle=\frac{189}{2},\qquad
9\operatorname{Var}(A_2)=126.
\]
These give (13) after substituting \(\epsilon=\sigma/(\sqrt2a_0)\). The calculation uses only exact rational Gaussian moments.

The fixed original chart cutoff stays inside the regular region. Its transition is separated from \((R_0,0)\), so restoring that cutoff and its original normalization changes every displayed finite Gaussian moment by an exponentially small tail, with the corresponding fixed polynomial factors. The rational coefficients are evaluated only on that chart; no singular extension through \(a=0\) or \(b=0\) is integrated. Taylor remainders are bounded on the fixed regular support before using Gaussian concentration.

For sufficiently small \(\sigma/a_0\), the Gram is positive and has eigenvalue scales

$$
\boxed{
\lambda_{\max}(\mathfrak G)
=\frac{\sigma^2}{4a_0^2}+O(\sigma^4/a_0^4),\qquad
\lambda_{\min}(\mathfrak G)
=\frac{63\sigma^4}{2a_0^4}+O(\sigma^6/a_0^6).
}
\tag{14}
$$

Thus normalizing the independent second shape direction costs order
\(a_0^2\sigma^{-2}=a_0^2h^{-4/3}\).
This cost is present even before Euler derivative estimates or the full physical reconstruction are applied. The affine changes in (9) also retain their displayed \(a_0\)-dependent constants.

The Gram (13) belongs to the actual tangential factor and actual potential coefficients. It is not the point Gram \(S^*P_ES\), and it is not the Gram after applying the original nonunitary spectral filters and dressing. Their original ordered map and mass matrix remain necessary.

## Coordinate observation algebra

There is an exact interpretation of the small second direction. Direct Gaussian identities give

$$
\begin{aligned}
(R-R_0)g_{01}
&=\frac{\sigma}{\sqrt2}g_{11},\\
\left(C^2-\frac32\sigma^2\right)g_{01}
&=\frac{\sqrt6}{2}\sigma^2g_{03}.
\end{aligned}
\tag{15}
$$

Their centered Gram is

$$
\operatorname{Gram}
\left[(R-R_0)g,\left(C^2-\frac32\sigma^2\right)g\right]
=\operatorname{diag}\left(\frac{\sigma^2}{2},
\frac{3\sigma^4}{2}\right).
\tag{16}
$$

As in (13), fixed-cutoff versions retain the old normalization and exponentially small source-side tails. Equations (4) and (15) identify actual shape directions that the coefficient multipliers could resolve; they do not declare these directions independently observed.

More generally, fix a compact reflected shape patch on which the original cutoff is nonzero in its interior. The unital algebra of real polynomials in \(\alpha_1,\alpha_2\) separates points of its \((R,C^2)\) quotient by (4). It is therefore uniformly dense in continuous even-in-\(C\) scalar functions on that patch. This can also be seen directly by uniformly approximating the positive reciprocal functions in (4), then ordinary coordinate polynomials.

Since the original odd Gaussian is nonzero almost everywhere away from \(C=0\), which has measure zero, multiplication gives

$$
\boxed{
\overline{
\{p(\alpha_1,\alpha_2)g:\ p\text{ a polynomial}\}
}^{\,L^2}
=
\{\text{odd scalar shape profiles supported in the same patch}\}.
}
\tag{17}
$$

The equality uses the fixed original scalar parity and the support where \(g\ne0\). It is an algebraic density statement for this local shape factor, not a completeness theorem for the physical eigenspace. It neither changes the angular/Clifford coefficient nor covers a different compensated parity or a region outside the source chart.

## Physical module requirement

The significant remaining question is whether the original source and the actual range of \(H-E\) generate the multiplier columns in (17), with controlled errors. Knowing that \(\delta\) contains \(\alpha_1s^2+\alpha_2s^4+\cdots\) is not a proof of that generation. The normal radial equation couples those coefficients to higher radial jets, the shape Hamiltonian, the axis operator, the fixed filters, the collar source and the complete physical complement.

These shape multipliers act before the original ordered preparation map. If that map is denoted by \(\mathcal K_h\), its weighted column is \(\mathcal K_h\mu\Phi_h\), not a declared physical multiplication \(\mu_{\rm phys}\mathcal K_h\Phi_h\). Their difference contains the exact operator \(\mathcal K_h\mu-\mu_{\rm phys}\mathcal K_h\), with its filter, dressing, endpoint and realization commutators. No bound for this difference is supplied or hidden in the coordinate inverse.

In particular, multiplication on the left does not preserve the physical range without an additional commutator. For a smooth invariant scalar multiplier \(\mu\) in the chart and an actual domain vector \(v\),

$$
\mu(H-E)v
=(H-E)(\mu v)-[H,\mu]v.
\tag{18}
$$

For a smooth Cartesian extension, the full physical scalar commutator is

$$
[H,\mu]
=-h^2\nabla\mu\cdot\nabla-\frac{h^2}{2}\Delta\mu.
\tag{19}
$$

Its chart expression carries the actual metric, density and any extension-cutoff terms. Thus applying \(\alpha_1\), \(\alpha_2\), or their products to a known source-plus-range relation creates additional derivative rows. Neither the eigenvalue equation nor right composition by a radial source-parameter operator deletes them.

The finite positive Gram (13) shows that the true scalar potential has enough independent local shape information, with an explicit \(h^{-4/3}\) conditioning cost for the second direction. Equation (17) identifies what exhaustive scalar shape observation would follow if its multiplier algebra were actually generated. Equations (18)--(19) explain why this conclusion cannot be imported into the physical source module without further work.

All tubular filters, full complementary inverses, higher occupations and global thresholds remain outside this scalar calculation and must be retained in that work. No source is replaced, no Cook detector estimate is transferred, and no exhaustive point-state coupling or successful capture residual is claimed.
