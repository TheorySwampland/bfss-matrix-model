# Ordinary and superspin threshold relation

Date: 2026-10-12. Status: exact operator decomposition, complete-multiplet representation countermodel, and spectral consequence of the established ordinary exclusion. No independent review is added. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. Every threshold below is an actual channel or full-operator spectral threshold; a leading semiclassical coefficient is used only in the explicitly stated remainder estimate.

Subsequent result: the [exact superspin gluing theorem](superspin-threshold-gluing.md) closes the possible near-rectangular interval left by the representation-only argument below, and excludes an eigenvalue at the superspin threshold. It uses new quantitative charge-transfer estimates, not equality of the ordinary and superspin thresholds. The identities and countermodel in this note remain unchanged.

## Result

Let $F=44\oplus84\oplus128$ be the 256-dimensional active Clifford module. Write

$$
m_{\lambda\kappa}
=\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
  (V_\lambda,F\otimes V_\kappa),
\qquad
\mathcal B_\kappa=\{\lambda:m_{\lambda\kappa}>0\}.
$$

The exact relation between the ordinary and superspin essential thresholds is the finite minimum

$$
\boxed{
\tau^J_{\lambda,\chi}
=\min_{\kappa':m_{\lambda\kappa'}>0}
  \tau^W_{\kappa',\chi},
\qquad \lambda_3>4.
}
\tag{1}
$$

Here $\chi$ is the same canonical color-conjugation sign on both sides. In particular,

$$
\boxed{
B_{\kappa,\chi}
:=\max_{\lambda\in\mathcal B_\kappa}
\tau^J_{\lambda,\chi}
\le\tau^W_{\kappa,\chi}.
}
\tag{2}
$$

Equality in (2) does **not** follow from the full 256-dimensional multiplet, scalar-harmonic branching, or their combination. The countermodel below preserves a complete active Clifford module on every internal energy eigenspace and works for both signs. It is an algebraic countermodel to that proposed inference, not a claim that (2) is strict for the actual BFSS operator.

The complete multiplet nevertheless gives a useful spectral transfer. Every spectral value in an exact $(\kappa,\chi)$ multiplicity Hamiltonian appears in **every** ordinary constituent $\lambda\in\mathcal B_\kappa$. Consequently ordinary exclusion at all the exact signed thresholds yields

$$
H_3|_{\kappa,\chi}^{W,+}\ge B_{\kappa,\chi},
\qquad
\ker(H_3|_{\kappa,\chi}^{W,+}-B_{\kappa,\chi})=0.
\tag{3}
$$

The [ordinary near-rectangle theorem](near-rectangular-exclusion.md) supplies the premise of (3) for every fixed-offset near-rectangular superspin family. Thus a possible exact-superspin eigenvalue below its own threshold is restricted to

$$
\boxed{
B_{\kappa,\chi}<E<\tau^W_{\kappa,\chi},
\qquad
0\le\tau^W_{\kappa,\chi}-B_{\kappa,\chi}
=O_D(k^{1/3})
}
\tag{4}
$$

when $|\kappa_i-k|\le D$. An eigenvalue at $\tau^W_{\kappa,\chi}$ is also not excluded if $B_{\kappa,\chi}<\tau^W_{\kappa,\chi}$. If equality holds for a particular actual sector, (3) excludes that threshold eigenvalue as well.

## Exact operator decomposition

Use the normalized physical charges on positive spectral support from [superspin route](superspin-route.md). They generate the full matrix algebra of the irreducible complex Clifford module $F$. Therefore there is a Hilbert-space decomposition

$$
\mathscr H_3^+\simeq F\otimes\mathscr K,
\qquad
H_3=I_F\otimes h,
\qquad
U_J(g)=U_F(g)\otimes U_W(g).
\tag{5}
$$

This is a decomposition of the exact operator, not an asymptotic channel identification. Strong commutation of the bounded Clifford action with the spectral resolution of $H_3$ gives the operator identity in (5), including its domain.

Physical color conjugation commutes with every charge, hence with every normalized charge. Its action in (5) is consequently

$$
C=I_F\otimes C_{\mathscr K}.
\tag{6}
$$

There is no extra sign attached to $44$, $84$, or $128$. The active module's fermion parity is not the color-conjugation label. Formula (6) is also consistent with the exact channel convention in [superspin exterior threshold](superspin-exterior-threshold.md), where $\chi=(-1)^\ell$ on the scalar relative harmonic.

