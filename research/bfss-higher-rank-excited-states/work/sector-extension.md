# Rotation channel saturation at rank three

## Status

The representation calculation below is complete. It gives every Spin(9) type in the abstract SU(3) channel consisting of an SU(2) block and a separated singleton. For sufficiently large third highest-weight coordinate, the internal block can be chosen to be an exact positive-energy eigenstate supplied by the accepted SU(2) theorem. In particular, taking the fourth highest-weight coordinate arbitrarily large does not eliminate positive-energy breakup channels.

The calculation alone is not a proof about the essential spectrum of the actual SU(3) operator. That requires an analytic lift of channel states. It also does not decide the existence of embedded SU(3) eigenvalues. Its purpose is to identify an exact obstruction to extending the SU(2) proof solely by choosing a rotation type whose channel space vanishes.

## Source

The source authority is fixed by [the input note](../input/README.md). The supplied October 5, 2026 SU(2) paper, pinned at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, is used through its rotation reduction lemma, orthogonal restriction rule, confinement proposition, and physical-sector construction. Its proof is not independently audited here. In its notation, if an integer $m$ satisfies $(m+9)/3-C>0$ and a physical type $\mu$ satisfies $\mu_2>m+M$, the restricted SU(2) Hamiltonian has compact resolvent and zero kernel. See [the supplied source](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), labels `lem:rotations`, `lem:branching`, `prop:confinement`, and `lem:large-sectors`.

