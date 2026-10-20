# SU(4) full coarse polar Gram

Date: 2026-10-20. Batch: 067. Status: an exact cancellation of the scalar cutoff current inside the reflected coarse congruence, an asymmetric coarse-side patch identity, and explicit conditions that a global polar normalization must still satisfy. No full-child isometry or global inverse is asserted. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

The accepted inputs are [deep child return source](su4-deep-child-return-source.md), [whole fine leaf extension](su4-whole-fine-leaf-extension.md), and the local [filtered coherent Gram](su4-filtered-coherent-gram.md). The distinction between their complete-child, finite-leaf, and filtered statements is retained.

## Scalar cutoff cancellation

Let \(L=H_3+T_y\). In one normalized actual coarse chart, write

$$
I=J\chi,\qquad D=J\chi+V,\qquad J^*V=0,
\tag{1}
$$

with the original scalar cone cutoff \(\chi\). The fast correction and its orthogonality have their actual graph meaning. The source identity is

$$
(H_4-z)D=I(L-z)+F_{\mathrm{fast}}+J[L,\chi].
\tag{2}
$$

On the common form core, \(D^\sharp J=\chi\). Thus the reflected local form is exactly

$$
\boxed{
D^\sharp(H_4-z)D
=\chi(L-z)\chi+D^\sharp F_{\mathrm{fast}}.
}
\tag{3}
$$

Indeed the two principal terms are \(\chi^2(L-z)+\chi[L,\chi]=\chi(L-z)\chi\). The raw current has been retained inside a congruence; it has not been estimated as a gain-\(5/2\) source.

Where division by \(\chi\) is bounded and preserves the required graphs, there is also the exact right-normalized identity

$$
\boxed{
(H_4-z)D\chi^{-1}
=J(L-z)+F_{\mathrm{fast}}\chi^{-1}.
}
\tag{4}
$$

The cancellation uses \(\chi(L-z)+[L,\chi]=(L-z)\chi\). Equation (4) is valid on a padded patch where \(\chi\ge c>0\), or in a genuinely global realization satisfying that lower bound. It is not a global formula for the actual vanishing cutoff. Restricting its input to such a patch retains that input restriction and any subsequent localization current.

For example, even the undressed scalar column \(J\chi\) has polar partial isometry \(J\mathbf1_{\{\chi>0\}}\). Removing the smooth cutoff this way does not justify preserving the form domain across the boundary of its support. The boundary term is not removed by the pointwise identity on \(\{\chi>0\}\).

## Full Gram and mixed Gram

At a real energy \(E\), the two relevant forms are

$$
\gamma=I^*D=\chi^2,\qquad
G=D^*D=\chi^2+V^*V.
\tag{5}
$$

They are different. More generally, suppose a proposed coherent asymmetric pair satisfies

$$
(H_4-E)D=I(L-E)+F,\qquad
D^*I=I^*D=\gamma.
\tag{6}
$$

Assume, additionally, that its polar operation is well defined with the required form preservation. For \(P=DG^{-1/2}\), its exact reflected compression is

$$
\boxed{
P^*(H_4-E)P
=G^{-1/2}\bigl[\gamma(L-E)+D^*F\bigr]G^{-1/2}.
}
\tag{7}
$$

The exact reflected identity is

$$
D^*F-F^*D=[L,\gamma].
\tag{8}
$$

It makes the whole bracket in (7) symmetric. It does not identify \(G\) with \(\gamma\), discard either Gram, or bound the normalized principal's difference from \(L-E\).

The literal requirement that the normalized column remain equal to the dressed \(D_{31}\) in the deep plateau is stronger still. There \(\chi=1\), and

$$
\|D_{31}f\|^2=\|f\|^2+\|Vf\|^2.
\tag{9}
$$

Unless \(V\) vanishes, an exact isometry cannot equal this same dressed column. Polar normalization changes its deep metric as well as the comparable region. A controlled higher-order change might be admissible, but it must be proved and retained. The original asymmetric pair already preserves the exact deep operator without requiring (9) to equal \(\|f\|^2\).

## Complete-child coverage

The actual cut coarse column satisfies \(D_{31}=D_{31}\chi_p\) for a padded relative-cone multiplier. Hence it kills inputs supported where \(\chi_p=0\). Its full Gram is not bounded below on the complete space \(\mathscr H_3\otimes L^2_y\).

Adding only a normalized positive-leaf extraction does not supply the missing complete-child coverage. A patch of the form

$$
D_g=D_{31}+T\,b\,U_e^*
\tag{10}
$$

still kills every input satisfying

$$
\chi_p f=0,\qquad U_e^*f=0.
\tag{11}
$$

The extension of \(U_e\) is an isometry from the finite positive internal leaf with its unrestricted centers. It is not an isometry onto the whole \(H_3\) space and supplies no gap on \(1-U_eU_e^*\). The actual compact fast profile and relative child cutoff leave complete-child directions outside its support; such directions can also be placed outside the coarse cone. Thus (11) is a genuine full-Hilbert-space null space for this class of patches. A finite collection of added leaf maps requires the corresponding intersection of extraction kernels to be addressed.