Decompose the commuting superspin and conjugation action as

$$
\mathscr K
=\bigoplus_{\kappa,\chi}
V_\kappa\otimes\mathscr M_{\kappa,\chi},
\qquad
h=\bigoplus_{\kappa,\chi}
I_{V_\kappa}\otimes h_{\kappa,\chi}.
\tag{7}
$$

An empty multiplicity space may be omitted. The actual channel construction establishes nonempty sectors in the range used here. The ordinary $(\lambda,\chi)$ restriction has the exact decomposition

$$
H^+_{3,\lambda,\chi}
\simeq
\bigoplus_{\kappa':m_{\lambda\kappa'}>0}
I_{V_\lambda}\otimes I_{\mathbb C^{m_{\lambda\kappa'}}}
\otimes h_{\kappa',\chi}.
\tag{8}
$$

Every constituent of tensoring by $F$ differs from the other highest weight by at most two in each orthogonal coordinate. This is the finite tensor-support bound used in [occupied channel label](occupied-channel-label.md). Hence only finitely many $\kappa'$ occur in (8), and each finite-dimensional multiplicity is harmless for essential spectrum. It follows that

$$
\begin{aligned}
\sigma(H^+_{3,\lambda,\chi})
&=\bigcup_{\kappa':m_{\lambda\kappa'}>0}
\sigma(h_{\kappa',\chi}),\\
\sigma_{\mathrm{ess}}(H^+_{3,\lambda,\chi})
&=\bigcup_{\kappa':m_{\lambda\kappa'}>0}
\sigma_{\mathrm{ess}}(h_{\kappa',\chi}).
\end{aligned}
\tag{9}
$$

If $\lambda_3>4$, every such $\kappa'$ has $\kappa'_3>2$. The [exact superspin threshold theorem](superspin-exterior-threshold.md) identifies each essential spectrum in (9) with $[\tau^W_{\kappa',\chi},\infty)$. Thus (9) proves (1) and, more fully,

$$
\sigma_{\mathrm{ess}}(H^+_{3,\lambda,\chi})
=[\tau^J_{\lambda,\chi},\infty).
\tag{10}
$$

The accepted zero-mode result puts the internal and full threshold states in ordinary rotational singlets. Thus the positive restriction makes no difference to the high ordinary types considered here. Without prescribing a sign,

$$
\tau^J_\lambda
=\min_{\chi=\pm1}\tau^J_{\lambda,\chi}
=\min_{\chi=\pm1}
\min_{\kappa':m_{\lambda\kappa'}>0}
\tau^W_{\kappa',\chi}.
\tag{11}
$$

Equation (8) also proves the spectral-transfer assertion. For each fixed $\lambda\in\mathcal B_\kappa$, $h_{\kappa,\chi}$ is a reducing summand of the ordinary restriction. A lower form bound transfers to that summand. If its threshold were an eigenvalue, a nonzero vector in the corresponding finite-dimensional intertwiner factor would create an ordinary eigenvector at the same energy. Taking a $\lambda$ attaining the finite maximum in (2) proves (3), once the ordinary exclusions are available.

This argument retains the whole Clifford multiplet. An arbitrary individual vector in the exact superspin sector may have zero projection to a selected ordinary constituent; applying the finite matrix algebra and the superspin action fills the multiplet. It is the multiplicity Hamiltonian in (7), rather than one vector's projection, that is copied into every constituent.

## Exact rectangle channel

The [harmonic multiplicity formula](minimal-channel-orbit.md) makes the allowed internal ordinary labels particularly explicit when

$$
\kappa=(k,k,k,k).
$$

The scalar channel exists exactly for

$$
\mu=(a,k,k,b),
\qquad a\ge k,\quad 0\le b\le k,
\tag{12}
$$

on the same integral or half-integral lattice as $\kappa$, subject to the physical occurrence of $\mu$. Its multiplicity polynomial is

$$
\sum_\ell m_\ell(\kappa,\mu)t^\ell
=t^{a-b}(1+t+\cdots+t^{2b}).
\tag{13}
$$

For $b>0$, both conjugation signs occur. For $b=0$, only $\chi=(-1)^a$ occurs. Thus the actual exact threshold is

$$
\tau^W_{\kappa,\chi}
=\inf\left\{
e_2(a,k,k,b):
\mathscr H_{2,(a,k,k,b)}\ne0,
\ a\ge k,\ 0\le b\le k,
\ b>0\ \text{or}\ \chi=(-1)^a
\right\}.
\tag{14}
$$

For half-integral weights $b\ge\tfrac12$, so the sign condition in (14) imposes no additional restriction. In particular the two rectangular half-integral superspin thresholds are exactly equal:

$$
\boxed{
\tau^W_{(k,k,k,k),+}
=\tau^W_{(k,k,k,k),-}
\quad\text{if }k\in\mathbb Z+\tfrac12.
}
\tag{15}
$$

More generally, the harmonic multiplicity formula gives equality of the two exact superspin thresholds for every half-integral target with $\kappa_3>2$: every admissible internal weight is half-integral, so $\min(\kappa_4,\mu_4)\ge\tfrac12$ and both parities occur for every feasible pair. No equality of the two signs is asserted for a general integral target.

Completing the internal Clifford module does not by itself remove the integral sign distinction. For example, take an abstract complete internal packet $F\otimes V_\rho$ with $\rho=(a,k,k-2,0)$ and integers $a\ge k\ge2$. Among its $44\otimes V_\rho$ constituents, a rectangle-admissible $\mu=(a',k,k,b)$ must have harmonic distance $D=|a'-a|+2+b\le2$. Hence the only possibility is $(a,k,k,0)$, and it does occur. The $84$ weight coordinates have absolute value at most one, so its tensor constituents cannot raise the third coordinate from $k-2$ to $k$; the $128$ constituents are half-integral and cannot enter this integral scalar channel. Thus this complete packet supplies only the sign $(-1)^a$. Putting the analogous packet with first row $a+1$ at a different energy gives an algebraic model with different integral-sign thresholds. As with the countermodel below, this makes no assertion about the actual ordering of physical SU(2) energies.

For large fixed $k$, (14) is attained by an actual positive internal eigenvalue, by the compact-sector and finite-sublevel argument in [low-rank superspin channel](low-rank-superspin-channel.md). The unknown quantity is the minimum of those actual eigenvalues, not the minimum of their shared leading asymptotic expression.

## Consequence using only the established ordinary rectangle

The unsigned [ordinary rectangular theorem](rectangular-global-gluing.md) already implies a nontrivial part of (4), independently of the near-rectangle extension. Set $\lambda=\kappa=(k,k,k,k)$ with a sufficiently large integer $k$. Since $44=\mathcal H_2$, applying the exact harmonic formula to the pair $(\kappa,\kappa)$ gives

$$
\sum_\ell m_\ell(\kappa,\kappa)t^\ell
=1+t+\cdots+t^{2k}.
$$

Its coefficient at $t^2$ is one. Hence $\kappa\in\mathcal B_\kappa$. The complete-multiplet transfer yields, for either prescribed sign,

$$
\boxed{
H_3|_{\kappa,\chi}^{W,+}\ge\tau^J_\kappa,
\qquad
\ker(H_3|_{\kappa,\chi}^{W,+}-\tau^J_\kappa)=0.
}
\tag{16}
$$

In particular an exact-superspin eigenvalue below its own threshold must obey

$$
\tau^J_\kappa<E<\tau^W_{\kappa,\chi}.
\tag{17}
$$

There is an explicit, nonoptimal bound for the width. Put $C_*=9\,2^{-4/3}$. An ordinary rectangular scalar-vacuum channel has internal third row $\mu_3\ge k-2$. The [internal angular remainder](su2-angular-remainder.md) gives

$$
e_2(\mu)
\ge C_*\left[\mu_3^{4/3}-\frac{40}{3}\mu_3^{1/3}\right].
$$

For $k\ge6$, the function in brackets is increasing on $[k-2,\infty)$. The mean-value bound for the leading power therefore gives

$$
\tau^J_\kappa
\ge C_*\left[(k-2)^{4/3}-\frac{40}{3}(k-2)^{1/3}\right]
\ge C_*k^{4/3}-16C_*k^{1/3}.
\tag{18}
$$

The [uniform rectangular upper bound](threshold-relative-occupation.md) is

$$
\tau^W_{\kappa,\chi}
\le C_*k^{4/3}+\frac{13}{2}C_*k^{1/3}.
$$

Combining this with (1), (11), and (18) gives

$$
\boxed{
0\le\tau^W_{\kappa,\chi}-\tau^J_\kappa
\le\frac{45}{2}C_*k^{1/3}.
}
\tag{19}
$$

The stronger signed maximum in (2) can only shorten this interval. The [near-rectangular threshold estimate](near-rectangular-threshold.md) gives the same $O_D(k^{1/3})$ width in every fixed-offset family. None of these width estimates makes the interval empty.

## Complete internal multiplet countermodel

Here is a representation-level obstruction to reversing (2). Fix $\kappa=(k,k,k,k)$ with sufficiently large integral or half-integral $k$, and let $\mathcal B_\kappa$ be its finite set of ordinary constituents. We construct a positive internal supersymmetric Hamiltonian with two energy levels $0<E_0<E_1$ for which

$$
\tau^J_{\lambda,+}=\tau^J_{\lambda,-}=E_0
\quad(\lambda\in\mathcal B_\kappa),
\qquad
\tau^W_{\kappa,+}=\tau^W_{\kappa,-}=E_1.
\tag{20}
$$

All thresholds in this countermodel are exact thresholds of its free-center channel. Its internal energy eigenspaces are complete $F\otimes V_\rho$ modules, with sixteen self-adjoint charges $D_\alpha=\sqrt E\,c_\alpha$ on each energy-$E$ packet. Thus the countermodel cannot be dismissed by completing a missing Clifford multiplet.

First observe the uniform bound

$$
\lambda_4\le k+\tfrac12
\qquad(\lambda\in\mathcal B_\kappa).
\tag{21}
$$

The highest weights of the three summands of $F$ are $(2,0,0,0)$, $(1,1,1,0)$, and $(\tfrac32,\tfrac12,\tfrac12,\tfrac12)$. Their coordinate sums are at most three. Tensor-product dominance gives $\sum_i\lambda_i\le4k+3$, while $4\lambda_4\le\sum_i\lambda_i$. For the $44$ and $84$ summands, $\lambda_4-k$ is integral and therefore at most zero; for $128$ it is half-integral and therefore at most one half. This proves (21) without enumerating the constituents.

For each $\lambda\in\mathcal B_\kappa$, choose

$$
b_\lambda=
\begin{cases}
1,&\lambda\text{ integral},\\
\tfrac12,&\lambda\text{ half-integral},
\end{cases}
$$

and define three dominant weights on that same lattice:

$$
\begin{aligned}
\rho_\lambda&=(\lambda_1,\lambda_1,\lambda_4-4,b_\lambda),\\
\mu_\lambda&=(\lambda_1,\lambda_1,\lambda_4-2,b_\lambda),\\
\nu_\lambda&=(\lambda_1,\lambda_1,\lambda_4,b_\lambda).
\end{aligned}
\tag{22}
$$

The bounded tensor shift $\lambda_4\ge k-2$ ensures dominance for sufficiently large $k$; $k\ge7$ is sufficient. The harmonic formula gives

$$
\mu_\lambda\subset44\otimes V_{\rho_\lambda},
\qquad
\nu_\lambda\subset44\otimes V_{\mu_\lambda}.
\tag{23}
$$

Indeed each pair in (23) differs by exactly two in its third coordinate, has nonnegative interlacing gaps, and has $D=2$. The coefficient at $t^2$ is consequently one. No assumption about a tensor-product endpoint or an uncomputed PRV component is needed.

The pair $(\lambda,\nu_\lambda)$ also satisfies every scalar-harmonic interlacing inequality:

$$
\begin{aligned}
\min(\lambda_1,\nu_{\lambda,1})
&=\lambda_1
=\max(\lambda_2,\nu_{\lambda,2}),\\
\min(\lambda_2,\nu_{\lambda,2})
&=\lambda_2
\ge\max(\lambda_3,\nu_{\lambda,3})=\lambda_3,\\
\min(\lambda_3,\nu_{\lambda,3})
&=\lambda_4
=\max(\lambda_4,\nu_{\lambda,4}).
\end{aligned}
$$

Its minimum fourth coordinate is $b_\lambda>0$, so it admits both scalar harmonic parities. Therefore

$$
V_\lambda
\subset F\otimes F\otimes V_{\rho_\lambda}
\otimes\mathcal H_\ell
\quad\text{for some $\ell$ of either prescribed parity.}
\tag{24}
$$

Place the complete internal ordinary module $F\otimes V_{\rho_\lambda}$ at energy $E_0$. Its free-center ordinary channel contains $\lambda$ for both signs by (24). However, every ordinary internal constituent $\mu'$ of this complete packet satisfies

$$
\mu'_3\le\rho_{\lambda,3}+2
=\lambda_4-2
\le k-\tfrac32<k.
\tag{25}
$$

The exact rectangle criterion (12) requires $\mu'_3=k$. Thus **none** of these low-energy complete packets contributes to superspin $\kappa$, for either sign. Taking the finite direct sum over $\lambda\in\mathcal B_\kappa$ places every ordinary constituent at threshold $E_0$ while leaving $\kappa$ absent there.

Finally set $b_*=1$ for integral $k$ and $b_*=\tfrac12$ for half-integral $k$, and place the complete packet

$$
F\otimes V_{\rho_*},
\qquad
\rho_*=(k+2,k,k,b_*),
$$

at energy $E_1$. The harmonic formula at degree two gives the internal constituent

$$
\mu_*=(k,k,k,b_*)\subset44\otimes V_{\rho_*}.
$$

Its scalar channel into $\kappa$ has multiplicity polynomial

$$
t^{k-b_*}(1+t+\cdots+t^{2b_*}),
$$

and therefore both signs. This proves (20). The internal color-conjugation action is trivial, just as on the physical SU(2) space; the two external signs are supplied solely by the relative harmonic parity. The recoupling uses the same exact complete-multiplet representation as [low-rank superspin channel](low-rank-superspin-channel.md).

The constructed internal operator is not the SU(2) BFSS differential operator, and this argument does not claim that its prescribed packets are physical SU(2) superspin sectors with arbitrarily assignable energies. Its purpose is precise: full Clifford supersymmetry and all the relevant representation rules do not force equality in (2). An actual BFSS equality needs additional internal spectral information.

## Missing actual-energy condition

For a general target define the physical internal support set

$$
\mathcal S_{\kappa,\chi}
=\left\{\mu:\mathscr H_{2,\mu}\ne0,
\quad m_\ell(\kappa,\mu)>0
\text{ for some }(-1)^\ell=\chi\right\}.
$$

Then

$$
\tau^W_{\kappa,\chi}
=\inf_{\mu\in\mathcal S_{\kappa,\chi}}e_2(\mu),
\qquad
\mathcal A_{\lambda,\chi}
=\bigcup_{\kappa':m_{\lambda\kappa'}>0}
\mathcal S_{\kappa',\chi},
\qquad
\tau^J_{\lambda,\chi}
=\inf_{\mu\in\mathcal A_{\lambda,\chi}}e_2(\mu).
\tag{26}
$$

For every $\lambda\in\mathcal B_\kappa$, the inclusion $\mathcal S_{\kappa,\chi}\subset\mathcal A_{\lambda,\chi}$ is automatic. Because $\mathcal B_\kappa$ is finite, equality in (2) is equivalent to the existence of at least one $\lambda\in\mathcal B_\kappa$ such that

$$
\boxed{
e_2(\mu)\ge\tau^W_{\kappa,\chi}
\quad\text{for every }
\mu\in\mathcal A_{\lambda,\chi}
\setminus\mathcal S_{\kappa,\chi}.
}
\tag{27}
$$

This is the exact missing spectral ordering. In equivalent spectral language, one ordinary constituent must remain absent from the complete channel representation of the **entire actual internal spectral subspace below** $\tau^W_{\kappa,\chi}$. Absence of superspin $\kappa$ from that subspace does not imply the existence of such an ordinary constituent; the countermodel exhibits the failure with complete internal multiplets.

The leading function $F(\Lambda_2,\Lambda_3,\Lambda_4)$ and a two-sided $O(k^{1/3})$ remainder do not establish (27): all relevant competing labels differ by bounded shifts, precisely the scale left unresolved by that remainder. No exact ordering between those finitely displaced internal energies has been proved here.

The conclusions of this representation argument are (1), the signed finite-maximum exclusion (3), the residual interval (4), and the exact both-sign equality for half-integral superspin thresholds in (15). The proposed identification of $B_{\kappa,\chi}$ with $\tau^W_{\kappa,\chi}$ remains an internal SU(2) spectral question. Ordinary near-rectangular exclusion alone leaves possible eigenvalues that are subthreshold in exact superspin but embedded in every ordinary constituent. The separate [superspin gluing proof](superspin-threshold-gluing.md) excludes those eigenvalues dynamically, while retaining the possibly nonzero threshold difference.

The supplementary [Sage calculation](rectangular-clifford-branching.sage) and [constituent table](rectangular-clifford-branching.txt) record the 25 ordinary constituents of a large rectangle and their multiplicities. The complete-multiplet countermodel above uses only the proved tensor bounds and harmonic formula; it does not depend on this enumeration.