One additional algebraic fact is used: a nonzero coordinate-independent fermionic Spin(9)×SU(2) singlet $s$ exists. [Hoppe–Lundholm–Trzetrzelewski, arXiv:0809.5270v2, §2, equation (4)](https://arxiv.org/html/0809.5270v2#S2) explicitly constructs it. The same paper states the single-color Clifford decomposition $F_{16}=44\oplus84\oplus128$. Neither assertion identifies $s$ with a normalizable zero-energy wavefunction; only its finite-dimensional invariance is used.

## Channel criterion

Write $G=\operatorname{Spin}(9)$ and $K=\operatorname{Spin}(8)$, the stabilizer of a nonzero separation vector. For an internal SU(2) representation $V_\mu$, the angular part of the $2+1$ channel is

$$
\mathscr C_\mu
=V_\mu\otimes L^2(S^8)\otimes F_{16}.
$$

The radial coordinate only supplies multiplicity. Since $L^2(S^8)=\operatorname{Ind}_K^G\mathbf1$, the tensor identity and Frobenius reciprocity give

$$
\operatorname{Hom}_G(V_\lambda,\mathscr C_\mu)
\cong
\operatorname{Hom}_K
\bigl(V_\lambda|_K,(V_\mu\otimes F_{16})|_K\bigr).
\tag{1}
$$

The full orthogonal interlacing rule is

$$
V_\lambda|_K=\bigoplus_{\nu\prec\lambda}V_\nu,
\qquad
\lambda_1\geq\nu_1\geq\lambda_2\geq\nu_2
\geq\lambda_3\geq\nu_3\geq\lambda_4\geq|\nu_4|,
\tag{2}
$$

with matching integral or half-integral lattices. This is the rule underlying the supplied paper's orthogonal restriction lemma; its character calculation also proves the full interlacing criterion.

The slow fermion representation restricts as

$$
F_{16}|_K
=(35_v\oplus8_v\oplus1)
\oplus(56_v\oplus28)
\oplus(56_s\oplus56_c\oplus8_s\oplus8_c).
\tag{3}
$$

The first bracket follows by restricting traceless symmetric two-tensors of $\mathbb R^9$ to $\mathbb R^8\oplus\mathbb R$; the second follows from exterior three-tensors. For the third, restrict the gamma-traceless vector-spinor $128$: $(8_v\oplus1)\otimes(8_s\oplus8_c)$ contains two copies of each chiral eight-dimensional spinor, and gamma trace removes one copy of each. Only the scalar and the $8_s$ highest weight $(1/2,1/2,1/2,1/2)$ will be needed.

There is no exchange parity condition on the separation coordinate in this channel. Blocks of sizes two and one cannot be exchanged by the residual block permutation group. For example, $\operatorname{diag}(a,a,-2a)$ and its negative have different eigenvalue multisets when $a\ne0$, so $r\mapsto-r$ is not a gauge identification.

## Explicit internal type

Choose isotropic highest-weight vectors $w_1,w_2,w_3$ in the complexified nine-dimensional vector representation and set

$$
z_i^a=w_i\cdot x^a,
\qquad
Q=\sum_{a=1}^3(z_1^a)^2,
\qquad
D=\det(z_i^a)_{i,a=1}^3.
\tag{4}
$$

The adjoint SU(2) action is SO(3), so both $Q$ and $D$ are gauge invariant. The first is a highest vector of weight $(2,0,0,0)$. The second comes from $w_1\wedge w_2\wedge w_3$ and is highest of weight $(1,1,1,0)$. The determinant uses the orientation preserved by SO(3); there is no reason to impose invariance under all of O(3).

If $a\geq b\geq0$ are integers with $a\equiv b\pmod2$, define

$$
f_{a,b}(x)
=\chi(|x|)Q(x)^{(a-b)/2}D(x)^b s,
\qquad
\chi\in C_c^\infty((0,\infty)).
\tag{5}
$$

This is a smooth physical core vector of exact rotation type

$$
\mu=(a,b,b,0).
\tag{6}
$$

It is nonzero for any nonzero radial cutoff: take the three real color vectors along the real parts of $w_1,w_2,w_3$ with equal positive length, where both $Q$ and $D$ are nonzero, and scale into the cutoff support. Its type follows because the polynomial product is highest of the indicated dominant weight and $s$ is a rotation singlet. Pairwise disjoint radial supports give infinitely many linearly independent vectors in the same physical type.

For $b$ above the supplied confinement threshold, the exact internal operator in this type has compact resolvent, no zero eigenvector, and an unbounded positive eigenvalue sequence. Each finite-dimensional eigenspace is a sum of copies of $V_\mu$, because the entire isotypic sector has type $\mu$ and the Hamiltonian commutes with rotations. Thus at least one exact finite positive-energy internal channel with representation $V_\mu$ is available. For smaller $b$, equation (5) still supplies a finite-form-energy internal vector, without making a claim about internal point spectrum.

## Saturation proof

Let $\lambda=(\lambda_1,\lambda_2,\lambda_3,\lambda_4)$ be any dominant Spin(9) weight.

If its coordinates are integral, take

$$
b=\lambda_3,
\qquad
a=\min\{n\in\mathbb Z:n\geq\lambda_2,\ n\equiv b\pmod2\},
\qquad
\mu=(a,b,b,0).
\tag{7}
$$

The $K$ weight

$$
\nu=(\lambda_2,\lambda_3,\lambda_4,0)
\tag{8}
$$

interlaces both $\lambda$ and $\mu$. For $\mu$, the inequalities are explicitly

$$
a\geq\lambda_2\geq b\geq\lambda_3=b
\geq b\geq\lambda_4\geq0\geq0.
$$

The scalar in $F_{16}|_K$ therefore makes the right side of (1) nonzero.

If the coordinates of $\lambda$ are half-integral, take

$$
b=\lambda_3-\tfrac12,
\qquad
a=\min\{n\in\mathbb Z:n\geq\lambda_2-\tfrac12,
\ n\equiv b\pmod2\},
\qquad
\mu=(a,b,b,0).
\tag{9}
$$

Now $V_\mu|_K$ contains

$$
\eta=(\lambda_2-\tfrac12,
\lambda_3-\tfrac12,
\lambda_4-\tfrac12,0).
$$

Its Cartan product with the $8_s$ in (3) has highest weight

$$
\nu=(\lambda_2,\lambda_3,\lambda_4,\tfrac12).
\tag{10}
$$

This interlaces $\lambda$, including the endpoint $\lambda_4=1/2$. Equation (1) again gives a nonzero multiplicity.

Consequently,

$$
\boxed{\text{Every Spin(9) type occurs in the physical abstract }2+1\text{ channel.}}
\tag{11}
$$

The condition $a\equiv b\pmod2$ is always met by increasing $a$ by at most one. It creates no missing target types.

## Large fourth coordinate

The particularly transparent family is

$$
\mu_k=(k,k,k,0),
\qquad
\lambda_k=(k,k,k,k),
\qquad
\nu_k=(k,k,k,0).
\tag{12}
$$

The physical internal polynomial is simply $D^k s$ with a radial cutoff. The two Spin(9) types share the displayed Spin(8) type, and the slow fermions provide a Spin(8) scalar. For every sufficiently large integer $k$, the supplied SU(2) theorem therefore gives an exact internal positive-energy eigenstate whose $2+1$ channel includes $\lambda_k$.

More generally, the saturation construction uses an exact internal positive-energy eigenspace whenever $b=\lambda_3$ in (7), or $b=\lambda_3-1/2$ in (9), exceeds the supplied SU(2) threshold. Thus the obstruction remains when all lower highest-weight coordinates are made large. A channel threshold may rise with these coordinates; it does not become absent.

## Consequence and next mechanism

SU(2) has one asymptotic separation direction. Its compact-sector argument excludes low transverse excitation through the first weight of the Spin(8) stabilizer and a finite fermionic weight bound. In SU(3), an SU(2) internal block already carries unbounded third-coordinate rotation content. Coupling it to the outer separation fills the fourth coordinate. The finite fermion bound does not bound this internal orbital contribution.

The appropriate remaining variational target is therefore an eigenvalue below the lowest allowed positive breakup threshold in a chosen rotation sector, or an embedded-eigenvalue mechanism that survives open channels. A proof that high rotation types eliminate the all-singleton zero-energy channel is not sufficient: the positive SU(2) channels in (12) must also be controlled. Their existence does not produce an SU(3) eigenstate, and their presence does not exclude one.

This record contains no claim that the Atlas assertion is true or false. It isolates the representation input needed for a channel analysis and prevents the false inference that large $\lambda_4$ alone restores compact resolvent at rank three.