This observation does not rule out a construction with further physical columns, an exact quotient, or an explicit elimination of the uncovered sector. Nor does it assert failure of a separately defined source-restricted estimate. It identifies the additional coverage theorem needed before claiming \(G_g\ge cI\) on the complete coarse space. The finite-leaf normalization cannot serve as that theorem.

## Coarse-side patch identity

There is a useful exact patch formula that keeps \(L\) on the complete coarse input. Suppose

$$
\begin{aligned}
(H_4-z)D_0&=I_0(L-z)+F_0,\\
(H_4-z)D_f&=I_f(l-z)+F_f,\\
(L-z)U_d&=U(l-z)+F_c.
\end{aligned}
\tag{12}
$$

Here \(l\) is the admitted fine product, \(U\) is the undressed inner inclusion, and \(U_d\) its asymmetric dressing. Write \(X^\sharp(z)=X(\bar z)^*\), and set

$$
\delta=D_f-D_0U_d,\qquad
\epsilon=I_f-I_0U,\qquad
\mathcal R=F_f-F_0U_d-I_0F_c.
\tag{13}
$$

Then \((H_4-z)\delta=\epsilon(l-z)+\mathcal R\). For a fine scalar cutoff \(b\) supported on the comparable region, define

$$
\begin{aligned}
D_g&=D_0+\delta bU^*,\\
I_g&=I_0+\epsilon bU_d^\sharp,\\
F_g&=F_0+\mathcal RbU^*
+\epsilon[l,b]U^*-\epsilon bF_c^\sharp.
\end{aligned}
\tag{14}
$$

Reflection of the last line in (12) gives \(U_d^\sharp(L-z)=(l-z)U^*+F_c^\sharp\). Substitution proves

$$
\boxed{
(H_4-z)D_g=I_g(L-z)+F_g.
}
\tag{15}
$$

No derivative of \(U\) or \(U_d\) has been estimated or suppressed. The input spaces and reflected pair are asymmetric in the displayed formula. Its mixed Gram must consequently be kept as computed; symmetry or an isometry is not inferred from (15).

If \(F_0\) contains the actual raw source \(G_\chi\), its contribution through the first two terms of \(F_g\) is exactly

$$
G_\chi(1-U_dbU^*).
\tag{16}
$$

On \(\ker U^*\), the correction in \(D_g\) vanishes and this raw contribution remains \(G_\chi\). The other displayed sources must be treated in their actual slots. In particular, no gain beyond two for (16) follows from the fine matching estimates alone. The complete coarse complement requires its own matching, elimination, or principal realization.

## Filtered polar limitation

The accepted coherent Gram estimate has the form

$$
f(l)(G_{\mathrm{coh}}-1)f(l)=O(R^{-3})
\tag{17}
$$

on a finite-leaf comparable collar. It compares the filtered Gram with \(f(l)^2\). It is not a bound on an inverse square root on the entire coarse Hilbert space, nor a commutator estimate for that inverse square root.

Even a positive, bounded Gram shows the distinction. Embed \(\mathbb C^2\) isometrically as the first two coordinates of \(\mathbb C^2\oplus\mathbb C\), and let the orthogonal correction be

$$
V(x_1,x_2)=(0,0,\varepsilon x_1+x_2).
\tag{18}
$$

For \(D=I+V\), \(G=1+V^*V\), and the projection \(P_1\) onto the first input coordinate,

$$
P_1(G-1)P_1=\varepsilon^2P_1,
\qquad
\|(G^{-1/2}-1)P_1\|\asymp\varepsilon.
\tag{19}
$$

The second estimate follows by diagonalizing the rank-one form \(V^*V\): its nonzero eigenvector is proportional to \((\varepsilon,1)\), and its eigenvalue is \(1+\varepsilon^2\). Thus \(\varepsilon=R^{-3/2}\) gives a two-sided filtered gain-three Gram but only a gain-\(3/2\) polar change. This is a functional-calculus example, not an assertion that the actual fast correction has this frequency mixing. Excluding that mixing requires a further actual graph or off-energy estimate.

For the actual dressing, the available gain-\(3/2\) Hilbert bound has a first-form-graph input. It does not even assert boundedness of \(V\) on the entire unfiltered Hilbert space. A closed-operator polar decomposition can still be considered, but its graph preservation and its effect on the reflected principal remain additional analytical questions.

The constructive content is (3), (4), and (15): the scalar current cancels inside its exact congruence, and the full coarse operator can be retained in an asymmetric patch identity. A global exact-isometry argument needs complete-child coverage, the actual full Gram, and the relevant normalization calculus. The existing finite-leaf filtered Gram theorem supplies none of those globally by itself.
