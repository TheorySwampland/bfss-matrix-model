# Stationary reverse binary geometry

Date: 2026-10-16. Batch: 047. Status: an exact separation of the actual principal $P004$ Hamiltonian into a free binary center and a bounded internal central motion, and a compact-energy obstruction for every other row of its reverse contact ladder. The original fixed-lobe ray has nonzero internal angular momentum. After the allowed fixed support narrowing, its unbroken $P004$ continuation is regular and meets the original ladder contact exactly once. These are principal-flow statements; the complete stationary return amplitudes and exact child spectral response remain undetermined. The unit [ENTRY](../ENTRY.md) was reread in full.

The physical source and detector remain those of [the original higher-pair observation](stationary-original-higher-pair-observation.md), in ordinary type $\Lambda=(6,6,6,0)$ and physical conjugation sign $-1$. A fixed ordinary type has zero total ordinary angular momentum at principal order. The nonzero internal and binary angular momenta below cancel in that total. No fixed-axis kinetic approximation or independently launched detector source is used.

## Pair and binary coordinate

Use the actual Cartesian Jacobi vectors from [the separated geometry](stationary-separated-higher-pair-geometry.md#free-coincidence). Write $\mathbf A$ for half the edge joining centers $1$ and $3$, and $\mathbf M$ for the displacement of center $2$ from their midpoint. Put

$$
a=|\mathbf A|,
\qquad m=|\mathbf M|,
\qquad s=2a,
\qquad r_{12}=|\mathbf A+\mathbf M|,
\qquad r_{23}=|\mathbf A-\mathbf M|.
\tag{1}
$$

The physical kinetic energy and canonical momenta are

$$
K=|\dot{\mathbf A}|^2+\frac13|\dot{\mathbf M}|^2
=\frac14|p_A|^2+\frac34|p_M|^2,
\qquad p_A=2\dot{\mathbf A},
\quad p_M=\frac23\dot{\mathbf M}.
\tag{2}
$$

Reducing (2) at zero total angular momentum gives precisely the body kinetic term

$$
\frac{p_a^2}{4}+\frac34(p_x^2+p_z^2)
+\frac{(xp_z-zp_x)^2}{4a^2}
\tag{3}
$$

used in the existing geometry. In particular, the last term of (3) is retained by using (2).

The occupation order is $(n_{12},n_{23},n_{13})$. Thus $P004$ puts four quanta on edge $13$ and zero on both edges connecting center $2$ to that pair. Its actual principal occupation Hamiltonian is

$$
\boxed{
H_P=\frac14|p_A|^2+8|\mathbf A|+\frac34|p_M|^2
=H_{\rm int}+H_{\rm bin}.
}
\tag{4}
$$

Edge $13$ is the geometrically long edge at the original contact. At binary infinity it is the bounded internal child edge. Calling its occupation a long-pair excitation does not mean that its excited root grows along that binary end. The corresponding end is $(13)\mid2$.

## Exact unbroken flow

On the $P004$ surface,

$$
\dot{\mathbf A}=\frac12p_A,
\qquad \dot p_A=-8\frac{\mathbf A}{a},
\qquad \dot{\mathbf M}=\frac32p_M=:v,
\qquad \dot p_M=0.
\tag{5}
$$

Consequently

$$
\begin{aligned}
\mathbf M(t)&=\mathbf M_*+v(t-t_*),\\
E_{\rm int}&=\frac14|p_A|^2+8a,\\
E_{\rm bin}&=\frac34|p_M|^2=\frac13|v|^2,\\
E&=E_{\rm int}+E_{\rm bin}
\end{aligned}
\tag{6}
$$

are exact. The angular bivectors

$$
L_A=\mathbf A\wedge p_A,
\qquad L_M=\mathbf M\wedge p_M,
\qquad L_A+L_M=0
\tag{7}
$$

are separately conserved on this surface. The binary escape function is equally explicit:

$$
g_{\rm bin}=\mathbf M\cdot p_M,
\qquad H_{H_P}g_{\rm bin}=\frac32|p_M|^2=2E_{\rm bin}.
\tag{8}
$$

This derivative is strictly positive when $v\ne0$. No assumption about monotonic internal radius is used.

Let $L=|L_A|$ and $p_a=\mathbf A\cdot p_A/a$. The exact internal radial equation is

$$
\boxed{
\dot a^2+\frac{L^2}{4a^2}+8a=E_{\rm int},
\qquad \dot a=\frac12p_a.
}
\tag{9}
$$

For $L>0$, the effective potential has its unique minimum at

$$
a_0=(L^2/16)^{1/3},
\qquad V_{\rm eff}(a_0)=12a_0.
\tag{10}
$$

If $E_{\rm int}>12a_0$, the two turning radii $a_-<a_+$ are the positive roots of

$$
8a^3-E_{\rm int}a^2+\frac{L^2}{4}=0,
\qquad
\frac{L}{2\sqrt{E_{\rm int}}}\le a_-\le a(t)\le a_+\le\frac{E_{\rm int}}8.
\tag{11}
$$

The radial motion is periodic, with finite period

$$
T_r=2\int_{a_-}^{a_+}
\frac{da}{\sqrt{E_{\rm int}-8a-L^2/(4a^2)}}.
\tag{12}
$$

At the minimum it is circular instead. A radial period need not be a period of the internal vector and momentum. More decisively, $\mathbf M(t)$ escapes when $v\ne0$, so even an exactly closed internal orbit would not give recurrence of the complete principal phase point.

Equations (6) and (11) imply

$$
r_{13}=2a\le E_{\rm int}/4,
\qquad
r_{12},r_{23}=|v|\,|t|+O(1)
\quad(t\to\pm\infty).
\tag{13}
$$

Thus the unbroken $P004$ surface has binary escape in both time directions. Its internal turning is not a turn of the binary center.

## Actual fixed-lobe invariants

At the original contact the existing source has, in its common invariant plane,

$$
\mathbf A(0)=Ae,
\quad \mathbf M(0)=Xe,
\quad \dot{\mathbf A}(0)=-\frac{Xw}{3A}u,
\quad \dot{\mathbf M}(0)=wu,
\qquad e\perp u.
\tag{14}
$$

The total angular momentum is zero, while its two parts are

$$
L_A(0)=-\frac{2Xw}{3}\,e\wedge u,
\qquad L_M(0)=\frac{2Xw}{3}\,e\wedge u.
\tag{15}
$$

Follow the actual $D\to M202\to P004$ or reflected $D\to M022\to P004$ broken ray to the early detector. Positions and momenta agree at each energy-equal switch. The duration to the exit is $O(A/w)$, the two-switch interval has duration $O(A|X|/w^3)$, and all three root lengths there are comparable to $A$.

These facts give the quantitative exit invariants

$$
\boxed{
L_A^P=-\frac{2Xw}{3}\,e\wedge u+O(A|X|/w),
\qquad
v=wu+O(A/w).
}
\tag{16}
$$

For completeness, on $D$ the exact torque is

$$
\dot L_A=-2\mathbf A\wedge\mathbf M
\left(\frac1{r_{12}}-\frac1{r_{23}}\right).
\tag{17}
$$

It is $O(X)$ on this short regular corridor: the inverse-length difference is $O(X/A^2)$ and the wedge is $O(A^2)$. Integrating gives the first error in (16). On the short intermediate branch the torque is $O(A)$, but its duration gives only $O(A^2|X|/w^3)$. On $P$ the torque vanishes. The $D$ and intermediate accelerations of $\mathbf M$ are bounded by fixed constants, proving the second estimate in (16). These estimates are uniform for $A$ in the fixed source interval and sufficiently small $|X|/A$.

Choose the already required sufficiently large fixed speed, then fix the nonzero lobes. Equations (16) give

$$
L>0,
\qquad E_{\rm bin}>0,
\qquad v\cdot u\ge w-CA/w>0.
\tag{18}
$$

The angular barrier in (11) is therefore present for the actual source, including its Weyl-reflected lobe. Its lower radius can be small as the fixed lobe width tends to zero, but is positive before $h\downarrow0$.

The symmetric limiting ray $X=0$ is different. At its reverse contact, the [competing-history calculation](stationary-competing-history-geometry.md#backward-source-mismatch) gives $\dot a_c>0$. On the unbroken radial $P$ branch, backward time $\tau\ge0$ gives

$$
a(t_c-\tau)=a_c-\dot a_c\tau-2\tau^2,
\qquad
\tau_{\rm hit}=
\frac{\sqrt{\dot a_c^2+8a_c}-\dot a_c}{4}.
\tag{19}
$$

It reaches the child collision in finite time. The regular occupation description cannot be continued through that collision by declaring the same root oscillator valid. Equation (19) cannot be substituted for the fixed nonzero-lobe behavior in (11).

## Binary section and contact return

Let $t_b$ be the time of closest approach of the free line $\mathbf M(t)$ to the origin, and let $b$ be its impact distance. Then

$$
m(t)^2=|v|^2(t-t_b)^2+b^2,
\qquad b=\frac{3L}{2|v|}
\tag{20}
$$

at zero total angular momentum. The original reverse ladder contact requires

$$
r_{12}+r_{23}=s.
\tag{21}
$$

Equality in the triangle inequality says exactly that the three centers are collinear and center $2$ lies between centers $1$ and $3$. In particular $m\le a\le a_{\max}:=E_{\rm int}/8$. Every possible visit to this contact therefore lies in the finite interval

$$
\boxed{
|t-t_b|\le
\frac{\sqrt{a_{\max}^2-b^2}}{|v|}
}
\tag{22}
$$

when $b\le a_{\max}$; if $b>a_{\max}$ there is no such visit. Internal radial recurrence cannot cause a return to this contact after the ray has left (22). Later collinearity with center $2$ outside the pair, if present, is a different ordering and does not satisfy (21).

There is a useful strengthening for the source order of choices already allowed by the observation theorem. After fixing large $w$, narrow the existing fixed lobes so that $|X|w\le cA^{3/2}$. This is independent of $h$. The initial internal speed and the bounded force over $O(A/w)$ give $E_{\rm int}\le C A$, hence (22) has length $O(A/w)$. Throughout that interval,

$$
\mathbf A=Ae+O(A\sqrt A/w),
\qquad |\dot{\mathbf A}|\le C\sqrt A,
\qquad |\mathbf M|\le CA.
\tag{23}
$$

For the oriented planar determinant $F=\mathbf A\wedge\mathbf M$,

$$
\dot F=\dot{\mathbf A}\wedge\mathbf M+\mathbf A\wedge v
\ge cAw-CA\sqrt A>0
\tag{24}
$$

at sufficiently large fixed speed. Thus there is at most one collinear event in the whole possible contact window. The already established regular reverse contact supplies its existence, so this unbroken ray meets (21) exactly once. The known event has $m<a$ strictly. Any short-root collision would instead have $F=0$ and $m=a$; it is therefore excluded by the same uniqueness, while outside (22) the bound $m>a_{\max}\ge a$ excludes it directly. Together with $a_->0$, this proves regularity of this unbroken principal ray for all time under the stated fixed support narrowing.

For a finite binary section use the fixed laboratory longitudinal coordinate $\eta=\mathbf M\cdot u$, not the rotating body bend coordinate. By (18), $\dot\eta=v\cdot u>0$ is constant. Each plane $\eta=\eta_0$ is crossed at most once. Choose $R_B>a_{\max}$ sufficiently large; on $\eta=-R_B$ both cross-root distances are at least $R_B-a_{\max}$. Backward continuation reaches that plane at

$$
t-t_*=
\frac{-R_B-\mathbf M_*\cdot u}{v\cdot u}.
\tag{25}
$$

Its momentum is incoming in forward Hamilton time: the outward normal at the negative binary end is $-u$, and $p_M\cdot(-u)<0$. In the mass-normalized binary coordinate $y=\sqrt{2/3}\,\mathbf M$, this is the same sign for $p_y$. Backward motion toward that end is not a new outgoing boundary condition for the original forward stationary problem.

## Other reverse ladder surface

The [complete backward detector](stationary-full-backward-detector.md#source-phase-exclusion) retains the entire exactly resonant contact ladder

$$
n(k)=(4-k,4-k,k),
\qquad 0\le k\le4.
\tag{26}
$$

Its actual principal potentials are

$$
V_k=(4-k)(r_{12}+r_{23})+2ka,
\qquad
V_k-V_4=(4-k)(r_{12}+r_{23}-2a)\ge0.
\tag{27}
$$

For $k<4$ they obey the two separate global bounds

$$
\boxed{
V_k\ge8a,
\qquad V_k\ge2(4-k)m.
}
\tag{28}
$$

Indeed $r_{12}+r_{23}\ge2a$ and $r_{12}+r_{23}\ge2m$. The fixed-energy sublevel on each such surface consequently satisfies

$$
a\le E/8,
\qquad m\le\frac{E}{2(4-k)},
\qquad |p_A|\le2\sqrt E,
\qquad |p_M|\le2\sqrt{E/3}.
\tag{29}
$$

It is compact in Cartesian phase space. No fixed $k<4$ ladder ray can reach this or another spatial infinity while preserving that surface. The energy set includes possible pair collisions where a regular occupation chart can fail. Compactness does not prove that a specified ray returns to the original contact, and a recurrence theorem would additionally need a complete measure-preserving regular flow on an invariant region. Neither an individual return nor its quantum amplitude is asserted here.

Thus the unbroken $P004$ ray is an escaping row within a contact cluster containing confined rows. Its escape function (8) cannot be used as an all-row backward-escape argument. A transition can enter a confined row, and a later transition can return it to an outer-vacuum row or change the binary partition. Those full histories are not determined by (29).

## Actual binary complement

The distinction in (28) has the actual binary-channel interpretation. For the $(13)\mid2$ end, $P004$ has vacuum occupation on the two cross-block roots. Every $k<4$ row has $n_{12}=n_{23}=4-k>0$, so its leading regular-to-binary symbol belongs to the excited outer sector. The internal $13$ occupation is part of the child, not an outer excitation.

The exact binary construction does not retain a frozen root oscillator as its child. Its retained Hamiltonian is $H_{2,h}+p_y^2/2$, with the full SU(2) child $H_{2,h}$, and its actual transported complement obeys

$$
D^v\ge cR
\tag{30}
$$

in the moving-box regime of [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md#why-the-ordinary-gap-is-the-wrong-gap) and [binary Sylvester locality](binary-sylvester-locality.md#form-input). The large common outer boost is removed before comparing (30) with the fixed child-plus-fluctuation energy window. At sufficiently large $R$, the independent complementary component is closed at those energies; it does not supply an additional open fixed-energy binary channel.

A bare regular occupation row is not declared exactly orthogonal to the dressed covariant outer vacuum. Physical reconstruction can create correlated vacuum components, which must be retained. Equation (30) controls the actual complementary component after that split. It neither removes the finite coupling to the retained child channel nor proves trapping for the full BFSS operator.

The classical bounded internal motion in (9) also does not identify a quantum child eigenstate. The exact stationary child spectral response, and its correlation with the outer energy and detector polarization, remain part of an on-shell binary comparison.

## Stationary limitation

The local source-covector mismatch in the existing corridor excludes the whole reverse contact group from the original source during that finite passage. The new geometry proves why it cannot by itself be promoted to an all-history statement: the group contains the compact surfaces (29), while only its unbroken $P004$ row has the free binary escape (6). The selected transition amplitudes into those surfaces and any later return relation have not been computed.

Accordingly, no global error smaller than $h^{13/3}$ follows from the finite corridor estimate alone. Such a comparison must also handle reflected or transitioned ladder histories and the exact child stationary response. The present geometry does not prove that the desired comparison is false, or that a returning term has nonzero leading amplitude. It identifies the escaping binary child, proves the fixed-surface obstruction for the other actual ladder rows, and separates internal radial motion from a return of the complete ray.

Only this Markdown artifact was created for this calculation. No script, numerical run, existing certificate, test, STATUS, report, ENTRY or commit was changed.
