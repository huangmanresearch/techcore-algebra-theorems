# 05 · Evaluation, partial orders and decisions

TechCore Algebra Theorem Library · TCA6 v6.20

- [TCA6.20-T-0003](#TCA6.20-T-0003)
- [TCA6.20-T-0004](#TCA6.20-T-0004)
- [TCA6.20-T-0005](#TCA6.20-T-0005)
- [TCA6.20-T-0006](#TCA6.20-T-0006)
- [TCA6.20-T-0007](#TCA6.20-T-0007)
- [TCA6.20-T-0008](#TCA6.20-T-0008)
- [TCA6.20-T-0009](#TCA6.20-T-0009)
- [TCA6.20-T-0010](#TCA6.20-T-0010)
- [TCA6.20-T-0011](#TCA6.20-T-0011)
- [TCA6.20-T-0012](#TCA6.20-T-0012)
- [TCA6.20-T-0013](#TCA6.20-T-0013)
- [TCA6.20-T-0014](#TCA6.20-T-0014)
- [TCA6.20-T-0072](#TCA6.20-T-0072)
- [TCA6.20-T-0076](#TCA6.20-T-0076)
- [TCA6.20-T-0077](#TCA6.20-T-0077)
- [TCA6.20-T-0078](#TCA6.20-T-0078)
- [TCA6.20-T-0079](#TCA6.20-T-0079)
- [TCA6.20-T-0080](#TCA6.20-T-0080)
- [TCA6.20-T-0082](#TCA6.20-T-0082)
- [TCA6.20-T-0083](#TCA6.20-T-0083)
- [TCA6.20-T-0084](#TCA6.20-T-0084)
- [TCA6.20-T-0085](#TCA6.20-T-0085)
- [TCA6.20-T-0086](#TCA6.20-T-0086)
- [TCA6.20-T-0087](#TCA6.20-T-0087)
- [TCA6.20-T-0088](#TCA6.20-T-0088)
- [TCA6.20-T-0089](#TCA6.20-T-0089)
- [TCA6.20-T-0090](#TCA6.20-T-0090)
- [TCA6.20-T-0107](#TCA6.20-T-0107)
- [TCA6.20-T-0126](#TCA6.20-T-0126)
- [TCA6.20-T-0129](#TCA6.20-T-0129)
- [TCA6.20-T-0149](#TCA6.20-T-0149)
- [TCA6.20-T-0150](#TCA6.20-T-0150)
- [TCA6.20-T-0173](#TCA6.20-T-0173)
- [TCA6.20-T-0174](#TCA6.20-T-0174)
- [TCA6.20-T-0212](#TCA6.20-T-0212)
- [TCA6.20-T-0218](#TCA6.20-T-0218)
- [TCA6.20-T-0219](#TCA6.20-T-0219)
- [TCA6.20-T-0220](#TCA6.20-T-0220)
- [TCA6.20-T-0227](#TCA6.20-T-0227)
- [TCA6.20-T-0228](#TCA6.20-T-0228)
- [TCA6.20-T-0229](#TCA6.20-T-0229)
- [TCA6.20-T-0237](#TCA6.20-T-0237)
- [TCA6.20-T-0238](#TCA6.20-T-0238)
- [TCA6.20-T-0239](#TCA6.20-T-0239)
- [TCA6.20-T-0240](#TCA6.20-T-0240)
- [TCA6.20-T-0241](#TCA6.20-T-0241)
- [TCA6.20-T-0243](#TCA6.20-T-0243)
- [TCA6.20-T-0274](#TCA6.20-T-0274)
- [TCA6.20-T-0305](#TCA6.20-T-0305)
- [TCA6.20-T-0327](#TCA6.20-T-0327)
- [TCA6.20-T-0328](#TCA6.20-T-0328)
- [TCA6.20-T-0329](#TCA6.20-T-0329)
- [TCA6.20-T-0330](#TCA6.20-T-0330)
- [TCA6.20-T-0334](#TCA6.20-T-0334)
- [TCA6.20-T-0335](#TCA6.20-T-0335)
- [TCA6.20-T-0336](#TCA6.20-T-0336)
- [TCA6.20-T-0338](#TCA6.20-T-0338)
- [TCA6.20-T-0345](#TCA6.20-T-0345)
- [TCA6.20-T-0365](#TCA6.20-T-0365)
- [TCA6.20-T-0382](#TCA6.20-T-0382)
- [TCA6.20-T-0402](#TCA6.20-T-0402)
- [TCA6.20-T-0406](#TCA6.20-T-0406)
- [TCA6.20-T-0408](#TCA6.20-T-0408)
- [TCA6.20-T-0416](#TCA6.20-T-0416)
- [TCA6.20-T-0417](#TCA6.20-T-0417)
- [TCA6.20-T-0418](#TCA6.20-T-0418)
- [TCA6.20-T-0428](#TCA6.20-T-0428)
- [TCA6.20-T-0437](#TCA6.20-T-0437)
- [TCA6.20-T-0443](#TCA6.20-T-0443)
- [TCA6.20-T-0457](#TCA6.20-T-0457)
- [TCA6.20-T-0464](#TCA6.20-T-0464)
- [TCA6.20-T-0471](#TCA6.20-T-0471)
- [TCA6.20-T-0570](#TCA6.20-T-0570)
- [TCA6.20-T-0573](#TCA6.20-T-0573)
- [TCA6.20-T-0576](#TCA6.20-T-0576)
- [TCA6.20-T-0579](#TCA6.20-T-0579)
- [TCA6.20-T-0580](#TCA6.20-T-0580)
- [TCA6.20-T-0588](#TCA6.20-T-0588)
- [TCA6.20-T-0596](#TCA6.20-T-0596)
- [TCA6.20-T-0628](#TCA6.20-T-0628)
- [TCA6.20-T-0642](#TCA6.20-T-0642)
- [TCA6.20-T-0643](#TCA6.20-T-0643)
- [TCA6.20-T-0657](#TCA6.20-T-0657)
- [TCA6.20-T-0658](#TCA6.20-T-0658)
- [TCA6.20-T-0660](#TCA6.20-T-0660)
- [TCA6.20-T-0662](#TCA6.20-T-0662)
- [TCA6.20-T-0663](#TCA6.20-T-0663)
- [TCA6.20-T-0665](#TCA6.20-T-0665)
- [TCA6.20-T-0666](#TCA6.20-T-0666)
- [TCA6.20-T-0669](#TCA6.20-T-0669)
- [TCA6.20-T-0673](#TCA6.20-T-0673)
- [TCA6.20-T-0675](#TCA6.20-T-0675)
- [TCA6.20-T-0676](#TCA6.20-T-0676)
- [TCA6.20-T-0677](#TCA6.20-T-0677)
- [TCA6.20-T-0678](#TCA6.20-T-0678)
- [TCA6.20-T-0681](#TCA6.20-T-0681)
- [TCA6.20-T-0682](#TCA6.20-T-0682)
- [TCA6.20-T-0683](#TCA6.20-T-0683)
- [TCA6.20-T-0688](#TCA6.20-T-0688)
- [TCA6.20-T-0689](#TCA6.20-T-0689)
- [TCA6.20-T-0691](#TCA6.20-T-0691)
- [TCA6.20-T-0692](#TCA6.20-T-0692)
- [TCA6.20-T-0693](#TCA6.20-T-0693)
- [TCA6.20-T-0695](#TCA6.20-T-0695)
- [TCA6.20-T-0696](#TCA6.20-T-0696)
- [TCA6.20-T-0697](#TCA6.20-T-0697)
- [TCA6.20-T-0698](#TCA6.20-T-0698)
- [TCA6.20-T-0699](#TCA6.20-T-0699)
- [TCA6.20-T-0700](#TCA6.20-T-0700)
- [TCA6.20-T-0701](#TCA6.20-T-0701)
- [TCA6.20-T-0702](#TCA6.20-T-0702)
- [TCA6.20-T-0706](#TCA6.20-T-0706)
- [TCA6.20-T-0708](#TCA6.20-T-0708)
- [TCA6.20-T-0709](#TCA6.20-T-0709)
- [TCA6.20-T-0710](#TCA6.20-T-0710)
- [TCA6.20-T-0711](#TCA6.20-T-0711)
- [TCA6.20-T-0714](#TCA6.20-T-0714)
- [TCA6.20-T-0716](#TCA6.20-T-0716)
- [TCA6.20-T-0718](#TCA6.20-T-0718)
- [TCA6.20-T-0725](#TCA6.20-T-0725)
- [TCA6.20-T-0730](#TCA6.20-T-0730)
- [TCA6.20-T-0732](#TCA6.20-T-0732)
- [TCA6.20-T-0738](#TCA6.20-T-0738)
- [TCA6.20-T-0743](#TCA6.20-T-0743)
- [TCA6.20-T-0744](#TCA6.20-T-0744)
- [TCA6.20-T-0745](#TCA6.20-T-0745)
- [TCA6.20-T-0746](#TCA6.20-T-0746)
- [TCA6.20-T-0751](#TCA6.20-T-0751)
- [TCA6.20-T-0752](#TCA6.20-T-0752)
- [TCA6.20-T-0758](#TCA6.20-T-0758)
- [TCA6.20-T-0759](#TCA6.20-T-0759)
- [TCA6.20-T-0765](#TCA6.20-T-0765)
- [TCA6.20-T-0800](#TCA6.20-T-0800)
- [TCA6.20-T-0801](#TCA6.20-T-0801)
- [TCA6.20-T-0833](#TCA6.20-T-0833)
- [TCA6.20-T-0902](#TCA6.20-T-0902)
- [TCA6.20-T-0903](#TCA6.20-T-0903)
- [TCA6.20-T-0904](#TCA6.20-T-0904)
- [TCA6.20-T-0905](#TCA6.20-T-0905)
- [TCA6.20-T-0906](#TCA6.20-T-0906)
- [TCA6.20-T-0907](#TCA6.20-T-0907)
- [TCA6.20-T-0908](#TCA6.20-T-0908)
- [TCA6.20-T-0909](#TCA6.20-T-0909)
- [TCA6.20-T-0910](#TCA6.20-T-0910)
- [TCA6.20-T-0911](#TCA6.20-T-0911)
- [TCA6.20-T-0913](#TCA6.20-T-0913)
- [TCA6.20-T-0914](#TCA6.20-T-0914)
- [TCA6.20-T-0915](#TCA6.20-T-0915)
- [TCA6.20-T-0916](#TCA6.20-T-0916)
- [TCA6.20-T-0917](#TCA6.20-T-0917)
- [TCA6.20-T-0923](#TCA6.20-T-0923)
- [TCA6.20-T-0924](#TCA6.20-T-0924)
- [TCA6.20-T-0927](#TCA6.20-T-0927)
- [TCA6.20-T-0928](#TCA6.20-T-0928)
- [TCA6.20-T-0929](#TCA6.20-T-0929)
- [TCA6.20-T-0930](#TCA6.20-T-0930)
- [TCA6.20-T-0932](#TCA6.20-T-0932)
- [TCA6.20-T-0933](#TCA6.20-T-0933)
- [TCA6.20-T-0934](#TCA6.20-T-0934)
- [TCA6.20-T-0935](#TCA6.20-T-0935)
- [TCA6.20-T-0936](#TCA6.20-T-0936)
- [TCA6.20-T-0937](#TCA6.20-T-0937)
- [TCA6.20-T-0938](#TCA6.20-T-0938)
- [TCA6.20-T-0939](#TCA6.20-T-0939)
- [TCA6.20-T-0957](#TCA6.20-T-0957)
- [TCA6.20-T-0958](#TCA6.20-T-0958)
- [TCA6.20-T-0966](#TCA6.20-T-0966)
- [TCA6.20-T-0970](#TCA6.20-T-0970)
- [TCA6.20-T-0972](#TCA6.20-T-0972)
- [TCA6.20-T-0982](#TCA6.20-T-0982)
- [TCA6.20-T-0988](#TCA6.20-T-0988)
- [TCA6.20-T-0990](#TCA6.20-T-0990)
- [TCA6.20-T-0994](#TCA6.20-T-0994)
- [TCA6.20-T-1018](#TCA6.20-T-1018)
- [TCA6.20-T-1019](#TCA6.20-T-1019)
- [TCA6.20-T-1020](#TCA6.20-T-1020)
- [TCA6.20-T-1021](#TCA6.20-T-1021)
- [TCA6.20-T-1022](#TCA6.20-T-1022)
- [TCA6.20-T-1023](#TCA6.20-T-1023)
- [TCA6.20-T-1024](#TCA6.20-T-1024)
- [TCA6.20-T-1027](#TCA6.20-T-1027)
- [TCA6.20-T-1030](#TCA6.20-T-1030)
- [TCA6.20-T-1031](#TCA6.20-T-1031)
- [TCA6.20-T-1032](#TCA6.20-T-1032)
- [TCA6.20-T-1033](#TCA6.20-T-1033)
- [TCA6.20-T-1034](#TCA6.20-T-1034)
- [TCA6.20-T-1035](#TCA6.20-T-1035)
- [TCA6.20-T-1036](#TCA6.20-T-1036)
- [TCA6.20-T-1037](#TCA6.20-T-1037)
- [TCA6.20-T-1038](#TCA6.20-T-1038)
- [TCA6.20-T-1039](#TCA6.20-T-1039)
- [TCA6.20-T-1040](#TCA6.20-T-1040)
- [TCA6.20-T-1042](#TCA6.20-T-1042)
- [TCA6.20-T-1063](#TCA6.20-T-1063)
- [TCA6.20-T-1064](#TCA6.20-T-1064)
- [TCA6.20-T-1068](#TCA6.20-T-1068)
- [TCA6.20-T-1070](#TCA6.20-T-1070)
- [TCA6.20-T-1073](#TCA6.20-T-1073)
- [TCA6.20-T-1078](#TCA6.20-T-1078)
- [TCA6.20-T-1086](#TCA6.20-T-1086)
- [TCA6.20-T-1087](#TCA6.20-T-1087)
- [TCA6.20-T-1093](#TCA6.20-T-1093)
- [TCA6.20-T-1094](#TCA6.20-T-1094)
- [TCA6.20-T-1095](#TCA6.20-T-1095)
- [TCA6.20-T-1096](#TCA6.20-T-1096)
- [TCA6.20-T-1097](#TCA6.20-T-1097)
- [TCA6.20-T-1107](#TCA6.20-T-1107)
- [TCA6.20-T-1111](#TCA6.20-T-1111)
- [TCA6.20-T-1113](#TCA6.20-T-1113)
- [TCA6.20-T-1114](#TCA6.20-T-1114)
- [TCA6.20-T-1115](#TCA6.20-T-1115)
- [TCA6.20-T-1116](#TCA6.20-T-1116)
- [TCA6.20-T-1117](#TCA6.20-T-1117)
- [TCA6.20-T-1120](#TCA6.20-T-1120)
- [TCA6.20-T-1123](#TCA6.20-T-1123)
- [TCA6.20-T-1124](#TCA6.20-T-1124)
- [TCA6.20-T-1125](#TCA6.20-T-1125)
- [TCA6.20-T-1126](#TCA6.20-T-1126)
- [TCA6.20-T-1127](#TCA6.20-T-1127)
- [TCA6.20-T-1132](#TCA6.20-T-1132)
- [TCA6.20-T-1133](#TCA6.20-T-1133)
- [TCA6.20-T-1134](#TCA6.20-T-1134)
- [TCA6.20-T-1135](#TCA6.20-T-1135)
- [TCA6.20-T-1136](#TCA6.20-T-1136)
- [TCA6.20-T-1137](#TCA6.20-T-1137)
- [TCA6.20-T-1142](#TCA6.20-T-1142)
- [TCA6.20-T-1147](#TCA6.20-T-1147)
- [TCA6.20-T-1148](#TCA6.20-T-1148)
- [TCA6.20-T-1151](#TCA6.20-T-1151)
- [TCA6.20-T-1156](#TCA6.20-T-1156)
- [TCA6.20-T-1158](#TCA6.20-T-1158)
- [TCA6.20-T-1159](#TCA6.20-T-1159)
- [TCA6.20-T-1160](#TCA6.20-T-1160)
- [TCA6.20-T-1165](#TCA6.20-T-1165)
- [TCA6.20-T-1166](#TCA6.20-T-1166)

<a id="TCA6.20-T-0003"></a>

## TCA6.20-T-0003 · Uniqueness of the closed-capability measure preserving Moore joins

Whole-theorem Lean verification

Fix the Moore lattice $\mathsf{CD}(P_\Gamma)$ of closed downsets, with joins defined by

$$
\bigvee^{\mathsf{CD}}_aJ_a
=
\operatorname{ClDown}\left(\bigcup_aJ_a\right).
$$

**Theorem.** Suppose the closed-capability operator $M_c$ satisfies:

1. $M_c(\{\pi\})=\operatorname{ClDown}\{o(\pi)\}$.
2. $M_c(\bigcup_a\Pi_a)=\bigvee_a^{\mathsf{CD}}M_c(\Pi_a)$.
3. $M_c(\varnothing)=\bot_{\mathsf{CD}}$.

Then it is uniquely given by

$$
\boxed{
M_c(\Pi,o)
=
\operatorname{ClDown}\bigl(o[\Pi]\bigr).
}
$$

**Proof P02.** As in P01, decompose $\Pi$ into the union of singleton routes. Join preservation and singleton calibration give $\bigvee_\pi\operatorname{ClDown}\{o(\pi)\}$. By the Moore-join definition, this is $\operatorname{ClDown}(o[\Pi])$. Indeed, a closed downset contains every $o(\pi)$ if and only if it contains every singleton closure. The formula preserves joins by the same least-closed-upper-bound property and sends the empty set to the bottom element.

**Scope.** Limit points added by `ClDown` receive the label `VIRTUAL-CAPABILITY-COMPLETION`. They can be marked actually attainable only when policy compactness and a closed-graph condition provide limit policies.

**Addition to v0.5.** Section 66.6 supplies the lattice. This theorem characterizes the closed-capability measures preserving its joins.

<a id="TCA6.20-T-0004"></a>

## TCA6.20-T-0004 · The full vector of benchmark truth values is a canonical order embedding

Whole-theorem Lean verification

For a capability downset $J\in\operatorname{Down}(P_\Gamma)$, define

$$
\boxed{
\mathbf b(J)
=
\left(\mathbf1\{D\in J\}\right)_{D\in P_\Gamma}
\in\{0,1\}^{P_\Gamma}.
}
$$

**Theorem.**

$$
\boxed{
J_1\subseteq J_2
\Longleftrightarrow
\mathbf b(J_1)\le\mathbf b(J_2)
\quad\text{coordinatewise}.
}
$$

The map $\mathbf b$ preserves arbitrary unions and intersections.

**Proof P04.** Inclusion is equivalent to the pointwise inequality between all membership indicators. Indicators turn unions into coordinatewise suprema and intersections into coordinatewise infima, with the empty union and intersection giving the bottom and top vectors, respectively.

**Scope.** The embedding is generally infinite-dimensional and serves as a canonical benchmark for lossless representation. A practical KPI can use finitely many coordinates and may lose information.

**Addition to v0.5.** Section 74.6 gives only finitely many preregistered benchmarks. The full benchmark family gives exact, lossless coordinates.

<a id="TCA6.20-T-0005"></a>

## TCA6.20-T-0005 · The free complete join-semilattice property of downset capabilities

Whole-theorem Lean verification

Let $P$ be a poset and let $\iota(p)=\downarrow p$. For any complete join-semilattice $L$ and order-preserving map $f:P\to L$, define

$$
\bar f(J)=\bigvee_{p\in J}f(p).
$$

**Theorem.** The map $\bar f:\operatorname{Down}(P)\to L$ is the unique map that preserves arbitrary joins and satisfies

$$
\bar f(\downarrow p)=f(p)
$$

**Proof P06.** Every downset has the decomposition

$$
J=\bigcup_{p\in J}\downarrow p.
$$

Thus the value of a map that preserves arbitrary joins is uniquely determined by its values on principal downsets, and must be the formula above. The formula preserves joins: the join of the values over a family of downsets is the join of $f(p)$ over their union. Order preservation gives $\bigvee_{q\le p}f(q)=f(p)$, since $f(p)$ bounds the terms and is one of them.

**Scope.** Preserving meets as well requires additional compatibility between $f$ and $L$. The theorem alone gives neither a ring homomorphism nor real-valued additivity.

**Addition to v0.5.** This gives the frame in Section 66.5 a universal property: every scale that preserves joins of route options factors through downset capabilities.

<a id="TCA6.20-T-0006"></a>

## TCA6.20-T-0006 · Numerical order representations are unique only up to increasing transformations

Whole-theorem Lean verification

**Proposition.** If $U$ represents a complete preorder, every strictly increasing $g:U(X)\to\mathbb R$ gives a representation $g\circ U$ of the same preorder. Conversely, on the quotient by indifference classes, two real-valued representations are determined up to a strictly increasing transformation on their ranges.

**Proof P09.** A strictly increasing function preserves and reflects the order on the reals. Conversely, map the $U$-value of each indifference class to that class's value in the other representation. Representing the same preorder makes this map well-defined and strictly increasing.

**Scope.** A claim such as “capability increased by 20%” requires additional scale structure, such as a zero point, a unit, additivity, meaningful difference comparisons, or mixture-independence axioms.

**Addition to v0.5.** Section 75 gives a dashboard of scales. This proposition specifies the uniqueness of an overall score.

<a id="TCA6.20-T-0007"></a>

## TCA6.20-T-0007 · Attainment of a route maximum for an authorized scalar objective

Whole-theorem Lean verification

Fix $\theta$. Assume that the route set $\Pi(\theta)$ is nonempty and compact, that $o_\theta:\Pi(\theta)\to P_\Gamma$ is continuous, and that the authorized scalar function $u:P_\Gamma\to\mathbb R$ is upper semicontinuous.

**Theorem.** There exists

$$
\pi^\star\in\Pi(\theta)
$$

such that

$$
u(o_\theta(\pi^\star))
=
\max_{\pi\in\Pi(\theta)}u(o_\theta(\pi)).
$$

**Proof P14.** The composition $u\circ o_\theta$ is upper semicontinuous on a nonempty compact set, so it attains its maximum by the extreme-value theorem.

**Scope.** Attainment is for the given $u$. Different increasing utility functions can select different routes, and the theorem does not imply an FSD-greatest policy.

**Addition to v0.5.** Section 67.2 proves coverage by the frontier. This theorem gives conditions for the existence of an actual maximizing route in each conditional scalar decision.

<a id="TCA6.20-T-0008"></a>

## TCA6.20-T-0008 · A greatest route may fail to exist without compactness

Whole-theorem Lean verification

**Strict counterexample CE04.** Take the routes and outcome laws

$$
\Pi=\{\pi_n:n\ge2\},
\qquad
o(\pi_n)=\delta_{1-1/n}.
$$

For each $n$, $\pi_{n+1}$ strictly first-order stochastically dominates $\pi_n$: the degenerate outcome $1-1/(n+1)$ is strictly larger than $1-1/n$. The limiting law $\delta_1$ is unattainable. Every route is dominated, so the frontier is empty and there is no greatest capability route.

**Scope.** A supremum or virtual completion can be reported with the label `FRONTIER-UNATTAINED`.

**Addition to v0.5.** This is the compactness negative control for AM-R17 and AM-R18. It applies directly to the scope of the attainment axiom for measurement.

<a id="TCA6.20-T-0009"></a>

## TCA6.20-T-0009 · Antitone comparative statics under a tighter goal

Whole-theorem Lean verification

Let the baseline goals satisfy $\beta_2\succeq_{\mathrm{FSD}}\beta_1$ and define the feasible routes by

$$
\Pi(\beta)
=
\{\pi:o(\pi)\succeq_{\mathrm{FSD}}\beta\}.
$$

**Theorem.**

$$
\boxed{
\Pi(\beta_2)\subseteq\Pi(\beta_1),
\qquad
J_{\beta_2}\subseteq J_{\beta_1}.
}
$$

For every authorized value functional $V$ monotone with respect to set inclusion,

$$
V(J_{\beta_2})\le V(J_{\beta_1}).
$$

**Proof P16.** Transitivity of FSD gives the first inclusion. Monotonicity of the route image and of downward closure gives the second. Monotonicity of $V$ gives the final inequality.

For a fixed scalar objective over the routes, taking the supremum over the smaller feasible family gives a weak decrease, while taking the infimum gives a weak increase (on nonempty feasible sets, or with the usual extended-real empty-set conventions). These inequalities can be equalities. A single route whose outcome dominates both baselines, for example, gives the same value at both.

**Scope.** The conclusion concerns the feasible choice set. A stricter goal can lead the decision maker to choose a route with better survival outcomes.

**Addition to v0.5.** This gives comparative statics for changes to the baseline in a dynamic goal card.

<a id="TCA6.20-T-0010"></a>

## TCA6.20-T-0010 · A small tightening of the goal can cause a jump in the optimal route

Lean verification of the revised statement

**Strict counterexample CE05.** There are two routes:

$$
\pi_0:\ T\equiv0,\quad c(\pi_0)=0,
\qquad
\pi_1:\ T\equiv1,\quad c(\pi_1)=1.
$$

The secondary objective is to minimize cost. The baseline is $\beta_\theta=\delta_\theta$. A route is feasible exactly when its outcome law FSD-dominates this baseline. At $\theta=0$, the optimum is $\pi_0$. For $0<\theta\le1$, $\pi_0$ is infeasible and $\pi_1$ is the only feasible route. When $\theta>1$, both routes are infeasible. As $\theta\downarrow0$, $\delta_\theta\Rightarrow\delta_0$, yet both the optimal route and cost jump at zero.

**Scope.** Monotone comparative statics for goals do not imply continuity. Discrete routes, interface thresholds, and safety gates can each produce jumps.

**Addition to v0.5.** This provides a mechanism for the failure of continuity in AM-R20.

<a id="TCA6.20-T-0011"></a>

## TCA6.20-T-0011 · The unanimous order across populations is a partial order

Lean verification of the revised statement

For a nonempty family of populations, suppose each has a partial order $\succeq_i$ on the same joint route set $X$. Define the unanimity order by

$$
x\succeq_\cap y
\Longleftrightarrow
x\succeq_i y\quad\forall i.
$$

**Theorem.** If every $\succeq_i$ is reflexive, antisymmetric, and transitive, so is $\succeq_\cap$.

**Proof P18.** Every $x$ is related to itself by each component relation, hence also by their intersection. If $x$ and $y$ are related in both directions by the intersection, antisymmetry of each component gives $x=y$. If the intersection relates $x$ to $y$ and $y$ to $z$, every component does so, and transitivity in every component then relates $x$ to $z$.

**Scope.** The relation is typically less complete. This incomparability is the cost of retaining each population's noncompensatory goals. Two distinct physical implementations with identical outcomes may violate antisymmetry on the raw routes. If the local comparisons are initially preorders, use the common outcome-equivalence quotient only after verifying that the comparisons descend to it and are antisymmetric there.

**Addition to v0.5.** The theorem supplies an aggregation rule for preference or capability orders alongside the intersection of goals in Section 55.

<a id="TCA6.20-T-0012"></a>

## TCA6.20-T-0012 · Union of partial orders need not preserve transitivity or antisymmetry

Whole-theorem Lean verification

**Strict counterexample CE06.** There are three routes $a,b,c$. Three populations record only the following strict comparisons:

$$
a\succ_1b,\qquad
b\succ_2c,\qquad
c\succ_3a.
$$

Take each order to consist of its displayed edge and the diagonal. The union has $a\succeq b$ and $b\succeq c$ but lacks $a\succeq c$, so it is not transitive. Its transitive closure contains $a\succeq b\succeq c\succeq a$, violating antisymmetry.

**Supplement for antisymmetry of the raw union.** On two distinct points $a,b$, take the diagonal together with $a\succeq b$ as one partial order and the diagonal together with $b\succeq a$ as the other. Their raw union contains both comparisons between distinct points, so it violates antisymmetry.

**Scope.** Declaring one outcome socially better whenever any population considers it better does not give a safe aggregation rule. Alternatives include intersecting relations, intersecting goal sets, or specifying a social choice rule.

**Addition to v0.5.** This distinguishes transitivity in capability fusion from the aggregation of relations across decision makers.

<a id="TCA6.20-T-0013"></a>

## TCA6.20-T-0013 · Lossless vector representation of joint goals

Lean verification of the revised statement

Suppose each population $i$ has a family of coordinates $\mathbf U_i(x)$ giving an order embedding of its authorized local order. Define the joint vector by

$$
\boxed{
\mathbf U(x)
=
\bigl(\mathbf U_i(x)\bigr)_{i\in S}.
}
$$

Then the unanimous order is represented exactly:

$$
x\succeq_\cap y
\Longleftrightarrow
\mathbf U(x)\ge\mathbf U(y)
\quad\text{memberwise and coordinatewise}.
$$

**Proof P21.** The local order embedding preserves and reflects the comparison for each population. Taking the conjunction of these equivalences over all populations gives exactly the indicated memberwise and coordinatewise comparison.

**Scope.** The vector may have high dimension. It retains which members benefit or lose. A weighted sum adds a rule allowing compensation. Such a sum can, for example, identify $(1,0)$ and $(0,1)$.

**Addition to v0.5.** This gives the noncompensatory intersection of goals in Section 55 an order embedding at the measurement level.

<a id="TCA6.20-T-0014"></a>

## TCA6.20-T-0014 · Robustness radius for scalar rankings and the inconclusive band

Whole-theorem Lean verification

Suppose two scalar capability estimates satisfy

$$
|\widehat V_i-V_i|\le b_i,
\qquad
|\widehat V_j-V_j|\le b_j,
$$

The following condition suffices for the strict ranking $V_i>V_j$. It is also necessary for a guarantee based only on the two bounds when the admissible joint errors fill the Cartesian product of the two intervals:

$$
\boxed{
\widehat V_i-\widehat V_j>b_i+b_j
}
$$

Under this rectangular uncertainty contract, if the estimated difference is in $[-(b_i+b_j),b_i+b_j]$, output:

```text
SCALAR-RANK-INCONCLUSIVE
```

If the outcome laws are structurally incomparable under FSD, output:

```text
FSD-INCOMPARABLE
```

The two labels have different conditions.

**Proof P29.** The lowest true difference permitted by the error bounds is $\widehat V_i-\widehat V_j-b_i-b_j$. The displayed criterion makes this lower bound strictly positive. If the criterion fails, the two opposite endpoint errors are compatible with a true difference at most zero. That shows sharpness under rectangular uncertainty. Under a correlated contract, those two endpoint errors may be incompatible. For example, common errors $e_i=e_j$ cancel in the difference, so any strictly positive observed difference already preserves the ordering.

**Scope.** The two estimates use the same authorized scalar. A ranking on that scalar does not imply inclusion of capability downsets.

**Addition to v0.5.** The estimation or geometric errors give an explicit band in which the scalar ranking is inconclusive.

<a id="TCA6.20-T-0072"></a>

## TCA6.20-T-0072 · First-order stochastic dominance of expansion under a common coupling

Whole-theorem Lean verification

**Assumptions**

Fix a common probability space $(\Omega,\mathcal F,P)$ and real-valued measurable expansion variables $X_1,X_2$. Define $F_{X_i}(x)=P(X_i\le x)$. For the expansion interpretation, fix in advance the boundary $B$, horizon $h$, and a measurable measure of expansion $\mu$ that is monotone under outcome-set inclusion. Pathwise lifting $L$ is the model's basis for outcome inclusion. The direct premise of the probability proof is the almost sure order on the common space.

**Statement**

If $X_2\ge X_1$ almost surely on one coupling, then $F_{X_2}(x)\le F_{X_1}(x)$ for every $x\in\mathbb R$, so $X_2$ first-order stochastically dominates $X_1$. If $P(X_2>X_1)>0$, the inequality is strict at some rational cutoff.

**Proof**

Let $N=\{X_2<X_1\}$, so $P(N)=0$. Outside $N$, $X_2\le x$ implies $X_1\le x$. Taking probabilities of the nested events outside the null set gives the distribution inequality for each $x$.

Density of the rationals gives
$$
\{X_1<X_2\}=\bigcup_{q\in\mathbb Q}\{X_1\le q<X_2\}.
$$
If the event on the left has positive probability, some member of the countable union has positive probability. Since $P(N)=0$, that $q$ satisfies
$$
F_{X_1}(q)-F_{X_2}(q)=P(X_1\le q<X_2)>0.
$$

<a id="TCA6.20-T-0076"></a>

## TCA6.20-T-0076 · A partial order on capability sets modulo downward closure

Reviewed mathematical proof

**Assumptions**

Compare performances in a common coordinate-ordered domain. Write $\downarrow Y$ for the downward closure of an attainable set $Y$. The relation $Y_C\succeq_{\rm cap}Y_D$ means that for every $y\in Y_D$ some $x\in Y_C$ satisfies $x\ge y$.

**Statement**

Capability dominance is a partial order on downward-closed sets and a preorder on raw attainable sets. It becomes a partial order after quotienting by $\downarrow Y_C=\downarrow Y_D$.

**Proof**

Coverage is equivalent to $\downarrow Y_D\subseteq\downarrow Y_C$. To recover coverage from inclusion apply the definition of downward closure to each $y\in Y_D$. In the other direction combine $v\le y$ for any $v$ in the dominated closure with the witness $y\le x$. For already downward-closed sets this is reverse inclusion and has all three partial-order properties. Pulling back to raw sets preserves reflexivity and transitivity. Antisymmetry can fail: in the same real performance space $\{1\}$ and $\{0,1\}$ have the same downward closure $(-\infty,1]$. Mutual coverage on the quotient identifies one common downward closure and therefore restores antisymmetry.

<a id="TCA6.20-T-0077"></a>

## TCA6.20-T-0077 · Pareto frontier coverage of a compact attainable set

Reviewed mathematical proof

**Assumptions**

Let $Y\subseteq\mathbb R^d$ be nonempty and compact with the coordinatewise order. Its Pareto frontier consists of points not dominated by a distinct point of $Y$.

**Statement**

The frontier is nonempty, and each $y\in Y$ has a frontier point $y^\star\ge y$.

**Proof**

For each $y$, the upper slice $Y_y=Y\cap[y,\infty)^d$ contains $y$ and is a closed subset of a compact set. The continuous sum of coordinates attains its maximum at some $y^\star$ on the slice. Any point of $Y$ strictly dominating that maximizer also belongs to the slice and increases the sum, a contradiction. Hence $y^\star$ is a frontier point and dominates $y$. The same argument works whenever each nonempty upper slice has a maximizer of a strictly coordinate-increasing utility. Without a suitable attainment condition, the noncompact example $Y=[0,1)$ has no frontier point.

<a id="TCA6.20-T-0078"></a>

## TCA6.20-T-0078 · A real-valued scalar cannot exactly represent a Pareto order with incomparable points

Reviewed mathematical proof

**Assumptions**

Let $\mathcal Y\subseteq\mathbb R^d$, $d\ge2$, with the coordinatewise order, and suppose it contains two incomparable points.

**Statement**

No map $m:\mathcal Y\to\mathbb R$ satisfies $x\ge y\Longleftrightarrow m(x)\ge m(y)$ for every $x,y\in\mathcal Y$.

**Proof**

Choose incomparable $x,y$. The total order on the reals gives at least one of $m(x)\ge m(y)$ and $m(y)\ge m(x)$, with both true at equality. Order reflection in the proposed equivalence would force at least one original comparison, contradicting incomparability. A one-way order-preserving scalar is still possible under a separately specified value rule.

<a id="TCA6.20-T-0079"></a>

## TCA6.20-T-0079 · Positive linear weights can select only part of a Pareto frontier

Reviewed mathematical proof

**Assumptions**

Let $Y\subseteq\mathbb R^d$ be nonempty and compact with larger coordinates preferred. Use strictly positive weights $w_i>0$ in every coordinate.

**Statement**

Every global maximizer of $w^\top y$ on $Y$ is a Pareto frontier point. A nonconvex set can have frontier points that no positive linear weight selects.

**Proof**

The continuous score attains a maximum by compactness. A point strictly dominating any maximizer would weakly increase each coordinate and strictly increase at least one, giving a strictly larger positive-weight score, a contradiction. Consider $Y=\{(0,2),(1,0.9),(2,0)\}$. Its middle point is nondominated. To weakly beat both endpoints it would require $w_1+0.9w_2\ge2w_2$ and $w_1+0.9w_2\ge2w_1$. These imply $w_1\ge1.1w_2$ and $w_1\le0.9w_2$ simultaneously, impossible since $w_2>0$.

<a id="TCA6.20-T-0080"></a>

## TCA6.20-T-0080 · Cumulative fusion rank does not determine system capability

Reviewed mathematical proof

**Assumptions**

Current capability satisfies CM-03 account responsiveness: with task and resource contracts fixed, loss of active feasible policies that eliminates a performance not dominated by the remaining policies strictly reduces current capability. $A$ is the cumulative coordinate and $\lambda$ the fixed fusion parameter.

**Statement**

A function of $(A,\lambda)$ alone, including fusion rank $R_\lambda(A)$, cannot in general represent $\mathfrak C^{\rm cur}$, $\mathfrak C^{\rm comb}_h$, or $\mathfrak C^{\rm evo}$.

**Proof**

Take two states with the same cumulative TechCore set, $A$, $\lambda$, and lawful history. In $z_1$ the required interface is callable. In $z_2$ the unique necessary interface fails, removing a nondominated task performance attainable only from $z_1$. By account responsiveness their current capabilities differ, while every function of the common $(A,\lambda)$ agrees. In the same witness, fix the policy domain so that the interface is necessary and repair, substitution, or a bypass is unavailable. The real composition gates and sustained task operation can then be satisfied in $z_1$ but not in $z_2$, so finite-horizon and long-run capabilities can also differ. Changing the active account is compatible with preserving cumulative history. Distinct values of $\lambda$ specify distinct normalized additive coordinates of the fusion monoid, so comparing them requires a separate map.

<a id="TCA6.20-T-0082"></a>

## TCA6.20-T-0082 · Preserving cumulative history does not preserve current capability

Reviewed mathematical proof

**Assumptions**

Let $L$ be a state shock that leaves the cumulative ontological account intact while possibly reducing the active stock, callable interfaces, or available capacity. Current capability is the downward closure of performances under currently feasible actual policies.

**Statement**

It is possible to have $A(Lz)=A(z)$ and $\mathcal L^{\rm ont}(Lz)=\mathcal L^{\rm ont}(z)$ together with $\mathfrak C^{\rm cur}(Lz)\subsetneq\mathfrak C^{\rm cur}(z)$.

**Proof**

Take an already generated TechCore that remains in cumulative history. Its unique callable carrier implements one task with success probability one. Let $L$ destroy that carrier with no callable copy remaining while retaining the verified history and cumulative entries. The feasible current policy that depended on the carrier is removed, so its performance is lost. If the remaining choices have only zero success probability, they cannot dominate the formerly attainable probability-one performance, and the downward closure strictly shrinks. The cumulative TechCore membership and historical identity persist.

<a id="TCA6.20-T-0083"></a>

## TCA6.20-T-0083 · Expanding the disturbance set shrinks robust capability

Reviewed mathematical proof

**Assumptions**

Fix $z$, the common policy domain, resources, and observation rules, and use the same performance set $\mathfrak C(z,u)$ for each disturbance. Let $\mathcal U_1\subseteq\mathcal U_2$. Robust capability is the intersection over disturbances, possible capability is the downward closure of their union, and the directional margin is $m_a(z;\mathcal U)=\inf_{u\in\mathcal U}\sup_{y\in\mathfrak C(z,u)}a^\top y$.

**Statement**

$\mathfrak C_{\rm rob}(z;\mathcal U_2)\subseteq\mathfrak C_{\rm rob}(z;\mathcal U_1)$, $\mathfrak C_{\rm poss}(z;\mathcal U_1)\subseteq\mathfrak C_{\rm poss}(z;\mathcal U_2)$, and $m_a(z;\mathcal U_2)\le m_a(z;\mathcal U_1)$.

**Proof**

Membership in every set indexed by the larger disturbance domain implies membership in every set of the smaller domain. The smaller union is contained in the larger union, and downward closure preserves this inclusion. Holding the support value $\sup_{y\in\mathfrak C(z,u)}a^\top y$ at each disturbance fixed, expanding the infimum domain cannot increase the infimum. Under the convention that fixes one policy before evaluating its disturbance guarantee, each policy guarantee is also nonincreasing and the supremum over the same policy domain preserves that direction. Any joint change to policies, resources, or observation rules requires a separate comparison.

<a id="TCA6.20-T-0084"></a>

## TCA6.20-T-0084 · Stability of a directional margin under performance perturbation

Reviewed mathematical proof

**Assumptions**

Both models use the same feasible policy and disturbance domains, and $\|\widetilde P(\pi,u)-P(\pi,u)\|_\infty\le\varepsilon$ for every common pair $(\pi,u)$. Take $a\ge0$ with $\|a\|_1=1$.

**Statement**

For finite directional robust margins, $|\widetilde m_a-m_a|\le\varepsilon$. With extended-real suprema and infima, the order bounds $m_a-\varepsilon\le\widetilde m_a\le m_a+\varepsilon$ still hold.

**Proof**

Hölder's inequality gives $|a^\top(\widetilde P-P)|\le\|a\|_1\|\widetilde P-P\|_\infty\le\varepsilon$ at every pair. Write this as two uniform one-way bounds. For the CM-22 margin take the supremum over the common policy domain at each fixed disturbance and then the infimum over the common disturbances. Both operations preserve the inequalities and commute with adding the constant $\varepsilon$. The pointwise Hölder bound uses only $\|a\|_1=1$. Nonnegativity supplies the original preference interpretation and matches the directional-margin definition. Individual Pareto frontier members can change even under small perturbations.

<a id="TCA6.20-T-0085"></a>

## TCA6.20-T-0085 · A positive Lyapunov exponent is insufficient for capability improvement or strict technological upgrade

Reviewed mathematical proof

**Assumptions**

Use the fixed linear type-growth model and task proxy projection $B$, whose exponent is $\gamma_B(n_0)=\limsup_{k\to\infty}k^{-1}\log\|BT_{k-1}\cdots T_0n_0\|$. Fix the task, interfaces, resource viability domain, and any survival or cross-level comparison contract.

**Statement**

Positivity of $\gamma_B$ alone implies none of enlargement of the current frontier, viability of the trajectory, strict technological upgrade, FSD improvement in capability, or improvement of $H_0$.

**Proof**

In a one-dimensional copy-count proxy choose $T_k=2$, $B=1$, and $n_0>0$. Then $n_k=2^kn_0$ and $\gamma_B=\log2>0$. These are copies of one existing TechCore. A required interface limits actual task performance independently of the copy count, so the frontier does not expand and no strict upgrade occurs. An independent resource-stock coordinate can drop below a required threshold in finite time, disproving viability without changing the exponent. Let the local lifetimes under growth and under the comparison be deterministically 1 and 2, respectively. Their right tails at threshold 1 are 0 and 1, so the growth regime fails even weak FSD dominance. Without a suitable cross-level bridge the exponent does not define a root-level $H_0$ comparison. Even a valid bridge can leave the root-level law constant when copy counts change, so positive growth cannot force strict improvement.

<a id="TCA6.20-T-0086"></a>

## TCA6.20-T-0086 · Strict technological upgrade is an acyclic strict order

Reviewed mathematical proof

**Assumptions**

Fix the common capability universe, physical boundary $B$, and recovery relation. Each $\operatorname{Cap}_B(\kappa)$ is already closed under that recovery relation. A strict upgrade retains the original constitutive capabilities, material-process interfaces and verification semantics in a structure-preserving way, and adds a capability unrecoverable from the original under the same boundary. The retention relation is transitive.

**Statement**

The strict upgrade relation $\prec_B^U$ is irreflexive, transitive, and acyclic.

**Proof**

Structure-preserving retention gives containment of the old capability closure in the new one, and an unrecoverable addition makes it strict. If $\kappa_1\prec_B^U\kappa_2$ and $\kappa_2\prec_B^U\kappa_3$, the fixed boundary and transitive retention give $\kappa_3$'s retention of $\kappa_1$. The two strict inclusions imply $\operatorname{Cap}_B(\kappa_1)\subsetneq\operatorname{Cap}_B(\kappa_3)$. Choose a capability in the difference. Because the old set is already recovery-closed, the old TechCore cannot recover it within the boundary. Thus the composite satisfies all strict upgrade tests. Each edge gives strict inclusion, which also precludes self-edges and finite directed cycles. Retention transitivity is independently required for transitivity of the full predicate.

<a id="TCA6.20-T-0087"></a>

## TCA6.20-T-0087 · First-order stochastic dominance is equivalent to ordered expectations of all bounded nondecreasing utilities

Reviewed mathematical proof

**Assumptions**

Let $X,Y$ be real-valued random variables on a common outcome order. Write $X\succeq_{\rm FSD}Y$ when $\Pr(X>t)\ge\Pr(Y>t)$ for every real threshold $t$.

**Statement**

$X\succeq_{\rm FSD}Y$ if and only if $\mathbb E[u(X)]\ge\mathbb E[u(Y)]$ for every bounded nondecreasing Borel function $u$.

**Proof**

Dominance gives $F_X(t)\le F_Y(t)$ at every threshold. With a common uniform $U$, the generalized inverse CDFs satisfy $F_X^{-1}(U)\ge F_Y^{-1}(U)$ and have the respective original marginal laws. Applying the nondecreasing $u$ gives an almost-sure utility comparison in this coupling and hence the inequality of expectations. Conversely, choose $u_t(s)=\mathbf1_{\{s>t\}}$ at each $t$. These are bounded nondecreasing Borel functions and their expected values are precisely the upper-tail probabilities.

<a id="TCA6.20-T-0088"></a>

## TCA6.20-T-0088 · FSD dominance of sets is a partial order modulo downward closure

Reviewed mathematical proof

**Assumptions**

On a common domain of reachable distributions, write $\mathcal D_2\unrhd_{\rm FSD}\mathcal D_1$ when each law in $\mathcal D_1$ is first-order stochastically dominated by a law in $\mathcal D_2$. The FSD downward closure consists of all laws dominated by some member of the given set.

**Statement**

$\unrhd_{\rm FSD}$ is reflexive and transitive, and it becomes a partial order on the quotient by equality of FSD downward closures.

**Proof**

Reflexivity chooses each law itself. If $\mathcal D_3\unrhd_{\rm FSD}\mathcal D_2\unrhd_{\rm FSD}\mathcal D_1$, choose for each $D_1$ a dominating $D_2$ and then a dominating $D_3$. Upper-tail inequalities compose at every threshold, so these witnesses give the desired coverage. Equivalently the dominated set's downward closure is included in the dominating set's closure. Distinct raw sets can share a downward closure, such as $\{\delta_1\}$ and $\{\delta_0,\delta_1\}$. On the quotient, mutual inclusion identifies one closure, proving antisymmetry.

<a id="TCA6.20-T-0089"></a>

## TCA6.20-T-0089 · Mean lifetime alone cannot represent first-order stochastic dominance

Reviewed mathematical proof

**Assumptions**

Consider laws of nonnegative lifetimes $T$ with finite expectation. Write $S_T(t)=\mathbb P(T>t)$, with FSD defined by pointwise comparison of survival at every threshold.

**Statement**

No scalar depending only on $\mathbb E T$ can represent the FSD order of these lifetime laws exactly.

**Proof**

Let $X$ take values $0$ and $2$ with probability $1/2$ each and let $Y\equiv1$. Both expectations are one. For $0<t<1$, $S_X(t)=1/2<S_Y(t)=1$. For $1<t<2$, $S_X(t)=1/2>S_Y(t)=0$. The laws are FSD-incomparable. A scalar that depends only on expectation takes the same value on both and would treat them as tied, so it cannot represent the order exactly.

<a id="TCA6.20-T-0090"></a>

## TCA6.20-T-0090 · Opposite monotone utility comparisons for FSD-incomparable laws

Reviewed mathematical proof

**Assumptions**

Let $X,Y$ have lifetime laws incomparable under first-order stochastic dominance (FSD). Write $S_X(t)=\mathbb P(X>t)$ and $S_Y(t)=\mathbb P(Y>t)$.

**Statement**

There exist two bounded nondecreasing utilities $u_1,u_2$ with $\mathbb E u_1(X)>\mathbb E u_1(Y)$ and $\mathbb E u_2(X)<\mathbb E u_2(Y)$.

**Proof**

Incomparability means neither pointwise weak inequality holds universally. Choose thresholds $t_1,t_2$ with $S_X(t_1)>S_Y(t_1)$ and $S_X(t_2)<S_Y(t_2)$. For each $i$, the function $u_i(x)=\mathbf1\{x>t_i\}$ is bounded and nondecreasing. Its expected value is the corresponding survival probability and therefore supplies the required strict inequality.

<a id="TCA6.20-T-0107"></a>

## TCA6.20-T-0107 · A single real scalar cannot faithfully represent incomparable multidimensional responses

Whole-theorem Lean verification

**Assumptions**

Responses y have at least two noncompensable coordinates compared by the Pareto order, with two distinct incomparable responses such as (2,1) and (1,2). Strict Pareto dominance requires coordinatewise weak dominance and a strict improvement in at least one coordinate.

**Statement**

No real scalar s injective on distinct responses can satisfy y(C)≺_P y(D) if and only if s(C)<s(D) for every pair of configurations.

**Proof**

Take the two incomparable responses. Injectivity makes their scalars different, so one is strictly smaller in the real total order. Order reflection in the proposed equivalence gives a strict Pareto comparison, contradicting incomparability. Supplementary task weights can define a task-specific score for a stated valuation, but that score cannot recover every strict comparison and incomparability.

<a id="TCA6.20-T-0126"></a>

## TCA6.20-T-0126 · CP-19: Selection direction and strict upgrading can vary independently

Reviewed mathematical proof

**Assumptions**

Fix the common denominator and proportional dynamics for two active token types. Define the selection coefficient as their relative net replication rate. Evaluate strict upgrading by frozen tests for retention of old abilities and addition of a new causal ability that cannot be recovered in reverse.

**Statement**

Positive or negative selection and the presence or absence of strict upgrading can be combined independently into four cases.

**Proof**

Take $n_i(t)=n_i(0)e^{r_i t}$ with positive initial counts and set $p=n_1/(n_1+n_2)$. Differentiation gives $\dot p=(r_1-r_2)p(1-p)$, so the selection coefficient sets the sign in the interior. Separately give type two tested abilities $\{a\}$. In the upgrade case give type one $\{a,b\}$, with no way to realize $b$ from $a$ under the frozen reverse ability rules. In the comparison case type one has only $\{a\}$, with no added ability. In either case set $r_1-r_2$ to $1$ or $-1$ independently. This gives the four models. With asynchronous entry or selective outflow, the frequency equation has additional flow terms, whose sign must also be accounted for.

<a id="TCA6.20-T-0129"></a>

## TCA6.20-T-0129 · CP-24: Information states for experimentation and control, and net information value

Reviewed mathematical proof

**Assumptions**

Fix a partially observed controlled Markov model with transition, observation, and reward kernels given the physical state, latent parameter, and action. The Fisher comparison uses a correctly specified regular likelihood and a conditionally independent added experiment. Evaluate net experimental value against a common baseline that includes actual delay, risk, and opportunity costs.

**Statement**

A fully observed physical state and a parameter posterior can form a sufficient state. With hidden physical state a joint posterior can be used. The parameter posterior can be redundant when the parameter affects none of the relevant future kernels. A positive semidefinite Fisher information increment does not guarantee positive net value.

**Proof**

Let $H_t$ be the full observed history and $\pi_t$ the conditional law of the current hidden state and parameter given $H_t$. For a fixed action, integrate the common transition and observation kernels against $\pi_t$ to obtain the next-observation law and apply Bayes’ rule to obtain $\pi_{t+1}$. Prediction and current payoffs are consequently functions of the belief state. A fully observed physical component has a point mass in its posterior and can be stored directly alongside the parameter posterior. If the parameter affects none of the transitions, observations, or rewards, integrating it out leaves all these kernels unchanged. For example, let the observed two-state system use the same transition rate and payoffs under every parameter. A new independent experiment with score $s$ adds positive semidefinite information $E[ss^\top]$. In a regular model the old and new scores have zero cross expectation, so information adds. Positive gross information may have zero decision value. If there is just one future action with a parameter-independent payoff, an informative Bernoulli measurement adds information while its positive cost makes the net increment negative.

<a id="TCA6.20-T-0149"></a>

## TCA6.20-T-0149 · Gibbs variational identity

Reviewed mathematical proof

**Assumptions**

Let \(\Omega_x\) be finite and nonempty and \(\beta>0\). The energy \(H(\omega)=c(\omega)-\mu K(\omega)-\beta^{-1}\sum_j\theta_jN_j(\omega)\) is finite and real, with \(y=e^{\beta\mu}\). Set \(Z_x=\sum_\omega e^{-\beta H(\omega)}\) and \(S(P)=-\sum_\omega P(\omega)\log P(\omega)\), using \(0\log 0=0\).

**Statement**

Over all probability distributions on \(\Omega_x\), \(\min_P(\mathbb E_PH-\beta^{-1}S(P))=-\beta^{-1}\log Z_x\). The unique minimizer is \(P_*(\omega)=e^{-\beta H(\omega)}/Z_x\).

**Proof**

Every \(P_*(\omega)\) is positive. On states with \(P(\omega)>0\), apply \(-\log u\ge1-u\) to \(u=P_*(\omega)/P(\omega)\) to obtain \(D(P\Vert P_*)\ge1-\sum_{\omega:P(\omega)>0}P_*(\omega)\ge0\). Equality requires full support and all ratios equal to one, so \(P=P_*\). Substitute \(\log P_*=-\beta H-\log Z_x\) to obtain \(\mathbb E_PH-\beta^{-1}S(P)=-\beta^{-1}\log Z_x+\beta^{-1}D(P\Vert P_*)\). Positivity of \(\beta\) gives the value and uniqueness of the minimizer. The identity quantifies the energy–entropy trade-off under the stated weights.

<a id="TCA6.20-T-0150"></a>

## TCA6.20-T-0150 · Partition-function derivative identities for order and cost

Reviewed mathematical proof

**Assumptions**

On a finite nonempty state space with finite statistics \(K,c,N_j\), take \(y>0\), \(\vartheta=\log y\), and \(Z_x=\sum_\omega e^{\vartheta K(\omega)-\beta c(\omega)+\sum_j\theta_j N_j(\omega)}\). Expectations use the normalized Gibbs weights.

**Statement**

\(\partial_\vartheta\log Z_x=\mathbb E K\) and \(\partial_\vartheta^2\log Z_x=\operatorname{Var}(K)\ge0\). With \(y,\boldsymbol\theta\) fixed, \(-\partial_\beta\log Z_x=\mathbb E c\). The Hessian in linearly coupled parameters is the covariance matrix of their statistics, hence positive semidefinite.

**Proof**

Differentiate the finite sum term by term. If \(u\) couples linearly to statistic \(A\), then \(Z^{-1}\partial_uZ=\mathbb E A\). Differentiate in a second parameter that couples linearly to statistic \(B\). The quotient rule gives \(\mathbb E(AB)-(\mathbb EA)(\mathbb EB)\). The quadratic form in any direction is the variance of the corresponding linear combination. Taking \(A=K\) gives the first two identities, and taking \(A=-c\) with \(\vartheta,\boldsymbol\theta\) fixed gives the cost identity. At fixed \(\mu\) with \(\vartheta=\beta\mu\), the chain rule instead gives \(-\partial_\beta\log Z_x=\mathbb E(c-\mu K)\).

<a id="TCA6.20-T-0173"></a>

## TCA6.20-T-0173 · Strict upgrade is acyclic and increases finite capability rank

Reviewed mathematical proof

**Assumptions**

Freeze boundary $B$, the capability universe, and admissible recoverability. On the TechCore identity quotient, $\preceq_B$ is a structure-preserving preorder, and $\operatorname{Cap}_B(\kappa)$ is closed under capabilities admissibly recoverable from $\kappa$. By E12, $\kappa\prec_B^U\kappa'$ means that $\kappa\preceq_B\kappa'$ and $\kappa'$ has a capability missing from and unrecoverable by $\kappa$. Assume each strict upgrade gives strict capability-set inclusion.

**Statement**

$\prec_B^U$ is irreflexive, transitive and acyclic. For finite capability sets, $\operatorname{rank}_B(\kappa)=|\operatorname{Cap}_B(\kappa)|$ increases by at least one along each strict upgrade edge.

**Proof**

Strict inclusion makes the relation irreflexive. For $a\prec_B^U b\prec_B^U c$, compose the structure-preserving preorder to get $a\preceq_B c$. The chain of strict capability inclusions gives a capability $d$ in $\operatorname{Cap}_B(c)\setminus\operatorname{Cap}_B(a)$. If it were admissibly recoverable by $a$, closure would place it in $\operatorname{Cap}_B(a)$, a contradiction. E12 now gives $a\prec_B^U c$. A directed cycle of strict inclusions would make a set properly contain itself. Strict inclusion of finite sets increases cardinality by at least one. Transitivity pertains to the full defined relation, while a registry containing only selected observed edges can omit a transitive edge.

<a id="TCA6.20-T-0174"></a>

## TCA6.20-T-0174 · Strict upgrade and positive token selection are independent in both directions

Reviewed mathematical proof

**Assumptions**

Use the frozen capability quotient and recoverability test of E12 for $\kappa_j\prec_B^U\kappa_i$. The token selection coefficient is $s_{ij}=r_i-r_j$. No additional relationship between capabilities and replication payoffs is imposed.

**Statement**

$s_{ij}>0$ does not imply $\kappa_j\prec_B^U\kappa_i$, and $\kappa_j\prec_B^U\kappa_i$ does not imply $s_{ij}>0$.

**Proof**

For the first counterexample let both types have the same closed capability set, say $\{a\}$, and take $r_i=2,r_j=1$. The selection coefficient is positive, but no new unrecoverable capability exists. For the second, let the closed capability sets of $j$ and $i$ be $\{a\}$ and $\{a,b\}$. Have $i$ preserve $j$'s interfaces and verification semantics through a structure-preserving embedding, with $b$ unrecoverable by $j$. Then E12 gives the upgrade. Take $r_i=1,r_j=2$ to give a negative selection coefficient. Both payoff assignments satisfy their respective capability contracts, refuting both implications from the definitions.

<a id="TCA6.20-T-0212"></a>

## TCA6.20-T-0212 · Expected utility on a full finite lottery space

Reviewed mathematical proof

**Assumptions**

The outcome set is finite and the domain is the full simplex of lotteries. Preferences are nontrivial, complete, transitive, mixture-continuous and independent. Independence holds for mixtures with a common third lottery and any strictly positive weight on the compared lotteries.

**Statement**

An outcome utility u represents lottery preference exactly by ∑ᵢpᵢu(i), and u is unique up to a positive affine transformation.

**Proof**

Take the best and worst pure outcomes b and w. Independence lets one replace an outcome in a mixture by a weakly better one while preserving the comparison, so every lottery lies between w and b. Nontriviality then gives b≻w. The standard lottery L(p)=pb+(1−p)w is strictly increasing in p. For p>q, L(p) mixes b with L(q) with positive weight on b, and b≻L(q) follows by independence. For each pure outcome i, the sets of standard lottery parameters weakly above and weakly below i are closed, cover [0,1] and are both nonempty. They intersect, and strict monotonicity gives a unique cᵢ. Set u(i)=cᵢ. By independence replace each atom in a lottery with mass vector p by the equivalent L(cᵢ). Their mixture collapses to L(∑ᵢpᵢu(i)), so expected utility represents preference. Any other expected utility representation normalized to 1 on b and 0 on w must assign the same value to i as to L(cᵢ), and therefore equals u. The proof takes the preference relation as given. Identifying it from behavior requires a separate link.

<a id="TCA6.20-T-0218"></a>

## TCA6.20-T-0218 · Edge-cost thresholds under admissible institutional partitions

Reviewed mathematical proof

**Assumptions**

Fix a finite interface graph and a nonempty family of partitions admissible under $\Gamma$. Let $x_e(P)=1$ denote internalization of edge $e$. With no further coupling, compare $C(P)=\sum_e[x_e(P)c_e^{org}+(1-x_e(P))c_e^{mkt}]$ using nonoverlapping cost accounts. The single-edge comparative static allows other coupling costs, but varies only the outsourcing cost $z$ of that edge, with other costs and the admissible partitions fixed.

**Statement**

An admissible partition realizing every edgewise minimum is globally optimal. Edgewise additivity alone does not guarantee those minima can be realized together. An increase in one edge's outsourcing cost can only exclude outsourcing of that edge above its threshold. At equality both choices may be optimal.

**Proof**

The minimum of each separate cost is a lower bound on the cost of that edge under any partition. Their sum bounds total cost from below. A partition realizing all these minima attains that bound. On three vertices $a,b,c$, let $ab,bc$ strictly favor internalization and let $ac$ strictly favor outsourcing. Internalizing the first two places all three vertices in one class, contrary to the third choice.

For the designated edge, minimize separately over partitions internalizing and outsourcing it. The first minimum is a constant $A$. The second is $B+z$ since every outsourcing partition receives the same change. When both families are nonempty, $B+z<A$ selects only outsourcing, $B+z>A$ selects only internalization, and equality permits both. If a family is empty only the other is feasible. This comparison imposes no common direction on other edge choices. Implementing a partition requires the corresponding institutional authorization.

<a id="TCA6.20-T-0219"></a>

## TCA6.20-T-0219 · The cooperation-path incentive threshold under public detection without false alarms

Reviewed mathematical proof

**Assumptions**

Fix an infinite two-party repeated contract and $0\le\delta<1$. Let $R$ be the cooperative stage payoff, $T>R$ the stage payoff upon deviation and $P<R$ the punishment-stage payoff. A departure is publicly detected with fixed probability $q\in[0,1]$, with no false alarm on cooperation. The prescribed continuation stays cooperative if undetected and enters a sequentially rational permanent punishment upon detection. The one-shot deviation principle applies.

**Statement**

No single departure on the cooperative path pays if and only if $\delta\ge (T-R)/[T-(1-q)R-qP]$, with positive denominator.

**Proof**

The cooperative value is $V_C=R/(1-\delta)$. A deviation yields $T$ now, followed by value $V_C$ if undetected and by $P/(1-\delta)$ if detected. Thus $V_D=T+\delta[(1-q)V_C+qP/(1-\delta)]$. Multiply $V_C\ge V_D$ by $1-\delta$ and rearrange to obtain $\delta[(T-R)+q(R-P)]\ge T-R$. The bracket is positive, giving the equivalence. At $q=0$ the threshold is one, infeasible for $\delta<1$. At $q=1$ it is the perfect detection threshold. For $T=5,R=3,P=1,\delta=0.6$, the thresholds at $q=1$ and $q=1/2$ are respectively $1/2$ and $2/3$, so the latter fails the incentive constraint. A public perfect equilibrium additionally requires incentive compatibility in the punishment continuation.

<a id="TCA6.20-T-0220"></a>

## TCA6.20-T-0220 · Contractible signal refinement and indistinguishable effort laws

Reviewed mathematical proof

**Assumptions**

Fix utility over wages, action costs, participation, wage bounds, budget and enforceable commitments in the same action and type contract. The old contractible signal is $Y=h(Y')$. Using the new signal $Y'$ entails no additional cost relative to $Y$ and the contract may ignore its extra information. A restricted contract pays only as a function of its specified contractible signal.

**Statement**

Old feasible contracts embed in the contracts available with the new signal, so the principal's attainable optimum weakly increases. If high and low effort induce the same old signal law and high effort is strictly more costly, the old signal alone cannot induce the high effort.

**Proof**

For an old wage $w(Y)$ use $w(h(Y'))$ after refinement. It gives the same wage for each action, type and actual event, preserving budget, participation, incentives and the principal's value. The supremum can only increase. If the laws of $Y$ under $a_H,a_L$ agree and wage utility is integrable, then $\mathbb E[u_A(w(Y))\mid a_H]=\mathbb E[u_A(w(Y))\mid a_L]$. Subtracting the strictly higher cost $c_A(a_H)$ makes high effort strictly worse. If the refined signal distinguishes them noiselessly, and the limits on wages, budget and participation permit a choice with $u_A(w_H)-u_A(w_L)>c_A(a_H)-c_A(a_L)$, high effort is strictly better in this two-action comparison. This suffices when these are the only actions or the remaining incentive constraints also hold.

<a id="TCA6.20-T-0227"></a>

## TCA6.20-T-0227 · Existence of finite one-to-one stable matching on institutionally admissible edges

Reviewed mathematical proof

**Assumptions**

Take finite sides $A,B$ and a fixed admissible edge set $E^\Gamma\subseteq A\times B$. Each participant has strict preferences over acceptable partners and being unmatched, with unlawful or unacceptable edges excluded. Preferences depend only on one's own matching outcome and capacity is one-to-one.

**Statement**

Finite deferred acceptance produces an individually rational and unblocked $\Gamma$-admissible stable matching.

**Proof**

An unmatched proposer on side $A$ approaches its highest-ranked acceptable partner not previously approached. Each receiver on side $B$ keeps its favorite acceptable proposal so far and rejects the others. A new preferable proposal can replace a held one. Each edge receives at most one proposal, so the process terminates. Only acceptable edges are held, giving individual rationality. If $(a,b)$ blocked, $a$ would prefer $b$ to its final partner or being unmatched. It must therefore have proposed to $b$ earlier and been rejected at some stage. At that stage $b$ held a proposal it preferred to $a$, and its held partner can only improve, contradicting the alleged block. Arbitrary many-to-one bundle preferences, couples and intertemporal constraints fall outside this existence proof.

<a id="TCA6.20-T-0228"></a>

## TCA6.20-T-0228 · Positive-affine invariance and an ordinal-scale counterexample for the Nash product

Reviewed mathematical proof

**Assumptions**

Fix a compact convex feasible utility set $F$ for two parties and a disagreement point $d=(d_1,d_2)\in F$. Restrict to $u_i\ge d_i$ and assume a feasible point strictly improves both gains. Use the stipulated Nash product criterion.

**Statement**

The Nash product has a unique maximizing utility vector. Positive affine transformations of each utility with the corresponding transformation of disagreement preserve the underlying result. An order-preserving nonaffine transformation need not preserve it.

**Proof**

The feasible individually rational set is compact, so the continuous product attains its maximum. A strict joint gain makes the maximum positive. On positive gains $\log(u_1-d_1)+\log(u_2-d_2)$ is strictly concave, giving a unique utility vector on the convex set. Under $v_i=a_i u_i+b_i$ with $a_i>0$ and $d_i'=a_i d_i+b_i$, the product is multiplied by the same positive constant $a_1a_2$, preserving maximizing outcomes. For a counterexample take $F=\{u_1+u_2\le1,\ u_i\ge0\}$ and $d=0$. The positive maximum lies on the frontier $u_1+u_2=1$. Maximizing $u_1(1-u_1)$ gives $u_1=1/2$. Re-expressing the first coordinate as $u_1^2$, strictly increasing on $[0,1]$, gives product $u_1^2(1-u_1)$ with maximum at $u_1=2/3$. For a convex feasible set also in the transformed coordinates, use the full downward-closed triangle and the concave relabeling $u_1\mapsto\sqrt{u_1}$. The transformed feasible region is the hypograph $v_2\le1-v_1^2$ in the nonnegative quadrant, and product maximization gives $u_1=1/3$. Thus ordinal preferences alone do not select the Nash outcome.

<a id="TCA6.20-T-0229"></a>

## TCA6.20-T-0229 · Public sources of correlation, obedience in correlated equilibrium, and nonidentification from marginals

Reviewed mathematical proof

**Assumptions**

Fix a finite carrier game with fixed payoff functions \(u_i\). A joint random source produces a recommendation profile \(a\sim\pi\). Each player acts on the recommendation \(a_i\) received. The source may be exogenous randomization, an information interface, or a mediator implemented through institution \(\Gamma\). Deviations may use the information actually available to the player. The formula below applies when deviations are conditioned on the player's own recommendation.

**Statement**

\(\pi\) is a correlated equilibrium exactly when \(\sum_a\pi(a)[u_i(a)-u_i(d_i(a_i),a_{-i})]\ge0\) for every player \(i\) and deviation map \(d_i\). Fixed individual action marginals and payoff functions can still give different joint pairings and outcomes. Those marginals and individual utility scalars without joint provenance do not recover joint outcomes in general.

**Proof**

Condition on a recommendation \(a_i\) of positive probability. With the other players obeying, incentive compatibility says that conditional mean payoff from obedience is at least that from every alternative action. Weight each recommendation by its probability and sum to obtain the inequality for every deviation map. Conversely, a profitable alternative on one positive-probability recommendation gives a map that changes the action only there and violates the inequality. Randomized deviations are conditional mixtures of deterministic ones, so checking deterministic maps suffices. If the whole common signal is public and allows finer deviations, condition on the information actually observed and check that larger class.

In a two-player game with actions \(L,R\), pay each player 1 for coordination and 0 otherwise. A mediator recommends \(LL\) or \(RR\) with equal probabilities. Both marginals are uniform, obedience is optimal for each recommendation, and total payoff is always 2. Independent uniform actions have the same marginals and payoffs but coordinate with probability one-half, giving expected total payoff 1. Equal marginal inputs cannot distinguish them. Retain joint actions and outcomes or source evidence sufficient to recover their joint law. When the full joint actions and outcomes are already retained, the signal coordinate can be redundant for that readout. Obedience constrains gains from deviation.

<a id="TCA6.20-T-0237"></a>

## TCA6.20-T-0237 · Integer marginal threshold for fixed-sample search

Reviewed mathematical proof

**Assumptions**

Fix a finite baseline \(m_0\). Let \(X_j\) be independent, identically distributed candidate net values with \(E[X_1^+]<\infty\). Each draw costs \(c>0\), and the searcher chooses a deterministic integer sample count \(n\ge0\). Put \(M_n=\max(m_0,X_1,\ldots,X_n)\), \(V(n)=E M_n\), and \(b_n=E[(X-M_n)_+]\) for an independent draw \(X\) of the same law. Record price, search, attention, access, and discovery failure under their own contracts.

**Statement**

The smallest optimal sample count is \(n_*=\min\{n\ge0:b_n\le c\}\), maximizing \(V(n)-cn\). An interior optimum satisfies \(b_{n-1}\ge c\ge b_n\), with potential ties when a discrete gain is zero. Raising \(c\) weakly lowers the smallest optimum.

**Proof**

Pathwise, \(M_{n+1}-M_n=(X_{n+1}-M_n)_+\), so \(V(n+1)-V(n)=b_n\). Coupling different sample sizes on one sequence shows \(b_n\) is nonincreasing. Almost surely \(M_n\) tends to the larger of \(m_0\) and the distribution's essential supremum, since any level below that supremum has positive probability of being exceeded in an independent draw. Thus \((X-M_n)_+\to0\), dominated by the integrable \((X-m_0)_+\), and \(b_n\to0\). The objective's discrete increment is \(b_n-c\), so the first nonpositive increment occurs at the smallest optimum. Raising \(c\) can only move this crossing earlier. The difference criterion also applies to other decreasing-marginal models, while dependence, adaptive stopping, and endogenous offers can change the increments.

An attention capacity such as \(I(S;A)\le\kappa\) is a separate information constraint. The same nonpurchase can arise from low preference, insufficient budget, failed discovery, denied access, or failed performance, so the nonpurchase record alone does not identify preference.

<a id="TCA6.20-T-0238"></a>

## TCA6.20-T-0238 · Incentive constraints for two-signal separation and the boundary on production effects

Reviewed mathematical proof

**Assumptions**

Fix two types \(\theta_H,\theta_L\), the signals \(\{0,e^*\}\), zero costs \(c_H(0)=c_L(0)=0\), and wages \(w_H,w_L\) consistent with the proposed separating path and beliefs. The usual single-crossing condition supports a lower cost of \(e^*\) for the high type.

**Statement**

The high type choosing \(e^*\) and the low type choosing \(0\) satisfy both incentive constraints on these two actions exactly when \(c_H(e^*)\le w_H-w_L\le c_L(e^*)\). Two strict inequalities give strict separation incentives. Wage association does not identify the signal's causal effect on actual output.

**Proof**

The high type compares \(w_H-c_H(e^*)\) with \(w_L\). The low type compares \(w_L\) with \(w_H-c_L(e^*)\) from imitation. Rearranging gives the bounds. If both types have equal costs, the bounds force both to be indifferent, so no strict incentives are possible. With a third signal, the two comparisons cannot exclude deviations to it. For instance let \(w_L=1,w_H=3,c_H(e^*)=1,c_L(e^*)=3\). If a third signal pays 3 and costs zero to both types, both would deviate. In a larger signaling game, check all off-path signals, beliefs, wage assignments, and participation. Signaling starts with a message from the informed side, whereas screening starts with a menu from the uninformed side. If the signal changes skill, identifying the \(do(e)\to Y\) effect requires a separate causal condition.

<a id="TCA6.20-T-0239"></a>

## TCA6.20-T-0239 · Monotonicity of minimax regret under identified-set refinement with fixed loss and actions

Reviewed mathematical proof

**Assumptions**

Fix a nonempty feasible action set \(\mathcal A_{I^\Gamma}\), a common-scale loss \(L(a,\theta)\) under a fixed version, and a nonempty closed identified set \(\Theta\). The statewise benchmark \(\inf_{b\in\mathcal A_{I^\Gamma}}L(b,\theta)\) is finite. Change only the identified set, to \(\varnothing\ne\Theta'\subseteq\Theta\).

**Statement**

Define \(r(a,\theta)=L(a,\theta)-\inf_b L(b,\theta)\) and \(R^*(\Theta)=\inf_a\sup_{\theta\in\Theta}r(a,\theta)\). Then \(R^*(\Theta')\le R^*(\Theta)\). The objective attains a minimum on a finite action set, or on a nonempty compact action space with lower semicontinuity of every \(L(\cdot,\theta)\). In general retain the infimum.

**Proof**

For each unchanged action \(a\), the supremum over the smaller set cannot exceed the one over the larger set. The statewise best-action benchmark continues to use the same action set. Taking the infimum over \(a\) preserves the inequality. A finite action set permits direct minimization. On a compact set each regret function is lower semicontinuous in \(a\), and their supremum is lower semicontinuous, so the minimum is attained. If a finite infimum is not attained, its definition gives arbitrarily close approximate minimizers. For two states and two actions, with loss zero for a correct guess and one otherwise, worst regret is initially one and can fall to zero on identifying a single state. The conclusion compares realized nested identified sets. Changing actions, scale, or normative loss changes the comparison, and this argument does not establish a general ex ante value-of-information result.

<a id="TCA6.20-T-0240"></a>

## TCA6.20-T-0240 · Existence, uniqueness, and stability of two-sided platform participation

Reviewed mathematical proof

**Assumptions**

Fix prices \((p_A,p_B)\) and the opportunity and institutional contract \(I^\Gamma\). Define \(D(n_A,n_B)=(D_A(p_A,n_B,I^\Gamma),D_B(p_B,n_A,I^\Gamma))\) on a finite-dimensional nonempty compact convex participation domain \(X\). Assume \(D:X\to X\) is continuous. The global uniqueness branch additionally assumes a uniform contraction factor \(q<1\) in one complete metric on \(X\). The local branch assumes a \(C^1\) representation near the fixed point.

**Statement**

At least one participation fixed point exists. Global contraction makes it unique and gives convergence of plain iteration from every initial state. At a \(C^1\) fixed point whose Jacobian has spectral radius less than one, the point is locally unique and locally stable under iteration. Positive cross-side response does not imply global contraction.

**Proof**

Brouwer gives existence for the continuous self-map of a nonempty compact convex domain. Under global contraction, successive distances in \(n_{k+1}=D(n_k)\) are bounded by the initial successive distance times \(q^k\). A geometric tail bound gives a Cauchy sequence, and completeness and continuity give a fixed point. Two distinct fixed points would have a positive distance bounded by \(q\) times itself, so it is unique. Locally, if \(J=D'(n^*)\) has spectral radius less than one, choose \(q_0\in(\rho(J),1)\). The equivalent norm \(\|v\|_*=\sum_{k\ge0}q_0^{-k}\|J^k v\|\) gives \(\|J\|_*\le q_0\). By continuity of the derivative, a sufficiently small neighborhood still has Lipschitz constant less than one and a small ball centered at the fixed point, intersected with \(X\), maps into itself. This yields local uniqueness and stability.

On \(X=[0,1]^2\), \(D(n_A,n_B)=(n_B,n_A)\) has positive cross-side responses and fixes the entire diagonal. Iteration from an off-diagonal state alternates. Total price alone can also lose relevant information. For instance let \(D_A=\mathbf1_{p_A\le0.4+0.1n_B}\) and \(D_B=\mathbf1_{p_B\le0.8+0.1n_A}\). With total price one, \((0.3,0.7)\) gives \((1,1)\), while \((0.6,0.4)\) gives \((0,1)\). This threshold comparison does not use the continuity-based existence result. Participants remain carriers, and their access or matching opportunities are measured separately.

<a id="TCA6.20-T-0241"></a>

## TCA6.20-T-0241 · A common random utility vector implies menu regularity

Reviewed mathematical proof

**Assumptions**

Fix a finite set of options. On every menu \(A\), choose a maximizer of the same latent random utility vector \(v(\theta)\), resolving ties by one fixed total ordering. The menu is observed and the shock distribution is menu independent.

**Statement**

If \(i\in B\subseteq A\), then \(P(i\mid A)\le P(i\mid B)\). Violating regularity rejects the stated representation. Passing regularity alone does not ensure a common random utility representation.

**Proof**

For any utility realization in which \(i\) wins on the larger menu, it already outranks every rival on the smaller one, including ties resolved by the fixed ordering. Thus it also wins on the smaller menu. Taking probabilities proves the inequality. Consequently \(P(a\mid\{a,b\})=0.4\) and \(P(a\mid\{a,b,c\})=0.6\) give a direct falsification pattern.

For a regular choice rule without that representation, use four options \(a,b,c,d\). Choose uniformly on menus omitting \(a\). On menus of sizes two, three, and four containing \(a\), give \(a\) probabilities \(0.5,0.4,0.1\), sharing the remaining mass uniformly among other options. Singletons choose their only option. Each other option then has probabilities \(0.5,0.3,0.3\) as those menus grow, all bounded by the corresponding uniform probabilities after removing \(a\). Thus regularity holds throughout. Under a common ordering, let \(E_1,E_2\) be the events of choosing \(a\) on \(\{a,b,c\}\) and \(\{a,b,d\}\). Their intersection is the event of choosing \(a\) on all four, and their union is contained in the event of choosing \(a\) on \(\{a,b\}\). Inclusion–exclusion would require \(0.4+0.4-0.1\le0.5\), a contradiction. Menu-dependent shocks change the contract. Choice probabilities still require an actual opportunity count and occurrence gate to give event volumes.

<a id="TCA6.20-T-0243"></a>

## TCA6.20-T-0243 · Implementation channels and positive-definite cost select a minimum-cost horizontal lift

Reviewed mathematical proof

**Assumptions**

Fix a smooth local bundle projection $\pi:E_{\rm geom}\to B$, an implementation-response map $Y_x:\mathbb R^k\to T_xE_{\rm geom}$, and a symmetric positive-definite channel cost $C_x$. The map $\mathsf B_x=D\pi_xY_x$ is onto the base tangent space. Real control vectors are subject only to the stated linear equality. A smooth local connection requires smooth data and maintained rank throughout the region.

**Statement**

For a prescribed base velocity $u$, the unique minimizer of $\tfrac12c^\top C_xc$ under $\mathsf B_xc=u$ is
$$
c_*=C_x^{-1}\mathsf B_x^\top(\mathsf B_xC_x^{-1}\mathsf B_x^\top)^{-1}u .
$$
The image of the lift $\operatorname{hor}_x(u)=Y_xc_*$ and the vertical space $\ker D\pi_x$ give a direct sum decomposition of $T_xE_{\rm geom}$.

**Proof**

Put $M=\mathsf B_x C_x^{-1}\mathsf B_x^\top$. Since $\mathsf B_x^\top$ is injective and $C_x^{-1}$ positive definite, $M$ is positive definite and invertible. For $\lambda=M^{-1}u$ and $c_*=C_x^{-1}\mathsf B_x^\top\lambda$, we have $\mathsf B_xc_*=u$ and $C_xc_*=\mathsf B_x^\top\lambda$. Any other feasible $c=c_*+v$ has $\mathsf B_xv=0$, so the cost difference is $v^\top\mathsf B_x^\top\lambda+\tfrac12v^\top C_xv=\tfrac12v^\top C_xv>0$ for $v\ne0$. This proves uniqueness. Since $D\pi_x\operatorname{hor}_x=I$, each tangent vector $w$ decomposes into $\operatorname{hor}_x(D\pi_xw)$ and the vertical remainder $w-\operatorname{hor}_x(D\pi_xw)$. The two spaces intersect trivially. Smooth inversion and multiplication give smooth dependence.

<a id="TCA6.20-T-0274"></a>

## TCA6.20-T-0274 · A differential certificate for strong antimonotonicity on a fixed price slice

Reviewed mathematical proof

**Assumptions**

Fix a convex set $C$ in an affine normalized price space and let $T$ be the direction space of its affine hull. Let the excess-demand selection $Z$ be $C^1$ on a relative neighborhood of $C$. Assume $\kappa>0$ and $d^\top\operatorname{sym}DZ(p)d\le-\kappa\|d\|^2$ for every $p\in C$ and $d\in T$.

**Statement**

On $C$, $\langle Z(q)-Z(p),q-p\rangle\le-\kappa\|q-p\|^2$. The variational inequality $\langle Z(p^*),q-p^*\rangle\le0$ for all $q\in C$ has at most one solution. The differential bound follows in the reverse direction at relative interior points.

**Proof**

Put $d=q-p$. Integrating along $p+td$ yields
$\langle Z(q)-Z(p),d\rangle=\int_0^1 d^\top\operatorname{sym}DZ(p+td)d\,dt$. The skew-symmetric part vanishes in the quadratic form and the entire chord lies in $C$. Use the uniform negative bound. If both $p,q$ solve the variational inequality, testing against one another gives $\langle Z(p),d\rangle\le0$ and $\langle Z(q),d\rangle\ge0$. Thus the difference is nonnegative, which contradicts the strict negative bound when $p\ne q$. Conversely at a relative interior point take $q=p+hd$, divide by $h^2$ and let $h\downarrow0$ to recover the differential bound.

Pointwise negative definiteness need not give a uniform constant. For $Z(p)=-p^2$ on $(0,1)$ the derivative is negative and approaches zero. With a fixed tangent space, compact $C$ and continuous derivative, maximizing the quadratic form over $C$ and tangent unit vectors gives a strictly negative margin. The certificate gives uniqueness conditional on existence, which depends on the separate variational-inequality conditions.

<a id="TCA6.20-T-0305"></a>

## TCA6.20-T-0305 · Pure persistence TEF under horizonwise unanimity

Reviewed mathematical proof

**Assumptions**

Fix the same qualified TechCore persistence subject $O_n$. Before evaluation use a common death card, telos instantiation card and horizonwise unanimity card to fix its terminal event, time scale, horizons $\mathfrak H_n$, boundary, baseline, censoring and full outcome readout. Use the subject's own death as its fixed persistence failure. Record pollution, lock-in, interfaces, descendants, risks, common shocks, dependencies and externalities in the full outcomes before reading the common lifetime $\tau_n$. The pure persistence instance of Telos Evaluation Functionals (TEF) compares survival at the specified horizons.

**Statement**

$A\succeq_{T_n^{\mathrm{tel}}} B$ if and only if $\Pr_A(\tau_n>h)\ge\Pr_B(\tau_n>h)$ for every $h\in\mathfrak H_n$. Equal lifetime marginals belong to the same evaluation class. Strict dominance needs at least one strict horizon, and opposite strict directions at two horizons give incomparability.

**Proof**

Push each full outcome law through the same measurable lifetime readout. This gives probability laws on a common lifetime space. A horizon readout is the probability of $\{\tau_n>h\}$. The unanimity rule requires all those coordinates to be weakly higher, which is exactly the displayed system of tail inequalities. No weighting or scalarization enters. One strict inequality with all the others weak in the same direction gives strict dominance. When each direction fails at a horizon, the two laws are incomparable. Equal lifetime marginals give the same coordinate for each horizon and hence mutual dominance, although other outcomes may differ. Including further evaluation dimensions needs the full-outcome preorder and an order-preserving transport. The representation does not select an executable policy or establish that the generating rules maximize the order.

<a id="TCA6.20-T-0327"></a>

## TCA6.20-T-0327 · M14-THM-BASELINE-001: A sufficient condition for actual noninferiority to a baseline under a common initial law

Reviewed mathematical proof

**Assumptions**

Fix a common initial distribution $\mu$ with version hash, measurable outcome space $(\mathsf Y,\mathcal Y)$, execution horizon, and conditional-probability version. Let $P_1,P_2$ be the actual old and new path laws. Require the full $\texttt{PolicyRetainCard}$: an explicit old-policy embedding, continuing access to old carriers, interfaces, resources and certification, no forced switching, permit withdrawal or budget preemption, preservation of old execution outcomes or a registered distance contract on the common horizon and event family, executable rollback within the horizon, retention of old failure and responsibility records, and distinct obligations for each retention contract. Also require that the joint selection–execution kernels satisfy $P_2(A\mid x)\ge P_1(A\mid x)$ for $\mu$-almost every $x$ for each $A$ in the fixed same-type event family $\mathcal A\subseteq\mathcal Y$.

**Statement**

For every $A\in\mathcal A$, the actual outcome probabilities satisfy $P_2(A)\ge P_1(A)$. Survival-threshold events also require a frozen common termination, horizon, and survival contract.

**Proof**

Let $K_i(x,A)=P_i(A\mid x)$ be the respective legal outcome kernels under the common initial state. Both laws of total probability use $\mu$. Thus for any fixed $A$,
$$
P_2(A)-P_1(A)=\int [K_2(x,A)-K_1(x,A)]\,\mu(dx)\ge0.
$$
This needs the statewise comparison for that event, without a common exceptional null set for all events. The retention contract keeps the old policy executable and need not make the new system choose it. For example, the old system actually selects only $a$, which succeeds with probability one. The new system retains $a$ but selects only $b$, which succeeds with probability zero. The statewise kernel hypothesis then fails. The common initial law also matters: if identical kernels give success zero at $x=0$ and one at $x=1$, taking only state one in the old system and only state zero in the new system reverses their integrated comparison.

<a id="TCA6.20-T-0328"></a>

## TCA6.20-T-0328 · Thresholds, smooth subsidies and attainable concave envelopes for finite hedging

Reviewed mathematical proof

**Assumptions**

Fix candidate classes, execution kernel, reporting window and value weights. The DRV-150 pinning model has K items. Protecting type i takes its failure risk from exp(−NΔHᵢ) to zero. Repeated protection adds no benefit. For positive weight wᵢ the benefit is bᵢ=wᵢexp(−NΔHᵢ), with linear entropy cost cᵢ=−log qᵢ>0 and budget E≥0. The large-N branch groups items by distinct ΔH, with identical (w,c,ΔH) within each class. Let δ>0 be the smallest adjacent distinct gap, treating a single identical class directly. In the DRV-151 smooth branch fix a finite cost spectrum Cᵢ, positive reference weights mᵢ, and target-class indicator Iᵢ. Let qᵅᵢ∝mᵢexp(−β(α)Cᵢ+αIᵢ), α≥0, where β(α) holds the actual budget E_{qᵅ}C=b̄ fixed on a differentiable interior branch with Var_{qᵅ}C>0. Put P(α)=E_{qᵅ}I, H(q)=−∑ᵢqᵢlog(qᵢ/mᵢ), and total entropy cost E_tot(α)=N[H(q⁰)−H(qᵅ)]. Use differentiable risk deficit ΔH(α) for the interior optimum. For concavification across types, values and budgets add, the per-type upper-envelope allocations attain their values, and lotteries, divisible populations or replication limits implement the required convex mixtures.

**Statement**

At fixed multiplier μ, select items with bᵢ>μcᵢ, omit items with bᵢ<μcᵢ, and allow either decision at equality. The budget-constrained fractional problem is solved in decreasing bᵢ/cᵢ order. For the integer problem discard cᵢ>E first. The better of the full fractional prefix and the best feasible single item, valued at zero if none exists, earns at least half the integer optimum. With several distinct classes, if Nδ>max{log[(K−1)w_max/w_min],log[w_max c_max/(w_min c_min)]}, the integer greedy algorithm that tries items in density order and skips each infeasible one is optimal for every budget. Smooth subsidies give β′=Cov(I,C)/Var(C), P′=Var(I)−Cov(I,C)²/Var(C)≥0, and H′=−αP′. At a finite interior maximizer, J=−w exp(−NΔH)−μE_tot satisfies wΔH′exp(−NΔH)=μαP′. A positive J′(0) excludes zero. A finite interior optimum additionally needs attainment and exclusion of an upper endpoint. Strict concavity of the total objective gives at most one maximizer. For attainable concave-envelope allocations, a common supporting multiplier and complementary slackness certify optimality. The piecewise-linear case admits slope-ordered filling.

**Proof**

Pinning changes the type's survival probability from 1−exp(−NΔHᵢ) to 1, so its weighted gain is bᵢ. Optimize each binary decision separately in ∑ᵢ(bᵢ−μcᵢ)yᵢ to get the threshold. In the fractional budget problem, transferring equal cost from a lower-density item with positive mass to a higher-density item that is not full improves value. Break density ties arbitrarily and take a full prefix with at most one fractional item. For the integer budget, items with cᵢ>E cannot be used, so exclude them before relaxation. If no item is feasible, the fractional, integer and algorithm values are all zero. Otherwise, if there is a strictly fractional item, the relaxation gap is smaller than its full benefit. With no fractional item the gap is zero. The fractional optimum is at most the feasible prefix's value plus the best feasible single item's value. The better of those two choices therefore earns at least half the integer optimum.

For large N, every earlier-class item i has density relative to any later-class j at least [w_min c_min/(w_max c_max)]exp(Nδ)>1. The earlier item alone gives at least w_min exp(−NΔHᵢ), while all later classes give at most (K−1)w_max exp(−N(ΔHᵢ+δ)), which is strictly smaller. Take an optimum with the longest decision prefix matching greedy. If the first divergence is an item taken by greedy but omitted by the optimum, the optimum cannot contain a later same-class item. Swapping that item would preserve benefit and cost and extend the matching prefix. All later-class gains together are smaller than the omitted item's gain, contradicting optimality. If the optimum takes an item greedy skips, the matching prefix plus that item exceeds budget, contradicting feasibility. In the single identical class it suffices to take the largest feasible number of items.

Differentiate the exponential family: ∂αE C=Cov(C,I) and ∂βE C=−Var(C). The fixed actual budget gives β′. Likewise ∂αE I=Var(I) and ∂βE I=−Cov(I,C). The chain rule and Cauchy–Schwarz yield the formula for P′. The equalities ∑qᵢ′=∑Cᵢqᵢ′=0, together with log(qᵢ/mᵢ)=−βCᵢ+αIᵢ−log Z, cancel the constant and cost terms in the entropy derivative. The remaining term is −αP′, so E_tot′=NαP′. On the positive-β interior KKT branch the exponent identity −βC+αI=−β(C−(α/β)I) expresses the share-floor multiplier α as a cost rebate α/β. The actual budget remains fixed when determining β. If the source's deficit is ΔH(α)=H(qᵅ)−H*_{−κ}(b̄−αP/β) and the entropy value with the class removed is differentiable, its envelope derivative β*_{−κ} gives ΔH′(0)=β*_{−κ}P(0)/β(0), positive when both β values and P(0) are positive. Differentiating J at an interior optimum and canceling N gives the asserted equation. A positive J′(0) allows the supremum to occur at infinity unless attainment is established. Strict concavity of the sum gives uniqueness when a maximizer exists. Concavity of both terms and strict concavity of at least one suffice.

For each type form the concave envelope Vᵢ(e) of achievable risk-reduction benefits at cost at most e. The original points include no action, smooth subsidy and deterministic pinning. Suppose the feasible eᵢ each maximize Vᵢ(e)−λe for a common λ≥0 with λ(∑eᵢ−E)=0. Sum their component inequalities against any other feasible allocation. The objective difference is bounded above by λ(∑eᵢ′−∑eᵢ)≤0. This gives the common marginal multiplier certificate. For piecewise-linear concave envelopes the certificate is constructed by allocating in decreasing slope order until the budget is used or positive slopes are exhausted. Envelope values are attainable optimization values only under an implementation contract permitting the necessary mixtures. For instance, one indivisible protection costs 1 and earns 1, while each realized budget is 1/2. The envelope value at 1/2 is 1/2 but the attainable integer benefit is zero. The source's numerical β is specific to its synthetic finite cost spectrum.

<a id="TCA6.20-T-0329"></a>

## TCA6.20-T-0329 · Borel selection of optimal policies from compact sections

Reviewed mathematical proof

**Assumptions**

Let the history space $H$ be standard Borel and the action space $A$ compact metrizable. The admissible correspondence $\mathcal P(h)$ has nonempty compact values and Borel graph. The real-valued objective $V:H\times A\to\mathbb R$ is jointly Borel and is upper semicontinuous in action for every history.

**Statement**

The value $v(h)=\max_{a\in\mathcal P(h)}V(h,a)$ is Borel. The argmax correspondence has nonempty compact values and Borel graph and admits a Borel selector. A full history-policy result requires these premises on the actual policy space.

**Proof**

Compactness and upper semicontinuity give attainment. For a real level $r$, the set $G_r=\{(h,a):a\in\mathcal P(h),\,V(h,a)\ge r\}$ is Borel with compact or empty vertical sections. The Arsenin–Kunugui Borel projection theorem makes its projection $\{h:v(h)\ge r\}$ Borel, so $v$ is measurable. The argmax graph is $\operatorname{graph}\mathcal P\cap\{(h,a):V(h,a)=v(h)\}$, Borel with nonempty compact sections. The Borel uniformization part of the theorem gives the selector.

The separate conditions are insufficient. Take $H=A=[0,1]\times\{0,1\}$ and a non-Borel set $N\subset[0,1]$. Let $f$ flip the second coordinate when the first lies in $N$ and keep it otherwise. This is a non-Borel bijection, since a preimage of a second-coordinate slice would make $N$ Borel. Set $\mathcal P(h)=A$ and $V(h,a)=\mathbf1_{\{a=f(h)\}}$. For fixed $a$, the function of $h$ has a Borel singleton as its nonzero set. For fixed $h$, the function of $a$ is the indicator of a closed singleton and is upper semicontinuous. The unique maximizing selection is $f$, which is non-Borel. Attainment and selection give existence of a rule under the stated contract. If a premise fails, an implementable $\varepsilon$-optimal kernel requires separate verification; otherwise selection remains open. Knowledge of the true $V$ and successful execution have separate conditions.

<a id="TCA6.20-T-0330"></a>

## TCA6.20-T-0330 · Supremum monotonicity of options under a common objective

Reviewed mathematical proof

**Assumptions**

Let $\varnothing\ne\mathcal P_1^{\rm adm}\subseteq\mathcal P_2^{\rm adm}$ and use the same real-valued or same-unit extended-real objective $V$ on both sets.

**Statement**

$\sup_{\pi\in\mathcal P_2^{\rm adm}}V(\pi)\ge\sup_{\pi\in\mathcal P_1^{\rm adm}}V(\pi)$.

**Proof**

Every value in the smaller set is attainable in the larger set. Thus every upper bound on the larger value set bounds the smaller one, and taking least upper bounds proves the inequality. Under $\sup\varnothing=-\infty$ the inequality also covers an empty set, with behavioral state `NO-ADMISSIBLE-POLICY`. The inequality concerns attainable values. Actual selection, execution, persistence outcomes and $T_0$ use separate conditions. The common objective is essential. On an unchanged singleton, changing the objective from one to zero lowers the supremum. Attainment is unnecessary.

<a id="TCA6.20-T-0334"></a>

## TCA6.20-T-0334 · Monotonicity of persistence capacity under a common measure

Reviewed mathematical proof

**Assumptions**

On one measure space $(X,\mu)$ take measurable $K_1\subseteq K_2$ and measurable probability reads $p_i:K_i\to[0,1]$. Assume $p_2\ge p_1$ $\mu$-almost everywhere on $K_1$. Assume finite integrals $\Xi_i=\int_{K_i}p_i\,d\mu$ when taking their difference.

**Statement**

$\Xi_2-\Xi_1=\int_{K_1}(p_2-p_1)d\mu+\int_{K_2\setminus K_1}p_2d\mu\ge0$. Strict inequality holds if and only if at least one of the two terms is positive.

**Proof**

Split $K_2$ into the disjoint sets $K_1$ and $K_2\setminus K_1$ and subtract the integral on the old domain to obtain the identity. The first integrand is nonnegative by the pointwise comparison and the second because it is a probability. This proves monotonicity and the characterization of strictness without extending $p_1$ off its domain. An added region with success probability zero and unchanged old probabilities gives strict set inclusion with equal capacity. For the order comparison alone, the extended nonnegative integral can be infinite.

<a id="TCA6.20-T-0335"></a>

## TCA6.20-T-0335 · Joint-failure lower bound under positive association and stop-loss order under supermodular comparisons

Reviewed mathematical proof

**Assumptions**

Fix types, replicas, exposure and the outcome readout. For DHM-020, replica failure indicators of one type are mutually independent conditional on a shock vector ξ with finitely many independent coordinates. The conditional failure probabilities pⱼ(ξ)∈[0,1] are monotone in the same direction along each coordinate. Orient each coordinate to make all functions nondecreasing and write p̄ⱼ=E pⱼ. For DHM-021, portfolio failure vectors share a finite binary replica space and satisfy Xᴮ≤sm Xᴬ, meaning each supermodular test function has expectation no greater under B than under A. Let Fκ(x)=∏_{j∈κ}xⱼ indicate that all replicas of type κ fail, and let D(x)=∑κFκ(x) count inactive types.

**Statement**

Under DHM-020, the joint failure probability of the type satisfies E∏ⱼpⱼ(ξ)≥∏ⱼp̄ⱼ. Pairwise disjoint shock-coordinate supports give equality, attaining the lower bound in a fixed-marginal comparator class with the stated association assumptions that permits disjoint supports. The inequality is strict if one pair of pⱼ has positive covariance and all remaining marginal probabilities are positive. Under DHM-021, E Fκ(Xᴮ)≤E Fκ(Xᴬ) for each κ and E[(D(Xᴮ)−a)₊]≤E[(D(Xᴬ)−a)₊] for every a∈ℝ. If additionally E D(Xᴮ)=E D(Xᴬ), then D(Xᴮ)≤cx D(Xᴬ). The orders alone give no threshold-by-threshold survival dominance.

**Proof**

Conditional independence first writes joint type failure as the expectation of a product. For one independent coordinate X and an independent copy X′, the covariance of two nondecreasing functions equals ½E[(f(X)−f(X′))(g(X)−g(X′))]≥0. For several independent coordinates, condition on the last. The conditional covariance is nonnegative by induction on the first d−1 coordinates, and both conditional means are nondecreasing in the last coordinate, so their covariance is nonnegative by the one-coordinate result. Products of nonnegative nondecreasing functions are nondecreasing. Apply the association inequality to each partial product and its next factor to get the lower bound. Disjoint supports make the probabilities independent and give equality. If Cov(pᵢ,pⱼ)>0, start from pᵢpⱼ and apply association to each remaining factor to obtain E∏p≥E[pᵢpⱼ]∏_{ℓ≠i,j}E pℓ. When the remaining product is positive, this lower bound strictly exceeds the product of all marginals. The association restriction matters. For a fair bit U, set X₁=U and X₂=1−U. Both margins are 1/2 but joint failure is zero, below 1/4. In a matched-marginal example use four replicas, independent Exp(1) shock coordinates and p(ξ)=1−e^(−1.5ξ), giving marginal 0.6. Separate coordinates give 0.6⁴=0.1296. One common coordinate gives ∑_{k=0}⁴ binom(4,k)(−1)^k/(1+1.5k)≈0.3156.

On the binary lattice the increment of Fκ in any one coordinate is the product of the other coordinates of its type, or zero outside the type. It is nondecreasing in the other coordinates. Hence Fκ and D are increasing supermodular. For convex nondecreasing φ, the difference φ(t+d)−φ(t) is nondecreasing in the base t and in the nonnegative increment d. Both the base and the one-coordinate increment of D increase with the other coordinates. Thus φ∘D is supermodular. Taking φ=(·−a)₊ gives stop-loss order, and each Fκ itself gives the type-level inequality. If the means of D agree, add a large enough linear term ct to any convex φ so it is nondecreasing on the finite integer range. Use its piecewise-linear convex nondecreasing extension and cancel the linear term by equal means to get convex order. Equal replica marginals do not suffice: within one type with two fair replicas, take B independent and A jointly failing. The expectation difference for each supermodular f is ¼[f(0,0)+f(1,1)−f(1,0)−f(0,1)]≥0, but the two inactive-count means are 1/4 and 1/2. Finally constant X=1 and Y taking 0 and 2 with equal probability satisfy X≤cxY by Jensen, yet their strict tail comparisons reverse between thresholds 0.5 and 1.5. First-order survival dominance requires its own threshold-by-threshold distribution proof on a common outcome space.

<a id="TCA6.20-T-0336"></a>

## TCA6.20-T-0336 · A first-order survival dominance certificate from uniform error bands

Whole-theorem Lean verification

**Assumptions**

On one complete horizon set $\mathbb T$ compare congruent survival curves $S_i$ and estimates $\widehat S_i$. Use deterministic bounds or bounds on one specified simultaneous event, $\sup_{t\in\mathbb T}|\widehat S_i(t)-S_i(t)|\le\varepsilon_i$ for $i=1,2$, and state the joint simultaneous coverage probability for statistical bands.

**Statement**

If $\widehat S_2(t)-\widehat S_1(t)\ge\varepsilon_1+\varepsilon_2$ for every $t\in\mathbb T$, system 2 weakly FSD-dominates system 1. A gap exceeding the combined error at some threshold gives a strict comparison there. The common bound $\varepsilon$ gives the original $2\varepsilon$ condition.

**Proof**

At each $t$, $S_2-S_1\ge(\widehat S_2-\varepsilon_2)-(\widehat S_1+\varepsilon_1)$. Apply the premise at every threshold. The pointwise error coefficient is sharp. Between two possible lifetimes choose true long-lifetime probabilities $S_2=1/2-\delta$ and $S_1=1/2+\delta$, with estimates $\widehat S_2=S_2+\varepsilon_2$ and $\widehat S_1=S_1-\varepsilon_1$, with the errors and $\delta>0$ small enough that all probabilities lie in $[0,1]$. The estimated difference is the error sum minus $2\delta$, with the true order reversed. Taking $\delta$ arbitrarily small brings the estimated difference arbitrarily close to the sum.

A finite grid alone cannot establish the full-domain comparison. Two distinct deterministic lifetimes in the same grid gap have identical grid tails and can have either strict order between the grid points. Transport from the grid requires support, shape or an error modulus. A direct simultaneous nonnegative lower bound for the full difference also certifies dominance and need not decompose into two separate bands. Failure of this certificate leaves dominance undecided by the stated evidence.

<a id="TCA6.20-T-0338"></a>

## TCA6.20-T-0338 · Conditional existence of an FSD frontier for reachable lifetime laws

Reviewed mathematical proof

**Assumptions**

Use one lifetime, clock and termination contract. Take a nonempty set of outcome laws from executable policies, quotient by equal lifetime marginals and use the FSD partial order. Assume either a finite quotient or a compact Hausdorff quotient with closed order graph. Application to $T_0$ requires prior verification of the full local-to-root bridge under the `PhiIdentificationCard`.

**Statement**

An FSD-maximal reachable law exists, meaning no other reachable law strictly dominates it. The frontier can have several incomparable maximal elements and can be empty without the stated closedness or compactness conditions.

**Proof**

In the finite case start at any element and ascend to a strict dominator whenever possible. A strict partial order has no cycle, so the process ends at a maximal element. In the compact case take any nonempty chain $\mathcal C$. The upper set $\{x:c\preceq x\}$ of each $c\in\mathcal C$ is closed by the closed order graph, and contains $c$. A finite collection of these sets contains the greatest member of the corresponding finite chain subset. Compactness gives an intersection point for all of them, an upper bound in the reachable set. The empty chain is bounded since the set is nonempty. Zorn's lemma gives a maximal element.

Two laws with crossing survival curves form a two-element set with two maximal elements and no greatest one. For example let $X\equiv1$ and let $Y$ be zero or two with equal chances. By contrast, $\{\delta_{1-1/n}:n\ge1\}$ is an increasing chain missing its limit $\delta_1$, and each member is strictly dominated by the next. Its frontier is empty. Comparison of actual histories applies only to the outcomes that occurred. Record `REACHABLE-DISTRIBUTION-EMPTY`, `FRONT-EMPTY`, `FRONT-NONEMPTY-NO-GREATEST` and `GREATEST-ATTAINED` for the empty reachable set, empty frontier, nonempty frontier with no greatest element, and attained greatest element, respectively.

<a id="TCA6.20-T-0345"></a>

## TCA6.20-T-0345 · Removing row and column potentials in a positive table separates cost and value interactions

Reviewed mathematical proof

**Assumptions**

Fix a full, comparable, strictly positive row–column table, with fixed units and aggregation rules. The log table Lᵢⱼ has specified decomposition aᵢ+bⱼ+βUᵢⱼ−λCᵢⱼ, where a,b are row and column potentials, U,C are value and cost readouts on the same cells, and the multipliers β,λ are specified.

**Statement**

Every rectangular contrast satisfies ΔL=βΔU−λΔC. Additive row and column potentials give zero contrast in every rectangle. On a full table, vanishing of all rectangles also implies row–column additivity. With structural zeros use alternating cycle sums on the positive-support graph.

**Proof**

Set ΔA=Aᵢⱼ−Aᵢⱼ′−Aᵢ′ⱼ+Aᵢ′ⱼ′. Each row or column potential occurs once with each sign, leaving the value and cost terms. Conversely, if every rectangular contrast vanishes, fix (i₀,j₀) to get Lᵢⱼ=Lᵢⱼ₀+(Lᵢ₀ⱼ−Lᵢ₀ⱼ₀), an explicit additive representation. With structural zeros only positive cells are usable. Treat rows and columns as bipartite vertices. Row and column potentials cancel in the alternating sum on every even cycle. If all cycle sums vanish, assign potentials recursively along a spanning tree of each connected component. The fundamental cycle of each nontree edge forces it to match the assigned potentials. This gives the positive-support version. The algebra does not identify a value proxy or establish that the actual KKT multipliers cancel the value and cost interactions.

<a id="TCA6.20-T-0365"></a>

## TCA6.20-T-0365 · Endogenous KKT multipliers do not create positive cancellation

Reviewed mathematical proof

**Assumptions**

Freeze the finite-dimensional differentiable convex optimization contract of DRV-184 and its feasible set, and use an optimizer with a KKT certificate. For example, maximize \(-\sum_i p_i\log(p_i/m_i)\) relative to positive weights \(m_i>0\), with probability normalization and linear constraints \(E_p C\le b,\ E_p U\ge u_0\), using stationarity on positive support. Let \(\beta\ge0\) be the cost multiplier and \(\lambda\ge0\) the value-floor multiplier. For a fixed row–column interaction map \(\Pi\), write \(v=\Pi C,w=\Pi U\). Consider the net cost–value interaction, or the log law after removing baseline interaction \(\Pi\log m\).

**Statement**

With strictly positive multipliers and \(v,w\ne0\), cancellation requires \(\beta v=\lambda w\), so the vectors lie on the same positive ray and its ratio matches the actual multipliers. Endogenous optimization cannot make non-positively-collinear vectors cancel. When \(\beta>0,\lambda=0\), cancellation requires \(v=0\). When \(\beta=0,\lambda>0\), it requires \(w=0\). With both zero the net interaction vanishes. Strict concavity gives at most one feasible primal optimizer, but does not by itself give unique multipliers.

**Proof**

Entropy stationarity gives \(\log(p_i/m_i)=c-\beta C_i+\lambda U_i\), where \(c\) absorbs the normalization multiplier. The interaction map kills the constant and gives \(-\beta v+\lambda w\). Dividing by a positive multiplier gives the necessary and sufficient positive ratio for cancellation; the zero-multiplier cases follow by retaining the remaining term. Two distinct optima on a convex feasible set contradict strict concavity at their interior convex combination. At one fixed optimizer, subtract two KKT stationarity equations. Only gradients of active and equality constraints remain, and linear independence of these gradients (LICQ) makes all coefficient differences zero. Without it, multiplicity is possible. For example, maximize \(-x^2\) with two identical constraints \(x\ge1\). The unique optimizer is 1, but the two nonnegative multipliers need only sum to 2. Whether real constraints bind and their actual ratio cancels needs the constraint targets and the KKT certificate.

<a id="TCA6.20-T-0382"></a>

## TCA6.20-T-0382 · NT-MC-06: Multiobjective path dynamic programming over a finite Pareto semiring

Reviewed mathematical proof

**Assumptions**

Use a finite directed graph with finite label sets on edges. Labels belong to an ordered commutative monoid $(R,\odot,e)$ with composition monotone in each argument. On finite antichains use pruned union for addition and pruned pairwise composition for multiplication. First bound the length by $m$. An unbounded-horizon computation also requires a truncation or discretization contract that justifies stopping with all nondominated feasible labels represented.

**Statement**

The $\ell$th matrix power gives the nondominated feasible labels for each input–output pair at exact length $\ell$. The sum $I\boxplus M\boxplus\cdots\boxplus M^m$ gives the corresponding labels at lengths at most $m$. If the cumulative matrix stays unchanged at one step for every ordered pair simultaneously, it gives the frontier without a length bound.

**Proof**

Orient dominance toward smaller labels. Each label in a finite set is dominated by some minimal label. Monotonicity makes a discarded label remain dominated after any common continuation, so each composition can equivalently prune its inputs or prune only after composing. The same applies to unions. Let $M_{ij}$ be the frontier of edge labels from $i$ to $j$. The identity matrix has $\{e\}$ on the diagonal for the zero-length walk and empty sets elsewhere. Induct on the last edge. The entry $(M^{\ell+1})_{ij}$ unions all labels arriving at $k$ in $\ell$ steps composed with the final edge $k\to j$, and safe pruning retains precisely the nondominated labels. Union over $\ell=0,\ldots,m$ and prune for the bounded-length result. Write $L_m=I\boxplus\cdots\boxplus M^m$. Safe pruning and distributivity give $L_{m+1}=I\boxplus L_m M$. If $L_{m+1}=L_m$ entrywise, induction gives $L_{m+k}=L_m$ for every $k\ge0$. Every finite-walk label is then dominated by a label in $L_m$, and every label in $L_m$ comes from a feasible walk. These two properties give the exact unbounded frontier. Finiteness of that frontier alone does not establish that this stopping condition is reached. Keeping labels $(1,10)$ and $(10,1)$ does not invent a feasible path with $(1,1)$. Without a length bound, a loop that increases one cost while reducing another can give mutually incomparable labels for every repetition count, so finite antichains need not be closed.

<a id="TCA6.20-T-0402"></a>

## TCA6.20-T-0402 · Max-min matrix powers and widest-path bottlenecks

Reviewed mathematical proof

**Assumptions**

Fix a finite graph with edge capacities $c_e$ and the max-min semiring. Use the bottom value for a missing edge, the top value as the bottleneck of the empty path, and the maximum capacity of parallel edges in matrix $A$.

**Statement**

$(A^{\otimes m})_{ij}=\max_{p:i\to j,\ |p|=m}\min_{e\in p}c_e$. The closure gives the best bottleneck over all finite walks.

**Proof**

The empty walk and absent walks give the matrix identity for $m=0$. An $(m+1)$-step walk splits at its final edge from $k$ to $j$. Its bottleneck is the minimum of the prefix bottleneck and the last capacity. Maximizing first over prefixes and then final choices uses distributivity of minimum over finite maxima and gives exactly matrix multiplication. Induction proves the fixed-length formula. Deleting a closed subwalk cannot lower the bottleneck of the remaining path, so a finite simple-path family suffices for the unrestricted optimum between distinct endpoints. The closure for a common endpoint attains the top value via the empty path. Max-plus uses ordinary addition as multiplication and gives a different update.

<a id="TCA6.20-T-0406"></a>

## TCA6.20-T-0406 · Finite Pareto antichains form a commutative idempotent semiring

Reviewed mathematical proof

**Assumptions**

Let $(R,\le,\odot,e)$ be a partially ordered commutative monoid with multiplication monotone in each argument. On finite antichains define $X\boxplus Y=\operatorname{Min}(X\cup Y)$ and $X\boxtimes Y=\operatorname{Min}\{x\odot y:x\in X,y\in Y\}$.

**Statement**

These operations give a commutative idempotent semiring with additive zero $\varnothing$ and multiplicative identity $\{e\}$.

**Proof**

Every member of a finite set lies above a minimal member, so $\uparrow A=\uparrow\operatorname{Min}(A)$, and the upward closure determines its minima. Taking minima of the inputs preserves the upward closure under union. For a product $a\odot b$, choose minimal $a'\le a,b'\le b$. Monotonicity gives $a'\odot b'\le a\odot b$, so minimizing operands beforehand or minimizing only the final product gives the same minima. All intermediate minimizations can be delayed to the end. Associativity, commutativity and distributivity follow from union and pairwise products. Union is idempotent, the empty set is the additive identity and absorbs multiplication, and $\{e\}$ is the multiplicative identity.

<a id="TCA6.20-T-0408"></a>

## TCA6.20-T-0408 · Path entropy decomposition under a deterministic output readout

Reviewed mathematical proof

**Assumptions**

Let $P$ be a discrete random path of finite Shannon entropy. A deterministic map $g$ gives its output TechCore class $K=g(P)$. Use the same logarithm base.

**Statement**

$H(P)=H(K)+H(P\mid K)$, with path information forgotten in collisions given by $H(P\mid K)\ge0$.

**Proof**

The chain rule yields $H(P,K)=H(P)+H(K\mid P)=H(K)+H(P\mid K)$. Given $P$, the deterministic output is a point mass, so $H(K\mid P)=0$. Conditional entropy averages nonnegative entropies. For a random output, a constant path can generate an independent fair bit and give $H(P)=0<H(K)$, so the formula fails. Finiteness makes subtraction legitimate. The difference measures information entropy.

<a id="TCA6.20-T-0416"></a>

## TCA6.20-T-0416 · Non-implications among survival frontiers, scalar values and actual execution

Reviewed mathematical proof

**Assumptions**

Compare FSD on the same lifetime and frozen termination contract, and use the nondominated frontier of executable outcome laws. Let $J_w$ be a fixed nonnegative integrable horizon-weighted integral. First detection, cross-level transport and actual selection have their separately specified contracts.

**Statement**

FSD nondominance does not imply a greatest class or unique policy. A scalar supremum does not imply attainment, and scalar ranking or $\epsilon$-optimality does not recover full FSD. Earliest first hit does not imply survival FSD. Local FSD does not imply root-level FSD after a bridge. $T_0$ evaluation does not imply actual selection, actual path or H0 realization.

**Proof**

In the set consisting of $\delta_1$ and $(\delta_0+\delta_3)/2$, the first has a higher early tail and the second a higher late tail. Both are maximal and there is no greatest law. Distinct policies can also produce the same greatest law. Let $P_s$ have probabilities $(s,1-2s,s)$ at $0,1,3$ with $0<s<1/2$. Early survival $1-s$ decreases with $s$, while late survival $s$ increases, so every pair of distinct $P_s$ is incomparable. On continuous time choose $w$ with positive integral supported in $(1,3)$. Then $J_w$ strictly increases with $s$ but its endpoint is absent. This gives a finite unattained supremum and also scalar comparisons of FSD-incomparable laws. For any $\epsilon>0$, two distinct $s$ close enough to $1/2$ from below are both $\epsilon$-optimal and FSD-incomparable.

For first detection, let one policy hit the detection event at time zero and have lifetime one. Let the other detect at time one and live to time two. Earlier detection is then compatible with worse survival. For transport use local lifetimes one and two and deterministic bridge $t\mapsto3-t$, which reverses the order. Finally hold the evaluation preferring policy $a$ over $b$ fixed while the actual selector uses $b$ or never deploys. The actual observations are compatible with the evaluation ordering. On one termination card and with common baseline $\delta_1$, let actual use of $a$ yield $\delta_2$ and use of $b$ leave $\delta_1$. This fixes the evaluation while changing H0 realization. The asserted transports need first-hit monotonicity, bridge order preservation or verified behavioral alignment respectively.

<a id="TCA6.20-T-0417"></a>

## TCA6.20-T-0417 · Supremum and attainment of a secondary scalar on the FSD frontier

Reviewed mathematical proof

**Assumptions**

Fix a nonempty set $\mathcal S$ of admissible counterfactual policies corresponding to an FSD frontier, a common time measure $\mu_T$, and a weight $w\ge0$ with $\int w\,d\mu_T<\infty$ and declared units. Use tail $S_\kappa(t)$ under the common termination contract and $J_w(\kappa)=\int wS_\kappa\,d\mu_T$. For attainment additionally take nonempty finite $\mathcal S$, or nonempty compact $\mathcal S$ with upper semicontinuous $J_w$.

**Statement**

$J_w^{sup}=\sup_{\kappa\in\mathcal S}J_w(\kappa)$ is finite, and $\{\kappa:J_w(\kappa)\ge J_w^{sup}-\epsilon\}$ is nonempty for every $\epsilon>0$. The stated attainment conditions give a maximizer. $J_w$ preserves weak FSD comparisons and generally does not reflect them.

**Proof**

As $0\le S_\kappa\le1$, one has $0\le J_w\le\int w\,d\mu_T$, giving a finite supremum on the nonempty set. By its definition a value exists within any positive $\epsilon$. A finite family has a largest value. On the compact family the nonempty closed level sets $\{\kappa:J_w(\kappa)\ge J_w^{sup}-1/n\}$ have the finite intersection property. A common point attains the supremum. Pointwise FSD inequalities survive integration against a nonnegative weight. Conversely take $X\equiv1$ and $Y$ equally likely zero or three. When $w$ is supported on $(1,3)$ with strictly positive integral, $Y$ has higher scalar value but worse early survival.

An empty evaluation domain is reported as FRONT-EMPTY or REACHABLE-DISTRIBUTION-EMPTY according to its cause, with no policy value. A maximizing witness requires attainment and reports SCALAR-ARGMAX-ATTAINED. SCALAR-SUP-NOT-ATTAINED requires evidence of nonattainment. In the absence of either use the supremum and $\epsilon$-set interpretation. This secondary score does not replace first-hit evaluation, full FSD or actual execution.

<a id="TCA6.20-T-0418"></a>

## TCA6.20-T-0418 · The lifetime FSD quotient order and its evaluation selection correspondence

Reviewed mathematical proof

**Assumptions**

Fix a common termination event and lifetime readout on full outcome laws of counterfactual policy–path objects already carrying an execution contract. Use an order-determining threshold set $\mathbb T$ for lifetime laws, such as all thresholds, a dense set for right-continuous tails, or all jump points of common finite support. The readout of $P$ is $S_P(t)=P(\tau_{surv}>t)$.

**Statement**

Pointwise tail comparison is a preorder on full outcome laws and a partial order after quotienting by equal lifetime marginals. Nondominated classes form the FSD frontier. A greatest class, if present, dominates every class. The evaluation correspondence is the preimage of the frontier among executable policy–path objects.

**Proof**

Tail inequalities are pointwise reflexive and transitive. With a dense threshold set, approximate each threshold from above and use right continuity to obtain the full-domain comparison. On common finite support the tail is constant between jumps. Dominance in both directions gives equality of lifetime marginals, including the mass at infinity. Distinct full outcomes may share that marginal and differ in resource loss, so antisymmetry holds on the quotient. Map each executable object to its lifetime class and take the preimage of the classes with no strict dominator in the reachable set. This is exactly the evaluation correspondence. A finite nonempty ordered set has a maximal element since every strict ascent terminates. A general reachable set needs additional compactness, closedness and attainment conditions for the corresponding frontier guarantees. Even a greatest class can correspond to several full laws and several policies.

If thresholds do not determine the full order, the output is T-GRID-SURVIVAL-DOMINANCE and FSD-THRESHOLD-SET-NOT-DETERMINING. This label reads the M15 survival order on counterfactual objects already bound to execution by M14. Empty reachability, empty frontier, frontier with no greatest class, attained greatest class, and the scalar attainment cases have distinct evidence states. Unproved measurability or PHI-GAMMA-U gives SELECTION-MEASURABILITY-OPEN or PHI-GAMMA-U-OPEN respectively. A factual choice or actual path from the evaluation correspondence requires a separately falsifiable behavioral alignment hypothesis and the choice and execution kernels. It does not follow from the FSD relation.

<a id="TCA6.20-T-0428"></a>

## TCA6.20-T-0428 · Local capacity margins at deterministic bottlenecks

Reviewed mathematical proof

**Assumptions**

In a deterministic static flow model with finitely many constraints maximize θ≥0 subject to vⱼbⱼθ≤cⱼ. Let aⱼ=vⱼbⱼ≥0 and cⱼ≥0, with at least one aⱼ>0. Write J₀={j:aⱼ>0} and M for the active bottleneck indices minimizing cⱼ/aⱼ.

**Statement**

θ*=min_{j∈J₀}cⱼ/aⱼ. Increasing a nonbottleneck capacity alone leaves θ* unchanged. For a unique bottleneck, the capacity margin is 1/aⱼ until the next bottleneck is reached. With ties, the one-sided directional derivative along a feasible direction d is min_{j∈M}dⱼ/aⱼ.

**Proof**

Each constraint with aⱼ>0 gives an upper bound on θ by division. The least bound satisfies all constraints simultaneously. A constraint with aⱼ=0 only requires cⱼ≥0 and places no further bound on θ. Among finitely many ratios, a strict positive gap keeps an inactive ratio inactive under sufficiently small perturbations. For a unique minimum, differentiate its linear ratio. For ties, expand each active ratio along c+td, take the minimum increment and divide by t↓0. Raising just one of several tied bottlenecks leaves another at the old value, so it gives no gain in θ*. This is a deterministic static margin without any queue waiting claim.

<a id="TCA6.20-T-0437"></a>

## TCA6.20-T-0437 · Quadratic drift of single-hop max-weight under conditional slack

Reviewed mathematical proof

**Assumptions**

Finite slotted single-hop queues obey Q_c(t+1)=[Q_c(t)−s_c(t)]₊+A_c(t). Given pre-slot history ℱ_t including Q(t), the conditional second-moment sum for arrivals and feasible service is uniformly bounded. After observing H(t), scheduling maximizes ∑Q_cs_c over S(H(t)). Under the same history and state-dependent feasibility constraints a comparison strategy s⁰ satisfies E[s⁰_c−A_c|ℱ_t]≥ε>0 for every class.

**Statement**

For V(Q)=½∑Q_c² the conditional drift is at most B−ε∑Q_c, giving strong mean-backlog stability when initial EV is finite. Markov positive recurrence additionally uses appropriate irreducibility and small-set conditions. Stationary ergodicity, finite second moments and an unconditional mean load below capacity alone do not give the claimed strong stability.

**Proof**

Expand ([Q−s]₊+A)²≤Q²+s²+A²+2Q(A−s). Conditional second-moment terms combine into B. Slotwise maximization makes ∑Q_cs_c at least the comparison value. Conditioning on the same ℱ_t gives the linear bound −ε∑Q_c. Summing drift yields strong stability, and a Foster criterion gives positive recurrence under its additional conditions. For a counterexample to unconditional slack, use a stationary renewal process with i.i.d. integer ON durations L of finite mean and infinite second moment. There are two arrivals per ON slot, then zero arrivals during 3L OFF slots, with one service per slot. The equilibrium renewal clock gives stationary ergodic bounded arrivals of mean one-half. After a ON slots the queue is at least a, so a cycle contributes at least L(L−1)/2 of backlog area. Its infinite expected area over finite mean cycle length gives infinite mean queue at an equilibrium observation time. Set W_t=[Q_t−1]₊ to obtain W_{t+1}=[W_t+A_t−1]₊. With negative mean net input, Lindley pathwise coupling makes an initially empty queue eventually agree with the finite stationary queue. Expectations of each bounded truncation then converge to the stationary truncation mean. Letting the truncation grow shows there is no finite bound on time-average expected backlog. Mean slack does not replace history-conditional slack.

<a id="TCA6.20-T-0443"></a>

## TCA6.20-T-0443 · Water filling for weighted max–min fairness

Reviewed mathematical proof

**Assumptions**

There are finitely many classes with weights wᵢ>0, demands capped by dᵢ≥0 and total capacity C≥0. Feasible allocations satisfy 0≤xᵢ≤dᵢ and ∑ᵢxᵢ≤C. Fairness means lexicographic maximization of the normalized shares xᵢ/wᵢ sorted in ascending order.

**Statement**

If total demand is at most C, allocate xᵢ=dᵢ. If total demand exceeds C, a water level θ≥0 satisfies ∑ᵢmin(dᵢ,wᵢθ)=C, and the fair allocation is xᵢ=min(dᵢ,wᵢθ).

**Proof**

Set yᵢ=xᵢ/wᵢ. Constraints become yᵢ≤dᵢ/wᵢ and ∑ᵢwᵢyᵢ≤C. Raise the lowest uncapped shares together. If capacity runs out first, raising a lowest share would require lowering another share at or below that level and cannot improve the lexicographic vector. If a demand cap is reached first, capped coordinates cannot rise further. Lexicographic optimality fixes them at their caps. Deduct their capacity and repeat on the remaining coordinates, freezing tied caps together. This finite procedure gives the common-level formula. Its total usage is continuous and nondecreasing from zero to total demand, giving the water level when demand exceeds capacity. With w=(1,2) and ample demand, allocations are in ratio 1:2. Equal nominal allocations would give unequal normalized shares. This fairness objective comes from the governing institution and need not coincide with total value or deadline objectives.

<a id="TCA6.20-T-0457"></a>

## TCA6.20-T-0457 · Coverage by fixed response sets is monotone and submodular

Reviewed mathematical proof

**Assumptions**

Fix a horizon $h$ on the frozen common shock probability space $(\Xi,\mathcal F,Q)$. Use a preregistered finite or countable set $J$ of response classes. The measurable response set $S_{i,h}$ records survival or eligibility for recovery at horizon $h$. Each $S_{i,h}$ stays fixed as the deployment subset changes and may be specified up to equality in the measure algebra. To interpret coverage as actual system survival, also require a bridge from coverage to the system termination readout and assume no unmodeled resource crowding, increase in shared dependencies, or harmful interactions.

**Statement**

Define $F_h(A)=Q(\bigcup_{i\in A}S_{i,h})$. It is normalized, monotone, and submodular. For $j\notin A$, $\Delta_jF_h(A)=Q(S_{j,h}\setminus\bigcup_{i\in A}S_{i,h})$, with strict gain exactly when the newly covered part has positive probability.

**Proof**

The empty union has zero mass. If $A\subseteq B$, the union expands, giving $F_h(A)\le F_h(B)$. Adding $j$ to $A$ adds precisely the previously uncovered part of $S_{j,h}$, proving the marginal formula. For $A\subseteq B$ and $j\notin B$, the previously uncovered part shrinks with the union, so $\Delta_jF_h(A)\ge\Delta_jF_h(B)$. The intersection of the two unions contains the union indexed by $A\cap B$, so inclusion–exclusion also gives $F_h(A)+F_h(B)\ge F_h(A\cup B)+F_h(A\cap B)$. For countably many sets, replacing representatives changes the union only inside the union of their null sets. Endogenous deployment can change the response sets. Take a deterministic shock and one unit of a shared resource. Each class needs one unit to survive, and the deployment rule divides the unit equally among the deployed classes. Either single class covers the whole space. If both are deployed, each receives half a unit, so both fail. Actual coverage drops from one to zero, exhibiting the need for the deployment bridge.

<a id="TCA6.20-T-0464"></a>

## TCA6.20-T-0464 · Normalized selection gain and search factor for a uniform unique-answer task

Whole-theorem Lean verification

**Assumptions**

Fix the task, losses, and trial baseline. There is exactly one correct label among $n>1$ choices. The baseline is uniform and symmetric, wrong outcomes have equal loss, and there are no missing responses or execution errors. Let $p_\tau$ be the comparison success probability and $T_\tau^{try}$ the attempt-throughput ratio.

**Statement**

The normalized score is $\iota_\tau=(np_\tau-1)/(n-1)$. The selection-gain ratio is $\varsigma_\tau^{gain}=1+(n-1)\iota_\tau=np_\tau$, and the search factor is $a_\tau^{search}=T_\tau^{try}[1+(n-1)\iota_\tau]$.

**Proof**

The uniform baseline succeeds with probability $1/n$, so the possible improvement up to perfect selection is $1-1/n$. Divide the realized gain $p_\tau-1/n$ by that headroom to get the normalized score. The relative success probability is $p_\tau/(1/n)=np_\tau$. Multiplication by the attempt-throughput ratio gives the relative successful-attempt throughput. The normalization is undefined at $n=1$. Nonuniform baselines, multiple correct choices, asymmetric losses, missing responses, or execution errors require the general outcome operator. The normalized score is task-specific.

<a id="TCA6.20-T-0471"></a>

## TCA6.20-T-0471 · A global welfare potential under a common value unit and zero periods

Lean verification of the revised statement

**Assumptions**

Pull each account value line back to a common path-connected smooth domain, with transport and trivialization in a common scalar value unit. Fix weights $\alpha_i$ and define $\omega=\sum_i\alpha_i\widetilde\beta_i$ from the transported smooth one-forms. Assume that integrals of $\omega$ around all piecewise smooth closed paths vanish.

**Statement**

$W(x)=\int_{x_0}^x\omega$ is path independent and $dW=\omega$. On this domain the potential is unique up to a constant. It attains a maximum on a nonempty compact feasible set. On such a set the maximizer is unique if the set is convex and $W$ is strictly concave.

**Proof**

Two paths to $x$ concatenate, with one reversed, to a closed path. Their difference of integrals is zero. The difference quotient along each short coordinate segment converges to its component of $\omega$, giving $dW=\omega$. Two potentials with the same differential agree up to a constant by integration along paths. Vanishing periods already imply closedness, equivalently by small coordinate rectangles. Conversely, on a simply connected smooth domain, closedness gives vanishing periods by homotopy invariance and Stokes' theorem. Compactness gives attainment by continuity. With strict concavity, the midpoint of distinct maximizers would have strictly larger value. The potential describes a formal model under the stated weights and common units. Settlement and receipts require evidence of execution. A real-valued aggregate in general need not use a common monetary trivialization.

<a id="TCA6.20-T-0570"></a>

## TCA6.20-T-0570 · Optimal points and constrained feasible motion in a moving convex institutional domain

Reviewed mathematical proof

**Assumptions**

On a finite window let C(t)⊂ℝᵈ be nonempty compact convex and Lipschitz in Hausdorff distance. The objective W(t,x) is continuous on the graph and strictly concave on each slice, or the unique slice maximizer is established separately. Let v(t,x) be continuous and uniformly Lipschitz in x on a common bounded neighborhood, possibly depending on the maximizer. Start at x₀∈C(0).

**Statement**

The slice maximizer x⋆(t) exists uniquely and is continuous. There is one absolutely continuous feasible trajectory x(t)∈C(t) with v(t,x)−x′∈N_{C(t)}(x) almost everywhere. For a fixed set, x′=P_{T_C(x)}v. If C(t)=C₀+a(t) with a∈C¹, then x′=a′+P_{T_{C₀}(x−a)}(v−a′).

**Proof**

Compactness gives attainment and strict concavity gives uniqueness. Along t_j→t take a convergent subsequence of maximizers in the common bounded domain. Hausdorff continuity places its limit in C(t). Approximate every y∈C(t) by y_j∈C(t_j) and pass the maximizing inequality to the limit; uniqueness gives convergence of the full sequence. Set x_{j+1}=P_{C(t_{j+1})}[x_j+h v(t_j,x_j)]. The bound B on v and Hausdorff motion L_C h give |x_{j+1}−x_j|≤(2B+L_C)h by the projection distance and triangle inequality. Linear interpolants have uniformly convergent subsequences and bounded weak-* derivatives, with feasible limits by domain continuity. Projection optimality supplies discrete normal inequalities. Test them against P_{C(t_{j+1})}q for rational q, integrate against nonnegative time tests and pass to the limit using continuity of projection, uniform state convergence and weak-* derivative convergence. Projected rational points are dense on each slice, giving the normal inclusion almost everywhere. For two solutions, monotonicity of the normal cone and Lipschitz continuity of v give the squared-distance derivative ≤2L_v|x−y|², proving uniqueness. With a fixed domain, forward and backward difference quotients place both x′ and −x′ in the tangent cone. The normal term is orthogonal to x′, giving the tangent projection. Translation follows by y=x−a. For C(t)=[0,1−t], W=−(2−t−x)² and pursuit v=1−t−x, starting at the upper boundary makes the uncorrected tangent projection nonnegative and incapable of following shrinkage. The corrected motion x=1−t is feasible.

<a id="TCA6.20-T-0573"></a>

## TCA6.20-T-0573 · Finite score regret bounds FSD advantage within a fixed comparison set of lifetime laws

Reviewed mathematical proof

**Assumptions**

Before observing outcomes, fix a common termination object, comparison horizon, and comparable set $\mathcal F$ of nonnegative lifetime laws. A law may use $T=\infty$ for permanent survival. Actual execution and acceptance independently establish $F_{\rm real}\in\mathcal F$. At a common physical clock, write $S_F(u)=\Pr_F(T>u)$ and take a finite nonnegative measure $w$ that assigns positive mass to every nonempty open interval of $[0,\infty)$. Define $J_w(F)=\int S_F\,dw$ and assume the following score-regret bound over the same $\mathcal F$:
$$
\sup_{G\in\mathcal F}J_w(G)-J_w(F_{\rm real})\le\epsilon,\qquad\epsilon\ge0.
$$
Weak dominance means $S_G(u)\ge S_{F_{\rm real}}(u)$ for all $u\ge0$; strict dominance requires at least one strict inequality. The quantitative branch additionally requires $0\le H<\infty$, $m>0$, $L\ge0$, and the support, measure lower bound, and slope control stated above.

**Statement**

Under the frozen comparison contract below, every $G\in\mathcal F$ that weakly first-order stochastically dominates the actual law $F_{\rm real}$ satisfies
$$
\int [S_G(u)-S_{F_{\rm real}}(u)]\,w(du)\le\epsilon.
$$
At $\epsilon=0$, $F_{\rm real}$ lies on the FSD-nondominated frontier within $\mathcal F$. If all compared laws have support in $[0,H]$, $w(du)\ge m\,du$ on that interval with $m>0$, and the tail difference $D=S_G-S_{F_{\rm real}}$ for the given dominator is $L$-Lipschitz on $[0,H]$, then
$$
\sup_{u\ge0}D(u)\le\sqrt{2L\epsilon/m}.
$$
When $L=0$, the tail difference vanishes everywhere.

**Proof**

Given a weak dominator $G\in\mathcal F$, we have $D\ge0$. By linearity of integration and regret over that same comparison set,
$$
0\le\int D\,dw=J_w(G)-J_w(F_{\rm real})
\le\sup_{F\in\mathcal F}J_w(F)-J_w(F_{\rm real})\le\epsilon .
$$
If $D(u_0)>0$ at some horizon, right continuity of the tails gives an open interval $(u_0,u_0+\eta)$ on which the difference is at least $D(u_0)/2>0$. The interval has positive $w$ mass, so the integral is strictly positive. Zero regret therefore excludes every strict dominator in $\mathcal F$.

In the bounded-support branch, $D(H)=0$ and $D(u)=0$ for $u>H$. If $H=0$, the conclusion follows immediately. If $H>0$, Lipschitz continuity gives a maximizer $v$ on $[0,H]$, with maximum $d=D(v)\ge0$. When $L=0$, $D$ is constant and its terminal value is zero. When $L>0$ and $d>0$, $D(H)=0$ implies $d\le L(H-v)$ and hence $v+d/L\le H$. For $u\in[v,v+d/L]$, we have $D(u)\ge d-L(u-v)$. Thus
$$
\epsilon\ge\int D\,dw\ge m\int_v^{v+d/L}[d-L(u-v)]\,du
=\frac{m d^2}{2L}.
$$
Rearrangement yields the stated bound. The $d=0$ case satisfies it directly.

The constant is attained in a class allowing an atom at time zero. Choose $0<d\le1$ and $d/L\le H$, set $F_{\rm real}=\delta_0$ and $G=(1-d)\delta_0+d\,\operatorname{Unif}[0,d/L]$, and put $\mathcal F=\{F_{\rm real},G\}$. Let $w$ have density $m$ on $[0,H]$ and any strictly positive integrable density on $(H,\infty)$. Then $D(u)=(d-Lu)_+$ and the mass beyond $H$ makes no contribution to the difference. Taking $\epsilon=md^2/(2L)$ gives equality in the quantitative bound.

<a id="TCA6.20-T-0576"></a>

## TCA6.20-T-0576 · Interior interface optimality and sufficient conditions for an inverted U

Reviewed mathematical proof

**Assumptions**

Set $J(I)=\dot N(I)-C_{\mathrm{build}}(I)-C_{\mathrm{maint}}(I)$. For an interior gradient condition the terms are differentiable at the point and $I$ can vary in an open neighborhood. For the unique inverted-U branch additionally take a scalar compact interval $[I_-,I_+]$, a strictly concave continuously differentiable $J$, and positive left-end and negative right-end one-sided derivatives.

**Statement**

Every differentiable interior extremum satisfies $\nabla_I\dot N=\nabla_I C_{\mathrm{build}}+\nabla_I C_{\mathrm{maint}}$. Under the scalar concavity conditions the unique optimum is interior, with strict increase before it and strict decrease after it. Increasing generation benefit and strictly convex maintenance alone do not ensure an inverted U.

**Proof**

Local comparisons in the positive and negative coordinate directions give a zero interior gradient. The derivative of a differentiable concave function is nonincreasing. The opposite endpoint signs and continuity give an interior root. Two roots would make the derivative zero on the intervening interval, contradicting strict concavity. The signs are therefore positive and negative on the respective sides. For $I\ge0$ take $\dot N=I^3+I$, $C_{\mathrm{build}}=0$ and $C_{\mathrm{maint}}=I^2$. The generation benefit is strictly increasing and maintenance strictly convex, yet $J'(I)=3I^2-2I+1=3(I-1/3)^2+2/3>0$. Congestion or coordination must be sufficient to reverse the net marginal benefit to support a peak.

<a id="TCA6.20-T-0579"></a>

## TCA6.20-T-0579 · Area bounds and coordination thresholds for parallel similar fronts

Reviewed mathematical proof

**Assumptions**

Take $d\ge2$ and total occupied volume $V>0$. There are $m$ separated bodies whose exposed surfaces effectively contact resources. Each is a scaled copy of a reference body of finite positive volume $V_0$ and area $S_0$. Volumes $V_i>0$ sum to $V$. Also assume equal-volume deployment is feasible for each $m$ considered, with the same input per unit of effective area, and set net benefit $B(m)=\kappa m^a-cm^\gamma$, where $a=1/d$ and $c,\kappa,\gamma>0$.

**Statement**

$S_m=C\sum_i V_i^{1-1/d}\le C V^{1-1/d}m^{1/d}$ with $C=S_0/V_0^{1-1/d}$ and equality exactly at equal volumes. For $\gamma>a$, the unique positive-real maximizer is $m^*=(a\kappa/(\gamma c))^{1/(\gamma-a)}$. Project it to an admissible continuous interval $[1,M]$. For integer deployment compare just the integer candidates bracketing that projection. Strict incremental gain holds exactly when $c/\kappa<[(m+1)^a-m^a]/[(m+1)^\gamma-m^\gamma]$, and this ratio is strictly decreasing for $\gamma>a$. For $\gamma=a$, the sign of $\kappa-c$ gives the direction. For $\gamma<a$, an interior stationary point is a minimum. An optimum on a bounded interval is at an endpoint, while the benefit is unbounded with no capacity ceiling.

**Proof**

Scale by $r$ to multiply volume by $r^d$ and area by $r^{d-1}$. Jensen's inequality for the strictly concave $x^{1-1/d}$ gives the area bound and its equality condition. The derivative $B'(m)=m^{a-1}(a\kappa-\gamma c m^{\gamma-a})$ gives the three exponent cases and the continuous boundary conclusions. In the strictly unimodal case, integer values on each side are monotone, so the bracketing candidates or a boundary suffice. Subtract adjacent values to obtain the exact gain test. The ratio is $(a/\gamma)$ times the weighted average of $x^{a-\gamma}$ on $[m,m+1]$ with weight $x^{\gamma-1}$, so it decreases strictly across intervals when $\gamma>a$. A tie can occur only between adjacent maximizers. Administrative partition of a single unseparated front does not increase actual contact area. With $d=2,\kappa=1,c=10,\gamma=2$, benefit strictly decreases on $m\ge1$; an independent instance without coordination cost increases strictly. Actual area and costs require evidence on front-level volumes, exposure, effective resource flows, deployable capacity, and coordination and maintenance costs.

<a id="TCA6.20-T-0580"></a>

## TCA6.20-T-0580 · Elasticity at a causal speed cap and net outcomes after saturation

Reviewed mathematical proof

**Assumptions**

Freeze $v_c,M_R>0$ and $\eta>0$ and put $v_F(a)=\min\{v_c,M_Ra^\eta\}$ for $a>0$, with $a_c=(v_c/M_R)^{1/\eta}$. Let $q$ collect all other varying channels and let a complete, consistently scaled function $B(v,q)$ give the net outcome. The integral form additionally assumes absolutely continuous $q(a)$ and $C^1$ dependence of $B$ on $q$.

**Statement**

The log elasticity of speed is $\eta$ for $a<a_c$ and zero for $a>a_c$. At $a_c$ its left and right log slopes are $\eta$ and zero, there is no ordinary derivative, and the Clarke slope set is $[0,\eta]$. The net change between two saturated points is $B(v_c,q(a_2))-B(v_c,q(a_1))$. Under the smooth contract it equals $\int_{a_1}^{a_2}D_qB(v_c,q(a))q'(a)\,da$.

**Proof**

Write $x=\log a$ so that $\log v_F(e^x)=\min\{\log v_c,\log M_R+\eta x\}$. The affine pieces give the two slopes. The Clarke set at the junction is their closed convex hull. With $\eta=0$ speed is constant and the threshold formula degenerates. With $\eta<0$ the saturated side is reversed. Substituting the common speed $v_c$ gives the finite difference, and the chain rule for the absolutely continuous composition gives the integral. A nonnegative integrand that is positive on a set of positive measure suffices for strict gain. Any strict net change requires variation in at least one non-speed coordinate, without identifying which one. Systems with the same speed curve and actual TechCore history can hold all of $q$ fixed, or vary resource conversion and increase $B$. The saturation curve alone therefore cannot establish an extra gain or identify mediation. The physical window used to measure the speed threshold must match the measurements of goal selection, resources, capacity, and maintenance.

<a id="TCA6.20-T-0588"></a>

## TCA6.20-T-0588 · Order comparisons for saturation time and the active stationary law on a fixed platform

Reviewed mathematical proof

**Assumptions**

Fix $\Omega\in\mathbb N_{>0}$, platform and TechCore deduplication, with $a\ge1,\rho>0,c=a^{-\rho}$. The hard-boundary pure-birth chain starts at $j_0$, has rates $b_j=\Omega\Lambda(1-cj/\Omega)$ in the interior with $\Lambda>0$, and stops at capacity. The active birth–deactivation branch uses $B>0$ in place of $\Lambda$ and deactivation rates $dj$, $d>0$. Interior fluid equilibrium and linear noise require $Bc+d>B$. A Bass comparison separately supplies a dual-channel equation with $p>0,q\ge0$.

**Statement**

The normalized interior birth rate has slope $-\Lambda c$. Its left limit at capacity is $\Lambda(1-c)$, agreeing with zero only at $c=1$. Holding other parameters fixed, increasing $a$ stochastically shortens the time to capacity, strictly if the path visits a positive interior state. Starting at zero, the mean time is $H_\Omega/\Lambda$ for $a=1$ and tends to $-\log(1-c)/(c\Lambda)$ at fixed $a>1$ as capacity increases. A fixed ordering of Bass calendar inflections needs common calibration. The finite-capacity active stationary law increases in first-order stochastic order as $a$ or $B/d$ increases. A strict increase in $B/d$ strictly increases the mean, and a strict mean effect from $a$ requires $\Omega\ge2$. The interior equilibrium $\varphi=B/(Bc+d)$ increases in $a,B$ and decreases in $d$. Its OU variance $V=dB/(Bc+d)^2$ does not give the actual finite-chain variance.

**Proof**

The adjacent normalized birth-rate difference is $-\Lambda c/\Omega$. A separate gate $\ell(x)$ tending continuously to zero makes the gated rate vanish at capacity. Global monotonicity still depends on its shape, with a nonnegative nonincreasing $\ell$ sufficient. Use shared independent unit exponentials $E_j$. Time to capacity is $\sum_{j_0\le j<\Omega}E_j/b_j$. Increasing $a$ lowers $c$ and strictly decreases every affected waiting time at positive interior $j$. At $c=1$ the expectation from zero is a harmonic sum, and for fixed $c<1$ it is a Riemann sum for $\int_0^1 dx/[\Lambda(1-cx)]$.

Under the separate Bass contract $x'=(p+qx)(1-x)$, $x(0)=0$, one has $x''=(q-p-2qx)x'$. An interior inflection exists only for $q>p$, at $(q-p)/(2q)$. Separation gives $(p+qx)/(1-x)=p e^{(p+q)t}$, with left side $q$ at the inflection, so its calendar time is $\log(q/p)/(p+q)$. Rescaling both parameters alters calendar time without changing the inflection state. The affine branch has $x''=-\Lambda c\,x'$ and no interior inflection.

Zero edge flux in the finite active chain gives $\pi_{j+1}/\pi_j=B(\Omega-cj)/[d(j+1)]$. A parameter increase raises each adjacent ratio weakly. The normalized new-to-old mass ratio $R(j)$ is then nondecreasing. Under the old law $E_{\rm new}f-E_{\rm old}f=\operatorname{Cov}_{\rm old}(f,R)$. Twice this covariance is $E[(f(J)-f(J'))(R(J)-R(J'))]$ for independent old-law copies, nonnegative for nondecreasing $f$. For $f(j)=j$, a single strict adjacent change suffices for positive covariance because all states have positive mass. A strict change in $B/d$ affects all interior ratios, and a change in $a$ affects only ratios for $j>0$.

Writing $D=Bc+d$, the equilibrium derivatives are $\varphi_a=B^2\rho a^{-\rho-1}/D^2$, $\varphi_B=d/D^2$ and $\varphi_d=-B/D^2$. The equilibrium OU process has variance rate $2d\varphi$ and return rate $D$, giving $V=dB/D^2$. Its derivatives are $V_a=2dB^2\rho a^{-\rho-1}/D^3$, $V_B=d(d-Bc)/D^3$, and $V_d=B(Bc-d)/D^3$. At capacity one the actual stationary law is Bernoulli with parameter $B/(B+d)$, whose variance slope in $B$ changes sign at $B=d$. A4's qualified posting leaves the waiting rates free, including constant and increasing schedules. Empirical comparisons require matching exposure times, an independent measure or intervention on $a$, entries and deactivation events, and common shocks. Bass tests need external and internal channel records. The noise claim needs a common scale and repeated observations.

<a id="TCA6.20-T-0596"></a>

## TCA6.20-T-0596 · Bellman recursion and exact FSD pruning of finite-horizon executable lifetime laws

Reviewed mathematical proof

**Assumptions**

Use a finite history tree with finitely many actions and observable branches and nodes retaining histories needed for legality, transition laws and evaluation. Deterministic history policies can be pasted freely across observable branches using legal continuations. Fix the same termination subject and time unit. After action $a$, branch $z$ has given probability $p_z$ and a nondecreasing lifetime conversion $f_{h,a,z}$, with fixed terminal readouts where applicable.

**Statement**

$\mathcal L(h)=\bigcup_a\{\sum_z p_z(f_{h,a,z})_\#\mu_z:\mu_z\in\mathcal L(haz)\}$. Retaining only maximal FSD laws at each child and pruning strictly dominated laws at the parent gives exactly the frontier of the full feasible set.

**Proof**

A legal policy chooses $a$ and then the permitted continuation on each observed branch. Total probability gives the mixture. Conversely choose a witnessing policy for each child law and paste the legal choices to realize that mixture. Start at the terminal laws. Composing any bounded increasing test with a nondecreasing edge map preserves monotonicity, so pushforward preserves FSD. A mixture with fixed nonnegative probabilities preserves it too. Finiteness gives a maximal dominator for each removed child law, so replacing deleted terms weakly dominates every full-domain parent law by a retained one. A full-domain frontier law weakly dominated by a retained law must coincide with it. A retained frontier law strictly dominated in the full set would be strictly dominated by a retained law dominating its dominator, a contradiction. Induct over nodes. If $s_1<s_2$ and $f(s_1)>f(s_2)$, pruning the smaller of two point-mass child lifetimes on one branch loses the unique greatest parent law, so the monotone edge premise is needed in general.

<a id="TCA6.20-T-0628"></a>

## TCA6.20-T-0628 · The normal interior Ramsey–Cass–Koopmans consumption Euler equation

Reviewed mathematical proof

**Assumptions**

Use final economic accounts with $\dot K^E=Y^E(t,K^E)-C^E-\delta_E K^E$ and objective $\int_0^\infty e^{-\varrho t}u(C^E(t))dt$. Take $\varrho>0$, differentiable production, and CRRA utility for positive consumption with $u'(C)=C^{-\theta}$, $\theta>0$, including log utility at $\theta=1$. Consider a normal interior optimum to which the differentiable maximum principle applies.

**Statement**

The current-value costate $\lambda$ satisfies $u'(C^E)=\lambda$ and $\dot\lambda=(\varrho+\delta_E-Y^E_K)\lambda$, hence $\dot C^E/C^E=[Y^E_K-\delta_E-\varrho]/\theta$. These are necessary interior first-order conditions.

**Proof**

Write $\mathcal H=u(C^E)+\lambda(Y^E-C^E-\delta_E K^E)$. Normality sets the utility multiplier to one. Interior consumption gives $\partial_C\mathcal H=0$, and the current-value costate equation is $\dot\lambda=\varrho\lambda-\partial_K\mathcal H$. These give the two stated equations. Logarithmically differentiate $\lambda=(C^E)^{-\theta}$ to get $\dot\lambda/\lambda=-\theta\dot C^E/C^E$, and eliminate the costate. This necessity does not select optimal initial consumption or settle the terminal condition. Sufficiency requires checking feasibility, concavity and the appropriate infinite-horizon transversality. Corners use their own inequalities and multipliers. The quantities $K^E,Y^E,C^E$ belong to the final $\pi_E$ accounts, and discounted utility is the specified economic objective. The frozen $T_0$ survival order has its own definition.

<a id="TCA6.20-T-0642"></a>

## TCA6.20-T-0642 · Shortest first passage and the survival FSD frontier can select different policies

Reviewed mathematical proof

**Assumptions**

On a common information, resource and clock contract and full candidate path set, compare lifetimes of the same terminal subject with the frozen first hit $\tau_{\mathcal U}(\Gamma)=\inf\{t:M_t(\Gamma)=M_{\mathcal U}\}$. A shortest witness requires an attained minimum.

**Statement**

Shortest first passage need not imply survival FSD nondominance, and FSD nondominance need not imply shortest first passage. A bridge preserving the first-hit order at every candidate and horizon licenses the corresponding one-way implication.

**Proof**

Use an executable model with two paths. A hits at time one and terminates at two. B hits at time two and terminates at three. Keep the target, termination rule, clock and resource contract common. A is uniquely fastest, while B's lifetime tail is never lower and is strictly higher at $2\le t<3$. Hence A is dominated and B is nondominated. B is not fastest, so the same model refutes both general directions. With a whole-domain order bridge, the shortest witness's weak comparisons can each be transported to survival-tail comparisons, giving the one-way result.

<a id="TCA6.20-T-0643"></a>

## TCA6.20-T-0643 · An attained shortest first hit gives a greatest FSD class under whole-domain monotonicity

Reviewed mathematical proof

**Assumptions**

Fix a candidate domain $\mathcal P$ with the same resources, information, clock, outcome type and termination subject. First-hit times $\tau_\mathcal U(\Gamma)=\inf\{t:M_t(\Gamma)=M_{\mathcal U}\}$ are well-defined and finite and the minimum is attained. Assume $\tau_\mathcal U(\Gamma_1)\le\tau_\mathcal U(\Gamma_2)\Rightarrow S_{\Gamma_1}(t)\ge S_{\Gamma_2}(t)$ for every horizon $t$ and every candidate pair.

**Statement**

Each shortest-hit candidate is FSD-nondominated and attains the greatest lifetime-law class. Tied shortest-hit candidates have equal lifetime marginals.

**Proof**

A minimizer has first-hit time at most every candidate's. The bridge gives all weak tail inequalities at once, hence dominance over the other classes. For tied hit times apply the bridge in both directions to get equal tails and therefore equal lifetime laws. Without attainment, times $\tau_i=1+1/i$ with lifetimes $5-\tau_i$ have hits before termination and obey the monotone bridge but have no fastest witness. Even with the bridge the reverse implication can fail: two distinct hit times with identical lifetime laws put both candidates in the greatest lifetime class.

<a id="TCA6.20-T-0657"></a>

## TCA6.20-T-0657 · First-order stochastic dominance is a partial order on common lifetime laws

Reviewed mathematical proof

**Assumptions**

Compare real-valued lifetime laws in a common distribution space, identifying equal probability laws. Write $D\succeq_{\rm FSD}D'$ when $P_D(T\ge t)\ge P_{D'}(T\ge t)$ for every real threshold $t$.

**Statement**

$\succeq_{\rm FSD}$ is reflexive, transitive and antisymmetric on laws, hence a partial order. Its pullback to policies inducing those laws is generally a preorder.

**Proof**

Pointwise equality gives reflexivity and chaining pointwise inequalities gives transitivity. Dominance in both directions gives equality of the probabilities of all closed upper half-lines. Those half-lines are closed under intersection and generate the Borel sigma-field, so they determine the probability law. Two distinct policies may both produce lifetime one, giving mutual dominance without equality of the policies.

<a id="TCA6.20-T-0658"></a>

## TCA6.20-T-0658 · Nonempty maximal frontier of a compact reachable outcome space

Reviewed mathematical proof

**Assumptions**

At fixed environment $q_i$ the admissible route set $\mathcal F_i(q_i)$ is nonempty and compact, its outcome map $\mathsf O_i$ is continuous, and the outcome partial order has a closed graph. Alternatively assume directly that the reachable image is nonempty and each chain in it has an upper bound in the image.

**Statement**

The reachable frontier $\operatorname{Front}(i;q_i)$ is nonempty. In particular a finite nonempty route set needs only the specified outcome order.

**Proof**

Set $Y=\mathsf O_i[\mathcal F_i(q_i)]$, a nonempty compact image. For each chain element $y$, its upper cone $\{z\in Y:y\preceq z\}$ is closed. Among any finite subfamily the greatest of the corresponding chain elements belongs to every cone in that subfamily. Compactness gives a common point of all cones and hence a chain upper bound. Zorn's lemma gives a maximal element. The direct upper-bound premise permits starting at that step. In a finite set strict ascents terminate at a maximal element. Maximality does not guarantee a greatest outcome dominating every other one. The ordinary order on the natural numbers has no maximal element. When attainable routes only approach a resource limit, distinguish a supremum from an attained route.

<a id="TCA6.20-T-0660"></a>

## TCA6.20-T-0660 · Weak monotonicity of fusion capability when old routes and outcomes remain usable

Reviewed mathematical proof

**Assumptions**

Under the same goal, environment and FSD comparison contract, old admissible routes $\Pi_A$ embed into fusion routes $\Pi_{A\boxtimes B}$. The embedding preserves resource and goal admissibility and each old route's outcome in the common comparison space. Fusion does not force the use of $B$, so the old witnesses remain executable. Capability $\mathfrak K$ is the down-closure of reachable outcomes satisfying the goal.

**Statement**

In the common outcome space, $\mathfrak K_A\subseteq\mathfrak K_{A\boxtimes B}$. For different original domains, express the same inclusion under the declared order-preserving outcome embedding.

**Proof**

For any old capability outcome $y$, a qualifying old route yields an outcome $z\succeq y$. Route embedding supplies a qualified witness in the fused domain with the same $z$ or its common outcome representation. Downward closure puts $y$ in the fused capability. With an outcome embedding, monotonicity transports $z\succeq y$. If fusion forces the shared use of a unique resource slot and the old route needs that entire slot, keeping its label does not give an execution or preserve its outcome. Competition for resources, added attack surface, or irreversible compatibility burdens require renewed checks of feasibility.

<a id="TCA6.20-T-0662"></a>

## TCA6.20-T-0662 · Nondecreasing utility preserves first-order stochastic dominance

Reviewed mathematical proof

**Assumptions**

Take real outcome laws $D,D'$ on the same space and a common Borel nondecreasing utility $u_i$ with well-defined expectations, possibly extended real values, excluding indeterminate infinity subtraction. Write $U_i(D)=E_Du_i(T)$.

**Statement**

$D\succeq_{\rm FSD}D'$ implies $U_i(D)\ge U_i(D')$. A comparison for one utility generally does not imply FSD in reverse.

**Proof**

FSD gives $F_D(t)\le F_{D'}(t)$ for each cumulative distribution threshold, hence $F_D^{-1}(p)\ge F_{D'}^{-1}(p)$ for generalized quantiles at $0<p<1$. Apply both quantiles to the same uniform random variable to get the desired marginals with samplewise order. The common nondecreasing utility preserves the order and expectations give the conclusion. For a converse counterexample compare lifetime one with a law equally likely to be zero or three. Under $u(t)=t$ the latter has larger mean $3/2$, but its survival tail is smaller for $0<t<1$. The two tails cross.

<a id="TCA6.20-T-0663"></a>

## TCA6.20-T-0663 · Same-endpoint addition and removal identity and historical asymmetry

Reviewed mathematical proof

**Assumptions**

Use a scalar set value $v$ on a fixed background and let $i\in T$. For a background $S$ without $i$, define addition gain $m_i(S)=v(S\cup\{i\})-v(S)$ and static removal loss $\ell_i(T)=v(T)-v(T\setminus\{i\})$.

**Statement**

$\ell_i(T)=m_i(T\setminus\{i\})$. To identify historical addition and actual removal losses automatically, compare the same two endpoints under the same value contract. A changed post-removal background can destroy equality.

**Proof**

Put $S=T\setminus\{i\}$ so $S\cup\{i\}=T$, yielding the identity. The signed change for removal is the negative of the addition gain. Under historical addition and subsequent removal, the starting and final backgrounds can be $s_0$ and $s_1$. The differences then use $v(\text{assembly})-v(s_0)$ and $v(\text{assembly})-v(s_1)$. Learning, sunk integration, policy lock-in, or environmental feedback can change the background. For example let the starting value be five, assembled value eight, and post-removal value four because the assembly leaves a permanent hole. Addition gains three and removal loses four. Restoring the original endpoints under the same contract warrants the static comparison.

<a id="TCA6.20-T-0665"></a>

## TCA6.20-T-0665 · Transitive capability dominance and its partial-order quotient

Reviewed mathematical proof

**Assumptions**

Fix the same goals, comparable resource environments, and common FSD outcome type. For system $S$, let $\mathfrak K_S$ be the FSD down-closure of reachable goal-compatible outcomes, compared separately at each shared environment when applicable. Define $A\succeq_{\mathfrak K}B$ by $\mathfrak K_B\subseteq\mathfrak K_A$.

**Statement**

Capability dominance is a preorder of systems. $A\succeq_{\mathfrak K}B$ and $B\succeq_{\mathfrak K}C$ imply $A\succeq_{\mathfrak K}C$. Identifying systems with equal down-closures yields a partial order.

**Proof**

Self-inclusion proves reflexivity. The two inclusions $\mathfrak K_C\subseteq\mathfrak K_B\subseteq\mathfrak K_A$ compose in every environment. In witness terms each $C$ outcome has a weak upper witness in $B$, which has one in $A$. FSD transitivity gives the required witness in $A$. Mutual inclusion is precisely equality of down-closures, making the relation on the quotient antisymmetric and representative-independent. Structurally distinct systems can have the same reachable laws, so mutual capability dominance does not identify the underlying systems.

<a id="TCA6.20-T-0666"></a>

## TCA6.20-T-0666 · Local-optimum factorization in an exact product model

Reviewed mathematical proof

**Assumptions**

Under the declared identification let the joint feasible route space be exactly $\mathcal F_A\times\mathcal F_B$ and the joint outcome order exactly the coordinatewise product of the local orders. The source contract additionally specifies no new cross-group routes, no shared resources, no externalities, no common-cause failures, and no information coupling. Every future interface value is included in its local outcome coordinate, and fusion maps are monotone and associative. The proof directly uses exact product feasibility and product order.

**Statement**

Under this identification $\operatorname{Opt}(A\boxtimes B)=\operatorname{Opt}(A)\times\operatorname{Opt}(B)$, where optimal routes are nondominated maximal routes.

**Proof**

If a joint maximal pair $(a,b)$ has a nonmaximal first coordinate, choose a strictly better local route $a'$. Product feasibility makes $(a',b)$ feasible, and the product order makes it a strict improvement, a contradiction. The second coordinate is analogous. Conversely, when both local coordinates are maximal, a strict joint improvement would need weak improvement in both and strict improvement in at least one, another contradiction. The two inclusions follow. Mere monotonicity of fusion does not establish the product order. For example each side can locally choose zero or one, but a single shared resource permits only one side to choose one. The pair of local optima $(1,1)$ is infeasible, and the joint frontier is $(1,0),(0,1)$.

<a id="TCA6.20-T-0669"></a>

## TCA6.20-T-0669 · Path independence of maximal choice under bare union in a fixed finite poset

Reviewed mathematical proof

**Assumptions**

Freeze a finite poset $P$ and take $X,Y\subseteq P$. Set $\operatorname{Ch}(X)=\operatorname{Max}_P(X)$. Combining alternatives uses only set union and keeps the same order.

**Statement**

$\operatorname{Ch}(X\cup Y)=\operatorname{Ch}(\operatorname{Ch}(X)\cup\operatorname{Ch}(Y))$.

**Proof**

Put $Z=\operatorname{Ch}(X)\cup\operatorname{Ch}(Y)$. A maximal point of the full union is maximal in each constituent containing it, so belongs to $Z$ and remains maximal there. Conversely, if a point $z\in Z$ has a strict dominator in the full union, ascend from that dominator within its constituent along a finite strict chain to a maximal $z'$. By transitivity $z'$ still strictly dominates $z$, and $z'\in Z$. Thus $z$ fails maximality in $Z$. The two directions give equality. If fusion adds cross-group routes, shared constraints change the order, or outcome coordinates omit future interface value, the bare-union and common-order conditions need to be established again.

<a id="TCA6.20-T-0673"></a>

## TCA6.20-T-0673 · Contextual preorder and fusion monotonicity on a common admissible test family

Reviewed mathematical proof

**Assumptions**

Fix a shared goal card, admissible embeddings, and a common context family $\mathcal X$. For each compared object $A$, every test $Y\in\mathcal X$ admits $Y\boxtimes A$, and the capabilities $K(Y\boxtimes A)$ are comparable in that test's common outcome space. Left multiplication by a fixed $X$ additionally requires admissibility and membership in $\mathcal X$ of each composite test $Y\boxtimes X$ and associative identifications preserving capabilities and their embeddings.

**Statement**

Define $A\preceq_{\rm ctx}B$ by $K(Y\boxtimes A)\subseteq K(Y\boxtimes B)$ for every $Y\in\mathcal X$. This is a preorder. Any $X$ satisfying the composition contract preserves it, so $X\boxtimes A\preceq_{\rm ctx}X\boxtimes B$.

**Proof**

Inclusion is reflexive and transitive in every context, and the common test domain permits the two comparisons to compose pointwise. For any test $Y$ after fusion, associativity identifies $Y\boxtimes(X\boxtimes A)$ with $(Y\boxtimes X)\boxtimes A$, and likewise for $B$. The composite test is admissible and in the original family, and the original comparison on it transports to the desired inclusion. If the composite is inadmissible, the comparison is certified only over the closed part of the test family. Using different shared tests for each pair can also break transitivity. Let one test give $A$ a strict superset of $C$’s capability set and be admissible for both but inadmissible for $B$, while another test gives all three equal capabilities. The first two pairwise comparisons do not constrain the distinguishing test. Pruning future routes by this preorder requires including each affected context in the verified domain.

<a id="TCA6.20-T-0675"></a>

## TCA6.20-T-0675 · Scalar Shapley efficiency and decomposition by interaction dividends

Reviewed mathematical proof

**Assumptions**

Fix a finite player set $N$ and an authorized real-valued game $v:2^N\to\mathbb R$. Let $\delta_v(T)=\sum_{S\subseteq T}(-1)^{|T|-|S|}v(S)$.

**Statement**

If $P_i$ is the predecessor set of $i$ in a uniform random permutation, then $\phi_i=E[v(P_i\cup\{i\})-v(P_i)]=\sum_{S\subseteq N\setminus\{i\}}\frac{|S|!(|N|-|S|-1)!}{|N|!}[v(S\cup\{i\})-v(S)]=\sum_{T\ni i}\delta_v(T)/|T|$, and $\sum_i\phi_i=v(N)-v(\varnothing)$.

**Proof**

There are $|S|!(|N|-|S|-1)!$ permutations with $P_i=S$, giving the coefficient. For each permutation the successive marginals telescope to $v(N)-v(\varnothing)$. Boolean inversion also yields $v(S)=\sum_{T\subseteq S}\delta_v(T)$. A dividend for $T$ containing $i$ appears in the marginal exactly when $i$ is last among $T$, an event of probability $1/|T|$. Terms lacking $i$ cancel. Expectation gives the decomposition. These are frozen scalar contributions. Causal attribution and actual removal need their own premises.

<a id="TCA6.20-T-0676"></a>

## TCA6.20-T-0676 · Expected option marginal and interface option value under a common background law

Reviewed mathematical proof

**Assumptions**

Fix a scalar game $v$ on finite $N$ and $i\notin S$. The future background is $S\cup R$ with $R\subseteq N\setminus(S\cup\{i\})$ almost surely. Remove $i$ in advance if it appears in the raw arrival record. Use the same feasible background distribution with and without the option.

**Statement**

The expected option gain is $\mathbb E_R[m_i(S\cup R)]$, where $m_i(B)=v(B\cup\{i\})-v(B)$. Put $\operatorname{OV}_i(S)=\mathbb E_R[m_i(S\cup R)]-m_i(S)$. It is nonnegative for supermodular $v$ and nonpositive for submodular $v$.

**Proof**

Condition on a fixed background. The difference between using and omitting the option is its marginal on that background, and a common law permits taking the expectation. Since $S\subseteq S\cup R$ and neither contains $i$, supermodularity increases the marginal while submodularity decreases it. Integration gives the signs. If the option changes the background law to $\mu_1$ or $\mu_0$, decomposing the comparison gives $\int m_i(B)d\mu_1+\int v(B)d(\mu_1-\mu_0)$, with an extra distribution-shift term. Retention costs and interface survival use the application contract.

<a id="TCA6.20-T-0677"></a>

## TCA6.20-T-0677 · Greedy approximation for a uniform-cost monotone submodular budget

Reviewed mathematical proof

**Assumptions**

Use a finite ground set, $1\le k\le|N|$, and allow any at most $k$ equal-cost choices. The function $v$ is monotone submodular with $v(\varnothing)=0$. Start empty and greedily add an element of greatest current marginal.

**Statement**

$v(G_k)\ge[1-(1-1/k)^k]v(OPT)\ge(1-e^{-1})v(OPT)$. For an unnormalized function apply the bound to $v-v(\varnothing)$.

**Proof**

At $j<k$, monotonicity yields $v(OPT)-v(G_j)\le v(G_j\cup OPT)-v(G_j)$. Add $OPT\setminus G_j$ one at a time. Submodularity bounds each added marginal by its marginal at $G_j$, and there are at most $k$ of them. The greedy step therefore closes at least $1/k$ of the gap. Iteration leaves at most $(1-1/k)^kv(OPT)$, and $1-1/k\le e^{-1/k}$ gives the final bound. With complementary threshold benefits two jointly required options can give one and all other options zero. With two dummy options and budget two, zero marginal ties can send greedy to both dummies, losing the full joint benefit.

<a id="TCA6.20-T-0678"></a>

## TCA6.20-T-0678 · Uniform perturbation bounds for Shapley values and interaction dividends

Reviewed mathematical proof

**Assumptions**

Let $v,\tilde v$ be scalar games on the same finite ground set with $\sup_S|v(S)-\tilde v(S)|\le\varepsilon$. Use the same Shapley permutation weights and Boolean-inversion dividends.

**Statement**

$|\phi_i(v)-\phi_i(\tilde v)|\le2\varepsilon$ and $|\delta_v(T)-\delta_{\tilde v}(T)|\le2^{|T|}\varepsilon$. Both are attainable in general scalar games.

**Proof**

Each permutation marginal compares two function values, so its perturbation is at most $2\varepsilon$ in absolute value. Averaging preserves the bound. Assign errors $+\varepsilon$ to sets containing $i$ and $-\varepsilon$ to the others to attain it. For fixed $T$, its dividend is an alternating sum of $2^{|T|}$ terms with unit absolute coefficients, giving the second bound by the triangle inequality. Errors $\varepsilon(-1)^{|T|-|S|}$ on $S\subseteq T$ make every summand have the same sign and attain it.

<a id="TCA6.20-T-0681"></a>

## TCA6.20-T-0681 · Reachable capability inclusion under free disposal

Reviewed mathematical proof

**Assumptions**

Let specifications $S\subseteq T$ use the same environment and outcome map. Every old policy remains feasible, extra components can be ignored at no cost, and there is no mandatory migration, crowding, enlarged exposure surface or added common risk.

**Statement**

$\mathcal V(S)\subseteq\mathcal V(T)$.

**Proof**

Take any old reachable outcome and its witnessing policy. Run that policy under $T$, ignoring $T\setminus S$. The frozen environment and readout give the same outcome. This transfers each witness and proves inclusion. Mandatory migration to an incompatible protocol can remove old policies. For example the old component alone delivers A, but the required new component permits only B. In that case additions and losses require separate accounting.

<a id="TCA6.20-T-0682"></a>

## TCA6.20-T-0682 · Nonnegative substitute coverage is monotone submodular

Reviewed mathematical proof

**Assumptions**

Take finitely many benchmarks $q$ with weights $w_q\ge0$. A fixed benchmark is covered by any one component of its substitute set $R_q$. Let $v(S)=\sum_qw_q\mathbf1\{S\cap R_q\ne\varnothing\}$.

**Statement**

$v$ is monotone submodular, so $m_i(S)\ge m_i(T)$ for $S\subseteq T,i\notin T$.

**Proof**

Adding elements weakly expands coverage, and nonnegative weights give monotonicity. The marginal of $i$ counts only benchmarks with $i\in R_q$ that the background has not yet covered. This set shrinks from $S$ to $T$, so the weighted marginal cannot increase. A single negative-weight benchmark with two substitutes has negative first marginal and zero marginal when the other substitute is present, refuting the bound without nonnegative weights.

<a id="TCA6.20-T-0683"></a>

## TCA6.20-T-0683 · Nonnegative all-prerequisite values are monotone supermodular

Reviewed mathematical proof

**Assumptions**

Use finitely many benchmarks $q$ with weights $w_q\ge0$. A term is realized only when its fixed prerequisite set $R_q$ is present. Let $v(S)=\sum_qw_q\mathbf1\{R_q\subseteq S\}$.

**Statement**

$v$ is monotone supermodular, so $m_i(S)\le m_i(T)$ for $S\subseteq T,i\notin T$.

**Proof**

Once a prerequisite set is complete it stays complete under enlargement, giving monotonicity. For any $q$, a unit marginal for $i$ means $i\in R_q$ and all of $R_q\setminus\{i\}$ are already present. Enlarging the background without adding $i$ preserves those conditions, hence its marginal remains one. A zero marginal is at most the new marginal. Summing with nonnegative weights gives supermodularity. With a negative-weight item requiring two complementary components, adding one to the empty background has zero value, but adding it with the other present gives a negative marginal and reverses the order.

<a id="TCA6.20-T-0688"></a>

## TCA6.20-T-0688 · Strict incentives for witness-backed capability reporting

Whole-theorem Lean verification

**Assumptions**

Represent a reported route by (π,D̂_π,w_π), where w_π witnesses the interface, resources, information and realization. Each feasible misreport about route i has expected gain g_i≤G_i, a common effective detection probability p_i∈(0,1], and enforceable net penalty L_i on detection. Compare deviations by expected net gain.

**Statement**

If p_iL_i>G_i, every feasible misreport has strictly negative expected net gain. If a feasible misreport attains G_i, the condition is also necessary for strict deterrence of all misreports. A nominal penalty satisfying L_i>G_i alone is insufficient.

**Proof**

The expected net gain is g_i−p_iL_i≤G_i−p_iL_i<0. If a feasible deviation attains G_i, substituting it into strict deterrence gives the converse. With G_i=1, p_i=1/4, L_i=2, and feasible g_i=1, the nominal penalty exceeds the gain but expected net gain is 1/2. If G_i is only a loose bound, actual feasible gains can all be below p_iL_i even when the bound is not. Omitted routes require omission-specific audit or exploration.

<a id="TCA6.20-T-0689"></a>

## TCA6.20-T-0689 · A countable threshold family exactly represents first-order stochastic dominance

Reviewed mathematical proof

**Assumptions**

D₁,D₂ are nonnegative lifetime laws on the same outcome scope, with S_D(t)=P_D(T>t). Use all nonnegative rational thresholds q.

**Statement**

D₂⪰FSD D₁ exactly when E_{D₂}1_{T>q}≥E_{D₁}1_{T>q} for every q∈ℚ_+.

**Proof**

The indicator expectation is the survival probability at that threshold, so dominance implies every rational comparison. Conversely, for any real t≥0 choose q_n↓t with q_n>t. The events {T>q_n} increase to {T>t}, so continuity from below gives S_D(q_n)↑S_D(t). Take limits in the inequalities for q_n. Both nonnegative lifetime laws have the same survival at negative thresholds. The countable family still uses infinitely many readouts.

<a id="TCA6.20-T-0691"></a>

## TCA6.20-T-0691 · Finite lattice operations on real laws of a common type

Reviewed mathematical proof

**Assumptions**

Compare probability laws on a common real outcome scope, with the FSD order reversing the pointwise CDF order. The lattice operations are in the space of all laws of that type.

**Statement**

The CDF of D∨E is min(F_D,F_E), and the CDF of D∧E is max(F_D,F_E). They are the least upper bound and greatest lower bound, respectively. The finite lattice operations are distributive.

**Proof**

Both pointwise envelopes are nondecreasing and right-continuous, with the limiting values zero and one at the ends. They are valid CDFs. The CDF of any common upper bound must lie at or below both original CDFs, hence at or below their minimum. The reversed order makes the law corresponding to the minimum the least upper bound. The parallel argument uses the maximum for the greatest lower bound. Apply the distributive identities for min/max on the real line pointwise. Arbitrary envelopes may need right-continuous regularization. An upper bound in the comparison lattice still needs an implementable policy witness to belong to a reachable set.

<a id="TCA6.20-T-0692"></a>

## TCA6.20-T-0692 · All capability downsets form a complete frame

Reviewed mathematical proof

**Assumptions**

Let P be any poset. Let Down(P) be the set of all downsets ordered by inclusion. A set D is downward closed when x∈D and y≤x imply y∈D.

**Statement**

In Down(P) arbitrary joins are unions and arbitrary meets are intersections. Finite meets distribute over arbitrary joins, so Down(P) is a complete frame.

**Proof**

If a point is in the union, it belongs to some member downset and every smaller point belongs to that member. If it is in the intersection, it and every smaller point belong to all members. Inclusion then gives the universal properties of union and intersection. Empty families give ∅ and P. An element lies in C∩⋃_jD_j exactly when it lies in C and at least one D_j, which is membership in ⋃_j(C∩D_j). If topological closure is required too, arbitrary joins generally use the closed downset hull.

<a id="TCA6.20-T-0693"></a>

## TCA6.20-T-0693 · Closed capability downsets form a complete Moore lattice

Reviewed mathematical proof

**Assumptions**

Fix a topology on the FSD poset P, and order the collection CD of all topologically closed downsets by inclusion.

**Statement**

The meet of any family {J_a}⊆CD is its intersection. The join is the intersection of all closed downsets containing ⋃_aJ_a. Thus CD is a complete Moore lattice.

**Proof**

Both P and ∅ are closed downsets, and the intersection of any family preserves both properties. The intersection has the inclusion property of the greatest lower bound. The family of closed downsets containing ⋃_aJ_a is nonempty because it contains P. Its intersection is a closed downset containing each J_a, and it is contained in every closed common upper bound. This gives the least upper bound and imposes both closure conditions simultaneously. Ordinary topological closure or an unverified interchange of the two closure operators does not replace this construction.

<a id="TCA6.20-T-0695"></a>

## TCA6.20-T-0695 · The first-order stochastic dominance graph is weakly closed

Reviewed mathematical proof

**Assumptions**

Real probability laws D_n,E_n of a common outcome type converge weakly to D,E, respectively, and D_n⪰FSD E_n for every n.

**Statement**

D⪰FSD E. Consequently the FSD order graph is closed in the product weak topology on real probability laws.

**Proof**

At a common continuity point t of F_D and F_E, weak convergence gives F_{D_n}(t)→F_D(t) and F_{E_n}(t)→F_E(t). Pass to the limit in F_{D_n}(t)≤F_{E_n}(t). The two discontinuity sets have countable union, so every threshold x can be approached from above by common continuity points. Right continuity extends the inequality to x. The weak topology on real probability laws and its finite product are metrizable, so sequential closedness is closedness.

<a id="TCA6.20-T-0696"></a>

## TCA6.20-T-0696 · A maximal frontier covers a compact reachable set of laws

Reviewed mathematical proof

**Assumptions**

Let the reachable set 𝒟 of common-type outcome laws be nonempty and compact, with a closed FSD order graph in the given topology.

**Statement**

For every D∈𝒟, there is an FSD-maximal M∈𝒟 with M⪰FSD D.

**Proof**

The upper section U_D={E∈𝒟:E⪰FSD D} contains D and is closed by the graph assumption, hence compact. For any chain in U_D, its members' upper sections in U_D are nonempty and closed. Each finite subfamily has nonempty intersection because the largest among its chain elements is in that intersection. Compactness gives an upper bound for the whole chain. Zorn’s lemma gives a maximal M in U_D. If an element of 𝒟 strictly dominated M, transitivity would put it in U_D, contradicting maximality. The noncompact set {δ_t:0<t<1} of deterministic lifetimes has no maximal member.

<a id="TCA6.20-T-0697"></a>

## TCA6.20-T-0697 · Directed distance excess characterizes capability-set inclusion

Reviewed mathematical proof

**Assumptions**

Let J₁,J₂ be nonempty closed capability sets in a fixed metric space of common-type outcome laws. The original directed Hausdorff setup additionally uses compact sets. Set e_H(J₁,J₂)=sup_{D∈J₁}inf_{E∈J₂}d(D,E), with extended values allowed generally.

**Statement**

J₁⊆J₂ exactly when e_H(J₁,J₂)=0. The equivalence only requires J₁ nonempty and J₂ nonempty and closed.

**Proof**

Under inclusion choose E=D for each D, giving zero distance. Conversely all point-to-set distances are nonnegative, so if their supremum is zero, each is zero. Pick E_n∈J₂ with d(D,E_n)→0. Closedness gives D∈J₂. Without closedness, J₁={0} and J₂=(0,1) in ℝ give zero excess without inclusion. When J₁⊆J₂ is known, the reversed excess measures geometric expansion.

<a id="TCA6.20-T-0698"></a>

## TCA6.20-T-0698 · A directed violation measure for first-order stochastic dominance

Reviewed mathematical proof

**Assumptions**

Let D₁,D₂,D₃ share a nonnegative lifetime outcome scope, with S_D(t)=P_D(T>t). Define δ⁻(E,D)=sup_{t≥0}[S_D(t)−S_E(t)]_+.

**Statement**

δ⁻(D₂,D₁)=0 exactly when D₂⪰FSD D₁. Also δ⁻(D₃,D₁)≤δ⁻(D₃,D₂)+δ⁻(D₂,D₁).

**Proof**

A supremum of nonnegative terms is zero exactly when S_{D₁}−S_{D₂}≤0 at every threshold, which is FSD. At each threshold decompose S_{D₁}−S_{D₃} into (S_{D₁}−S_{D₂})+(S_{D₂}−S_{D₃}) and use [a+b]_+≤[a]_++[b]_+. The supremum on the left is bounded by the sum of the two separate suprema on the right.

<a id="TCA6.20-T-0699"></a>

## TCA6.20-T-0699 · Capability coverage violation for a compact set of laws

Reviewed mathematical proof

**Assumptions**

Let A,B be nonempty sets of nonnegative lifetime laws of a common type, with B compact in the Kolmogorov distance d_K(D,E)=sup_t|F_D(t)−F_E(t)|. Set e₁(A,B)=sup_{D∈A}inf_{E∈B}δ⁻(E,D), where δ⁻(E,D)=sup_t[S_D(t)−S_E(t)]_+.

**Statement**

e₁(A,B)=0 exactly when for every D∈A there is E∈B with E⪰FSD D. The covering E may vary with D and works across every threshold for its D.

**Proof**

Fix D. The 1-Lipschitz property of the positive part and the supremum inequality give |δ⁻(E,D)−δ⁻(E′,D)|≤d_K(E,E′). The inner infimum is attained on compact B. If the outer supremum is zero, all nonnegative inner values are zero, so an attaining law gives FSD by the zero-violation characterization. Conversely a zero-violation witness for each D makes the supremum zero. Attainment matters. Take A={D} for uniform D on [0,1] and B={E_n:n≥2}, where E_n=(1−1/n)D+(1/n)δ₀. For t≥0, S_{E_n}(t)=(1−1/n)S_D(t), and S_D(0)=1. Thus δ⁻(E_n,D)=1/n, so no E_n dominates D, yet e₁=0.

<a id="TCA6.20-T-0700"></a>

## TCA6.20-T-0700 · Support-function representation of closed convex coordinatewise downsets

Reviewed mathematical proof

**Assumptions**

Let K₁,K₂⊆ℝ^m be nonempty, closed, convex, and downward closed in the coordinatewise order of all ℝ^m. For w≥0 set h_K(w)=sup_{x∈K}wᵀx, allowing the explicit value +∞.

**Statement**

K₁⊆K₂ exactly when h_{K₁}(w)≤h_{K₂}(w) for every w≥0.

**Proof**

A larger set has a weakly larger supremum. Conversely, if x∈K₁∖K₂, strict separation from the nonempty closed convex set gives w≠0 with wᵀx>sup_{y∈K₂}wᵀy. If w_j<0, then for any y∈K₂, downward closure gives y−te_j∈K₂ for all t≥0, with wᵀ(y−te_j)→∞, a contradiction. Hence w≥0 and h_{K₁}(w)≥wᵀx>h_{K₂}(w), contradicting the assumed inequalities. The closed convex scope matters because a set and its closed convex hull have the same support function.

<a id="TCA6.20-T-0701"></a>

## TCA6.20-T-0701 · Convexification of outcome laws by implementable ex ante randomization

Reviewed mathematical proof

**Assumptions**

Let π₁,π₂ be feasible policies of a common outcome type. Before execution, draw a legally permitted Z∼Bernoulli(λ) independently of future shocks, with 0≤λ≤1. Execute π₁ in full if Z=1 and π₂ in full if Z=0. The lottery and its whole-policy branches must be feasible under the original budget, information and resource rules, with no shared ex post resource constraint altering branch execution.

**Statement**

The lottery policy π_Z has law λD_{π₁}+(1−λ)D_{π₂}. If the feasible class is closed under all such binary lotteries, its reachable law set is convex.

**Proof**

For any Borel outcome set B, apply total probability conditional on Z. Independent selection and complete execution give the original D_{π₁},D_{π₂} as the conditional laws in the positive-probability branches. Weight them by the lottery probabilities. For λ=0 or 1 the procedure is the corresponding deterministic branch. Closure under this construction for every pair and λ gives convexity. The selection is of one whole policy. A domain allowing only stagewise switching or prohibiting the ex ante lottery need not realize the mixture.

<a id="TCA6.20-T-0702"></a>

## TCA6.20-T-0702 · The full quantile family exactly represents first-order stochastic dominance

Reviewed mathematical proof

**Assumptions**

Let D₁,D₂ be real probability laws of a common outcome type. Use the generalized inverse Q_D(p)=inf{t:F_D(t)≥p} of the right-continuous CDF for 0<p<1.

**Statement**

D₂⪰FSD D₁ exactly when Q_{D₂}(p)≥Q_{D₁}(p) for every p∈(0,1).

**Proof**

Dominance means F_{D₂}≤F_{D₁}, so the threshold set where the former reaches p is included in the threshold set where the latter reaches p. Taking infima gives the quantile order. Conversely use a common U∼Uniform(0,1). For any t, right continuity gives Q_D(U)≤t exactly when U≤F_D(t), so Q_D(U) has CDF F_D. The quantile order orders the two variables almost surely in this coupling and therefore orders all exceedance probabilities. The generalized inverse covers laws with atoms and jumps.

<a id="TCA6.20-T-0706"></a>

## TCA6.20-T-0706 · Lifetime FSD reverses the cumulative-hazard order

Whole-theorem Lean verification

**Assumptions**

Use the same termination subject and clock and the representations $S_i=e^{-H_i}$ on a common domain. A full FSD comparison covers every horizon. Read a zero tail as $H_i=\infty$.

**Statement**

$T_2\succeq_{\rm FSD}T_1$ exactly when $H_2(t)\le H_1(t)$ at every common horizon. Instantaneous hazards may cross.

**Proof**

The map $u\mapsto e^{-u}$ reverses order, also at the endpoint $\infty$ mapped to zero. Comparing tails at each threshold is therefore equivalent to reversing the integrated hazards. For example take $h_1=1$, while $h_2=0$ on $[0,1]$, two on $(1,2]$ and one thereafter. Initially $H_2=0$, then $H_2=2(t-1)\le t=H_1$, and the cumulative hazards are equal thereafter. The second lifetime is weakly better in FSD despite its larger hazard in the middle window.

<a id="TCA6.20-T-0708"></a>

## TCA6.20-T-0708 · Arbitrary option unions and singleton calibration uniquely determine downward-closed capability

Reviewed mathematical proof

**Assumptions**

Let $P$ be the FSD poset of comparable lifetime laws modulo equality in distribution, with outcome map $o:\Pi\to P$. The measurement $M$ sends each singleton route to $\downarrow o(\pi)$ and preserves all route unions, including the empty family.

**Statement**

$M(X,o)=\downarrow o[X]$ is the unique solution. Empty normalization and outcome extensionality are derived. The two axioms are independent.

**Proof**

Write $X$ as the union of singleton routes. Union preservation and calibration give $\bigcup_{\pi\in X}\downarrow o(\pi)=\downarrow o[X]$. This formula satisfies both axioms and depends only on the outcome image. An empty union gives empty capability. On a nonempty route set the zero operator preserves unions but fails calibration. For the other direction take two routes both reaching a lower element $a$ and let $b>a$. Send empty to empty, each singleton to $\downarrow a$ and the two-route set to $\downarrow b$. Calibration holds but union preservation fails. If lawful composition generates more routes, enlarge the route domain before using the measurement.

<a id="TCA6.20-T-0709"></a>

## TCA6.20-T-0709 · Closed capability measurement by Moore joins of closed downsets

Whole-theorem Lean verification

**Assumptions**

Use a Moore family of closed downsets on $P$, containing the whole set and closed under arbitrary intersections, with hull $\operatorname{ClDown}$. Let $o$ be the route outcome map. A singleton has measure $\operatorname{ClDown}\{o(\pi)\}$, and arbitrary route unions map to joins in that lattice.

**Statement**

$M_c(X,o)=\operatorname{ClDown}(o[X])$ uniquely. Added closure points carry virtual completion status until there is an executable route witness.

**Proof**

The singleton representation gives $M_c(X,o)=\bigvee_{\pi\in X}\operatorname{ClDown}\{o(\pi)\}$. A closed downset contains all those singleton hulls exactly when it contains all the singleton outcomes. The join and the direct hull therefore have the same upper bounds and coincide. To certify a limit outcome as reachable, check an executable limit route in the declared topology. For example with compact executable policy space and closed outcome graph into a Hausdorff outcome space, a net of executable routes with convergent outcomes has a convergent subnet of policies, and the closed graph gives the limit outcome at that policy. An abstract Moore hull by itself supplies no such witness.

<a id="TCA6.20-T-0710"></a>

## TCA6.20-T-0710 · Every maximal point of a raw capability downset has a route witness

Whole-theorem Lean verification

**Assumptions**

Fix an outcome map $o:\Pi\to P$ into comparable lifetime laws modulo equality in distribution, ordered by FSD. Use the raw capability set $\downarrow o[\Pi]$.

**Statement**

If $D$ is maximal in that downset there is a route $\pi$ whose outcome $o(\pi)$ equals $D$ as a law.

**Proof**

By downward closure there is a route with $D\preceq o(\pi)$, and $o(\pi)$ itself belongs to the same set. If the two classes differ, this is strict dominance, contradicting maximality. Thus the laws agree. This result applies to available maximal elements of the raw set. Reachability after adding completion points requires separate evidence.

<a id="TCA6.20-T-0711"></a>

## TCA6.20-T-0711 · The downset lattice is the free complete join semilattice on a poset

Whole-theorem Lean verification

**Assumptions**

Let $P$ be a poset, $\operatorname{Down}(P)$ its downsets with union as join, $L$ a semilattice with arbitrary joins, and $f:P\to L$ monotone.

**Statement**

There is a unique arbitrary-join preserving extension $\bar f:\operatorname{Down}(P)\to L$ satisfying $\bar f(\downarrow p)=f(p)$, given by $\bar f(J)=\bigvee_{p\in J}f(p)$.

**Proof**

Every downset is $J=\bigcup_{p\in J}\downarrow p$, forcing the formula for any extension. Its value on $\downarrow p$ is $f(p)$ because $f(p)$ is maximal among values $f(q)$ with $q\le p$ and bounds them all. Interchanging the two arbitrary joins verifies preservation for every family, including the empty join giving bottom. This proves existence and uniqueness.

<a id="TCA6.20-T-0714"></a>

## TCA6.20-T-0714 · A finite capability family has a lossless real-valued order exactly when it is a chain

Reviewed mathematical proof

**Assumptions**

Order a finite capability family $\mathcal X$ by inclusion and require a real-valued index to preserve and reflect that order.

**Statement**

There exists $I:\mathcal X\to\mathbb R$ with $J_1\subseteq J_2\iff I(J_1)\le I(J_2)$ exactly when the capability family is a chain.

**Proof**

Any two real values are comparable, so order reflection forces any two original objects to be comparable. Conversely rank a finite chain in increasing order using different integers, giving preservation and reflection. Under one-way preservation alone even a constant function is admissible, with no recovery of incomparability or distinct objects.

<a id="TCA6.20-T-0716"></a>

## TCA6.20-T-0716 · Real-valued utility representation of an authorized continuous total preorder

Reviewed mathematical proof

**Assumptions**

The capability space $X$ is second countable. An authorized rule fixes a complete transitive continuous preference $\succeq^*$, with closed weak contours and open strict contours.

**Statement**

A continuous real function $U$ represents $\succeq^*$ exactly. Any two representations are related by a strictly increasing transformation on their ranges. Percentage gains require additional conventions.

**Proof**

Apply Debreu's continuous utility representation theorem to the second-countable space and continuous total preorder. For representations $U,U'$, equality of $U(x),U(y)$ means indifference and therefore equality of $U'(x),U'(y)$. This makes $h(U(x))=U'(x)$ well-defined and strict preferences make it strictly increasing. For example a rise from one to 1.2 becomes a rise from two to 2.2 after translation by one. The order agrees while the percentage changes from 20% to 10%. This theorem supplies no comparison between outcomes incomparable under the original FSD relation. [Continuous utility representation and hypotheses](https://doi.org/10.1016/S0304-4068(03)00085-5)

<a id="TCA6.20-T-0718"></a>

## TCA6.20-T-0718 · Raising a survival target shrinks eligible capability on a common comparison domain

Whole-theorem Lean verification

**Assumptions**

Fix the route set and comparable lifetime outcomes $o(\pi)$. Define $\Pi(\beta)=\{\pi:o(\pi)\succeq_{\rm FSD}\beta\}$ and use a capability readout monotone in route inclusion, such as $\mathcal J_\beta=\downarrow o[\Pi(\beta)]$.

**Statement**

If $\beta_2\succeq_{\rm FSD}\beta_1$, then $\Pi(\beta_2)\subseteq\Pi(\beta_1)$ and $\mathcal J_{\beta_2}\subseteq\mathcal J_{\beta_1}$. Tightening the target can change eligible routes and optimal costs discontinuously.

**Proof**

By transitivity every route satisfying the higher target also satisfies the lower one. The monotone capability readout gives the second inclusion. For example a route costing one has lifetime one, and another costing ten has lifetime two. Raising a deterministic lifetime target from one to any $1+\varepsilon\le2$ removes the cheaper route immediately, jumping the minimum cost to ten. A change in eligibility does not determine the route actually taken.

<a id="TCA6.20-T-0725"></a>

## TCA6.20-T-0725 · FSD implies reverse Laplace order, with no general converse

Reviewed mathematical proof

**Assumptions**

Compare laws on a common nonnegative lifetime space, using the full common FSD threshold domain. For infinite lifetime set $e^{-s\infty}=0$.

**Statement**

If $\tau_2\succeq_{\rm FSD}\tau_1$, then $Ee^{-s\tau_2}\le Ee^{-s\tau_1}$ for every $s>0$. The converse can fail even when every positive $s$ satisfies the inequality.

**Proof**

The function $t\mapsto-e^{-st}$ is bounded and nondecreasing. FSD preserves its expected order, giving the inequality after changing sign. Equivalently integrate the tail comparison using $1-e^{-s\tau}=\int_0^\tau se^{-st}dt$. For the reverse direction let $\tau_A=1$ and let $\tau_B$ equal zero or two with equal probabilities. Convexity gives $e^{-s}\le(1+e^{-2s})/2$. The strict-survival tail of A is higher for $0\le t<1$ and the tail of B higher for $1\le t<2$, so Laplace comparison does not give FSD.

<a id="TCA6.20-T-0730"></a>

## TCA6.20-T-0730 · Preregistered-grid violation regret for a finite policy class

Reviewed mathematical proof

**Assumptions**

Take a finite class $\Pi$ with $K=|\Pi|\ge1$, a fixed nonempty threshold grid $Q_m$, and $R\ge1$ rounds. For comparable survival tails let $\ell_r(\pi)=\max_{q\in Q_m}[S_\beta(q)-S_{\pi,r}(q)]_+\in[0,1]$. All policy losses are revealed after each round. Start with uniform weights and use exponential learning rate $\eta>0$.

**Statement**

The exponential-weights mixture regret to the best fixed policy is at most $\log K/\eta+R\eta/8$. For $K>1$, choosing $\eta=\sqrt{8\log K/R}$ gives $\sqrt{R\log K/2}\le\sqrt{2R\log K}$. For $K=1$ regret is zero. On a fixed loss table, randomizing by these weights gives the same expected bound.

**Proof**

Use $w_{r+1}(\pi)=w_r(\pi)e^{-\eta\ell_r(\pi)}$, $W_r=\sum_\pi w_r(\pi)$ and $p_r=w_r/W_r$. Hoeffding's bound for bounded losses gives $\log(W_{r+1}/W_r)\le-\eta\sum_\pi p_r(\pi)\ell_r(\pi)+\eta^2/8$. Sum over rounds. The terminal weight sum is at least the weight of the best fixed policy, and $W_1=K$, yielding $\log(W_{R+1}/W_1)\ge-\eta\min_\pi\sum_r\ell_r(\pi)-\log K$. Combining proves the bound. Sampling according to $p_r$ gives the mixture loss in expectation on a fixed loss table. Choose $a<c<b$ in an open interval containing no registered grid point. A constant lifetime $c$ and an equal mixture of $a,b$ have identical grid tails, but their ordering reverses between $a\le t<c$ and $c\le t<b$. A grid result therefore cannot replace full-domain FSD.

<a id="TCA6.20-T-0732"></a>

## TCA6.20-T-0732 · Blackwell simulation preserves the FSD capability downset

Reviewed mathematical proof

**Assumptions**

Experiments $\mathcal E,\mathcal F$ share their parameter space, prior $\rho$, actions, outcome kernels, resources, costs and timing. There is one executable parameter-independent Markov kernel $K$ with $KP_\theta^{\mathcal E}=Q_\theta^{\mathcal F}$ for every $\theta$. Under $\mathcal E$, extra information can be ignored and randomization is available at no cost. Let $J_\Gamma$ be the FSD down-closure of reachable lifetime laws.

**Statement**

For any fixed prior $\rho$, $J_\Gamma(\mathcal F;\rho)\subseteq J_\Gamma(\mathcal E;\rho)$. Strict Blackwell improvement does not ensure strict capability improvement for the given task.

**Proof**

For any rule of $\mathcal F$, input the richer signal to $K$ and pass its output to that same rule. For every parameter the simulated signal law equals its law in $\mathcal F$. The same rule reproduces the action law and the fixed outcome kernel reproduces the lifetime law. Integrating over the prior preserves equality. Taking the FSD down-closure gives inclusion. If there is only one feasible action or every action has the same outcome kernel, more informative signals add no outcomes. A signal revealing a binary state can strictly dominate a constant signal while the single-action capability remains equal. If simulation or readout uses extra resources, feasibility of the old rule needs a new witness.

<a id="TCA6.20-T-0738"></a>

## TCA6.20-T-0738 · Nonimplications among FSD maximality, evolutionary stability, and social optimality

Reviewed mathematical proof

**Assumptions**

Use a finite nonempty capability quotient with lifetimes compared by common FSD. Evolutionary stability uses a separately specified symmetric frequency-payoff game, and social optimality an authorized aggregate payoff. No further bridge identifies these criteria.

**Statement**

The finite capability quotient has an FSD-maximal class. FSD maximality does not imply ESS, ESS does not imply social optimality, and neither reverse implication holds generally.

**Proof**

Strict ascents in a finite poset terminate at a maximal class. Give routes A and B deterministic lifetimes two and one, making A uniquely FSD-maximal. Separately give any player choosing B payoff one and any player choosing A payoff zero, regardless of the opponent. B strictly invades A, and B is a strict symmetric Nash equilibrium, so it is ESS. The same construction gives an ESS that is not FSD-maximal. In a prisoner's dilemma with $(T,R,P,S)=(5,3,1,0)$, defection strictly dominates. Mutual defection is strict Nash and ESS, with aggregate payoff two. Mutual cooperation gives aggregate payoff six, the largest of the four pure outcomes. No mixed profile exceeds the largest outcome sum. Mutual cooperation is thus socially optimal but susceptible to invasion by defectors.

<a id="TCA6.20-T-0743"></a>

## TCA6.20-T-0743 · Proposition 71.5. Scalar HJB values are support probes

Reviewed mathematical proof

**Assumptions**

Fix initial time $t$, state $x$, and terminal object $T_\Gamma$, and let $\mathscr D$ be the nonempty set of attainable lifetime laws. Fix the increasing utility $u$ in advance, with finite expectations, and use a distribution topology in which $\mu\mapsto\int u\,d\mu$ is continuous. The HJB formulation additionally uses the regularity conditions of the corresponding controlled diffusion and dynamic programming problem.

**Statement**

$V_u(t,x)=\sup_\pi\mathbb E_{t,x}^\pi u(T_\Gamma)=\sup_{\mu\in\overline{\operatorname{co}}\mathscr D}\int u\,d\mu$. Under the corresponding regularity conditions, each $V_u$ can satisfy its own HJB equation. A policy attains the scalar optimum for every utility in a complete increasing determining family if and only if an attainable policy is greatest in first-order stochastic dominance (FSD).

**Proof**

Write $L_u(\mu)=\int u\,d\mu$. The feasible policy image consists of precisely the attainable laws, so the first supremum equals the supremum over $\mathscr D$. If this supremum is finite and equal to $b$, the half-space $L_u\le b$ contains the convex hull by linearity and its closure by continuity. Set inclusion gives the reverse inequality and also covers $b=+\infty$. With classical dynamic programming regularity, apply Itô's formula to the smooth value function in the short-time Bellman equation and optimize over controls to obtain the corresponding scalar HJB and terminal-payoff boundary. A policy attaining every optimum in the determining family dominates every attainable law on each test, hence in FSD. Conversely, FSD implies the ordering of all the increasing tests. For the feasible laws $\delta_1$ and $(\delta_0+\delta_2)/2$, the tails at $1/2$ are 1 and 1/2, respectively, and at $3/2$ they are 0 and 1/2. Neither law nor any mixture attains both scalar suprema.

<a id="TCA6.20-T-0744"></a>

## TCA6.20-T-0744 · Theorem 71.3. Witnessed finite-horizon Bellman principle

Reviewed mathematical proof

**Assumptions**

The horizon is finite. The state is sufficient for transitions, residual resources, debt, risk budgets, and information. The policy class is closed under admissible conditioning and pasting. Measurable action and continuation selections exist, the outcome kernels and constraint graph are measurable, and every point of the lower closure has a common measurable realization witness. The enriched object $\widetilde{\mathcal J}$ retains policies, transitions, and feasibility accounts, while $\mathbb B_t$ composes the first action and its actual successor kernel with measurable continuations under the same contract.

**Statement**

For $n\ge1$, $\widetilde{\mathcal J}_{t,n}(x)=(\mathbb B_t\widetilde{\mathcal J}_{t+1,n-1})(x)$. Project to outcome laws and take lower closure under the same outcome order to obtain $\mathcal J_{t,n}(x)$.

**Proof**

Take a witness on the left. Its admissible global policy induces the first action and successor kernel. Conditioning gives measurable admissible continuations at the successor states, which record their exact residual resources, debt, and risk accounts. Composition realizes the original joint witness on the right. In reverse, take the first action and measurable family of continuation witnesses on the right. Each branch starts from a state actually produced by that first action, uses the residual balances carried in that state, and shares the mechanism and constraints. Policy pasting gives an admissible nonanticipating global policy, and its outcome kernel reproduces the selected outcome without double spending across periods. The zero-step case uses the termination witness for that state. Induction over the horizon gives equality, followed by projection and lower closure. If one hidden bit persists over two periods, each marginal can admit either 0 or 1, but a zero and a one drawn from different mechanisms cannot be pasted into a joint history.

<a id="TCA6.20-T-0745"></a>

## TCA6.20-T-0745 · Theorem 71.7. Rectangularity yields threshold-wise guarantee recursions

Reviewed mathematical proof

**Assumptions**

Use a finite horizon, a sufficient state, measurable transitions and admissible actions, and a policy class closed under admissible pasting. The rectangular environment family $\mathcal Q^{\rm rect}$ is closed under pasting measurably selected conditional adverse kernels on the same action histories. Fix move order and information for the policy and environment. Use conditional expectation or a time-consistent nested conditional risk evaluation, with measurable one-step optimizers or measurable approximate selectors and a one-step map nonexpansive in uniform error. The terminal state retains the threshold event.

**Statement**

For each fixed threshold $h$ with terminal payoff $\mathbf1_{\{T>h\}}$, the robust optimal value obeys $V_t^h(x)=\sup_a\inf_{Q_t\in\mathcal Q_t(x,a)}\mathcal R_t^{Q_t}(V_{t+1}^h)$. With conditional expectation this is $\sup_\pi\inf_Q\mathbb E_Q^\pi[\mathbf1_{\{T>h\}}]$; with time-consistent risk use the corresponding nested evaluation. For a fixed policy the threshold-wise guarantee is $\underline S^\pi(h)=\inf_Q S_Q^\pi(h)$; different environments can attain it at different thresholds.

**Proof**

The terminal step holds by definition. Suppose the next-stage value is known. Fix a current action and an admissible policy. At every successor history the environment can select an approximately least favorable continuation against that policy. Rectangularity pastes these to the current kernel, so consistency of the conditional evaluation yields the right side as an upper bound after taking errors to zero. Conversely, paste a near-optimal first action and near-optimal continuation policies at each successor. For every permissible current kernel, monotonicity bounds its guarantee from below by the evaluation of the next value minus the error. Uniform nonexpansiveness controls the error over the finite horizon. Let the error go to zero. If a fixed policy has environmental laws $\delta_1$ and $(\delta_0+\delta_2)/2$, its lower envelope at $1/2,3/2$ is $1/2,0$, and each law attains just one of those values. When only two deterministic common-bit paths are legal, choosing period bits afresh fabricates $(0,1)$ or $(1,0)$. Even with a fair first bit in both environments and an independent second Bernoulli bit whose parameter is either $1/4$ or $3/4$ in the two environments, selectively pasting different second kernels after the two first-bit histories creates a law outside the family, although both histories have positive probability under each original law.

<a id="TCA6.20-T-0746"></a>

## TCA6.20-T-0746 · Theorem 71.9. Capability monotonicity under pure information expansion

Reviewed mathematical proof

**Assumptions**

In one fixed model with the same environmental quantifier, the filtrations satisfy $\mathcal I_1\subseteq\mathcal I_2$. The extra information can be ignored at no cost; resources, actions, environments, outcome mechanisms, and all other contract terms remain fixed.

**Statement**

$\Pi(\mathcal I_1)\subseteq\Pi(\mathcal I_2)$ and $\mathcal J^{\rm ad}(\mathcal I_1)\subseteq\mathcal J^{\rm ad}(\mathcal I_2)$.

**Proof**

Every old decision measurable for the old information remains measurable for the larger filtration. The new policy may use the same decision function and ignore extra information, so it stays feasible and generates the same law under each environment allowed by the original contract. Inclusion of attainable laws gives inclusion of capability sets under the same order. If the old budget is 1 and the only action attaining a particular outcome costs 1, an unavoidable information fee $\varepsilon>0$ renders it infeasible. Mandatory automation and new attack exposure also change the contract.

<a id="TCA6.20-T-0751"></a>

## TCA6.20-T-0751 · Theorem 90.2. Existence of Nash bargaining solutions after FSD floors

Reviewed mathematical proof

**Assumptions**

For finitely many members, first impose each member's noncompensable FSD floor on the joint feasible image $K$, giving $K_F$. Fix disagreement point $d$, continuous utilities $u_i$, and weights $w_i>0$. The individually rational domain $K_{IR}=\{x\in K_F:u_i(x)\ge u_i(d)\ \forall i\}$ is nonempty and compact, and some point strictly improves every member's utility. Uniqueness additionally requires a nonempty convex positive-gain domain and a strictly concave weighted log-gain objective there.

**Statement**

$\max_{x\in K_{IR}}\prod_i[u_i(x)-u_i(d)]^{w_i}$ is attained and positive. Under the additional strict concavity premise, the solution is unique.

**Proof**

Each positive power of a nonnegative gain is continuous, so the finite product attains a maximum on the compact domain. A strict improvement yields positive product, placing all maximizers in the positive-gain domain. There, taking the logarithm preserves the ordering and yields $\sum_i w_i\log(u_i(x)-u_i(d))$. If two distinct maximizers existed, strict concavity would give a larger value at their feasible midpoint. The solution depends on the specified utilities, weights, and disagreement point; the FSD floors screen the outcomes before bargaining.

<a id="TCA6.20-T-0752"></a>

## TCA6.20-T-0752 · Theorem 90.3. A TU core criterion after FSD floors

Reviewed mathematical proof

**Assumptions**

The player set $N$ is finite, $v(\varnothing)=0$, and $v$ is a real-valued transferable-utility coalition game. Each authorized transferable coalition value $v(S)$ is defined after all coalition members meet their FSD floors.

**Statement**

The core is nonempty if and only if every balanced system of weights $\lambda_S\ge0$, $\sum_{S\ni i}\lambda_S=1$ for each $i$, satisfies $\sum_S\lambda_Sv(S)\le v(N)$. If $v$ is supermodular, every permutation marginal vector and their Shapley average belong to the core.

**Proof**

A core allocation satisfies $x(N)=v(N)$ and $x(S)\ge v(S)$, with $x(S)=\sum_{i\in S}x_i$. Multiplying the coalition inequalities by balanced weights and adding proves necessity. Conversely, minimize $x(N)$ subject to all coalition lower bounds. Large coordinates give feasibility, and singleton constraints bound the objective below. The grand coalition constraint gives a minimum at least $v(N)$. The dual maximizes $\sum_S\lambda_Sv(S)$, and the nonnegative multipliers and equalities for the unrestricted coordinates are exactly the balancing constraints. Strong duality and the balanced inequalities give a minimum at most $v(N)$, attained by a core allocation. Under supermodularity, the predecessor set $P_i$ in any permutation includes $P_i\cap S$, so $v(P_i\cup\{i\})-v(P_i)\ge v((P_i\cap S)\cup\{i\})-v(P_i\cap S)$. Summing for $i\in S$ telescopes to $x(S)\ge v(S)$, and summing over the grand coalition gives efficiency with equality. The core is convex, so it contains the Shapley average. In a three-player game with every pair worth 1, the grand coalition worth 1, and singletons worth 0, weighting each pair by $1/2$ gives a balanced sum of $3/2>1$, so the core is empty.

<a id="TCA6.20-T-0758"></a>

## TCA6.20-T-0758 · Theorem 92.1. Regret is additive under separable joint loss

Reviewed mathematical proof

**Assumptions**

For the common horizon $T$, a feasible joint action $a=(a_1,\ldots,a_m)$ has its $i$th coordinate in member $i$'s comparator domain. The per-period joint loss separates as $\ell_t(a)=\sum_i\ell_{it}(a_i)$. Each member has cumulative regret at most $R_i(T)$ against its best fixed action. Use the corresponding infimum when a minimum is not attained.

**Statement**

$\sum_{t=1}^T\ell_t(a_t)-\min_a\sum_{t=1}^T\ell_t(a)\le\sum_iR_i(T)$, where the joint comparator is a fixed jointly feasible action. For a product comparator domain, its optimal value is exactly the sum of the local optima.

**Proof**

For every fixed feasible joint action $a$, the optimal fixed loss at coordinate $i$ is at most $\sum_t\ell_{it}(a_i)$. Thus $\sum_t\ell_{it}(a_{it})\le\sum_t\ell_{it}(a_i)+R_i(T)$. Sum over coordinates and minimize over $a$. In a product domain, choose each coordinate minimizer independently, or choose approximate minimizers and take the limit, to obtain equality of the joint optimum and the sum. A separate interaction loss can defeat the conclusion: take two binary actions, zero local losses, and joint loss $\mathbf1_{\{a_1\ne a_2\}}$. Playing unequal actions on every round has zero local regret and joint regret $T$.

<a id="TCA6.20-T-0759"></a>

## TCA6.20-T-0759 · Theorem 92.2. Conditional convergence of projected consensus optimization

Reviewed mathematical proof

**Assumptions**

In finite dimension the common FSD floors give a nonempty closed convex set $K_F$, on which the sum $\sum_i\phi_i$ has a minimizer. Each $\phi_i$ is proper, lower semicontinuous, and convex. The selected $g_i^t\in\partial\phi_i(x_i^t)$ are uniformly bounded. Compact $K_F$, coercivity, or an explicit projection bound keeps the feasible iterates bounded. The fixed matrix $W$ is nonnegative and doubly stochastic, its communication graph is connected, its diagonal is positive, and the nonconsensus spectral radius is strictly below 1. Step sizes satisfy $\eta_t>0$, $\sum_t\eta_t=\infty$, and $\sum_t\eta_t^2<\infty$. The ideal iteration is $v_i^t=\sum_jW_{ij}x_j^t$, $x_i^{t+1}=\Pi_{K_F}(v_i^t-\eta_tg_i^t)$. Perturbations must give summable errors. A working contract permits conditionally mean-zero gradient noise $\xi_i^t$ with uniformly bounded conditional second moments, and absolutely summable communication, projection, or step-weighted gradient implementation errors, with actual iterates feasible.

**Statement**

Disagreement vanishes, and the sum of local objective values $\sum_i\phi_i(x_i^t)$ converges to $\min_{x\in K_F}\sum_i\phi_i(x)$, almost surely under the noise conditions. Convergence of the full sequence of iterates uses the finite-dimensional quasi-Fejér condition established below for this working contract.

**Proof**

Let $\bar x^t$ be the member average and $e_t=(x_i^t-\bar x^t)_i$. Since $v_i^t\in K_F$, nonexpansiveness of projection gives $\|x_i^{t+1}-v_i^t\|\le\eta_t(\|g_i^t\|+\|\xi_i^t\|)+\|r_i^t\|$, where the implementation residual $r^t$ is absolutely summable. The conditional second-moment bound and square-summable steps give $\sum_t\eta_t^2\|\xi^t\|^2<\infty$ a.s. Double stochasticity makes $e_{t+1}$ the image of $e_t$ under $W$ plus the centered residual. On the disagreement space $\|W^k\|\le C\rho^k$ for $0<\rho<1$. The $\ell^1\! *\! \ell^2$ convolution bound for this geometric kernel gives $e\in\ell^2$, hence $e_t\to0$ and $\sum_t\eta_t\|e_t\|<\infty$.

If the objectives are Lipschitz on the working domain, use those work functions. If only the selected subgradients are bounded, construct pathwise $\psi_i$ as the supremum of the supporting planes $\phi_i(x_i^t)+\langle g_i^t,x-x_i^t\rangle$ over $t$. These planes have uniformly bounded slopes and are bounded above at a fixed iterate by its function value. Thus $\psi_i$ is finite and Lipschitz, satisfies $\psi_i\le\phi_i$, agrees at all iterates, and has the same selected subgradients there. At any common subsequential limit $u$, lower semicontinuity and continuity give $\phi_i(u)\le\liminf\phi_i(x_i^t)=\psi_i(u)\le\phi_i(u)$ along that subsequence, so equality holds at $u$ as well.

With $D_t(y)=\sum_i\|x_i^t-y\|^2$ and $\Psi=\sum_i\psi_i$, expand the square and use nonexpansiveness and double-stochastic Jensen to get, for $y\in K_F$,
$D_{t+1}(y)\le D_t(y)-2\eta_t[\Psi(\bar x^t)-\Psi(y)]+b_t(y)+M_t(y)$.
Here $\sum_t|b_t(y)|<\infty$, with a bound of order $\eta_t\|e_t\|+\eta_t^2(1+\|\xi^t\|^2)+\|r^t\|$. The subgradient inequality applies at $x_i^t$, and Lipschitz continuity switches the argument to $\bar x^t$. Disagreement also controls $v_i^t-x_i^t$. The noise term is $M_t(y)=-2\eta_t\sum_i\langle\xi_i^t,v_i^t-y\rangle$. As $v_i^t$ is predictable and bounded, conditional second moments and square-summable steps give almost-sure convergence of the scalar sum $\sum_t\eta_t\sum_i\langle\xi_i^t,v_i^t\rangle$ and the vector sum $\sum_t\eta_t\sum_i\xi_i^t$, using localization for pathwise bounds. Thus $\sum_tM_t(y)$ converges on one event for all $y$, including pathwise limit points.

For any $y\in K_F$, sum the inequality. Nonnegativity of $D_t(y)$ and divergence of $\sum\eta_t$ yield $\liminf_t\Psi(\bar x^t)\le\Psi(y)$. Boundedness supplies a common convergent subsequence realizing this lower limit. Its limit $u\in K_F$ minimizes $\Psi$. Since the extension agrees with the original objectives at $u$ and is everywhere bounded above by them, $u$ also minimizes their original sum. With $y=u$, the objective gap in the quasi-Fejér inequality is nonnegative. Adding the tails of the summable errors and convergent martingale increments yields a nonincreasing adjusted distance, so the distance has a limit. It vanishes on the subsequence, giving full convergence to $u$. The local objective values agree with their Lipschitz extensions along the iterations, proving the objective claim. An empty common feasible set rules out feasible consensus. With no communications, $W=I$, members starting at distinct local minimizers may remain there forever.

<a id="TCA6.20-T-0765"></a>

## TCA6.20-T-0765 · Monotone allocation and the payment envelope for single-parameter DSIC

Reviewed mathematical proof

**Assumptions**

Hold other agents’ reports fixed. The type lies in [a,b], the direct mechanism has finite allocation x(θ) and payment p(θ), and utility is quasilinear: u(θ)=θx(θ)−p(θ). Compare truthful reporting with every alternative report.

**Statement**

The mechanism is dominant-strategy incentive compatible exactly when x is nondecreasing and p(θ)=θx(θ)−∫_a^θx(s)ds−u(a). Expressed using the bottom payment, the constant is +p(a)−a x(a). Zero bottom rent requires p(a)=a x(a). Critical-value payments for binary allocations are a special case.

**Proof**

The two incentive inequalities for θ′>θ give (θ′−θ)x(θ)≤u(θ′)−u(θ)≤(θ′−θ)x(θ′), so x is nondecreasing. Subdivide the interval. Lower and upper sums for a monotone function converge to the same integral, hence u(θ)=u(a)+∫_a^θx(s)ds. Substitute to obtain the payment. Conversely, the integral of nondecreasing x is bounded by the endpoint rectangles, recovering both incentive inequalities. For binary threshold allocation with the payment of unallocated types normalized to zero, the payment formula immediately reduces to the threshold for allocated types.

<a id="TCA6.20-T-0800"></a>

## TCA6.20-T-0800 · Deterministic nonreturn under a persistent negative relative growth gap

Reviewed mathematical proof

**Assumptions**

On the fixed platform $\pi$ during Stage R, positive old and successor capabilities $S_o^\pi,S_n^\pi$ are locally absolutely continuous. Write $R_t=\log(S_o^\pi(t)/S_n^\pi(t))$ with confirmed replacement $R_{\tau_d}=-d<0$. Include imports, substitution, reform, accumulated advantages and projection residuals in the effective rates, with no unaccounted crossing jump. Almost everywhere $\frac d{dt}\log S_o^\pi-\frac d{dt}\log S_n^\pi\le-\delta$ for $\delta>0$.

**Statement**

At every in-window $t\ge\tau_d$, $R_t\le-d-\delta(t-\tau_d)<0$. The old center cannot catch the successor or return as the global center.

**Proof**

On each compact window the positive continuous capabilities are bounded away from zero, so their logarithms are absolutely continuous. Integrate the relative derivative inequality to obtain the linear bound. Return requires at least $S_o^\pi\ge S_n^\pi$, equivalent to $R_t\ge0$, which is excluded. In the source mechanism decomposition, resource mismatch, lock-in and accumulated successor advantage can yield the required gap if their sum covers baseline recovery, reform, imports, substitution and the absolute projection residual, plus $\delta$. A nonpositive derivative suffices if only strict negativity is sought. Without absolute continuity, an unaccounted positive jump exceeding the current gap can cross zero despite the same almost-everywhere derivative bound. In source notation the sufficient inequality is $\Delta_t^{\mathrm{res}}+\Delta_t^{\mathrm{lock}}+\Delta_t^{\mathrm{agg}}\ge b_t^{\mathrm{base}}+u_t^{\mathrm{reform}}+u_t^{\mathrm{import}}+u_t^{\mathrm{subst}}+|\varepsilon_t^{\mathrm{proj}}|+\delta$.

<a id="TCA6.20-T-0801"></a>

## TCA6.20-T-0801 · Almost-sure eventual nonreturn when the cumulative negative term dominates

Reviewed mathematical proof

**Assumptions**

On the fixed platform in Stage R let $R_t=R_{\tau_d}-A_t+M_t+U_t$ with finite initial value. $A_t$ is cumulative structural disadvantage, $M_t$ the fluctuation (possibly centered), and $U_t$ cumulative recovery from reform, imports, substitution and positive jumps. Almost surely $A_t\to\infty$, $M_t/A_t\to0$, and $\limsup_{t\to\infty}U_t/A_t\le1-\eta$ for $\eta>0$.

**Statement**

$R_t\to-\infty$ almost surely. Hence almost surely there is a finite pathwise time after which the old center never catches its successor. Right-continuous paths allow a measurable random time.

**Proof**

On the joint probability-one event one eventually has $A_t>0$. Divide the decomposition by $A_t$. The initial and fluctuation ratios tend to zero, and the upper limit of the recovery ratio is at most $1-\eta$, giving $\limsup R_t/A_t\le-\eta$. For all sufficiently late times $R_t\le-(\eta/2)A_t$, which tends to minus infinity. Earlier returns are allowed, so this is weaker than nonreturn immediately after replacement. For $A_t=t,U_t=0$, take $M_t=2tZ$ for a symmetric sign $Z$. The noise is centered but half the paths increase, so mean zero cannot replace the pathwise ratio condition. For right-continuous paths choose the smallest integer $n$ with $R_q\le-1$ for all rational $q\ge n$. Countability gives measurability, and right continuity extends the bound to all later times.

<a id="TCA6.20-T-0833"></a>

## TCA6.20-T-0833 · Finite redundancy optimization for fixed costs and independent series modules

Reviewed mathematical proof

**Assumptions**

Each fixed series module j has finitely many configurations r with nonnegative costs and reliabilities $0\le R_j(r)\le1$. Given a full configuration, module success events are mutually independent. Total cost is at most B. Permit $\log0=-\infty$ and retain a separate feasibility flag. Define $F_j(b)$ as the maximum log product over feasible configurations of the first $j$ modules with budget $b$, with maximum of the empty set $-\infty$. Store backtracking choices only for feasible prefixes.

**Statement**

On the finite configuration space the best log reliability satisfies $F_j(b)=\max_{r:c_j(r)\le b}\{F_{j-1}(b-c_j(r))+\log R_j(r)\}$. When feasible, an optimizer can be recovered.

**Proof**

System reliability is the product of module reliabilities. The log preserves the order on positive products and sends zero to negative infinity. A feasible j-module choice has a final option of cost at most b because other costs are nonnegative; the prefix budget is at most $b-c_j(r)$. Its score is bounded by the corresponding candidate on the right. Conversely appending the last option to any optimal feasible prefix forms a feasible choice. The option sets are finite, so feasible maxima are attained. Start with $F_0(b)=0$ at nonnegative b and record backtracking choices. When all feasible scores are negative infinity, a feasible backtrack still gives a zero-reliability optimum.

<a id="TCA6.20-T-0902"></a>

## TCA6.20-T-0902 · Normalized monotone submodularity of a fixed product-failure coverage objective

Reviewed mathematical proof

**Assumptions**

Use finite projects and a fixed finite target-slot set $Y$, with slot definitions and TechCore identity frozen. Fix $w_y\ge0,p_{iy}\in[0,1]$ and define $F(X)=\sum_y w_y[1-\prod_{i\in X}(1-p_{iy})]$. A probability interpretation separately requires the joint failure probability on the same slot to equal this product, for example by mutual independence of project failures conditional on the frozen background.

**Statement**

$F(\varnothing)=0$, and $F$ is monotone and submodular. For $j\notin X$, $\Delta_jF(X)=\sum_y w_yp_{jy}\prod_{i\in X}(1-p_{iy})$.

**Proof**

The empty product is one, giving normalization. Subtract the objectives before and after adding $j$ and factor the old product to obtain the marginal. All its factors are nonnegative, giving monotonicity. If $X\subseteq X'$ and $j\notin X'$, each additional factor lies between zero and one, hence cannot increase the product. This gives diminishing returns. If the product is stipulated as a structural objective, actual probabilistic independence is unnecessary. Two projects delivering one unit only when executed together have zero marginal on empty and marginal one when the other is present. Such complementarity cannot be represented by the same fixed coverage formula.

<a id="TCA6.20-T-0903"></a>

## TCA6.20-T-0903 · One-minus-one-over-e approximation for one knapsack by three-item seed enumeration

Reviewed mathematical proof

**Assumptions**

Use a finite ground set with normalized nonnegative monotone submodular $F$ and exact value queries. Costs are $c_i>0$ under one additive budget $B$, after removing items with $c_i>B$. Use Sviridenko's three-item algorithm. Record all feasible sets of size at most two. For each feasible three-item seed, repeatedly take the largest current marginal density among unprocessed items, adding it if it fits and discarding it otherwise. Return the best candidate.

**Statement**

For optimal feasible $X^\star$, the output satisfies $F(X_{\mathrm{alg}})\ge(1-1/e)F(X^\star)$ using polynomially many value queries.

**Proof**

An optimum of at most three items is covered by enumeration. Otherwise, greedily order the first three items within an optimum $O$ by current marginal, giving seed $Y$. Each remaining optimal item has marginal at most each of those three increments once $Y$ is present, by submodularity, so at most $F(Y)/3$. Follow the run seeded by $Y$ until the first optimal item $j_*$ rejected for lack of room. Earlier discards were outside $O$. If no optimal item is discarded, the final set contains $O$. Write $D=B-c(Y)>0$. Before this rejection, at any current set $S$ with next selected density $d$, submodularity gives $F(O)-F(S)\le\sum_{i\in O\setminus S}\Delta_iF(S)\le Dd$. All remaining optimal items are available and their total cost is at most $D$.

For analysis, interpolate each accepted step linearly in its cost at its selected density, and extend at the density of $j_*$ until expenditure after the seed reaches $D$. Let $V(u)$ denote the interpolated value. Each interval starts at $F(S)$ and $V$ is nondecreasing, so $V'(u)\ge[F(O)-V(u)]/D$. Integration gives $V(D)\ge(1-1/e)F(O)+F(Y)/e$. Dropping the final fractional item loses at most $F(Y)/3$, covered by $F(Y)/e$. The actual run outputs an integer feasible set and can only improve after the rejection, giving the approximation. There are $O(n^3)$ seeds and at most $n$ iterations with $O(n)$ value queries each. With budget one, bare density greedy can choose a decoy of cost $\epsilon$ and gain $2\epsilon$, blocking a cost-one item of gain one. The algorithm contract therefore matters. [Sviridenko's theorem](https://www.sciencedirect.com/science/article/pii/S0167637703000622)

<a id="TCA6.20-T-0904"></a>

## TCA6.20-T-0904 · Distinct guarantees for simple and continuous greedy under a matroid

Reviewed mathematical proof

**Assumptions**

Take a finite ground set, a matroid independence family $\mathcal I$ satisfying heredity and augmentation, and normalized nonnegative monotone submodular $F$. Simple greedy adds an admissible item of largest marginal. The continuous branch uses the multilinear extension $f$, matroid linear optimization, exact gradient directions and applicable pipage rounding. Approximate gradients and numerical time steps need separate error bounds.

**Statement**

Simple greedy gives $F(G)\ge F(O)/2$. Ideal continuous greedy with rounding that does not decrease expected value gives $E F(C)\ge(1-1/e)F(O)$, where $O$ is an optimal feasible set.

**Proof**

Extend $O$ to a base by monotonicity. During greedy additions maintain a base containing the greedy prefix, initially $O$. If the next greedy item is already in the base, match it to itself. Otherwise matroid exchange replaces one previously unmatched original optimum item with it. The matched item was admissible before that step, so its marginal is at most the greedy marginal. Every original optimum item is matched once. Diminishing returns bounds the additional value of adjoining $O$ to final $G$ by the sum of matched marginals, at most $F(G)$. Hence $F(O)\le F(O\cup G)\le2F(G)$.

For continuous greedy start at $x(0)=0$ and use $x'(t)=v(t)$ maximizing $\nabla f(x)\cdot v$ in the matroid base polytope. Nonnegative gradients permit a base direction, and $x(1)$ is in the base polytope. Zero pure and nonpositive mixed second derivatives of the multilinear extension bound the gain from raising all optimal coordinates to one by $\nabla f(x)\cdot\mathbf1_O$, while the raised point has value at least $F(O)$. Thus $d f(x(t))/dt\ge F(O)-f(x(t))$, giving $f(x(1))\ge(1-1/e)F(O)$. Matroid pipage rounding moves along feasible exchange directions $e_i-e_j$ to endpoints. The extension is convex on such lines, so sampling endpoints with the probabilities preserving the current point does not reduce conditional expected value. Continue to a base vertex for a feasible set and the expected guarantee. Preserving marginal probabilities alone is insufficient without the value property. Numerical simulation needs its own gradient and discretization error bounds. [Continuous greedy and matroid rounding](https://doi.org/10.1137/080733991)

<a id="TCA6.20-T-0905"></a>

## TCA6.20-T-0905 · Submodularity and supermodularity criteria for a quadratic set function

Reviewed mathematical proof

**Assumptions**

On a finite ground set let $F(X)=\sum_{i\in X}a_i+\sum_{\{i,j\}\subseteq X}b_{ij}$.

**Statement**

$F$ is submodular iff all $b_{ij}\le0$, and supermodular iff all $b_{ij}\ge0$. Monotonicity holds iff each one-element marginal on every background is nonnegative.

**Proof**

For $i,j\notin X$, the mixed difference is $\Delta_j\Delta_i F(X)=b_{ij}$. Diminishing marginal returns on single-element extensions are equivalent to nonpositive mixed differences. Add the elements of a finite larger background successively to get the general diminishing-returns criterion. Reverse the signs for supermodularity. The first marginal equals $a_i+\sum_{j\in X}b_{ij}$. For instance, $a_1=a_2=1,b_{12}=-2$ violates monotonicity. A positive coefficient gives complementarity in the proxy payoff; actual essential use requires separate evidence.

<a id="TCA6.20-T-0906"></a>

## TCA6.20-T-0906 · Mean–risk optimality for a continuous investment portfolio

Reviewed mathematical proof

**Assumptions**

Let 𝒴⊆ℝ^d be nonempty, compact and convex, with γ>0, symmetric Σ⪰0, and objective f(y)=μᵀy−(γ/2)yᵀΣy. The uniqueness condition is positive definiteness of Σ on span(𝒴−𝒴). For a representation by differentiable convex inequalities and affine equalities, use an appropriate relative Slater or verified normal-cone qualification when expressing KKT.

**Statement**

A maximum is attained. Positive definiteness on feasible directions makes the optimizer unique. With convex constraints and the stated qualification, primal and dual feasibility, stationarity and complementary slackness characterize optimality.

**Proof**

Continuity on nonempty compact 𝒴 gives attainment. For y≠z in 𝒴 and 0<t<1, the concavity difference f(ty+(1−t)z)−tf(y)−(1−t)f(z) equals (γ/2)t(1−t)(y−z)ᵀΣ(y−z). Under positive definiteness it is strictly positive, ruling out two maximizers. Differentiation along feasible segments gives the necessary condition ∇f(y*)∈N_𝒴(y*), and the concave first-order upper bound gives sufficiency. Slater or a verified normal-cone formula expresses this normal as a nonnegative combination of active inequality gradients plus equality normals, giving KKT. Positive definiteness is sufficient; a linear objective can have a unique endpoint optimum.

<a id="TCA6.20-T-0907"></a>

## TCA6.20-T-0907 · Budget shadow price and the value-function envelope

Reviewed mathematical proof

**Assumptions**

Maximize a continuous concave f on fixed nonempty compact convex 𝒴 with budget cᵀy≤B. The compared budgets are feasible. At the budget of interest B, an appropriate Slater condition ensures strong duality and attainment of a budget multiplier λ_B≥0.

**Statement**

The value V(B)=max f(y) is nondecreasing and concave. An optimal budget multiplier λ_B is a supergradient of V. If B is interior to the effective domain and V differentiable there, V′(B)=λ_B≥0. The primal optimizer can be nonunique.

**Proof**

Relaxing the budget enlarges the feasible set. Mixing optima for two budgets gives a feasible point for their mixed budget, with value at least the mixture by concavity. For the optimal multiplier at B, the supremum of f(y)+λ_B(B′−cᵀy) over 𝒴 bounds V(B′) by weak duality. Strong duality at B writes this supremum as V(B)+λ_B(B′−B), the supergradient inequality. At an interior differentiability point the two directions identify the derivative. For f(y)=y on 0≤y≤1 with y≤B, V(B)=min(B,1) has a corner at one.

<a id="TCA6.20-T-0908"></a>

## TCA6.20-T-0908 · Discounted Bellman contraction and a stationary optimal policy

Reviewed mathematical proof

**Assumptions**

Use finite states, finite nonempty admissible action sets, bounded rewards $r$, a fixed Markov kernel $P$, and $0\le\beta<1$. The Borel-space version uses a compact-valued upper hemicontinuous action correspondence, bounded continuous rewards, a weakly continuous kernel, and measurable selection of maximizers, with the operator preserving the space of bounded upper semicontinuous functions.

**Statement**

The operator $TV(z)=\max_{a\in U(z)}[r(z,a)+\beta\int V(z')P(dz'\mid z,a)]$ contracts the sup norm with modulus $\beta$. Its unique bounded fixed point $V^\star$ is the optimal value, attained by a deterministic stationary policy.

**Proof**

For maximization over the same set, the difference in maxima is bounded in absolute value by the largest candidate difference. The kernel integral bounds that by $\beta\|V-W\|_\infty$. Completeness and contraction give the unique fixed point. In the Borel version, weak continuity makes the integral of a bounded upper semicontinuous value upper semicontinuous. The compact actions and upper hemicontinuous correspondence ensure maximization and preservation of the value space, and measurable selection gives a greedy policy. In the finite version one can choose a maximizing action directly. The greedy policy operator agrees with $T$ at $V^\star$ and itself contracts, so its discounted value is that fixed point. For any other policy, $V^\star$ bounds each conditional reward-plus-discounted-continuation value. Iterating the bound and using boundedness to let the discounted tail vanish gives the upper bound on its total reward. Uniqueness of the value does not imply uniqueness of the action. Without attainment one obtains only approximate selectors.

<a id="TCA6.20-T-0909"></a>

## TCA6.20-T-0909 · Value-iteration and Bellman-residual error bounds

Reviewed mathematical proof

**Assumptions**

Under the contraction assumptions of TCA6.20-T-0908, set $V_{n+1}=TV_n$ from $V_0$ in the invariant value-function space: bounded functions in the finite model and bounded upper semicontinuous functions in the Borel model.

**Statement**

$\|V_n-V^\star\|_\infty\le\beta^n\|V_0-V^\star\|_\infty$. If $\|TV_n-V_n\|_\infty\le\varepsilon$, then $\|V_n-V^\star\|_\infty\le\varepsilon/(1-\beta)$.

**Proof**

Apply contraction at every iteration with $TV^\star=V^\star$ for the first bound. With $e=\|V_n-V^\star\|_\infty$, inserting $TV_n$ in the difference gives $e\le\varepsilon+\beta e$ by the triangle and contraction inequalities. Rearrangement gives the second bound. A one-state self-loop with zero reward has $TV=\beta V$, attaining the residual bound. No uniqueness of the optimal policy is needed.

<a id="TCA6.20-T-0910"></a>

## TCA6.20-T-0910 · Performance of a greedy policy for an approximate value function

Reviewed mathematical proof

**Assumptions**

Fix a bounded-reward discounted Markov model with $0\le\beta<1$ and attainable, selectable action maximizers. Let $\widehat V$ be bounded with $\|\widehat V-V^\star\|_\infty\le\varepsilon$, and choose $\widehat\pi$ exactly one-step greedy for $\widehat V$.

**Statement**

$\|V^\star-V^{\widehat\pi}\|_\infty\le2\beta\varepsilon/(1-\beta)$. If one-step selection is only within $\delta$ of its maximum, add $\delta/(1-\beta)$ to the bound.

**Proof**

Greediness gives $T_{\widehat\pi}\widehat V=T\widehat V$. In the residual $V^\star-T_{\widehat\pi}V^\star$, insert $T\widehat V$ and use $V^\star=TV^\star$. Two contraction estimates bound it by $2\beta\varepsilon$. Apply the residual estimate of TCA6.20-T-0909 to the contracting policy operator with fixed point $V^{\widehat\pi}$. An approximate one-step selection gives an intermediate discrepancy at most $\delta$, hence the additional term.

<a id="TCA6.20-T-0911"></a>

## TCA6.20-T-0911 · Monotone optimal policies under Topkis conditions

Reviewed mathematical proof

**Assumptions**

States and actions have lattice orders. Feasible actions U(z) are nonempty finite sublattices, or compact sublattices of a Euclidean lattice with an upper semicontinuous maximand. For z≤z′ require U(z)≤_sU(z′): a∈U(z) and b∈U(z′) imply a∧b∈U(z) and a∨b∈U(z′). In a finite-horizon or discounted Bellman problem the maximand Q(z,a) must be defined on the common product of state and action lattices, be supermodular in actions and have increasing state–action differences. Verify this from the reward, continuation value and transition preservation conditions.

**Statement**

The maximizing action set has a least and a greatest element, both nondecreasing in state. When the application requires a measurable policy, also verify measurability of the selected extremes. Ordinary inclusion of action sets does not suffice.

**Proof**

At one state, supermodularity and feasible lattice closure make the meet and join of two optimizers optimal as well. In a finite sublattice take the meet and join of all its elements. In a compact Euclidean sublattice take a finite meet of coordinate minimizers and a finite join of maximizers. Across states take a maximizer a at z and b at z′. Supermodularity gives Q(z,a∨b)−Q(z,b)≥Q(z,a)−Q(z,a∧b)≥0, and increasing differences transfer the left difference to z′. Optimality of b forces all inequalities to be equalities. Thus the meet is optimal at the lower state and the join at the higher state. Applying this to the extremal optimizers gives monotonicity. For U(0)={1}, U(1)={0,1}, and Q=−a, ordinary inclusion holds and increasing differences are zero, yet the optimizer decreases.

<a id="TCA6.20-T-0913"></a>

## TCA6.20-T-0913 · Existence of a finite-horizon ordinary optimum with a closed convex augmented-velocity graph

Reviewed mathematical proof

**Assumptions**

Fix T<∞, an initial condition, and closed state constraints. Feasible ordinary trajectories exist and are uniformly bounded. Dynamics f and running reward ℓ are continuous on feasible state–action pairs, f is locally Lipschitz in state, and terminal reward Ψ is upper semicontinuous. On the relevant compact state region the action graph is measurable and the uniformly bounded augmented correspondence G(z)={(f(z,a),r):a∈U(z), −M≤r≤ℓ(z,a)} is nonempty, compact-valued, convex-valued and upper semicontinuous, with M bounding the rewards. Assume measurable selection of controls witnessing velocities and reward bounds.

**Statement**

An ordinary control attains the maximum of ∫₀ᵀℓ(z(t),a(t))dt+Ψ(z(T)). Pointwise compact action sets and a measurable graph alone are insufficient.

**Proof**

Take a maximizing sequence and augment each state trajectory by its cumulative running reward. The uniform derivative bound gives equicontinuity, so Arzelà–Ascoli gives a uniform limit and a subsequence has weakly converging derivatives. Around any limit time t, upper semicontinuity puts the augmented velocities of nearby states in an arbitrarily small neighborhood of convex G(z(t)). Averaging over a small time window keeps the average there. Pass to the limit, shrink the window at times of differentiability, and then shrink the neighborhood to get membership of the limit derivative almost everywhere. Closed state constraints pass to the limit, and measurable selection from the matching-velocity and reward-bound graph recovers an ordinary control. Upper semicontinuity at the endpoint and recovered running reward at least the limiting reward give attainment. For z′=a, z(0)=0, 0≤z≤1 and T=2, take U(z)=[0,1] below one and U(1)={1}. Maximizing ∫z has upper path min(t,1), approximable by stopping at 1−ε. The plateau would need a=0 at z=1, so the supremum is unattained.

<a id="TCA6.20-T-0914"></a>

## TCA6.20-T-0914 · Normal necessary conditions in the Pontryagin maximum principle

Reviewed mathematical proof

**Assumptions**

Fix a horizon T and the initial state. An optimal process (z*,a*) maximizes ∫ℓ(z,a)dt+Ψ(z(T)) with z′=f(z,a). Assume the appropriate differentiability and local derivative bounds in state, continuity of f and ℓ in actions, well-posed state and admissible needle variations, and a normality qualification. For the standard equations below use a fixed compact control set or a regular control graph for which the required needles are admissible, a free endpoint, and no active state-path constraint.

**Statement**

Normalize p₀=1 and let H(z,a,p)=ℓ(z,a)+pᵀf(z,a). An absolutely continuous costate satisfies z*′=H_p, p′=−H_z and p(T)=∇Ψ(z*(T)); a*(t) maximizes H almost everywhere. Nontriviality is of the pair (p,p₀), allowing p≡0. Active state constraints require the corresponding measure multipliers and endpoint conditions.

**Proof**

At a suitable Lebesgue point t insert a feasible control a for a needle of length ε. The first-order state change divided by ε is initialized after the needle by f(z*(t),a)−f(z*(t),a*(t)) and then follows the f_z variational equation. Solve backward with p(T)=∇Ψ and p′=−ℓ_z−f_zᵀp. Differentiation and integration of its pairing with the variation express the state and terminal reward change as p(t) paired with the initial velocity difference. The direct running reward change makes this the Hamiltonian difference, which optimality requires to be nonpositive. For a fixed compact action set a countable dense test family and continuity give a common almost-everywhere statement. A state-dependent graph needs admissibility and selection qualifications for the analogous variations. For z′=0, ℓ=−a² and Ψ=0, the normal solution can have a*=0, p=0, p₀=1. Active path constraints add their first variation, with multipliers acting on the path inequalities.

<a id="TCA6.20-T-0915"></a>

## TCA6.20-T-0915 · Switching rule for an affine Hamiltonian on a control box

Reviewed mathematical proof

**Assumptions**

Under the normal maximum-principle assumptions of TCA6.20-T-0914, let $H=H_0(z,p)+\sum_j\varphi_j(z,p)a_j$ with the uncoupled admissible box $0\le a_j\le\bar a_j$.

**Statement**

A maximizing control uses $\bar a_j$ when $\varphi_j>0$ and zero when $\varphi_j<0$. At $\varphi_j=0$ first-order maximization leaves the coordinate undetermined. A switching function persistently zero on a positive-measure time interval requires a singular-arc check.

**Proof**

At the fixed state and costate, each linear term $\varphi_j a_j$ can be maximized separately on its interval. A positive coefficient takes the upper endpoint and a negative coefficient takes the lower. A zero coefficient ties the entire interval at first order. Persistent zero calls for further differentiation along the state and costate equations and the appropriate higher-order necessary conditions. Coupled constraints can make the separate endpoint choices jointly infeasible. The switching rule is only necessary without the corresponding verification conditions.

<a id="TCA6.20-T-0916"></a>

## TCA6.20-T-0916 · Classical verification for the infinite-horizon discounted HJB equation

Reviewed mathematical proof

**Assumptions**

Take discount $\delta>0$, feasible dynamics $\dot z=f(z,a)$, and payoff rate $\ell(z,a)$, with the compactness, continuity, and local Lipschitz conditions needed for trajectories and payoffs. Suppose bounded $C^1$ candidate $W$ satisfies $\delta W(z)=\sup_{a\in U(z)}[\ell(z,a)+\nabla W(z)^\top f(z,a)]$. A maximizing feedback is measurable, admits a globally feasible closed-loop trajectory, and the discounted terminal term vanishes.

**Statement**

$W$ equals the infinite-horizon optimal discounted value, and the feasible maximizing feedback is optimal.

**Proof**

Along any admissible path, the chain rule and the HJB inequality give $\frac{d}{dt}[e^{-\delta t}W(z(t))]+e^{-\delta t}\ell(z(t),a(t))\le0$ almost everywhere. Integrate to $T$ and let $T\to\infty$. The vanishing terminal term shows that $W$ upper-bounds every payoff. Along the measurable feasible maximizing feedback all inequalities are equalities, so it attains $W$. Boundedness already ensures vanishing of the discounted terminal term. If boundedness is relaxed, that term needs a separate check: on the positive domain with zero reward and $\dot z=z$, the function $W(z)=z^\delta$ solves the equation but is not the value, and its discounted terminal term does not vanish. Nonsmooth value functions need the corresponding viscosity verification and comparison.

<a id="TCA6.20-T-0917"></a>

## TCA6.20-T-0917 · Stabilizing optimal feedback for continuous-time LQR

Reviewed mathematical proof

**Assumptions**

Use the linearized dynamics y′=Ay+Bu with unsaturated control and quadratic cost ∫₀∞(yᵀQy+uᵀRu)dt, Q⪰0 and R≻0. Let C=Q^{1/2}. Assume (A,B) stabilizable and (C,A) detectable.

**Statement**

The algebraic Riccati equation AᵀP+PA−PBR⁻¹BᵀP+Q=0 has a unique stabilizing positive semidefinite solution P. With K=R⁻¹BᵀP, feedback u=−Ky makes the linear closed loop exponentially stable and attains the minimum infinite-horizon cost y₀ᵀPy₀ in the quadratic model.

**Proof**

Finite-horizon Riccati value matrices with zero terminal cost increase in the positive semidefinite order as the horizon grows. A stabilizing linear feedback gives a uniform quadratic upper bound, so the limit P⪰0 exists. Time translation and continuity of the finite-horizon Riccati flow make the limit an equilibrium, yielding the algebraic equation. For A_c=A−BK, the equation gives A_cᵀP+PA_c=−Q−KᵀRK. An eigenvector with Re s≥0 would have Cv=Kv=0 and Av=sv, contradicting detectability. Thus A_c is Hurwitz. Completing squares gives ℓ+d(yᵀPy)/dt=(u+Ky)ᵀR(u+Ky). Any finite-cost input has u,Cy∈L². Detectability gives L with A−LC Hurwitz, so use y′=(A−LC)y+Bu+LCy to show y(t)→0 by exponential convolution, splitting off the old-input exponential tail and bounding the recent L² tail. Integration then gives cost at least y₀ᵀPy₀, with equality under the stable feedback. Any stabilizing positive semidefinite solution gives the same optimal quadratic value and hence equals P. Without stabilizability, y′=y with B=0 and Q=1 has infinite cost for nonzero initial states.

<a id="TCA6.20-T-0923"></a>

## TCA6.20-T-0923 · Convex CVaR optimization for convex losses

Reviewed mathematical proof

**Assumptions**

Let decisions a lie in a convex domain. Fix α∈(0,1) and assume L(a,ξ) is almost surely convex in a, measurable in the random scenario, and integrable. For attainment assume a nonempty compact convex feasible set, almost-sure lower semicontinuity in a, and an integrable common lower bound m(ξ)≤L(a,ξ). A finite scenario set is a simple instance.

**Statement**

Define C(a)=inf_{η∈ℝ}{η+(1−α)⁻¹E[(L(a,ξ)−η)_+]}. Then C is convex. The minimum is attained under the attainment hypotheses and is unique if C is strictly convex.

**Proof**

Since positive part is convex and nondecreasing, (L(a,ξ)−η)_+ is jointly convex in (a,η), as is its expectation plus the linear η term. Mix near-minimizing η values for two decisions and send the approximation errors to zero to get convexity after partial infimization. Write c=(1−α)⁻¹>1. Fatou’s lemma and the continuous η term make the joint objective lower semicontinuous. It is bounded below both by η and by (1−c)η+cE m, so η remains uniformly bounded on any sublevel set of finite height. Compactness and lower semicontinuity yield a joint minimizer, hence a minimizer of C. Strict convexity excludes two distinct minimizing decisions.

<a id="TCA6.20-T-0924"></a>

## TCA6.20-T-0924 · A Lipschitz expectation bound over a first-order Wasserstein ball

Reviewed mathematical proof

**Assumptions**

On a metric space (Ξ,d), the reference P̂ and comparison laws have finite first moments and the loss ℓ is L-Lipschitz. Set ε≥0 and 𝒫_ε={P:W₁(P,P̂)≤ε}.

**Statement**

sup_{P∈𝒫_ε}E_Pℓ≤E_{P̂}ℓ+Lε. If the loss also depends on a decision and is convex scenario by scenario, the robust expected loss over the same fixed ball is convex.

**Proof**

For any coupling γ of P and P̂, E_Pℓ−E_{P̂}ℓ=∫[ℓ(x)−ℓ(y)]dγ≤L∫d(x,y)dγ. Taking the infimum over couplings and supremum over the ball gives the inequality. Each expected loss is convex in the decision and the pointwise supremum preserves convexity. Equality can fail. On the two-point space at distance one take ℓ(x)=x and P̂=δ₁. The worst expectation is already one, while the bound is 1+ε for ε>0.

<a id="TCA6.20-T-0927"></a>

## TCA6.20-T-0927 · Pure Nash equilibrium for public-good interface investment

Reviewed mathematical proof

**Assumptions**

There are finitely many players. Each strategy set A_i is nonempty, compact and convex in a finite-dimensional Euclidean space. Payoffs u_i(a_i,a_{−i}) are continuous on profiles and quasiconcave in own action a_i. The public-good interface model u_i=B_i(Σ_j a_j)−c_i(a_i) is one setting in which to check these assumptions.

**Statement**

A pure-strategy Nash equilibrium exists.

**Proof**

At fixed a_{−i}, continuity and compactness give a nonempty compact best-response set. Quasiconcavity makes mixtures of maximizers optimal, so the set is convex. For convergent opponents and best responses a_{−i}^n→a_{−i} and b_i^n→b_i, take limits in u_i(b_i^n,a_{−i}^n)≥u_i(a_i,a_{−i}^n) for every alternative a_i. This gives a closed graph, hence upper semicontinuity with values in the fixed compact action set. The product of best responses has these properties on the compact convex profile space. Kakutani’s theorem gives a fixed point, which is a pure Nash equilibrium.

<a id="TCA6.20-T-0928"></a>

## TCA6.20-T-0928 · Nash uniqueness under Rosen’s diagonal strict concavity condition

Reviewed mathematical proof

**Assumptions**

Finitely many players have nonempty convex strategy sets and payoffs concave and differentiable in their own actions. Some weights r_i>0 give a pseudo-gradient g(a)=(r_i∇_{a_i}u_i(a))_i satisfying (a−b)ᵀ[g(a)−g(b)]<0 for distinct profiles a,b. Existence additionally uses compactness and continuity or the corresponding best-response hypotheses.

**Statement**

There is at most one Nash equilibrium. Under the additional existence hypotheses there is exactly one.

**Proof**

Suppose a and b are equilibria. At a, take the first-order inequalities in direction b_i−a_i, weight by r_i and sum to get (b−a)ᵀg(a)≤0. At b, directions a_i−b_i give (a−b)ᵀg(b)≤0. Together they imply (a−b)ᵀ[g(a)−g(b)]≥0, contradicting the strict condition unless a=b. Compact convex strategies and continuous own-concave payoffs give existence via the best-response fixed point.

<a id="TCA6.20-T-0929"></a>

## TCA6.20-T-0929 · An exact potential for public-good interface investment

Reviewed mathematical proof

**Assumptions**

Let G=Σ_i a_i and u_i(a)=B(G)−c_i(a_i), with a common benefit function B for all players. For existence take finite strategy sets, or compact strategy sets and a continuous potential.

**Statement**

Φ(a)=B(G)−Σ_i c_i(a_i) is an exact potential. A finite game has a pure Nash equilibrium and every path of strict unilateral improvements terminates. In the continuous compact case every global potential maximizer is a pure Nash equilibrium.

**Proof**

A unilateral change by i leaves other costs fixed. The potential change is the change in B less the change in i’s cost, exactly the change in u_i. Thus a global potential maximizer admits no strictly profitable unilateral deviation. Such a maximizer exists on a finite profile set or by continuity on a compact one. In the finite case every strict improvement raises Φ, preventing revisits and forcing termination.

<a id="TCA6.20-T-0930"></a>

## TCA6.20-T-0930 · Conditional underinvestment in homogeneous public-good interfaces

Reviewed mathematical proof

**Assumptions**

There are n≥2 homogeneous players with identical strategy intervals and payoffs B(G)−c(a_i), where G=Σ_i a_i. Compare a unique interior Nash equilibrium and a unique interior social optimum. On the relevant interval B′>0, B″≤0, c′>0 and c″>0. Social welfare is Σ_i B(G)−Σ_i c(a_i).

**Statement**

The Nash and socially optimal profiles are symmetric, and their totals satisfy G^N<G^S. Their interior conditions are B′(G^N)=c′(G^N/n) and nB′(G^S)=c′(G^S/n).

**Proof**

Permuting players preserves the model, so uniqueness makes both profiles symmetric. Differentiate the private objective and the social objective to obtain the stated first-order conditions. At G^N the social marginal surplus is nB′(G^N)−c′(G^N/n)=(n−1)B′(G^N)>0. This difference strictly decreases with G because marginal benefit is nonincreasing and marginal cost strictly increasing. Its zero at the interior social optimum therefore occurs at G^S>G^N. The strict ranking does not extend by this argument to heterogeneous, boundary, or negative-externality cases.

<a id="TCA6.20-T-0932"></a>

## TCA6.20-T-0932 · Coarse-correlated welfare bound in a smooth game

Reviewed mathematical proof

**Assumptions**

Let welfare W≥0, λ>0 and μ≥0, and let a* be an attainable optimum. There are fixed deviations b_i(a*) independent of the sampled current profile a, satisfying Σ_i u_i(b_i(a*),a_{−i})≥λW(a*)−μW(a) at every a. Payoffs and welfare are integrable, and EΣ_i u_i(a)≤EW(a) under the coarse correlated equilibrium.

**Statement**

Every such coarse correlated equilibrium σ satisfies E_σW≥λW(a*)/(1+μ). For positive optimal welfare the price of anarchy is at most (1+μ)/λ.

**Proof**

The coarse correlated inequalities give E u_i(a)≥E u_i(b_i(a*),a_{−i}) for the fixed deviations that do not depend on recommendations. Sum and apply the pointwise smoothness inequality and the welfare bound to get EW≥λW(a*)−μEW. Rearrangement proves the result. If a deviation depends on the current recommendation, this coarse correlated inequality is unavailable without a stronger equilibrium condition.

<a id="TCA6.20-T-0933"></a>

## TCA6.20-T-0933 · VCG efficiency and dominant-strategy truthfulness

Reviewed mathematical proof

**Assumptions**

All reports share the same feasible outcome set 𝒳, the reported welfare maximum is attained, and there is a fixed implementable tie rule. Player i has private valuation v_i(x,θ_i), transferable payments and utility valuation minus payment. Use a Groves payment p_i=h_i(θ_{−i})−Σ_{j≠i}v_j(x*,θ_j), where h_i is independent of i’s report.

**Statement**

Truthful reporting is weakly dominant. When everyone reports truthfully the chosen outcome maximizes true total valuation. Budget balance is a separate property.

**Proof**

Fix others’ reports. For any outcome x induced by i’s report, i’s true utility equals v_i(x,θ_i)+Σ_{j≠i}v_j(x,report_j)−h_i(report_{−i}). The last term is fixed. A truthful report causes the mechanism to maximize the preceding expression, so no feasible outcome induced by a misreport gives greater utility. If every report is truthful, welfare maximization yields efficiency. Attainment can be ensured by finiteness or compactness and continuity. The dominance argument does not require independently drawn types.

<a id="TCA6.20-T-0934"></a>

## TCA6.20-T-0934 · Bilateral trade impossibility with independent overlapping private types

Reviewed mathematical proof

**Assumptions**

There is one risk-neutral buyer and one risk-neutral seller with quasilinear preferences. Buyer value B and seller cost S are independent and continuous, with genuinely overlapping support intervals [b_min,b_max] and [s_min,s_max]. Payoffs are integrable and interim outside utilities are normalized to zero. Both trading and nontrading type pairs occur with positive probability.

**Statement**

No mechanism simultaneously satisfies Bayesian incentive compatibility, interim individual rationality, ex ante weak budget balance, and ex post efficient trade.

**Proof**

Efficiency trades exactly when B≥S, up to null ties, so the interim trade probabilities are q_B(b)=F_S(b) and q_S(s)=1−F_B(s). The two incentive inequalities bound buyer utility increments and give U_B(b)=U_B(b_min)+∫_{b_min}^bq_B(x)dx; the seller cost direction reverses to give U_S(s)=U_S(s_max)+∫_s^{s_max}q_S(x)dx. Interim rationality makes both endpoint terms nonnegative. Tonelli therefore bounds the buyer’s expected rent below by ∫_{b_min}^∞F_S(x)(1−F_B(x))dx and the seller’s by the integral of the same integrand over (−∞,s_max]. Independence and (B−S)_+=∫1_{S≤x<B}dx express expected gains from trade as the whole-line integral. The two rent intervals cover its positive support and count a strictly positive overlapping part twice. Thus E(U_B+U_S)>E(B−S)_+. Ex ante weak budget balance instead requires buyer payments to cover seller receipts in expectation, so expected total utility cannot exceed gains from trade.

<a id="TCA6.20-T-0935"></a>

## TCA6.20-T-0935 · Minimum incentive spread for hidden action with binary success

Reviewed mathematical proof

**Assumptions**

A risk-neutral quasilinear agent chooses unobservable effort e∈{0,1}, with success probability p_e and cost c_e. Let Δp=p₁−p₀>0 and Δc=c₁−c₀>0. The contract pays w₁ on success and w₀ on failure. Where participation is imposed, use reservation utility ū. Limited liability means w₀,w₁≥0.

**Statement**

With ties resolved in favor of high effort, high effort is incentive compatible exactly when Δp(w₁−w₀)≥Δc. Strict preference for high effort requires a strict inequality. Under weak implementation, limited liability, and the specified participation constraint, the minimum expected high-effort payment is max{ū+c₁,p₁Δc/Δp}.

**Proof**

The expected utility of effort e is w₀+p_e(w₁−w₀)−c_e. Subtract to get the incentive comparison. Put d=Δc/Δp. The high-effort expected payment m=w₀+p₁(w₁−w₀) must satisfy m≥ū+c₁ for participation and m≥p₁d for incentives and nonnegative w₀. Set w₀=max{0,ū+c₁−p₁d} and w₁=w₀+d to attain the bound. Equality in the incentive condition is sufficient only under the stated tie rule.

<a id="TCA6.20-T-0936"></a>

## TCA6.20-T-0936 · Bayes-adaptive Bellman recursion on belief states

Reviewed mathematical proof

**Assumptions**

Let θ be a fixed unknown parameter with given prior and a fixed model. Conditional on θ, observed state z and action a, let the joint probability of next observable state z′ and signal y be p_θ(z′,y∣z,a). The belief b is the posterior from the complete observed history. The available action set U(z,b) is determined by the observed state and posterior. Conditional on θ, the expected reward r_θ(z,a) is bounded. For stationary existence take finite nonempty state, parameter, feasible action and observation sets, a measurable nonempty U(z,b), and discount β∈[0,1).

**Statement**

The pair (z,b) is Markov sufficient. Set p_b=Σ_θ b(θ)p_θ and update b′(θ)=b(θ)p_θ(z′,y∣z,a)/p_b(z′,y∣z,a) at positive predictive probability. The Bellman equation is V(z,b)=max_{a∈U(z,b)}{Σ_θb(θ)r_θ(z,a)+βΣ_{z′,y}p_b V(z′,b′)}. The finite branch has a unique bounded value and a deterministic stationary optimal policy.

**Proof**

Given the posterior and action, the mixture kernel gives the next observational distribution and Bayes’ rule gives the new belief, so their joint transition only uses (z,b,a). If observed rewards convey additional information, include them in the joint observation as well. Finite sums and Bayes updates at positive-predictive outcomes are measurable; zero-probability updates can be defined arbitrarily. On bounded measurable values the finite maximum preserves the Bellman sup-norm bound β‖V−W‖∞. Contraction gives the unique fixed point. A fixed tie rule supplies a measurable stationary maximizer, whose optimality follows by fixed-policy contraction or the vanishing discounted remainder. Discarding z′ when it carries parameter information generally produces the wrong posterior.

<a id="TCA6.20-T-0937"></a>

## TCA6.20-T-0937 · The value of free, ignorable information is nonnegative

Reviewed mathematical proof

**Assumptions**

After observing a signal the decision maker can still use the original actions and objective. The signal is free and actions may depend on it. Payoffs have an integrable upper envelope and satisfy the required conditional-expectation and measurable selection conditions. When the optimum is not attained, use the supremum over measurable near-optimal policies. In a Blackwell comparison, the stated garbling kernel can simulate the old experiment.

**Statement**

The optimal expected value with the added signal, or with the Blackwell more informative experiment, is no smaller. With a no-observation baseline and attained choices, E[max_a E(U(a,θ)∣Y)]≥max_a E U(a,θ).

**Proof**

With added observations, any old strategy can ignore the new part and run unchanged. For a Blackwell comparison, draw a simulated old signal through the garbling kernel and follow the old decision rule. This reproduces its joint law and expected payoff. Taking the supremum over old strategies gives the value comparison. In the no-observation case the conditional maximum is at least E(U(a,θ)∣Y) for every fixed a. Take total expectation and then the supremum over a. Costs, enforced disclosure, or strategic responses change the feasible decision problem and enter the net value.

<a id="TCA6.20-T-0938"></a>

## TCA6.20-T-0938 · Greedy guarantee for adaptive submodular search with unit costs

Reviewed mathematical proof

**Assumptions**

Use finitely many items, fixed outcome and observation laws, and item outcomes revealed on selection. Costs are one and the budget is k≥1. Given any partial realization ψ, each available item’s conditional expected marginal gain Δ(e∣ψ) of F(S,Φ) is nonnegative and nonincreasing as ψ grows. These are adaptive monotonicity and submodularity. The expected empty-set value is nonnegative. Greedy chooses a largest current conditional marginal.

**Statement**

The greedy k-step expected value is at least 1−(1−1/k)^k≥1−1/e times the optimal k-step value. More precisely the same factor compares the two values after subtracting their empty-set baseline.

**Proof**

Let g_i be greedy’s expected value after i steps, and O the optimal expected value. Virtually continue after a greedy history with the optimal policy acting on its own observations, reusing any already available item observations. At most k additional items are selected. On the same outcome realization this concatenation contains the optimal selected set. Reversing policy concatenation order leaves the union unchanged and adaptive monotonicity bounds its expected value below by O. Conditional on the greedy history, adaptive submodularity bounds every later conditional marginal by the current largest marginal, so O−g_i≤k(g_{i+1}−g_i). Iteration gives O−g_k≤(1−1/k)^k(O−g₀). If items run out, pad with zero-gain steps. Static submodularity alone does not bound these conditional marginals.

<a id="TCA6.20-T-0939"></a>

## TCA6.20-T-0939 · The scope of certainty equivalence in LQG control

Reviewed mathematical proof

**Assumptions**

Use standard LQG with known parameters, linear state and observation equations, independent additive Gaussian noise, a Gaussian initial law, and quadratic loss. Controls are adapted to the available history and unconstrained in amplitude, with positive semidefinite state weights and positive definite control weights. The observation operator, noise and future information quality are unaffected by control. Assume the finite-horizon problem is well-posed, or the required stabilizability, detectability and integrability for the infinite-horizon application.

**Statement**

The optimal output feedback combines the Kalman estimate of the conditional mean with full-state Riccati feedback, substituting that mean for the state. Certainty equivalence can fail when actions affect later information.

**Proof**

Conditional on the current history, a known input shifts the predicted mean. The Kalman covariance recursion uses only the specified state and observation matrices and noise, so its innovation covariance is likewise unaffected by current control. For conditional mean m and covariance P, E[xᵀQx∣history]=mᵀQm+tr(QP). In dynamic programming, the next estimate has conditional mean A m+B a and a zero-mean update with control-independent covariance. Thus its next-stage quadratic value has conditional expectation (A m+B a)ᵀ P_{t+1}(A m+B a) plus a control-independent trace, where P_{t+1} is the next value’s quadratic coefficient. Backward induction from the quadratic terminal loss and completion of squares give the full-state Riccati recursion and feedback acting on m. For a counterexample, take unknown X∼N(0,1). At the first stage an observation reveals X at cost 0<c<1, or is skipped. Then choose a with loss (a−X)². Neither first-stage action changes the current mean of X. Skipping leads to a=0 and loss one in expectation, while observing leads to a=X and total cost c. Using the current mean alone misses the future value of the observation.

<a id="TCA6.20-T-0957"></a>

## TCA6.20-T-0957 · Bernoulli tests and separation conditions for finite Blackwell dominance

Reviewed mathematical proof

**Assumptions**

Consider two experiments on the same nonempty finite state-parameter set $\Theta$, with finite observation spaces and randomized decision rules. Affine normalization writes finite losses as payoffs $u(\theta,a)\in[0,1]$. For each task, after $(\theta,a)$ use common independent randomization to generate a two-point lifetime $B\in\{0,1\}$ with success probability $u(\theta,a)$.

**Statement**

The following are equivalent. First, $\mathcal E$ Blackwell-dominates $\mathcal F$. Second, for every prior, finite action set, and bounded loss, the minimum Bayes risk under $\mathcal E$ is no greater than under $\mathcal F$. Third, for every such Bernoulli-payoff task, the optimal two-point lifetime under $\mathcal E$ first-order stochastically dominates the optimal two-point lifetime under $\mathcal F$. In testing the third condition, one can fix the uniform prior and label actions by $\mathcal F$'s observations while allowing all payoff matrices in $[0,1]$. A restricted task family gives the converse exactly when it separates each nondominant pair under consideration. For fixed $\mathcal E$ and a fixed finite rival output set, a finite separating family is obtained from the garbling polytope.

**Proof**

Write the experiments as row-stochastic matrices $P,Q$. If $Q=PK$, use the stochastic kernel $K$ to simulate $\mathcal F$'s observation, then apply any $\mathcal F$ decision rule. The conditional action law is the same, preserving achievable Bayes payoff in all tasks and proving the second and third claims from the first. For thresholds $0\le t<1$, two-point survival equals success probability. At all other thresholds the tails agree. Optimal success probability equals the maximum Bayes payoff. An affine transformation using a nonzero scale reverses bounded losses into payoffs, while constant losses yield ties. Thus the second and third claims are equivalent. If $Q\notin\mathcal C=\{PK:K\text{ row stochastic}\}$, let $M^*\in\mathcal C$ be a Euclidean nearest point. The right derivative of squared distance along the segment from $M^*$ to any $M\in\mathcal C$ is nonnegative at zero. Hence $U=Q-M^*$ satisfies $\langle U,M-M^*\rangle\le0$ and $\langle U,Q-M^*\rangle>0$. Label actions by the observations of $Q$, use the uniform prior, and apply a common positive affine normalization to the entries of $U$ into $[0,1]$. Row sums equal one, so strict inner-product separation is preserved. Under $\mathcal F$, reporting the observation gives strictly greater success than every $\mathcal E$ rule. This single task refutes dominance. The necessary and sufficient separation property for restricted families follows. With fixed rival output domain, row-stochastic $K$ form a polytope and their linear image $\mathcal C$ is a polytope. Use a finite half-space description, splitting affine equalities into two inequalities, and convert each into a Bernoulli test as above. Every rival violating one inequality is separated by its test.

<a id="TCA6.20-T-0958"></a>

## TCA6.20-T-0958 · One-dimensional Wasserstein distance, directed mean difference, and first-order stochastic dominance

Reviewed mathematical proof

**Assumptions**

Let $D_1,D_2$ be laws on the real line with finite absolute first moments. Let $F_i(t)=P(T_i\le t)$ be right-continuous and $Q_i(p)=\inf\{t:F_i(t)\ge p\}$. The nonnegative lifetime case additionally assumes $T_i\ge0$.

**Statement**

For such one-dimensional laws, $W_1(D_2,D_1)=\int_{\mathbb R}|F_2(t)-F_1(t)|\,dt=\int_0^1|Q_2(p)-Q_1(p)|\,dp$. For nonnegative lifetimes this also equals $\int_0^\infty|S_2(t)-S_1(t)|\,dt$, where $S_i(t)=P(T_i>t)$. For all real laws with finite absolute first moments, $D_2\succeq_{\rm FSD}D_1$ if and only if $W_1(D_2,D_1)=\mathbb ET_2-\mathbb ET_1$. A small $W_1$ alone or combined with a positive mean gap cannot establish the direction of dominance.

**Proof**

For any coupling $(X_2,X_1)$, use $|X_2-X_1|=\int_{\mathbb R}|\mathbf1_{\{X_2\le t\}}-\mathbf1_{\{X_1\le t\}}|\,dt$, Tonelli, and the triangle inequality to obtain $E|X_2-X_1|\ge\int|F_2-F_1|$. The quantile coupling $X_i=Q_i(U)$ with common uniform $U$ makes the indicator events nested at every threshold, giving equality with coupling cost equal to the quantile integral. For nonnegative variables use $S_i=1-F_i$ and equality on the negative half-line. The signed layer-cake identity and finite first moments give $\mathbb ET_2-\mathbb ET_1=\int_{\mathbb R}(F_1-F_2)\,dt$. For $g=F_1-F_2$, the difference $W_1-(\mathbb ET_2-\mathbb ET_1)=2\int g_-\,dt$. Stochastic dominance means $g\ge0$ everywhere, proving equality. Conversely, if the integral vanishes then the negative part vanishes almost everywhere. Any $g(t)<0$ would persist by right continuity over an interval of positive length, a contradiction. Thus the directed equality is equivalent to dominance.

<a id="TCA6.20-T-0966"></a>

## TCA6.20-T-0966 · A deterministic schedule with the same permissions dominates randomized W/R discovery

Reviewed mathematical proof

**Assumptions**

W sets the state to 1. R returns Θx and then resets the state to zero. Standards 0 and 1 are admissible and calibration is transportable. Serial composition and local storage within a task are permissible. Use common deadlines, the same work-unit hazard law, and the scheduling charge specified in the source.

**Statement**

Under the stated W/R contract, an eight-work-unit deterministic scheduler without persistent rewriting first-order stochastically dominates every finite randomized fixed-slot protocol with R≥1.

**Proof**

Run WR on the two admissible standards and record their outputs and labels. Transportable calibration gives a deterministic decoding table for the two target outputs, so a target WR run delivers the correct result with only within-task state. Scheduling costs 1, two calibrations cost 4, preparation costs 1, and the target run costs 2, totaling 8. The source fixed-slot protocol costs 5 per slot plus 3. Each source slot independently identifies with probability 1/4, and failure of all slots is followed by a symmetric guess, giving accuracy 1−(3/4)^R/2. Use the common deadline and a shared hazard threshold for the monotone work-hazard clock: spending more work cannot improve pre-delivery survival. At delivery the deterministic method is correct, and under the source deadline law correct delivery is weakly safer than incorrect delivery when coupled with common post-delivery hazard draws. Survival is therefore no lower at every horizon, with a strict gain at the source's post-delivery comparison horizon.

<a id="TCA6.20-T-0970"></a>

## TCA6.20-T-0970 · A paid signal under fixed latent risk gives mean lifetime 4943/1200 and an exact threshold

Reviewed mathematical proof

**Assumptions**

The latent risk type Z is fixed with equal prior probabilities. Survival of the initial diagnosis has probability b=197/320 independently of Z. Conditional on survival, report accuracy is p=9/10. Subsequent per-period survival rates for the correct and incorrect responses are 13/16 and 5/8, respectively. Fixed policies do not read feedback.

**Statement**

A single paid diagnosis followed by a fixed response chosen from the report gives mean lifetime 4943/1200>4. More generally, at effective report accuracy p≥1/2, it strictly improves on a static response within the same kernel if and only if b(1+p)>9/8.

**Proof**

Write s_G=13/16 and s_W=5/8. At integer horizons h≥1, the diagnostic tail is q_L(h)=b[p s_G^{h−1}+(1−p)s_W^{h−1}], whereas the static tail is q_H(h)=(s_G^h+s_W^h)/2. Both tails are one at h=0. Summing the geometric series gives m_L=1+b[(16/3)p+(8/3)(1−p)]=1+(8/3)b(1+p) and m_H=4. The threshold is b(1+p)>9/8. Substituting b=197/320 and p=9/10 yields m_L=4943/1200. At these parameters q_L(1)=197/320<23/32=q_H(1), while their tail ratio tends to 2bp/s_G>1, so the curves cross. Both geometrically decaying tails have zero mass at infinity.

<a id="TCA6.20-T-0972"></a>

## TCA6.20-T-0972 · A positive example with internal testing, noisy reporting, and rejection or installation

Reviewed mathematical proof

**Assumptions**

Use the fixed fee menu, period-end settlement, and per-path spending cap. In the uninstalled state death occurs first with probability δ+c, where 0<δ≤δ+c≤1. On survival, attempt with probability t∈[0,1]. The newly drawn candidate is independent and fair, the match report flips independently with probability ε∈[0,1], and only a positive report triggers installation. The correct and incorrect installed hazards obey 0<δG<δW≤1. Set A=(1−δ−c)t(1−ε)/2 and B=(1−δ−c)tε/2.

**Statement**

Under the stated kernel, report-triggered installation strictly improves on the frozen policy's mean lifetime if and only if A(δ/δG−1)+B(δ/δW−1)>c. If ε<1/2, it also first-order stochastically dominates an independent fair acceptance gate with the same acceptance probability.

**Proof**

In the uninstalled state one earns the current active period, the installed means are 1/δG and 1/δW, and uninstalled continuation has mass 1−δ−c−A−B. Hence V=[1+A/δG+B/δW]/[δ+c+A+B]. Cross-multiplication by the positive denominators in V>1/δ gives the threshold. An independent fair coin also installs on half of the attempted trials, so the waiting kernel through installation or death before installation is the same. Couple the waiting and installation time, then use a common uniform draw for correctness probabilities 1−ε and 1/2. When ε<1/2 the report procedure is pathwise no worse in installed correctness. Use shared period hazard draws thereafter. The lower hazard of correct installation gives no earlier termination on every coupled path.

<a id="TCA6.20-T-0982"></a>

## TCA6.20-T-0982 · R100 paid learning with c=.971859 separates feedback from every feedback-free open-loop policy

Reviewed mathematical proof

**Assumptions**

Use the frozen R100 contract. Draw the good-process assignment fairly once and keep it fixed, with aG∈[.89,.91], aB∈[.49,.51], and independent weak tasks of probability in [.39,.41]. Each successful input gives two qualified membranes through the paid pipeline with lag L₀≤5. Demand H∈{1,2} is paid before delivery under actual serial protection. Both sources share the independent report flip rate δ∈[0,.05]. Pay for 100 reports per source. Opening stock is 480, all training and waits use at most 215 periods, and postcommitment startup consumes at most 10. After choosing a source the learning policy keeps it. Qualification and all accounts need hold only on [0,10000]. The fair benchmark includes any prearranged or independently randomized sequence, with no source changes based on report, arrivals or inventory and no additional opening credit.

**Statement**

On the specified closed R100 parameter domain with inventory 480, paid feedback learning has strictly greater survival at the prespecified n=4000 and strictly greater RMST through H=10000 than any predetermined or independently randomized open-loop sequence. The respective gaps exceed .4176 and 2393.

**Proof**

The report separation is at least (1−2·.05)(.89−.51)=.342. Hoeffding applied to the two groups of 100 and deviations from their mean midpoint bounds wrong selection by 2e^{−100(.342)²/2}=2e^{−5.8482}. Each correct training history leaves at least 50 units. Charge the worst startup lag 10, leaving 40. In the shifted mathematical filtration pairing arrivals with their completion-date tasks, X=2A_good−H has worst E e^{−.1 X}=.3471e^{−.1}+.5429+.0429e^.1+.0671e^.2<1. Include failures only after the virtual stock starting at 40 can cross 2, with probability at most e^{−3.8}. A union bound gives uniform c through 10000. For any fixed open-loop sequence, grant zero lag and no fees. Its means across the two assignments average at most −.17n, so one assignment has at most that mean. Survival requires 480+ΣX≥0. Since X∈[−2,1], Hoeffding at n=4000 bounds survival in that assignment by exp[−2(.17n−480)²/(9n)]=e^{−20/9}. The other assignment contributes at most one, giving β=(1+e^{−20/9})/2, also after averaging an independent schedule seed. Survival monotonicity bounds open-loop restricted mean by 4000+6000β and the learner's by a lower bound 10000c. Their endpoint and restricted-mean gains exceed .4176 and 2393.

<a id="TCA6.20-T-0988"></a>

## TCA6.20-T-0988 · At H=30 the report policy beats every continuous-time precommitment in terminal survival

Reviewed mathematical proof

**Assumptions**

Use the frozen H=30 twelve-state atomic menu on (M,Q,P)∈{H,I}×{E,G,B}×{0,1}, starting with empty material, P=0 and a fair initial M, with the common-origin comparison under the frozen hidden-orientation contract. GF/GS are fresh/source production, CF/CS fresh/source calibration, and RM paid repair. Available material, service durations and hazards, in-service material erasure, installation damage and repair death or completion failure use the frozen positive kernels. Fresh draws and repair resets are independently fair. Open-loop schedules are preselected words with continuous waits and independent mixtures, with no new reports and no free interruption of atomic services. The candidate pays for repair after the specified public orientation-flip report, without access to true states.

**Statement**

In the frozen twelve-state atomic model at H=30, the candidate policy that recovers according to the public report has q strictly greater than that of every continuous-time precommitted word over CF/CS/GF/GS/RM and every independently randomized mixture of such words. The certified margin is at least 14727/274877906944.

**Proof**

First apply the deletion rules. Without GS, replace C by holding on the same calendar, and replace nonproductive tails by holding. Before the first C, GS=GF, and the first CS equals CF. An unfinished tail service can be replaced by holding. This leaves 345 useful-material words and the separate GF/RM class, whose ten words and continuous wait simplices give upper bound 38211/16777216. For a continuous wait box let u=e^{−νt}, a=κtu and g=1−u+(κ/ν)[1−u(1+νt)]. After factoring out e^{−(κ+η)t}, the P0 rows use uT_Q to retain mode and protection and 1−u to reach I/E/P0. The P1 rows use uT_Q to keep protection, aT_Q to lose it and g to reach I/E/P0. Here T_Q retains or erases material according to e^{−ωt}. Thus the exact scaled live mass is M+c(t)P with c(t)=(κ/ν)(1−u), with an extra repair factor (1−ζ)e^{−5ξ}. Bound positive entries outward using exponential endpoints and extrema of κtu. Tighten each upper coordinate to min(u_i,M_U−Σ_{j≠i}l_j) using the true mass bound, which discards no feasible distribution. At scale 2^40 the certificate closes 803 boxes across all 345 words with none unresolved, giving upper bound 627607161/274877906944. Subtract the larger upper bound from candidate lower bound 38307/16777216 to get 14727/274877906944. Independent mixtures preserve the upper bound by linearity. The source interval certificate 含校准连续菜单_十二态攻击证据.json has SHA-256 0b024a09639221c02e16ee014f4fb2cb8fe6d59afc146b5a42098b9c3a33075f. This proves a terminal gain, while four GF operations have a higher restricted mean.

<a id="TCA6.20-T-0990"></a>

## TCA6.20-T-0990 · Immediate production is optimal over the entire menu in the first feasible deployment window

Reviewed mathematical proof

**Assumptions**

Start from common origin E/P0. Activities are atomic and cannot be interrupted for free. G takes τ>0 and δ is the shortest activity duration including G, so 0<δ≤τ. Only completion of production G installs protection. An empty-slot wait gives no extra observations. A common failure of rate ν locks mode I, and true M/P/σ or future events cannot be queried. Other actions cannot protect before G or directly lower the baseline hazard. Fix θ>0, κ,η,ν≥0, h₀=θ+η and λ=κ+ν.

**Statement**

In the first feasible deployment window τ<H≤τ+δ, immediate fresh/SOURCE G followed by holding reaches the pointwise q and RMST upper bounds for the entire registered public-feedback menu and equals the precommitment optimum.

**Proof**

An earlier different atom makes the first G complete no earlier than τ+δ≥H. Two G atoms make the second complete no earlier than 2τ≥H. Completion exactly at H has no effect on earlier tails or survival at that instant. The only effective protection path waits a≥0, completes one fresh/SOURCE G at b=a+τ and then holds. Conditional on initial public history h and orientation σ let γ=P(M=H|h,σ). The fair fresh draw and survival without a common failure to b give gain γe^{−(h₀+ν)b}Dλ(t−b)/2; it is zero for t≤b. Here Dλ(s)=θ[e^{−(λ+η)s}−e^{−h₀s}]/(θ−λ), with continuous limit θs e^{−h₀s}. Since Dλ′=θe^{−h₀s}−(λ+η)Dλ, the derivative with respect to b is −e^{−(h₀+ν)b}[θe^{−h₀s}+(θ−κ)Dλ(s)], up to the nonnegative coefficient. The bracket is positive when κ≤θ. If κ>θ put A=κ+ν−θ>0. The bracket divided by e^{−h₀s} becomes θ[1−(κ−θ)(1−e^{−As})/A]>0. Thus compare the earliest G for each h,σ and allowed wait before averaging over actual histories. It maximizes survival pointwise, with possible equality for γ=0, and hence maximizes the restricted mean. It is a precommitment, so both menus have the same optimum.

<a id="TCA6.20-T-0994"></a>

## TCA6.20-T-0994 · Parametric training, FIFO protection, and comparison with open-loop policies

Reviewed mathematical proof

**Assumptions**

Use a single-stream FIFO inventory with demand before deliveries. A successful input yields g qualified items after lag L. The iid demand D∈{d₋,…,d₊} has mean μ and 1≤d₋≤d₊, independent of arrivals and reports. Good and bad arrival rates satisfy a_G>a_B. Draw their physical assignment fairly once; conditional on it, inputs are independent. Opening stock q₀≤B, overflow is discarded, and delivered residual life S>ceil(B/d₋). Each source has n independent Bernoulli reports with separation Δ>0. Prepay c₀+2nc, finish training at T_n=2n+τ, and fix the selected source after commitment with startup lag L. Require R_n=q₀−c₀−2nc−d₊(2n+τ+L)>d₊ and H≥2n+τ+L+1. Choose θ>0 with E e^{−θ(gA_G−D)}≤1, and let ρ=μ−g(a_G+a_B)/2>0 and W=g+d₊−d₋. Open-loop schedules are precommitted or independent mixtures and may receive opening credit K for the upper bound, with no arrival, stock or report feedback. All other costs are payable on each actual prefix.

**Statement**

The learning lower bound is c_n=(1−e^{−nΔ²}−e^{−θ(R_n−d₊)}−H e^{−θ(B−d₊)})₊. After N the open-loop tail is at most β_N=[1+exp(−2(ρN−q₀−K)₊²/(NW²))]/2. The restricted-mean gain is at least Hc_n−N−(H−N)β_N. Under the stated equal three-way risk allocation and the other fixed capacity, qualification and resource gates, the integer training window is ceil[log(3/η)/Δ²]≤n≤floor(n_afford), where n_afford=min{[q₀−c₀−d₊(τ+L)−d₊−θ^{−1}log(3/η)]/[2(c+d₊)],(H−τ−L−1)/2}, with B≥d₊+θ^{−1}log(3H/η).

**Proof**

The mean report difference is nΔ. Hoeffding on 2n independent width-one terms bounds wrong selection by e^{−nΔ²}. Ignoring training deliveries leaves R_n after worst-case training and startup. Each task consumes at least d₋ items, so a FIFO item at position j≤B is used within ceil(j/d₋) tasks and before expiry. Pair postcommitment arrivals to their shifted completion-date tasks. The virtual stock Z_k=min(B,Z_{k−1}+gA_G−D) is a lower bound for actual stock, and failure requires a crossing Z≤d₊. Use the uncapped exponential supermartingale on the first excursion and each later excursion from capacity until the next upper hit. Bounds are e^{−θ(R_n−d₊)} on the first and e^{−θ(B−d₊)} on at most H later excursions. The union with wrong selection yields c_n. Any fixed open-loop schedule has mean net supply at most −ρN in at least one assignment. Survival requires q₀+K+Σ(gA−D)≥0. Hoeffding with width W bounds that assignment, and the fair mixture gives β_N, also for independently randomized schedules. Integrating the early upper bound one and late β_N yields the gain. Requiring each risk term to be at most η/3 gives the statistical lower endpoint, the two affordability and time upper endpoints, and the stated capacity gate. This is feasibility of the chosen certificate.

<a id="TCA6.20-T-1018"></a>

## TCA6.20-T-1018 · Joint regeneration accounting and a capacity upper bound for every policy

Reviewed mathematical proof

**Assumptions**

Let $n\ge2$ be finite, with positive $V,K_i,\beta_i,\delta_i$. The $x_i$ are actual material component inventories under a fixed generative template. The common external work or material bottleneck has throughput bound $V$. Set $\Phi(x)=\prod_{i=1}^n x_i/(K_i+x_i)$ and $F(x)=V\Phi(x)$. The product form assumes independent fast equilibrium of the required gates with inventories acting as reservoirs. Given finite nonnegative $x(0)$, admissible processes have nonnegative absolutely continuous states and measurable allocations $u_0,u_i\ge0$, with $u_0+\sum_i u_i\le1$. Almost everywhere, $\dot x_i=\beta_i u_iF(x)-\delta_i x_i$ and $\dot Y=u_0F(x)$, with $Y(0)=0$. Manufacturing and external output draw on this same flow with no free extra supply. History-dependent and randomized policies are admissible when they generate such valid trajectories. Write $V_c=\min_{x_i>0}M(x)/\Phi(x)$ for the critical throughput analyzed in TCA6.20-T-1019.

**Statement**

Set $S=\sum_i x_i/\beta_i$, $M=\sum_i\delta_i x_i/\beta_i$, and $J=\max(F-M)$. Every admissible policy satisfies $S(T)+Y(T)\le S(0)+TJ$. If $J>0$ and a maximizing state is available as the start, constant allocation attains $Y(T)=TJ$.

**Proof**

The equations give $S'=F\sum_i u_i-M$ and $Y'=Fu_0$. Hence $S'+Y'\le F-M\le J(V)$, and integration proves the bound, including $Y(T)\le S(0)+TJ(V)$ by nonnegativity of stock. Smooth bounded $F$ and $x_i'\le\beta_i V-\delta_i x_i$ give unique global nonnegative solutions for fixed exogenous measurable bounded allocations. Valid history-based or randomized policies satisfy the same inequality pathwise. Feasibility of a discontinuous closed-loop rule still requires existence of its trajectories. For example, with $n=2$, all component parameters one, $V=16$, $x_0=(1,1)$, $u_1=\mathbf1_{\{x_1\le1\}}$, and $u_0=u_2=0$, the discontinuity can preclude a solution. Since $F$ is bounded and $M$ is positive linear, a maximum exists. With $J>0$ it is interior and $F^*>M^*>0$. The fixed allocation $u_i=\delta_i x_i^*/(\beta_i F^*)$ and $u_0=1-M^*/F^*$ is feasible and keeps all stocks at $x^*$ while producing $J$. It yields the maximum long-run rate when that same start is available. For an arbitrary initial state the argument gives an upper bound but does not establish reachability of $x^*$. If $F\le M$ globally, $Y(T)\le S(0)$ and every long-run average vanishes, including at criticality. If $V<V_c$, $S'\le-(1-V/V_c)\delta_{\min}S$ gives exponential decay; at criticality nonzero stock can remain stationary with zero output.

<a id="TCA6.20-T-1019"></a>

## TCA6.20-T-1019 · Exact threshold and one-scalar optimization for a heterogeneous common gate

Reviewed mathematical proof

**Assumptions**

Use C01 with strictly positive parameters and $n\ge2$. At $V=V_c$ total output is finite, although a constant nonzero inventory with zero net output is possible.

**Statement**

Set $a_i=\delta_iK_i/\beta_i$. Define $\theta_i$ by $\theta_i^2/(1-\theta_i)=\eta a_i$. There is a unique $\eta_c$ with $\sum_i\theta_i=1$, and $V_c=1/[\eta_c\prod_i(1-\theta_i)]$. Positive capacity $J>0$ holds if and only if $V>V_c$. Then the same scalar expression for $V$ determines a unique $\eta<\eta_c$ and $J=(1-\sum_i\theta_i)/\eta$.

**Proof**

Write $d_i=\delta_i/\beta_i$, $S=\sum_i x_i/\beta_i$, and $M=\sum_i d_i x_i$. The budget gives $(S+Y)'=F(u_0+\sum_i u_i)-M\le F-M\le J(V)$ on every valid, possibly randomized history. Boundedness of $F\le V$ and linear coercivity of $M$ give existence of the maximizer. The origin gives $J\ge0$. A positive maximizer is interior with $F^*>M^*>0$, and $u_i=d_i x_i^*/F^*$, $u_0=1-M^*/F^*$ attain $J$ from that available start. For the threshold use $z_i=x_i/K_i$, $a_i=d_i K_i$, and minimize $H=(\sum_i a_i z_i)\prod_i(1+z_i)/z_i$. It diverges when any coordinate tends to infinity or when a bounded sequence approaches the boundary with some nonzero coordinate limit. At the all-zero limit, let $t=\max_i z_i$. Then $H\ge a_{\min}t/t^n\to\infty$ because $n\ge2$. Thus an interior minimum exists. The stationary equations are $a_i/M=1/[z_i(1+z_i)]$. Define $\theta_i=1/(1+z_i)$ and $\eta=1/M$, giving $\theta_i^2/(1-\theta_i)=\eta a_i$, $\eta a_i z_i=\theta_i$, and $\sum_i\theta_i=1$. Each root rises continuously and strictly from zero to one with $\eta$, so $\eta_c$ is unique. Existence and uniqueness of the stationary point give the global minimum and stated $V_c$. Therefore $J>0$ precisely above $V_c$. At a positive maximum of $F-M$, $\partial F/\partial z_i=F/[z_i(1+z_i)]$ gives the same root equation with $\eta=1/F$. Then $M=\sum_i\theta_i/\eta$, and positivity gives $\sum_i\theta_i<1$ and $\eta<\eta_c$. Use $F=V\prod_i(1-\theta_i)=1/\eta$. Implicit differentiation gives $\eta\theta_i'=\theta_i(1-\theta_i)/(2-\theta_i)$ and $\eta\,d\log V/d\eta=-1+\sum_i\theta_i/(2-\theta_i)<0$ for $\eta\le\eta_c$. This yields uniqueness of the positive maximizing state and the displayed formula for $J$. At $V=V_c$, $F\le M$ and $Y\le S(0)$, with possible maintenance of nonzero stock and zero output. At $V<V_c$, stock decays exponentially by $S'\le-(1-V/V_c)\delta_{\min}S$. With $n=1$ the threshold is infimum $a$ and has no interior minimizing point. If a necessary initial component is zero it stays zero because the product flow vanishes, even above threshold. For two components, $\theta_1+\theta_2=1$ gives $(\theta_1/\theta_2)^3=a_1/a_2$ and $V_c=(a_1^{1/3}+a_2^{1/3})^3$. Equal $a_i=a$ gives $\theta_i=1/n$, $V_c=an^{n+1}/(n-1)^{n-1}$, and $V_c/(an^2)\to e$. Equal $a_i$ need not imply equal $K_i$, and this conditional scaling uses the product-gate assumptions.

<a id="TCA6.20-T-1020"></a>

## TCA6.20-T-1020 · Water-filling dominance across policies for the Schur-concave class

Reviewed mathematical proof

**Assumptions**

Fix $n\ge2$, common decay rate $\delta>0$, $\beta_i=1$, and a finite nonnegative initial inventory $x(0)=a$. An admissible process has nonnegative absolutely continuous states and measurable allocations $u_0,\ldots,u_n\ge0$ with $\sum_{i=0}^n u_i\le1$. The equations $\dot x_i=F(x)u_i-\delta x_i$ and $\dot Y=F(x)u_0$ hold almost everywhere, and $Y(0)=0$. On the nonnegative orthant, $F$ is nonnegative, bounded, locally Lipschitz, coordinatewise nondecreasing, and Schur-concave, with $F=0$ whenever any component is zero. The water-filling policy allocates all processing to manufacture. Compare total inventory and instantaneous processing.

**Statement**

Let $w_i(b)=\max(a_i,\ell(b))$, where $\ell$ solves $\sum_i(w_i-a_i)=b$. The water-filling path satisfies $B_g'=e^{\delta t}F(e^{-\delta t}w(B_g))$ and $B_g(0)=0$. Its total inventory and instantaneous processing at every time are at least those of each valid policy.

**Proof**

Use the floor-constrained water level $w_i(b)=\max\{a_i,\ell(b)\}$, taking $\ell(0)=\min_i a_i$. The vector $w$ is continuous, piecewise linear, coordinatewise nondecreasing, with sum $\sum_i a_i+b$. For any $z_i\ge a_i$ of the same sum, $z$ majorizes $w(b)$. Indeed, transfer from an excess $z_i>w_i$ to a deficit $z_j<w_j$. The deficit must have $w_j=\ell$, and $z_i>w_i\ge\ell$. Transfer $\min\{z_i-w_i,w_j-z_j\}$. The donor stays at or above $\ell$, the recipient at or below $\ell$, the floors and total remain fixed, and at least one discrepancy disappears. Finitely many such Robin Hood transfers reach $w$. Each decreases majorization, so Schur concavity makes processing nondecreasing. Positive common scaling preserves majorization. Set $g(t,b)=e^{\delta t}F(e^{-\delta t}w(b))$. This is locally Lipschitz in $b$ on finite time intervals and is bounded by $Ce^{\delta t}$. Thus $W'=g(t,W)$ with $W(0)=0$ has a global solution. Use $x^g=e^{-\delta t}w(W)$, sharing manufacturing equally among water-level components, and select the admissible measurable allocation at breakpoints and zero-flow segments. For any policy, $z_i=e^{\delta t}x_i$ satisfies $z_i'=e^{\delta t}F(x)u_i\ge0$, so $z_i\ge a_i$. For $B=\sum_i(z_i-a_i)$, the budget and static majorization give $B'=e^{\delta t}F(x)\sum_i u_i\le e^{\delta t}F(x)\le e^{\delta t}F(e^{-\delta t}w(B))=g(t,B)$. Scalar absolutely continuous comparison gives $B\le W$. The static majorization lemma and coordinatewise monotonicity give $\sum_i x_i\le\sum_i x_i^g$ and $F(x)\le F(x^g)$ at every time. Common decay and nonnegative investment provide the coordinate floors. Without coordinatewise monotonicity the total-stock argument remains valid, but it does not imply instantaneous processing dominance.

<a id="TCA6.20-T-1021"></a>

## TCA6.20-T-1021 · Scalar capacity for a fixed seed in the Schur-concave class

Reviewed mathematical proof

**Assumptions**

Use the C03 contract. Long-run capacity is the achievable long-run average under legal policies. The class need not have only two levels, as shown by $q=2<J=12$.

**Statement**

If water-filling never becomes balanced, fixed-seed long-run capacity is zero and total output is finite. If balance is reached in finite time, write $r'=G(r)/n$ and $G(r)=F(r\mathbf1)-n\delta r$. Let $R$ be the limit of that actual trajectory. Then $q=\max_{0\le v\le R}G(v)$, and if $q=0$ total output is finite.

**Proof**

Let $m=\max_i a_i$, $b_{\rm bal}=nm-\sum_i a_i$, and $\tau$ the first time $W$ reaches $b_{\rm bal}$, with $\tau=0$ for a balanced start and $\infty$ if unreachable. Set $h(r)=F(r\mathbf1)$, $G(r)=h(r)-n\delta r$, and $q(a)=\sup_\pi\liminf_{T\to\infty}Y(T)/T$. When $\tau=\infty$, the water-fill transformed mass has $\sum_i w_i(W)<nm$, hence policy stocks decay at least as fast as the bound $nm e^{-\delta t}$. Local Lipschitzness and $F(0)=0$ give $F(x)\le L\|x\|$ near zero. Bounded early processing and an integrable late exponential bound give finite total output. When $\tau<\infty$, equal components start at $r_0=m e^{-\delta\tau}$ and follow $r'=G(r)/n$. Boundedness of $h$, local Lipschitzness, and $h(0)=0$ give a bounded nonnegative path. It is stationary or monotone without crossing an equilibrium, so $r\to R$ and $G(R)=0$. Each policy has $F(x)\le h(S/n)$ by Schur concavity and $S\le nr(t)$. With $Q(s)=\max_{0\le v\le s}G(v)$, a continuous function, $(S+Y)'\le Q(r(t))$. Integrate and divide by $T$ to get $q\le Q(R)$. If $Q(R)>0$, take a maximizer $0<r^*<R$. If $r^*\le r_0$, turn off all allocations and decay to it in finite time. If $r^*>r_0$, the increasing water-fill path reaches it in finite time. Maintain it using $u_i=\delta r^*/h(r^*)$ and $u_0=1-n\delta r^*/h(r^*)$, attaining $Q(R)$. If $Q(R)=0$, a strictly increasing path from $r_0<R$ would contradict $G>0$ on $(r_0,R)$, so $r_0\ge R$. If it decreases, $G\le0$ on $[R,r_0]$. Consequently $G\le0$ on $[0,r_0]$ and $(S+Y)'\le G(S/n)\le0$ for all policies after $\tau$. Thus $Y(\infty)\le C\tau+nr_0$. The free-seed envelope is $J=\max_{r\ge0}G(r)$. For the intermediate example use $n=2,\delta=1$ and $F(x,y)=h(\min\{x,y\})$, with $h(r)=4r$ on $[0,1]$, $4$ on $[1,3]$, $4+16(r-3)$ on $[3,4]$, and $20$ thereafter. This is bounded, monotone, locally Lipschitz, zero on the requisite boundary, and Schur-concave. The low maximum of $G$ is 2 at 1 and the global maximum is 12 at 4. From $(1,1)$ water-filling tends to $R=2$, yielding $q=2$. Alternatively $S\le4$ is invariant by scalar comparison and $F-S\le2$ there, while $u_1=u_2=1/4,u_0=1/2$ attains 2. This example respects the same budget and admissible information.

<a id="TCA6.20-T-1022"></a>

## TCA6.20-T-1022 · A finite critical clock for arbitrary imbalanced homogeneous seeds

Reviewed mathematical proof

**Assumptions**

Use homogeneous $n\ge2$, common $K=k>0$ and $\delta>0$, $\beta_i=1$, and a product gate above threshold $V>V_c$. Let $W$ be the transformed stock increment of C03. Finite-precision certification of the critical equality is separate.

**Statement**

For initial state $a$, take $m=\max_i a_i$, the smaller positive surplus root $r_-$ of $F(r\mathbf1)-n\delta r$, and $b_{\rm bal}=\sum_i(m-a_i)$. If $m>r_-$, put $t_c=\log(m/r_-)/\delta$. Then fixed-seed capacity is $q=J$ exactly when $W(t_c)>b_{\rm bal}$, and zero otherwise. If $m\le r_-$ there is also failure.

**Proof**

Write $A_0=\sum_i a_i$ and let $\tau$ be the first time $W=b_{\rm bal}=nm-A_0$, with $\tau=\infty$ when absent and zero for a balanced start. The threshold is $V_c=\delta k n^{n+1}/(n-1)^{n-1}$. At or below it, $F\le\delta S$ globally by maximizing processing at balance for any fixed total $S$, so $Y(T)\le A_0$. Above it, the no-output balanced scalar equation is $\dot r=(V/n)(r/(k+r))^n-\delta r$. The positive equilibria $r_-<(n-1)k<r_+$ solve $V r^{n-1}/[n(k+r)^n]=\delta$, whose left-hand side peaks uniquely at $(n-1)k$. Thus $J=\max_{r\ge0}\{V(r/(k+r))^n-n\delta r\}>0$ is also the all-state maximum surplus, giving $Y(T)+S(T)\le A_0+JT$. If $\tau=\infty$, $W<b_{\rm bal}$ and dominance bounds all stocks by $nm e^{-\delta t}$. Thus the output integral is at most $V(nm/k)^n/(n\delta)$, and it is zero if $m=0$. If $\tau<\infty$, the balanced path starts at $m e^{-\delta\tau}$. When this is at most $r_-$ it stays there or below, and so $S\le nr_-$ for every policy after $\tau$. Hence $F\le\delta S$ and $Y(T)-Y(\tau)\le S(\tau)\le nr_-$, giving finite total output. When $m e^{-\delta\tau}>r_-$, choose a positive-surplus maximizer $r^*\in(r_-,r_+)$. Grow by the balanced no-output flow from below, or let all stocks decay from above, to reach $r^*$ in finite time. Maintain it with $u_i=\delta r^*/F^*$ and $u_0=1-n\delta r^*/F^*$, attaining $J$. To obtain the clock rule, if $m\le r_-$ then $S\le nr_-$ is invariant by scalar comparison and $Y\le A_0$. Otherwise a highest unfilled component of the greedy path remains at $m e^{-\delta t}$ before balance. If balance occurs, all components are then positive and $W$ increases strictly afterwards. The same holds after a positive balanced start. Thus $W(t_c)>b_{\rm bal}$ is exactly $\tau<t_c$, which makes the balanced seed strictly exceed $r_-$. Equality gives $\tau=t_c$. If the threshold has not been reached, all greedy components at $t_c$ are at most $r_-$ and all policies subsequently remain below the total-stock threshold. This is a scalar finite-time criterion whose exact critical equality still requires controlled arithmetic.

<a id="TCA6.20-T-1023"></a>

## TCA6.20-T-1023 · Equal total seed work can still give different startup outcomes

Reviewed mathematical proof

**Assumptions**

Compare the same product gate, control domain, and modeled work units. Actual physical preparation costs are outside this counterexample.

**Statement**

Take $n=2$, $K_1=K_2=\delta=1$, $\beta_i=1$, and $V=12$. The seeds $(1/2,1/2)$ and $(9999/10000,1/10000)$ have the same total stock of one, but long-run capacities $J>0$ and zero, respectively.

**Proof**

All parameters, rules, allocations, and the time convention agree, with no extra material inputs. Here $r_-=2-\sqrt3$ and $1/4<r_-<1/2$. The balanced seed has $\tau=0$ and components $1/2>r_-$, so paid no-output growth followed by maintenance achieves $J>0$. For the imbalanced seed $(m,a)=(9999/10000,1/10000)$, $t_c=\log(m/r_-)>0$. Before greedy balance, the high component is $x=m e^{-t}$ and the transformed low component $z=e^t y$ obeys $z'=e^t12xy/[(1+x)(1+y)]\le(12x/(1+x))z$. Integration gives $z(t)\le a[(1+m)/(1+m e^{-t})]^{12}$. For $t\le t_c$, the ratio is at most $(1+m)/(1+r_-)$, which is strictly below $8/5$, hence $z(t)<(8/5)^{12}/10000<m$, using $8^{12}<9999\cdot5^{12}$. Balance by $t_c$ would require $z=m$ at its first occurrence. Thus balance is later or absent, the exact clock criterion gives $q=0$, and every policy produces finite total output. Exchanging the two coordinates has the same conclusion. This analytic argument isolates seed composition; finite-time numerical integration is supplementary and does not establish the quantified policy comparison.

<a id="TCA6.20-T-1024"></a>

## TCA6.20-T-1024 · Paid connectivity and a fixed-seed dichotomy for heterogeneous Monod gates

Reviewed mathematical proof

**Assumptions**

Use the C01 contract with $J>0$. If $J=0$, the all-policy total-output bound still applies. The result does not give an explicit boundary for all successful seeds.

**Statement**

In the heterogeneous Monod model, $P=\{x>0:F(x)>M(x)\}$ is open and convex in log coordinates. Any two of its points are connected by a finite admissible path under the same budget. A fixed seed has $q=J>0$ if and only if some admissible path enters $P$ in finite time. If $P$ is unreachable then every policy satisfies $Y(T)\le S(0)$.

**Proof**

Write $z_i=x_i/K_i=e^{y_i}$ and $a_i=\delta_iK_i/\beta_i$. The log of the maintenance-to-gate ratio is $\log H_z(e^y)=\log(\sum_i a_i e^{y_i})+\sum_i\log(1+e^{y_i})-\sum_i y_i$. Log-sum-exp is convex and every softplus term strictly convex, so the positive-surplus sublevel set is open and convex in log coordinates. For $x^a,x^b\in P$, take their log-linear path $\gamma_i(s)=\exp[(1-s)\log x_i^a+s\log x_i^b]$, $0\le s\le1$. On the compact path let $\varepsilon=\min(F(\gamma)-M(\gamma))>0$ and $v_i=\gamma_i'$. Choose finite $\tau$ large enough for $v_i/\tau+\delta_i\gamma_i\ge0$ and $\sum_i v_i/(\tau\beta_i)\le\varepsilon$ throughout, for example above the positive parts of the lower bounds from negative log slopes divided by $\delta_i$ and weighted total slope divided by $\varepsilon$. Put $u_i(t)=[v_i(t/\tau)/\tau+\delta_i\gamma_i(t/\tau)]/[\beta_iF(\gamma(t/\tau))]$ and $u_0=0$. Allocations are nonnegative and sum at most one, and they realize $\gamma(t/\tau)$ with every transition funded in the same flow. This feasible construction assumes known state and parameters. If $J>0$, a global positive maximizer belongs to $P$. From finite entry in $P$, reach that point by the constructed path and then maintain it with $u_i=\delta_i x_i^*/(\beta_iF^*)$, $u_0=1-M^*/F^*$. The transient does not change the long-run rate, and the all-policy bound gives $q=J$. If no path reaches $P$, then $F-M\le0$ on every valid path, including zero-component boundaries, so $(S+Y)'\le0$ implies $Y(T)\le S(0)$. When $J=0$ the global budget bound gives the same conclusion. There is no intermediate positive capacity under this contract. For other bounded locally Lipschitz gates vanishing on component-zero boundaries, the same proof works if positive surplus points can be linked to a positive maximizer by positive $C^1$ paths. Connectivity matters. For two components with $\beta_i=\delta_i=1$, let $S=x_1+x_2$ and $F=f(S)4x_1x_2/S^2$ off zero, with $F(0)=0$. Take $f=2S$ on $[0,2]$, $4(3-S)$ on $[2,3]$, zero on $[3,7]$, $20(S-7)$ on $[7,8]$, $20(9-S)$ on $[8,9]$, and zero beyond. The global maximum surplus is 12 at $(4,4)$. From $(1,1)$, $S\le3$ stays invariant by scalar comparison with $w'=f(w)-w$, giving surplus at most 2. Maintenance using quarter shares and half the flow for output attains 2, a strict intermediate level.

<a id="TCA6.20-T-1027"></a>

## TCA6.20-T-1027 · Algebraic equilibrium capacity with finite binding sites

Reviewed mathematical proof

**Assumptions**

Assume independent sites, common $K>0$, $n\ge2$, fixed external carrier $e>0$, instantaneous algebraic equilibrium, common decay $\delta>0$, and the original shared budget and work units. A finite-rate dynamic reduction is separate.

**Statement**

Write $\psi_e(\theta)=K\theta/(1-\theta)+e\theta$ and $\theta_e=\psi_e^{-1}$. Equilibrium processing is $F=V\prod_i\theta_e(x_i)$. The threshold concerns existence with a freely selectable finite positive seed. There exist a finite positive initial inventory and an admissible policy with positive long-run mean output if and only if $V>V_c$. Capacity from a prescribed seed is evaluated separately by the reachable balanced segment of C04. The threshold is $V_c=n\delta\min_{0<\theta<1}[K/(1-\theta)+e]/\theta^{n-1}$ and the unique minimizing $\theta$ satisfies $K[n\theta-(n-1)]=(n-1)e(1-\theta)^2$.

**Proof**

At equilibrium $E_S=e\prod_{i\in S}(c_i/K)/\prod_j(1+c_j/K)$, so $\theta_i=c_i/(K+c_i)$ and occupied amount is $e\theta_i$. Total stock is $x_i=c_i+e\theta_i=\psi_e(\theta_i)$. The map is increasing and strictly convex with derivatives $K/(1-\theta)^2+e$ and $2K/(1-\theta)^3$. Its inverse is smooth and strictly concave, vanishes at zero, and equals $[x+K+e-\sqrt{(x+K+e)^2-4ex}]/(2e)$. Its logarithm is strictly concave on the positive axis. Thus $F_e(x)=\gamma e\prod_i\theta_e(x_i)$, with $V=\gamma e$, satisfies the boundedness, monotonicity, Schur concavity, and gate hypotheses of the water-filling capacity theorem via Karamata applied to $\sum_i\log\theta_e(x_i)$. The budget equations are $x_i'=u_iF_e-\delta x_i$ and $Y'=u_0F_e$ with $\sum_{i=0}^n u_i\le1$. With free finite seed, Schur concavity at each fixed total makes a balanced positive surplus necessary and sufficient. If $F_e(r\mathbf1)>n\delta r$, maintenance shares $u_i=\delta r/F_e(r\mathbf1)$ and $u_0=1-n\delta r/F_e(r\mathbf1)$ realize it. Substitution of $r=\psi_e(\theta)$ gives the threshold objective, diverging at both endpoints. Differentiation gives the stated stationary equation. Its left side strictly increases, its right side decreases, and the solution lies in $((n-1)/n,1)$, proving uniqueness. For $e=0$, the comparison gives $\theta=(n-1)/n$ and $V_c(0)=\delta K n^{n+1}/(n-1)^{n-1}$. Every $e>0$ raises this threshold at fixed $V$, since the added term is strictly positive even at the new minimizer. At or below threshold, $F_e\le\delta\sum_i x_i$ and $Y(T)\le\sum_i x_i(0)$. As a counterexample to using the free-ligand formula on total stocks, take $n=2$, $K=e=\delta=1$, and $\gamma=10$. Then $\theta_*=2-\sqrt2$ gives stock 2 and $V_c=6+4\sqrt2>10$, so all policies have zero average. Naively replacing $\theta_e(x_i)$ by $x_i/(1+x_i)$ gives threshold eight and erroneous positive output $40/9-4=4/9$ from the same $(2,2)$. Varying $e$ physically also changes $V=\gamma e$. If $\gamma\le n\delta$, no positive surplus is possible. If $\gamma>n\delta$, sufficiently large $e$ works, specifically above $n\delta K/\max_{0<\theta<1}(1-\theta)(\gamma\theta^{n-1}-n\delta)$. This mathematical comparison assumes the carrier is accounted for.

<a id="TCA6.20-T-1030"></a>

## TCA6.20-T-1030 · Capacity separation between zero and $J$ at exactly equal initial work

Reviewed mathematical proof

**Assumptions**

Use the frozen C12 contract, with $\tau>0$ and $r^*$ a positive-surplus maximizer. Compare different execution stages under the same rules and exactly equal initial total work.

**Statement**

Fix $0<z_L<h(a)<z_H$. Put $W^*=na+\tau h(a)$ and $r_{L,H}=(W^*-\tau z_{L,H})/n$. If $\tau$ is smaller than both $n(r^*-a)/(h(a)-z_L)$ and $na/(z_H-h(a))$, then $q_L=J$ and $q_H=0$, with $Y(T)\le W^*$ for every policy in the latter state.

**Proof**

Use $W'+Y'=g(r)-(1-u-v)z\le g(r)$. The closed convex domain $D=\{0\le r\le a,\ nr+\tau z\le W^*,\ z\ge0\}$ is positively invariant. At $r=a$ it has $z\le h(a)$, so $r'\le0$. At $W=W^*$ with $r\le a$, $W'=g(r)-(1-u)z\le0$, and zero faces point inward. These boundary inequalities for a locally Lipschitz field under measurable time controls preserve the absolutely continuous trajectories. State H starts in $D$ with $g\le0$, giving $Y(T)\le W^*$. From L use $u=1,v=0$. Initially $r_L\in(a,r^*)$ and $z_L<h(a)$. While $z<h(a)$ and $r>a$, one has $r'<0$, $z'>0$, and $W'=g(r)>0$. Reaching $r=a$ first would imply $W\le W^*$, a contradiction. If $z$ never reached $h(a)$, monotone bounded convergence would give the equilibrium $(a,h(a))$ and return $W$ to $W^*$, also impossible. Thus $z$ reaches $h(a)$ at $r>a$ in finite time, followed by $r>a,z>h(a)$ with $r<r^*$ for some interval. Choose a dominated state $(s,t)$ there with $a<s<r$ and $n\delta s<t<h(s)$ and $t<z$. Its positive-drift cooperative trajectory increases to $(b,h(b))$, so the L path reaches $r^*$ at $z\ge n\delta r^*$. Maintain $r^*$ with $u=n\delta r^*/z$ and $v=1-u$, producing output rate tending to $J$. The global budget gives the matching $Y(T)\le W^*+JT$. The proof also yields a fixed-$\tau$ open interval: continuous dependence preserves entrance into the strict successful quadrant near L. Starting H with greedy control, $r<a$ and $g(r)<0$ imply $W<W^*$ after a short time while $r<a$. This persists for nearby initial budgets, giving subsequent invariance of $D$. Arbitrary control paths are dominated in $(r,z)$ by the greedy path by cooperativity, so all retain $r\le a$ and output at most their own $W(0)$. The intersected neighborhood works for both branches.

<a id="TCA6.20-T-1031"></a>

## TCA6.20-T-1031 · An open equal-work interval for execution-stage separation at fixed $\tau$

Reviewed mathematical proof

**Assumptions**

Use every model and control assumption in C13. The neighborhood size may depend on fixed $\tau$, with no uniform width asserted as $\tau\to0$.

**Statement**

Fix any $\tau$ satisfying both strict C13 bounds. There is $\varepsilon(\tau)>0$ so that if $|W-W^*|<\varepsilon(\tau)$, the equal-budget starts $((W-\tau z_L)/n,z_L)$ and $((W-\tau z_H)/n,z_H)$ still give $q=J$ and zero, respectively.

**Proof**

The identity $W'+Y'=g(r)-(1-u-v)z$ implies forward invariance of $D=\{0\le r\le a,\ nr+\tau z\le W^*,\ z\ge0\}$. At $r=a$, $z\le h(a)$ prevents upward crossing. At $W=W^*$ with $r\le a$, $W'=g(r)-(1-u)z\le0$; zero boundaries point inward. These inequalities apply to the locally Lipschitz field with measurable time controls. The H state at $W^*$ lies in $D$, where total output is bounded by $W(0)$. At L let $u=1,v=0$. Before $z$ reaches $h(a)$, $r$ decreases, $z$ increases, and $W$ strictly increases on $a<r<r^*$. Hitting $r=a$ while $z\le h(a)$ would require $W\le W^*$. Convergence without reaching $h(a)$ would give $(a,h(a))$ and the same contradiction. Hence the L path enters the strict region $a<r<r^*$, $z>h(a)$ at a finite time $t_L$. There choose a lower state $(s,t)$ with $a<s<r$, $n\delta s<t<h(s)$ and $t<z$. Its cooperative positive-drift path increases to $(b,h(b))$. L reaches $r^*$ in finite time with $z\ge n\delta r^*$ and maintains it by $u=n\delta r^*/z,v=1-u$, attaining $J$ by the inventory upper bound. Finite-time continuous dependence preserves the strict condition at $t_L$ for initial budgets near $W^*$. For H, greedy starts at $0<r_H<a$ and $g(r_H)<0$. At some short time $t_H>0$ it still has $r<a$ and has $W<W^*$. Nearby budgets preserve $r<a$ up to $t_H$ and these strict conditions at $t_H$, placing the greedy continuation in $D$. Every admissible path from the same start is dominated in $(r,z)$ by greedy through cooperative comparison. All therefore satisfy $r\le a$ and the budget identity gives $Y\le W(0)$, so $q=0$. Intersect the two open initial neighborhoods with the positivity and $r_L<r^*$ restrictions. No discontinuous feedback well-posedness is assumed.

<a id="TCA6.20-T-1032"></a>

## TCA6.20-T-1032 · Exact zero-regret threshold for correct static labels

Reviewed mathematical proof

**Assumptions**

Fix a finite simple undirected graph $G=(V,E)$ with $n=|V|\ge2$, no isolated vertices, and $1\le D_j=\deg(j)\le d$. Put $P_{ji}=1/D_j$ for $i\in N(j)$ and zero otherwise, and let exposure be $p_j(S)=\sum_iP_{ji}1_{\{i\in S\}}$. Sites have independent Poisson opportunities of rate $\nu>0$. Learning succeeds with probability $sr$, and copying succeeds with probability $s$ when the uniformly drawn neighbor is active, with $0<s\le1$, $\mu=\nu s$, and $0<r<1/d$. Each active site independently dies at rate $\delta>0$. The full configuration $S$ is visible. The static map $g:V\to\{1,\ldots,k\}$, $1\le k\le n$, is chosen before the initial state and reward and remains fixed during execution. Only the recipient label is revealed before acting; exact identity, mechanism, neighbor source, and outcome are revealed afterwards. Predictable policies use configuration, time, completed event records, and private randomness, with no cumulative intervention budget. The group learning probability $u_{g(j)}$ gives inactive-site birth rate $\mu[p_j(S)+u_{g(j)}(r-p_j(S))]$. Let $\mathcal F_n=\{f:f(\varnothing)=0,\ 0\le f(S\cup\{j\})-f(S)\le1/n\}$. At public initial state $S_0$ and public horizon $T$, $V_{g,f}(S_0,T)$ is the optimal expected terminal payoff of the informed comparator with the same labels. The candidate is blind to $f$, which does not affect the dynamics. Write $R_g(T)=\inf_{\pi\ {\rm blind}}\sup_{S_0}\sup_{f\in\mathcal F_n}[V_{g,f}(S_0,T)-E_{S_0}^{\pi}f(S_T)]$ and $R_{G,k}(T)=\inf_{|g(V)|\le k}R_g(T)$. The worst-case payoff may be selected after the candidate policy is chosen, but is fixed along the path. The design infimum is taken separately for each fixed $T$; a selected design remains static. Vertices $j,q$ are twins if $j=q$ or $N(j)\setminus\{q\}=N(q)\setminus\{j\}$. Let $m$ be the number of twin classes, $D=(m-k)_+$, $\rho=D/n$, $t_*=1/(\nu+\delta)$, and $C_d=2d^2+1$.

Use a simple undirected graph without isolated vertices and with maximum degree at most $d$. Suppose $0<r<1/d$ and $\mu,\delta>0$. The action precedes observation of the current recipient, the full configuration is visible, and the informed comparator has the same labels. The fixed terminal rewards are monotone and Lipschitz in normalized Hamming distance.

**Statement**

If the graph has $m$ twin classes, an exactly zero-regret static design for every horizon, initial state, and admissible reward exists if and only if the label budget satisfies $k\ge m$.

**Proof**

For the $q_c$ retained pairs in group $c$, the learning-side and copying-side first-order losses are $a_c(1-x_c)$ and $b_cx_c$, where $a_c=(q_c/n)\mu r$ and $b_c\ge(q_c/n)\mu(1/d-r)$. These coefficients sum the respective birth-rate gaps over the target vertices with weight $1/n$, as in the same short-time construction in TCA6.20-T-1033.

For same-label vertices that are not twins, orient the pair so that one endpoint has an exclusive neighbor $w$. Put each twin class's representative in its label group and pair representatives within groups. This gives at least $(m-k)/2$ mixed pairs with disjoint endpoints if $m>k$. Two supports, each the union of the pair's closed neighborhoods, can intersect only if two endpoints are at distance at most two. Such a ball has at most $1+d^2$ vertices, so the support conflict degree is at most $2d^2$. Greedily retain $Q\ge(m-k)/(2C_d)$ disjoint supports with $C_d=2d^2+1$. Activate the witnesses initially, giving paired exposures 0 and at least $1/d$. Fix any blind policy. For each group use its expected learning fraction $x_c=T^{-1}E\int_0^Tu_c\,dt$ to select one side as a fixed reward support, not as a path-adaptive target. The larger first-order loss is at least $a_cb_c/(a_c+b_c)\ge(q_c/n)\mu d r(1/d-r)$ for $q_c$ retained pairs in the group. The change in generator on the selected $Q$ target vertices and their neighbors is bounded in expectation by $D_0(Q/n)t$ with $D_0=(\nu+\delta)(\nu+\delta+\mu)$, because each coordinate changes at rate at most $\nu+\delta$. Integrating both policies gives a total remainder at most $D_0(Q/n)T^2$, yielding positive regret for sufficiently small positive $T$ whenever $m>k$. Conversely, simultaneously inactive members of a twin class have the same exposure. With one label per class, a single legal feedback chooses a common maximizer of the two birth mechanisms in every class and realizes the vertexwise maximal-birth envelope, which dominates all informed processes for the monotone payoffs. This gives zero regret on every horizon. Clique twin classes have size at most $d+1$, and independent twin classes at most $d$ because they have a common neighbor. A budget of $m$ makes an exact design possible but does not make arbitrary label maps exact.

<a id="TCA6.20-T-1033"></a>

## TCA6.20-T-1033 · Matching short-time deficit estimates with a deficit-scaled remainder

Reviewed mathematical proof

**Assumptions**

Fix a finite simple undirected graph $G=(V,E)$ with $n=|V|\ge2$, no isolated vertices, and $1\le D_j=\deg(j)\le d$. Put $P_{ji}=1/D_j$ for $i\in N(j)$ and zero otherwise, and let exposure be $p_j(S)=\sum_iP_{ji}1_{\{i\in S\}}$. Sites have independent Poisson opportunities of rate $\nu>0$. Learning succeeds with probability $sr$, and copying succeeds with probability $s$ when the uniformly drawn neighbor is active, with $0<s\le1$, $\mu=\nu s$, and $0<r<1/d$. Each active site independently dies at rate $\delta>0$. The full configuration $S$ is visible. The static map $g:V\to\{1,\ldots,k\}$, $1\le k\le n$, is chosen before the initial state and reward and remains fixed during execution. Only the recipient label is revealed before acting; exact identity, mechanism, neighbor source, and outcome are revealed afterwards. Predictable policies use configuration, time, completed event records, and private randomness, with no cumulative intervention budget. The group learning probability $u_{g(j)}$ gives inactive-site birth rate $\mu[p_j(S)+u_{g(j)}(r-p_j(S))]$. Let $\mathcal F_n=\{f:f(\varnothing)=0,\ 0\le f(S\cup\{j\})-f(S)\le1/n\}$. At public initial state $S_0$ and public horizon $T$, $V_{g,f}(S_0,T)$ is the optimal expected terminal payoff of the informed comparator with the same labels. The candidate is blind to $f$, which does not affect the dynamics. Write $R_g(T)=\inf_{\pi\ {\rm blind}}\sup_{S_0}\sup_{f\in\mathcal F_n}[V_{g,f}(S_0,T)-E_{S_0}^{\pi}f(S_T)]$ and $R_{G,k}(T)=\inf_{|g(V)|\le k}R_g(T)$. The worst-case payoff may be selected after the candidate policy is chosen, but is fixed along the path. The design infimum is taken separately for each fixed $T$; a selected design remains static. Vertices $j,q$ are twins if $j=q$ or $N(j)\setminus\{q\}=N(q)\setminus\{j\}$. Let $m$ be the number of twin classes, $D=(m-k)_+$, $\rho=D/n$, $t_*=1/(\nu+\delta)$, and $C_d=2d^2+1$.

Use the C15 model and its design and reward quantifiers. Fix $d,\nu,s,r,\delta$. The small-time horizon does not depend on graph size or $k$.

**Statement**

Let $\rho=(m-k)_+/n$. There are positive $c,C,T_0$ depending only on the fixed parameters such that $c\rho T\le R_{G,k}(T)\le C\rho T$ for $0\le T\le T_0$. The constructive lower bound has Taylor remainder $O(\rho T^2)$.

**Proof**

Pick one representative of each twin class and pair them within its assigned group. Unpaired representatives are at most $k$, so for $D=(m-k)_+$ there are at least $D/2$ disjoint-endpoint mixed pairs. Orient each pair $j_l,q_l$ around an exclusive neighbor $w_l\in N(q_l)\setminus(N(j_l)\cup\{j_l\})$, with support $U_l=N[j_l]\cup N[q_l]$. Intersecting supports have endpoints at distance at most two. Such a ball has at most $1+d^2$ points and each endpoint belongs to one pair, so the conflict degree is at most $2d^2$. Greedy packing leaves $Q\ge D/(2C_d)$ disjoint supports, $C_d=2d^2+1$. Initially activate only the witnesses, giving exposures zero and at least $1/d$. For each group $c$, let $x_c=T^{-1}E\int_0^Tu_t^c\,dt$ for the blind policy and $q_c$ the number of retained pairs. First-order learning loss is $a_c(1-x_c)$ with $a_c=q_c\mu r/n$, and copying loss is $b_cx_c$ with $b_c\ge q_c\mu(1/d-r)/n$. Select the larger side per group as a fixed reward set $L$. The informed policy uses that side's constant pure response, yielding first-order advantage at least $\sum_c a_cb_c/(a_c+b_c)\ge(Q/n)h_d$ for $h_d=\mu dr(1/d-r)$. For $f_L(S)=|S\cap L|/n$, the generator variation from initial state $S$ to $X$ is at most $(\nu+\delta)n^{-1}\sum_{j\in L}1_{\{j\in X\triangle S\}}+\mu n^{-1}\sum_{j\in L,i}P_{ji}1_{\{i\in X\triangle S\}}$. Each coordinate changes at rate at most $\nu+\delta$, so its integrated error for both policies is at most $D_0(Q/n)T^2$, with $D_0=(\nu+\delta)(\nu+\delta+\mu)$. The lower bound is $\rho[h_dT-D_0T^2]_+/(2C_d)$, at least $h_d\rho T/(4C_d)$ for $T\le h_d/(2D_0)$. For the upper bound, exact twin groups realize the pointwise best-response envelope. When $D>0$, retain $k-1$ full classes and combine the rest, with at most $(d+1)(D+1)\le2(d+1)D$ affected vertices. Keep the exact responses in exact groups and copy always in the combined group. Couple the envelope $X$ and the common blind policy $Y$ by inclusion from the same state. Let $Z_j=1_{\{j\in X\setminus Y\}}$, $B_j=1_{\{j\notin X\}}$, and $Q_j=\sum_iP_{ji}Z_i$. At a good point the discrepancy drift is at most $\mu Q_j-(\delta+\mu r)Z_j$. At a bad point add $\mu r(B_j+Z_j)\le\mu r$. The undirected degree identity $\sum_jD_jP_{ji}=D_i$ then yields $(EW)'\le(\mu r/n)\sum_{\rm bad}D_j-\kappa_r EW$, where $W=n^{-1}\sum_jD_jZ_j\ge|X\setminus Y|/n$ and $\kappa_r=\delta-\mu(1-r)$. On a bounded time interval, $\int_0^T e^{-\kappa_r t}dt\le T e^{|\kappa_r|T_0}$, whether or not $\kappa_r$ is positive. Since $\sum_{\rm bad}D_j\le2d(d+1)D$, Lipschitz rewards give a uniform $C\rho T$. With $D=0$ the exact design has zero regret. This keeps both the linear term and lower-bound remainder scaled by the deficit.

<a id="TCA6.20-T-1034"></a>

## TCA6.20-T-1034 · Matching deficit bounds over all designs and all horizons

Reviewed mathematical proof

**Assumptions**

Fix a finite simple undirected graph $G=(V,E)$ with $n=|V|\ge2$, no isolated vertices, and $1\le D_j=\deg(j)\le d$. Put $P_{ji}=1/D_j$ for $i\in N(j)$ and zero otherwise, and let exposure be $p_j(S)=\sum_iP_{ji}1_{\{i\in S\}}$. Sites have independent Poisson opportunities of rate $\nu>0$. Learning succeeds with probability $sr$, and copying succeeds with probability $s$ when the uniformly drawn neighbor is active, with $0<s\le1$, $\mu=\nu s$, and $0<r<1/d$. Each active site independently dies at rate $\delta>0$. The full configuration $S$ is visible. The static map $g:V\to\{1,\ldots,k\}$, $1\le k\le n$, is chosen before the initial state and reward and remains fixed during execution. Only the recipient label is revealed before acting; exact identity, mechanism, neighbor source, and outcome are revealed afterwards. Predictable policies use configuration, time, completed event records, and private randomness, with no cumulative intervention budget. The group learning probability $u_{g(j)}$ gives inactive-site birth rate $\mu[p_j(S)+u_{g(j)}(r-p_j(S))]$. Let $\mathcal F_n=\{f:f(\varnothing)=0,\ 0\le f(S\cup\{j\})-f(S)\le1/n\}$. At public initial state $S_0$ and public horizon $T$, $V_{g,f}(S_0,T)$ is the optimal expected terminal payoff of the informed comparator with the same labels. The candidate is blind to $f$, which does not affect the dynamics. Write $R_g(T)=\inf_{\pi\ {\rm blind}}\sup_{S_0}\sup_{f\in\mathcal F_n}[V_{g,f}(S_0,T)-E_{S_0}^{\pi}f(S_T)]$ and $R_{G,k}(T)=\inf_{|g(V)|\le k}R_g(T)$. The worst-case payoff may be selected after the candidate policy is chosen, but is fixed along the path. The design infimum is taken separately for each fixed $T$; a selected design remains static. Vertices $j,q$ are twins if $j=q$ or $N(j)\setminus\{q\}=N(q)\setminus\{j\}$. Let $m$ be the number of twin classes, $D=(m-k)_+$, $\rho=D/n$, $t_*=1/(\nu+\delta)$, and $C_d=2d^2+1$.

Use C15 and $\mu=\nu s$. Constants $c,C$ do not depend on $n,k,T$. Each relaxed stability condition applies only to its stated subclass.

**Statement**

Set $t_*=1/(\nu+\delta)$ and $\rho=(m-k)_+/n$. For $d\ge2$ and $\delta>2\mu$, every $T$ satisfies $c\rho\min(T/t_*,1)\le R_{G,k}(T)\le C\rho\min(T/t_*,1)$. The same form holds for $d=1$ with every $\delta>0$, and for $k=1$ with $\delta>\mu$.

**Proof**

**Short horizons and upper bounds.** The disjoint-witness packing of the short-time theorem gives a uniform lower estimate proportional to $\rho T$ on a fixed short interval. Merging at most $D+1$ twin classes for $D=(m-k)_+$ contaminates at most $2(d+1)D$ vertices. Degree-weighted discrepancy from the envelope obeys $W'\le2d(d+1)\mu r\rho-[\delta-\mu(1-r)]W$, with zero initial discrepancy. The Lipschitz payoff gap gives the requisite upper estimate whenever $\delta>\mu(1-r)$, in particular on the general and the single-group stability domains. **A local gradient bridge.** For a reward made of separate local factors, couple initial states differing in one coordinate with a near-optimal response on either side and project the shared response onto the other side. Comparing both choices bounds the optimal value difference without separating the joint optimization. Single-site propagation satisfies $x\le e^{(\mu P-\delta I)h}e_i$. For a support of size at most $M$, absence of opportunities or potential deaths inside it preserves the factor's original difference. Summed over initial coordinates in the support, the corresponding error is at most $M(1-e^{-M(\nu+\delta)h})$. Summed over coordinates outside the support, propagated discrepancy is at most $Me^{-\delta h}(e^{\mu h}-1)$ by $P\mathbf1=\mathbf1$. Summing over $p$ disjoint local factors bounds the total coordinate gradient error by $pB_M(h)/n$, where $B_M(h)=M\{1-e^{-M(\nu+\delta)h}+e^{-\delta h}(e^{\mu h}-1)\}$. For $0\le h\le t_0$, take $L_M=M\{M(\nu+\delta)+\mu e^{\mu t_0}\}$ so $B_M(h)\le L_Mh$. In particular $L_2$ is this bound for support size two. The actual Bellman residual is at least the immediate one minus $\mu pB_M(h)/n$. Let the near-optimal errors vanish. **Mixed groups.** For each of $b$ mixed groups choose one non-twin pair $j,q$ and its exclusive witness $w$. The coordinates in each of the fixed tasks indexed by the $j$ side and $q$ side have no within-group cancellation. Each witness can occur at most $d$ times, so the witness reward with weights $1/(dn)$ is legal. For $T\ge t_0>0$, pure learning gives each witness activation probability at least $a_0=\frac{\mu r}{\delta+\mu r}(1-e^{-(\delta+\mu r)t_0})$. If the candidate terminal witness sum is at most $ba_0/2$, the same-group comparator gives fixed witness regret at least $ba_0/(2dn)$. Put $K_0=2(d+1)$, $\sigma=\min(t_0/4,a_0/(16\nu))$, $p_0=e^{-(K_0\nu+\delta)\sigma}(1-e^{-\delta\sigma})^{K_0-1}$, and $z=a_0p_0/4$. Let $\beta=\min(r,1/d-r)>0$ and $U_l=N[j_l]\cup N[q_l]$. For $t\in[T-h_{\rm lab},T]$, where $h_{\rm lab}=\min(t_0/4,a_0/(16\nu),\beta z/(4L_1))$, the large-terminal-witness alternative implies an earlier activation sum at $t-\sigma$ of at least $ba_0/4$, by the per-vertex opportunity rate. Define $E_l(t)$ by an active witness at $t-\sigma$, no opportunities on $U_l$ in the next $\sigma$ time units, no death of the witness, and at least one potential death of every other support vertex. Given the active witness, the latter restrictions have probability at least $p_0$. Thus $\sum_lP(E_l(t))\ge bz$, and $j_l,q_l$ have respective exposures zero and at least $1/d$. No independence of overlapping witness events is needed. The sum of immediate residuals for the two fixed rewards is at least $\mu\beta bz/n$ in expectation. Subtract the two gradient errors, bounded in total by $2\mu(b/n)L_1h_{\rm lab}$, and integrate the remaining lower bound over the terminal window. The larger fixed reward has regret at least $c_{\rm lab}b/n$, with $c_{\rm lab}=\min(a_0/(2d),\mu\beta zh_{\rm lab}/4)>0$ also covering the small-witness case. **Large groups under $\delta>2\mu$.** Use the empty initial state. Since $\max(r,p)\le r+(1-r)p$, dominate the active-site set by the occupied sites of a multitype immigration and branching process: immigration $\mu r$ per site, births $\lambda P$ with $\lambda=\mu(1-r)$, deaths $\delta$. To couple, split births by the physical and total particle intensities and share the death clock of one designated particle with each occupied physical site; auxiliary particles preserve the linear particle marginal. Let $q_0=\delta-\lambda>0$. A family from site $i$ has expected degree-weighted size $D_i e^{-q_0t}$, so stationary arrival families from the past have finite expected mass, dominate the empty start, and the mean per type is $a_H=\mu r/q_0$. For nonnegative weights $a_i\le A$, let $u_i$ be the one-ancestor exponential moment minus one. Its backward equation is $u_i'=-\delta u_i+\lambda(1+u_i)\sum_jP_{ji}u_j$, justified by finite-generation truncation and monotone convergence after the uniform bound. The degree identity gives for $y=\max_i u_i/D_i$ the inequality $D^+y\le-q_0y+\lambda d y^2$. With $u_0=e^{\theta A}-1\le q_0/(2\lambda d)$, $y\le u_0e^{-q_0t/2}$. The row sum gives for $U=\sum_i u_i$ the bound $U'\le[-q_0+\lambda d u_0e^{-q_0t/2}]U$, hence $\int U\le U(0)e^{2\lambda d u_0/q_0}/q_0$. Poisson superposition and the chord bound therefore give $\log E e^{\theta\sum_i a_i Z_i}\le a_H e^{2\lambda d u_0/q_0}(u_0/A)\sum_i a_i$ for stationary particle counts. For the target set $J_c$ consisting of the $j_l$ endpoint from each of $L$ retained pairs in group $c$, use $a_i=r1_{\{i\in J_c\}}+\sum_{j\in J_c}P_{ji}$, with $a_i\le r+d$ and sum $(1+r)L$. The learning coefficient $A_c(S)=\sum_{j\in J_c\setminus S}(r-p_j(S))$ is bounded below by $rL-\sum_i a_i1_{\{i\in S\}}$. Since $\alpha=[r-(1+r)a_H]/2=r(\delta-2\mu)/(2q_0)>0$, small $\theta$ and Chernoff yield the unconditional bound $P(A_c<\alpha L)\le e^{-\xi L}$ uniformly over policies and times. **Deficit for every design.** For each label group $c$, let $L_c$ count the retained pairs in the disjoint-support packing, with $\sum_cL_c=Q\ge D/(2C_d)$. The group is light if $L_c<L_0=\max(2,\lceil\log(2/z)/\xi\rceil)$ and heavy otherwise. This size is the number of retained pairs. If at least $Q/2$ pairs belong to light groups, at least $Q/(2L_0)$ groups are mixed and the mixed-group bound applies. Otherwise there are $p=\sum_{c\ {\rm heavy}}L_c\ge Q/2$ pairs in heavy groups. Use three fixed tasks: the $j$-coordinates, AND indicators of both $q,w$ active, and the witnesses. Low terminal witness activation gives regret $pa_0/(2n)$. Otherwise use the same clearing events on $[T-h,T]$, where $h=\min\{t_0/4,a_0/(16\nu),\eta z/(8L_2)\}$ and $\eta=\min(\alpha,1/d-r)$. Their expected count is at least $pz$. Any nonzero AND gradient requires an active neighbor, hence copying advantage at least $1/d-r$ on the clearing events and no opposing sign elsewhere, even if $w$ has a different label. On the event $A_c\ge\alpha L_c$, the two task residuals sum to at least $(\mu/n)\min(\alpha,1/d-r)N_{E,c}$, with $N_{E,c}\le L_c$. The lost expectation on bad events is at most $\sum_cL_cP(A_c<\alpha L_c)\le pz/2$. This uses unconditional tails and requires no independence with the policy or clearing events. The chosen $h$ gives $2\mu(p/n)L_2h\le\mu\eta pz/(4n)$, leaving expected residual sum at least $\mu\eta pz/(4n)$. Integrating and selecting the larger fixed reward gives a constant times $p/n$, hence $\rho$, uniformly in $T\ge t_0$. All bounds precede the infima over policy and design; combining short and long windows gives the asserted form. **Degree one.** The graph consists of $K_2$ components. In the component graph of shared labels, a maximum matching of size $p$ leaves unmatched components pairwise disjoint in their labels. Matched components use at most $4p$ labels and can contaminate at most $4p$ unmatched components, leaving at least $m-6p$ components with private labels. Thus $D\le6p$. On matched pairs use an OR reward on one side and an AND reward on the other. OR gradients require an empty component and favor learning; AND gradients require the other endpoint active and favor copying. The group signs cannot cancel. If terminal joint activation on the AND side is low, pure learning supplies witness regret via its fixed positive activation floor squared. Otherwise the terminal clearing event and gradient bridge give a positive constant times $p/n$. Positive death rate alone suffices. For the upper bound isolate all but at most $4D$ vertices in complete good $K_2$ components. Good components agree with the envelope, and a bad component creates its first discrepancy at rate at most $2\mu r$, with discrepancy count at most two. This gives the upper bound $\min(1,4\rho,8\mu r\rho T)$ without a stability assumption. **One group.** When $k=1$ and $\delta>\mu$, let $W(S)=\sum_{j\in S}D_j$ and $v=\sum_jD_j$. Write $B_D(S)=\sum_{j\notin S}D_jp_j(S)$ for weighted births under copying. The degree identity gives $B_D(S)\le W(S)$. Define $A_D(S)=\sum_{j\notin S}D_j[r-p_j(S)]=r(v-W(S))-B_D(S)\ge rv-(1+r)W(S)$, so common response gives birth drift at most $\mu\max(W,r(v-W))$. The inequality $\mu r/(\delta+\mu r)<r/(1+r)$ leaves a threshold $av$ below $rv/(1+r)$ above which total drift is at most $-c_0v$. For $\Psi=e^{\theta W}$, jumps have size at most $d$ and the exponential remainder is bounded by $\theta^2d e^{\theta d}(\mu+\delta)v/2$ times $\Psi$. Small $\theta$ yields $L\Psi\le-c_*v\Psi+(C_*+c_*)v e^{\theta av}$ and a uniform empty-start moment bound. Using $A_D\ge rv-(1+r)W$, Chernoff gives $P(A_D<\alpha v)\le B_*e^{-\xi n}$ for some $\alpha>0$. The degree-weighted coordinate task and the AND task have opposing immediate residuals; the heavy-group terminal argument applies using the one-group coefficient. For large size, $p/n\ge1/[4C_d(d+1)]$ converts the coordinate gradient error to the same scale as the paired errors. The mixed-group bound covers the remaining bounded sizes. This proof uses one common response for the global maximum bound, which cannot be substituted for independently maximizing each group's response.

<a id="TCA6.20-T-1035"></a>

## TCA6.20-T-1035 · A size-uniform upper bound on the improved stability domain

Reviewed mathematical proof

**Assumptions**

Fix a finite simple undirected graph $G=(V,E)$ with $n=|V|\ge2$, no isolated vertices, and $1\le D_j=\deg(j)\le d$. Put $P_{ji}=1/D_j$ for $i\in N(j)$ and zero otherwise, and let exposure be $p_j(S)=\sum_iP_{ji}1_{\{i\in S\}}$. Sites have independent Poisson opportunities of rate $\nu>0$. Learning succeeds with probability $sr$, and copying succeeds with probability $s$ when the uniformly drawn neighbor is active, with $0<s\le1$, $\mu=\nu s$, and $0<r<1/d$. Each active site independently dies at rate $\delta>0$. The full configuration $S$ is visible. The static map $g:V\to\{1,\ldots,k\}$, $1\le k\le n$, is chosen before the initial state and reward and remains fixed during execution. Only the recipient label is revealed before acting; exact identity, mechanism, neighbor source, and outcome are revealed afterwards. Predictable policies use configuration, time, completed event records, and private randomness, with no cumulative intervention budget. The group learning probability $u_{g(j)}$ gives inactive-site birth rate $\mu[p_j(S)+u_{g(j)}(r-p_j(S))]$. Let $\mathcal F_n=\{f:f(\varnothing)=0,\ 0\le f(S\cup\{j\})-f(S)\le1/n\}$. At public initial state $S_0$ and public horizon $T$, $V_{g,f}(S_0,T)$ is the optimal expected terminal payoff of the informed comparator with the same labels. The candidate is blind to $f$, which does not affect the dynamics. Write $R_g(T)=\inf_{\pi\ {\rm blind}}\sup_{S_0}\sup_{f\in\mathcal F_n}[V_{g,f}(S_0,T)-E_{S_0}^{\pi}f(S_T)]$ and $R_{G,k}(T)=\inf_{|g(V)|\le k}R_g(T)$. The worst-case payoff may be selected after the candidate policy is chosen, but is fixed along the path. The design infimum is taken separately for each fixed $T$; a selected design remains static. Vertices $j,q$ are twins if $j=q$ or $N(j)\setminus\{q\}=N(q)\setminus\{j\}$. Let $m$ be the number of twin classes, $D=(m-k)_+$, $\rho=D/n$, $t_*=1/(\nu+\delta)$, and $C_d=2d^2+1$.

Use C15's original network, robust reward class, and informed comparator under the same labels, with degree weights from the undirected graph. The condition on $\kappa$ is sufficient.

**Statement**

If $\kappa=\delta-\mu(1-r)>0$, then for all $T$, $R_{G,k}(T)\le\min\{1,2d(d+1)\mu r\rho(1-e^{-\kappa T})/\kappa\}$.

**Proof**

Twinhood is transitive: for three twins the internal adjacencies agree and every exterior vertex is adjacent to all or none. A class is therefore a clique of size at most $d+1$ or an independent set of size at most $d$ with a common neighbor. Simultaneously inactive twins have the same exposure. Exact groups can realize the identity envelope $X$ with birth rates $\mu\max(r,p_j(X))$ and death rate $\delta$, which dominates informed policies. A non-twin pair in one group has the conflicting exclusive-neighbor configuration and opposite first-order requirements from the short-time proof, so a smaller budget cannot be exact. For $D=(m-k)_+>0$, retain $k-1$ whole classes and merge the remaining $D+1$. The number of bad vertices is at most $(d+1)(D+1)\le2(d+1)D$. Use envelope actions on exact groups and always copy in the merged group. Under the inclusion coupling from a common state, let $Z_j=1_{\{j\in X\setminus Y\}}$, $B_j=1_{\{j\notin X\}}$, and $Q_j=\sum_i P_{ji}Z_i$. For good sites, the discrepancy drift is at most $\mu Q_j-(\delta+\mu r)Z_j$ using the lower process's activation at least $\mu r$. For bad sites, add $\mu r(B_j+Z_j)$, which is at most $\mu r$ since those events are disjoint. Thus $x'_j\le\mu\sum_iP_{ji}x_i-(\delta+\mu r)x_j+\mu r1_{\rm bad}(j)$ for $x_j=EZ_j$. Undirectedness gives $\sum_jD_jP_{ji}=D_i$ and $\sum_iP_{ji}=1$. Then $W=n^{-1}\sum_jD_jZ_j\ge|X\setminus Y|/n$ satisfies $(EW)'\le(\mu r/n)\sum_{\rm bad}D_j-\kappa EW$ with zero initial disagreement. Integrating gives the claimed bound since $\sum_{\rm bad}D_j\le2d(d+1)D$. Every legal monotone normalized Lipschitz reward is bounded in gap by this discrepancy and by one. The comparison uses one goal-blind feedback for all rewards and initial states. When $D=0$, use exact groups and obtain zero.

<a id="TCA6.20-T-1036"></a>

## TCA6.20-T-1036 · Absolute convergence of long-horizon reachable sets and regret

Reviewed mathematical proof

**Assumptions**

Fix a finite simple undirected graph $G=(V,E)$ with $n=|V|\ge2$, no isolated vertices, and $1\le D_j=\deg(j)\le d$. Put $P_{ji}=1/D_j$ for $i\in N(j)$ and zero otherwise, and let exposure be $p_j(S)=\sum_iP_{ji}1_{\{i\in S\}}$. Sites have independent Poisson opportunities of rate $\nu>0$. Learning succeeds with probability $sr$, and copying succeeds with probability $s$ when the uniformly drawn neighbor is active, with $0<s\le1$, $\mu=\nu s$, and $0<r<1/d$. Each active site independently dies at rate $\delta>0$. The full configuration $S$ is visible. The static map $g:V\to\{1,\ldots,k\}$, $1\le k\le n$, is chosen before the initial state and reward and remains fixed during execution. Only the recipient label is revealed before acting; exact identity, mechanism, neighbor source, and outcome are revealed afterwards. Predictable policies use configuration, time, completed event records, and private randomness, with no cumulative intervention budget. The group learning probability $u_{g(j)}$ gives inactive-site birth rate $\mu[p_j(S)+u_{g(j)}(r-p_j(S))]$. Let $\mathcal F_n=\{f:f(\varnothing)=0,\ 0\le f(S\cup\{j\})-f(S)\le1/n\}$. At public initial state $S_0$ and public horizon $T$, $V_{g,f}(S_0,T)$ is the optimal expected terminal payoff of the informed comparator with the same labels. The candidate is blind to $f$, which does not affect the dynamics. Write $R_g(T)=\inf_{\pi\ {\rm blind}}\sup_{S_0}\sup_{f\in\mathcal F_n}[V_{g,f}(S_0,T)-E_{S_0}^{\pi}f(S_T)]$ and $R_{G,k}(T)=\inf_{|g(V)|\le k}R_g(T)$. The worst-case payoff may be selected after the candidate policy is chosen, but is fixed along the path. The design infimum is taken separately for each fixed $T$; a selected design remains static. Vertices $j,q$ are twins if $j=q$ or $N(j)\setminus\{q\}=N(q)\setminus\{j\}$. Let $m$ be the number of twin classes, $D=(m-k)_+$, $\rho=D/n$, $t_*=1/(\nu+\delta)$, and $C_d=2d^2+1$.

Use C15 on the finite, fully observed state space with a fixed design and a common stipulated response. The estimate concerns absolute error and does not establish uniformly relative error or a single stationary optimal feedback. As in the source, the terminal reachable set is the closure of the distributions realized by legal policies under the fixed design.

**Statement**

If $\delta>\mu$, the fixed-design terminal reachable sets converge to a compact set independent of the initial state, in the Hausdorff metric induced by normalized Hamming Wasserstein distance, with error at most $e^{-(\delta-\mu)T}$. Optimized regret has absolute error at most twice that amount.

**Proof**

Write $d_n(A,B)=|A\triangle B|/n$, let $W_n$ be the corresponding Wasserstein distance, and let $K_g(T,x)$ be the closed set of reachable blind terminal distributions. Private mixing gives nonempty compact convex sets. For a compact set $K$, set $\Gamma(K)=\inf_{\eta\in K}\sup_{\zeta\in K,f\in\mathcal F_n}\langle f,\zeta-\eta\rangle$. An informed strategy for each fixed reward may be stored as one legal policy table, so its value is the reachable set's support function. The blind candidate uses a single table, and public initial states allow its branches to be chosen separately. Thus $R_g(T)=\max_x\Gamma(K_g(T,x))$. Fix a reference strategy and couple the reference and target initial states between empty and full envelopes using the same predictable responses and shared opportunity, source, success, and death marks. Auxiliary initial seeds are independent of future marks. The envelope discrepancy satisfies $z'\le(\mu P-\delta I)z$, $z(0)=\mathbf1$. Since $P\mathbf1=\mathbf1$, each coordinate is bounded by $e^{-(\delta-\mu)T}$. Hence the normalized Wasserstein discrepancy has that bound, and Markov projection realizes the target marginal by a legal feedback. This works for initial laws as well as states and gives the same Hausdorff bound between initial states. For all $h\ge0$, project a longer policy at $T+h$, retain its tail after $h$, and transfer that tail's initial law to the given state. Conversely, run any legal prefix for $h$, then transfer a given $T$-policy to the induced initial law. These two directions give the same bound between $K_g(T+h,x)$ and $K_g(T,x)$ without providing a future state or count to the controller. Uniformity in $h$ makes the compact sets Cauchy and yields an initial-state-independent limit. If two reachable sets have Hausdorff distance at most $\varepsilon$, moving both candidate and comparator points by at most $\varepsilon$ changes $\Gamma$ by at most $2\varepsilon$ by reward Lipschitzness. Maxima over initial states and the infimum over designs preserve this uniform error. For a fixed finite graph, any $\delta>0$ also allows a weaker rate: a block of length $a>0$ has probability $p_a=e^{-n\nu a}(1-e^{-\delta a})^n>0$ of no opportunity and at least one potential death at every vertex. It merges the envelopes, giving error $(1-p_a)^{\lfloor T/a\rfloor}$ and double for regret, without size-uniformity. In the matching domains, taking limits preserves the order $\Theta(\rho)$. An absolute error bound on a vanishing scale $\rho$ requires horizons of order $\log(1/\rho)$ to infer relative accuracy, with no conclusion that one stationary feedback attains the limit.

<a id="TCA6.20-T-1037"></a>

## TCA6.20-T-1037 · A seventh-order five-cycle obstruction and a component-uniform $8/7$ upper-side exponent

Reviewed mathematical proof

**Assumptions**

Use the extended five-cycle model, retaining finite undirected graphs, fully visible configurations, label revelation before action and recipient identity and event records after action, and nonanticipating history policies with private randomness. On $G=qC_5$, $n=5q$, use $P_{ji}=1/2$ for $i\in N(j)$ and zero otherwise, and $p_j(S)=\sum_iP_{ji}1_{\{i\in S\}}$. Opportunities arrive at total rate $n\nu$ and draw recipients independently and uniformly. With $s\in(0,1]$, $\mu=\nu s$, extend to $0<r<1$. For group learning response $u_{g(j)}$, inactive site $j$ has birth rate $\mu[u_{g(j)}r+(1-u_{g(j)})p_j(S)]$. Active sites die independently at rate $\delta$. A static labeling $g$ uses only the graph and parameters, precedes actual selection of the initial state and reward, and remains fixed with at most $q$ labels. There is no intervention cost or cumulative budget. The initial state and horizon are public, and the benchmark's design infimum is evaluated separately at each fixed horizon. Let $\mathcal F_n$ consist of terminal payoffs with $f(\varnothing)=0$, monotonicity under inclusion, and Lipschitz constant one under normalized Hamming distance. The informed comparator has the same label map, while the candidate must be blind to the fixed terminal payoff. Write $\mathfrak R_g(T)=\inf_{\pi\ {\rm blind}}\sup_{S_0}\sup_{f\in\mathcal F_n}[V_{g,f}(S_0,T)-E^\pi_{S_0}f(S_T)]$ and $\mathfrak R_{qC_5,q}(T)=\inf_{|g(V)|\le q}\mathfrak R_g(T)$. The adversarial payoff can be chosen after the blind policy has been specified but is fixed along each comparison path.

Use the source extension $0<r<1$, $q$ disjoint five-cycles, at most $q$ static labels, a history policy facing an unknown fixed reward, and an informed comparator with the same labels. Approach resonance from above.

**Statement**

Fix $\mu,\delta,T>0$. For $r=1/2+\varepsilon$ and $q\ge1$, there exist $c,C,\varepsilon_0>0$, independent of $q$, such that for $0<\varepsilon<\varepsilon_0$, $c\varepsilon^{8/7}\le R_{qC_5,q}(T)\le C\varepsilon^{8/7}$.

**Proof**

At resonance let $Q_0$ have inactive birth rate $\mu\max(1/2,p_j)$ and active death rate $\delta$. On the five-cycle at $S_*=\{0,2\}$, the strict advantage operator is $A_0=(\mu/2)\nabla_1$. For $f_w(H)=1_{\{H\cap\{3,4\}\ne\varnothing\}}/5$, the exact two-variable polynomial recurrence gives $(A_0Q_0^mf_w)(S_*)=0$ for $0\le m\le6$, and $\mu^5\delta^3/5$ at $m=7$. Division by $7!$ gives leading coefficient $\mu^5\delta^3/25200$. Bellman Lipschitz comparison and Grönwall give $v_\varepsilon-v_0=O(\varepsilon t)$, so the informed learning advantage is $2\mu\varepsilon/5-\mu^5\delta^3t^7/25200+O(t^8+\varepsilon t)$ without assuming seventh derivatives at nonzero perturbation. For the upper bound, construct the positive inclusion coupling with 243 ordered states. Its graph has common births, excess upper births, lower catches, upper-only deaths, and common deaths. For each of the 26 strict initial states, collect coupling pairs reachable by depth $m$ from its strict-neighbor pairs. A nonseparated monotone Boolean task must be closed under both upward edges and the reverse implications $U\to L$ of these reachable pairs. If full can reach empty, it must be constant; otherwise the upward closed set reachable from full supplies an unseparated task. The exact finite certificate gives maximal required depths 4, 5, and 7 for 16, 5, and 5 states, respectively. Positive-edge uniformization gives $A_0P_0(t)h\ge c_Tt^7$ for all nonconstant monotone Boolean tasks $h$ and $0<t\le T$. The independent reconstruction uses the implication test, without repeating the original enumeration of all upsets or asserting analogous coverage for $C_6,C_7$. Perturb the fixed reference feedback to the above-resonance parameter. Duhamel gives semigroup error $O(\varepsilon t)$. At strict states an alternative action can have positive residual only for $t=O(\varepsilon^{1/7})$, and then it is $O(\varepsilon)$. At tied states, order preservation of $P_0$ bounds the residual by $O(\varepsilon^2 t)$, regardless of whether $P_\varepsilon$ preserves order. The compensator identity bounds the regret of every informed history policy by the time integral of these residuals, yielding $O(\varepsilon^{8/7})$. For the lower bound use $f_w$ and $f_s=1_{\{1\in H\}}/5$ at $S_*$ on a common path law. They require opposite actions during the final $t_w/2$ interval, with $t_w=[10080/(\mu^4\delta^3)]^{1/7}\varepsilon^{1/7}$. In this interval their nonnegative informed residuals at $S_*$ sum to at least $\mu\varepsilon/5$. The probability of no prior state change is at least $e^{-5(\mu+\delta)T}$. Integration and the larger of the two fixed-task regrets give at least $\mu t_w e^{-5(\mu+\delta)T}\varepsilon/20$. For arbitrary static designs on $q$ components, take a maximal matching of size $p$ in the component graph of shared labels. Unmatched components have disjoint labels; at most $2p$ are multicolored. Matched components use at most $10p$ labels and contaminate at most $10p$ unmatched components. Thus there are at least $q-14p$ private monochromatic components. If $p<q/28$, at least $q/2$ such components preserve the single-cycle obstruction. Their informed values add because labels are private. Their blind controls may depend on one another, but the common-path residuals and individual no-change probabilities suffice, and each component has weight $1/q$. If $p\ge q/28$, pick shared-label vertices on each matched pair, initialize one component with both neighbors active at the shared vertex and the other component empty, and use two fixed modular rewards on their respective shared coordinates. Under any fixed response table the inclusion coupling on $qC_5$ propagates normalized coordinate increments by at most $L_T/n$ with $L_T=e^{\mu T}$, and a selected modular coordinate retains increment at least $a_T/n$ with $a_T=e^{-(\mu+\delta)T}$ because a discrepancy there survives with at least this probability. Maxima over the finitely many tables preserve the bounds, as does time-step iteration and its Bellman limit. The value does not depend on unselected components, whose gradient is zero. On an unchanged strong component the chosen coordinate has exposure one and gives propagation advantage at least $\mu a_T/(4n)$. The two other inactive vertices contribute negative advantage at most $2\mu\varepsilon L_T/n$ combined. On an unchanged weak component all learning advantages are nonnegative and its selected coordinate contributes at least $\mu a_T/(2n)$. A changed component costs at most $6\mu L_T/n$ in the residual bound. The expected count of changed selected components is at most $10p(\mu+\delta)t$. Thus the two fixed-task residuals have expected sum at least $(\mu p/n)[a_T/4-2\varepsilon L_T-60L_T(\mu+\delta)t]$. Pick $\varepsilon\le\min(1/4,a_T/(32L_T))$ and $h=\min(T,a_T/[960L_T(\mu+\delta)])$, so the bracket is at least $a_T/8$ on $[0,h]$. Integrate and take the larger reward, giving at least $\mu a_T h/2240$ since $n=5q$ and $p\ge q/28$. For $\varepsilon\le1$ this implies the required lower order. For the multi-component upper bound, use one label per component; a reward's range on one component is at most $1/q$ and componentwise layer-set residual bounds add. The same constant therefore controls all history comparators. Together the two design cases prove uniformity in $q$ at fixed positive $\mu,\delta,T$.

The accompanying replay files give exact rational calculations for the 32-state generator and the 243-state relation. The rerun matches the sealed result. Among the 26 certified strict states, depths 4, 5, and 7 occur 16, 5, and 5 times, respectively.

<a id="TCA6.20-T-1038"></a>

## TCA6.20-T-1038 · Matching conflict-mass bounds for two constant response classes

Reviewed mathematical proof

**Assumptions**

Use a single shared group and two nonempty classes with fixed responses $r-\varepsilon$ and $r+\varepsilon$, where $0<\varepsilon\le\varepsilon_0<\min(r,1-r)$ and $\mu,\delta>0$. Policies may use the full history. The informed comparator uses the same group and the terminal reward.

**Statement**

Let $\beta=\min(N_L,N_H)/n$, $q_\pm=\delta+\mu(r\pm\varepsilon_0)$, and $p_0=\delta^2/[(\delta+\mu r)(\delta+\mu(r+\varepsilon_0))]$. Then $\mu\varepsilon\beta p_0(1-e^{-q_+T})/(2q_+)\le R_{h,1}(T)\le\mu\varepsilon\beta(1-e^{-q_-T})/q_-$.

**Proof**

Let $M=\min(N_L,N_H)$ and couple the blind process $Y$ to the identity envelope $X$ using common birth clocks, uniform thresholds, and death clocks, so $X\supseteq Y$. For the lower bound start both empty. The envelope coordinates are autonomous independent birth-death chains with birth rates $\lambda_j^*=\mu r$ on $L$ and $\mu(r+\varepsilon)$ on $H$, and death rate $\delta$. The blind process is represented by legal feedback after marginal projection. With $Z_j=1_{\{j\in X\setminus Y\}}$, $x_j=EZ_j$, and $D=n^{-1}\sum_jx_j$, the difference satisfies $x'_j=E[(\lambda_j^*-b_j)1_{\{j\notin X\}}-(\delta+b_j)Z_j]$. The birth shortfalls are $\mu\varepsilon(1-u)$ on $L$ and $\mu\varepsilon u$ on $H$, with $b_j\le\mu(r+\varepsilon_0)$. Pair $M$ distinct endpoints across classes. For each state and response, $(1-u)\sum_{j\in L}1_{\{j\notin X\}}+u\sum_{j\in H}1_{\{j\notin X\}}\ge\sum_{a=1}^M1_{\{\ell_a,h_a\notin X\}}$, since two inactive matched vertices contribute one. No independence of the blind action from the coupled state is required. A coordinate with birth rate $\lambda$ that starts empty is inactive at $t$ with probability $\delta/(\delta+\lambda)+\lambda e^{-(\delta+\lambda)t}/(\delta+\lambda)\ge\delta/(\delta+\lambda)$. Envelope independence gives pairwise joint inactivity at least $p_0$. Then $D'\ge\mu\varepsilon\beta p_0-q_+D$ with $D(0)=0$, giving $D(T)\ge\mu\varepsilon\beta p_0(1-e^{-q_+T})/q_+$. For the fixed reward $f_L(S)=|S\cap L|/n$, always learning attains the envelope value on $L$ within the same group. Always copying does so for $f_H(S)=|S\cap H|/n$. Both rewards are legal and informed regret for the two equals the respective discrepancy sums on $L,H$. Since they sum to $D(T)$ at least one gives $D(T)/2$. For the upper bound choose a constant learned response when $H$ is smaller and copy when $L$ is smaller. The unsacrificed coordinates coincide in the coupling. On each of the $M$ sacrificed sites the birth shortfall is $\mu\varepsilon$ and the lower rate is at least $\mu(r-\varepsilon_0)$, giving $x'_j\le\mu\varepsilon-q_-x_j$ with zero discrepancy at the common start. Integrate and use dominance and $f(X)-f(Y)\le|X\setminus Y|/n$ to obtain the upper bound for every reward and initial state. Finally $(1-e^{-1})\min(x,1)\le1-e^{-x}\le\min(x,1)$ gives matching order $\varepsilon\beta\min\{T/t_0,1\}$ with $t_0=1/(\mu+\delta)$. There is no neighbor propagation in this constant-response model.

<a id="TCA6.20-T-1039"></a>

## TCA6.20-T-1039 · A sufficient upper bound from weighted vertex deletion

Reviewed mathematical proof

**Assumptions**

Use monotone coordinate responses with the specified coordinatewise influence bounds, a common legal initial state, static labels, normalized Lipschitz terminal rewards, and the informed comparator within the same groups. For $\delta-\mu\Lambda\le0$ the bound is only finite-horizon.

**Statement**

Let $\zeta_k$ be the least weighted deletion cost to make the remaining conflict graph $k$-colorable, with each deleted vertex charged an upper bound on its response gap. If $C\ge0$ and weights $w\ge1$ satisfy $\sum_jw_jC_{ji}\le\Lambda w_i$, then $R\le\min\{1,\mu\zeta_k\int_0^T\exp[-(\delta-\mu\Lambda)t]\,dt\}$.

**Proof**

Assume $0\le h_j(X)-h_j(Y)\le\sum_i C_{ji}1_{\{i\in X\setminus Y\}}$ for $Y\subseteq X$ and $j\notin X$. Define $a_j=\sup_{S:j\notin S}|r-h_j(S)|\le1$ and $\zeta_k=n^{-1}\min_{B:\chi(H_h[V\setminus B])\le k}\sum_{j\in B}w_j a_j$. Full deletion is feasible, since the empty graph has chromatic number zero. Take a minimizing $B$, color the retained nodes correctly, and place the deleted nodes in the resulting groups arbitrarily, using one group if all nodes were deleted. At each configuration $Y$, choose learning in a group if any inactive retained node has $h_j(Y)<r$, and copying otherwise. Proper coloring forbids strict opposed preferences among retained nodes in one group. Thus retained nodes have maximal rate $b^*_j(Y)=\mu\max\{r,h_j(Y)\}$ and deleted nodes lose rate at most $\mu a_j$. This feedback is reward-independent and uses fixed groups. The identity envelope $X$ with rates $b^*_j(X)$ and deaths $\delta$ dominates every informed policy by monotonicity and common-threshold coupling, using marginal projection if necessary. Couple the candidate by inclusion. A discrepancy can be born at a jointly inactive node at rate at most $\mu\sum_i C_{ji}1_{\{i\in X\setminus Y\}}+\mu a_j1_{\{j\in B\}}$. Death removes discrepancies at rate $\delta$; ignoring further removal due to lower-process births gives $x'_j\le\mu\sum_iC_{ji}x_i-\delta x_j+\mu a_j1_{\{j\in B\}}$, $x_j(0)=0$. Multiply by $w_j/n$ and sum. The weighted discrepancy $W=n^{-1}\sum_j w_j x_j$ obeys $W'\le-(\delta-\mu\Lambda)W+(\mu/n)\sum_{j\in B}w_j a_j$. Integrating gives the displayed right-hand term. Since $W$ dominates the expected normalized Hamming discrepancy, the Lipschitz gap is at most that term and at most one. The same feasible design and policy work for all allowed initial states and rewards. Stable saturation requires $\delta-\mu\Lambda>0$, with scale-uniform constants only when the influence and weight bounds are themselves controlled.

<a id="TCA6.20-T-1040"></a>

## TCA6.20-T-1040 · CTMDP marginal projection and the geometry of reachable terminal laws

Reviewed mathematical proof

**Assumptions**

Use a finite state set and finitely many legal actions, with a nonempty action set at every state and bounded rates. Policies are predictable and admit time-dependent mixed intensities. Relevant budgets are recorded in the expanded state so that admissibility is Markov. Complete trajectory receipts are outside the projection result.

**Statement**

In a finite fully observed continuous-time controlled chain, a measurable time-state randomized kernel can realize the state marginals of a history-dependent policy at every deterministic time. For a fixed initial distribution and horizon, the set of reachable terminal distributions is compact and convex.

**Proof**

Let $p_y(t)=P(X_t=y)$ and let $m_{ya}(t)$ be the joint occupation weight of state $y$ and action $a$. The flow satisfies $m_{ya}\ge0$, $\sum_a m_{ya}=p_y$, and $p'_z=\sum_{y,a}m_{ya}Q^a_d(y,z)$ almost everywhere, with the fixed initial distribution. For any predictable history policy, conditional averaging gives these equations. Conversely choose $u(a\mid t,y)=m_{ya}(t)/p_y(t)$ when $p_y(t)>0$ and any legal action otherwise. The bounded finite-state nonhomogeneous generator gives the same unique forward solution and all deterministic-time marginals. The flow set is convex. The $m$ are uniformly bounded in $L^\infty$ and the simplex-valued $p$ are uniformly Lipschitz. Take a weak-star convergent subsequence of $m$ and a uniformly convergent subsequence of $p$. Nonnegativity, row-sum constraints, and integrated flow equations pass to the limit, so the terminal projection is compact and convex. Continuous time does not imply a finite polytope. The reduction can fail for hidden-history legality, path constraints not recorded in finite state, or nonrepresentable information constraints. For fixed labels, full state visibility, and independent sampling of the current request, permitted response tables can first be aggregated into finitely many extreme generators; correlated request sampling or changing labels require a new model.

<a id="TCA6.20-T-1042"></a>

## TCA6.20-T-1042 · A probability FPTAS for manufacturing and scheduling with a single tool

Reviewed mathematical proof

**Assumptions**

One tool can be manufactured only once, with known root success probability. Each independent child test is charged once and, on success, has a separate known completion charge with no further random failure. The shared fuel is integral and the budget binary-encoded. Costs and probabilities have exact encodings. The result is for one root.

**Statement**

Under the frozen single-tool contract, a $(1-\varepsilon)$ probability approximation is possible without increasing the budget. It uses a rational probability grid of $O(N^2/\varepsilon)$ states and $O(N^3/\varepsilon)$ updates, and returns a legal test and completion policy.

**Proof**

If $B-r_0<g$ or root success $\lambda=0$, the optimum is zero. Otherwise put $R=B-r_0-g$. Remove children with $c_i+h_i>R$ or $p_i=0$ and let $N$ remain. After a successful root manufacture, any affordable successful test can be completed immediately for payoff 1. An unaffordable positive completion cannot help because budget only decreases and the test is independent and unlocks no other action. Delete its test and simulate any needed random branch internally. The remaining nonterminal histories are all failures, so a deterministic policy follows one failure path. Randomization averages deterministic policies and cannot exceed their best value. A selected set $S$ succeeds with $q(S)=1-\prod_{i\in S}(1-p_i)$. The tests are jobs of lengths $c_i$ and deadlines $D_i=R-h_i$. Swapping adjacent jobs out of deadline order makes the earlier-deadline job complete sooner and the other by the old later completion position, which was no later than the earlier deadline. This preserves feasibility. The set may therefore be scheduled by nonincreasing $h_i$. The root multiplies the best conditional probability by $\lambda$. For rational $\varepsilon\in(0,1)$, if no item remains, stop. Otherwise $P=\max_i p_i>0$ is an attainable lower bound on the conditional optimum $Q^*$. Use grid step $\eta=\varepsilon P/N$. Since $q(S)\le\min(1,NP)$, indices are at most $N^2/\varepsilon$. Process jobs in the deadline order and store in grid state $k$ the least cumulative test cost and an immutable predecessor at represented probability $k\eta$. Start at zero. Skip job $i$ or, when $t+c_i\le D_i$, move to $k'=\lfloor(k\eta+p_i-k\eta p_i)/\eta\rfloor$. Ties keep the lower cost, which cannot harm any future feasibility. Each predecessor records an actual set whose probability is at least its grid value. The map $\phi_i(q)=q+p_i-qp_i$ is monotone and 1-Lipschitz, so at most $N$ roundings along an optimal path lose at most $N\eta=\varepsilon P$. The dynamic program retains a representative with no greater cost along this path. Its best recoverable set thus has probability at least $(1-\varepsilon)Q^*$, and multiplying by $\lambda$ preserves the factor even for small $\lambda$ or $P$. The state and update bounds follow. Rational arithmetic and binary cost comparisons have polynomial bit length; sorting takes $O(N\log N)$. The predecessor store can have $O(N^3/\varepsilon)$ nodes; the policy itself uses $O(N)$ entries, at most $N$ tests, one manufacture, and one actual installation and execution. The method never scans all fuel values or increases fuel. It handles $p_i=1$ without a logarithm, retains inclusion at $t+c_i=D_i$, and treats zero remaining budget, zero completion cost, and zero success at the respective feasibility steps. Strictly positive $g,c_i$ prevent free-cost loops.

<a id="TCA6.20-T-1063"></a>

## TCA6.20-T-1063 · A paid local substitution domain covering all sharing policies

Reviewed mathematical proof

**Assumptions**

For every type $b$ require $\mu_b\ge\gamma_b$ and $c_{M,b}\le c_{T,b}$. Local manufacture is legal whenever the transfer is legal, sufficient actual inputs are available with full payment, and manufacture uses the same receiving server and tool. Throttling and ignoring extra inventory are permitted. Financial resources, information, and homogeneous independent exponential lifetimes follow the original contract.

**Statement**

Under the R009 local substitution contract, for every sharing policy there is a legal isolated policy whose first actual completion time satisfies $T_I\le T_S$ almost surely in a coupling. Therefore the optimal deadline-success probabilities satisfy $V_I(H)=V_S(H)$ for every $H$.

**Proof**

The isolated controller runs a virtual sharing state with exactly the law generated by the given sharing policy $\pi_S$. It acts according to the virtual state without seeing future marks. Maintain a position-preserving mapping from every needed valid uncommitted virtual component to a physical isolated component, allowing extras to be ignored. The virtual and actual tool states and server schedules agree, and the actual cash balance is at least the virtual one. This holds initially. For a virtual manufacture or assembly, make the same physical call at the same charge and time with mapped inputs and shared operation and loss clocks. Its qualifications and balances suffice, and a virtual assembly completion gives actual completion, unless actual success has already occurred. For virtual transfer of type $b$ from $j$ to $i$, pay for local manufacture at $i$ on the same server and tool, at no higher cost. Set its intensity equal to the virtual transfer intensity $v(t)\le\gamma_b\le\mu_b$. On a virtual failure mark the isolated controller can abandon manufacturing at the same time without a refund. On virtual transfer success, map its received unit to the physically manufactured unit. The original source component at $j$ is now an extra and remains unused. The moved unit's conditional remaining lifetime upon arrival is $\operatorname{Exp}(\delta_b)$ by memorylessness, equal to that of the new unit; couple these future lifetimes. The remaining physical source unit receives its own independent residual clock. If the virtual source dies during transfer, abandon manufacture at that mark and let the still-mapped source unit share that death. No output is exposed to loss before it exists. For other units, share mapped loss clocks and maintain independent legal clocks for extras. Extras impose no server, spending, or hazard requirement. Income is common by site, outflows occur at the same times with no higher physical charge, and fixed capacity with permitted disposal preserves the balance ordering. This causal construction uses the same public history and private marks as available, and finite-event induction plus nonexplosion extends the coupling to all times. The virtual accounts are used only for the proof; both retained and manufactured physical units arise from actual paid or previously held inventory. Thus $G_I(H)\ge G_S(H)$ for the coupled policies and $V_I\ge V_S$ by taking suprema. Since every isolated action is allowed under sharing, $V_S\ge V_I$ as well.

<a id="TCA6.20-T-1064"></a>

## TCA6.20-T-1064 · Strict deadline advantage outside the local substitution domain

Reviewed mathematical proof

**Assumptions**

Each of two sites initially holds one of two complementary components and a working tool. Each has initial balance and buffer capacity 2, ongoing inflow 1, all three charges 1, and one server. There are no free tools or inputs. Score only the first actual completion.

**Statement**

At $H=.01$, $\mu=\sigma=\theta=\delta=1$, and $\gamma=10$, the two-site model satisfies $V_I(H)\le2F_{1,1}(H)<e^{-4H}F_{10,1}(H)\le V_S(H)$. Here $F_{x,y}$ is the distribution function of the sum of independent exponential times of rates $x,y$.

**Proof**

Site 1 has A and site 2 has B, and both outputs require A, B, and final assembly. The independent tool and component hazard rates are $\theta=\delta=1$. Manufacturing and assembly have rate limits $\mu,\sigma$, while the only added sharing action transfers A from site 1 to site 2 at rate at most $\gamma$. Transfer and assembly use the same receiving server and cannot overlap. For isolated completion at either site, at least one manufacture and a subsequent assembly must finish. Even removing losses, payment restrictions, and wrong manufacturing choices, the most optimistic sequential full-speed times give per-site bound $F_{\mu,\sigma}(H)$. A union bound gives $2F_{\mu,\sigma}(H)$ without independence between sites' controls. For unequal rates, $F_{x,y}(H)=1-[y e^{-xH}-x e^{-yH}]/(y-x)$; for equal rates it is $1-e^{-xH}(1+xH)$. A feasible sharing policy immediately pays one for transfer and one for assembly after the transfer, and ignores new inflows and other actions. The event that both tools and both original components survive through $H$ has probability $e^{-2(\theta+\delta)H}$ independently of operation clocks. This gives the lower bound $e^{-2(\theta+\delta)H}F_{\gamma,\sigma}(H)$. At the stated parameters the lower bound is about $.000463216$ and the isolated upper bound $.0000993358$. At small $H$ the bounds have leading terms $\gamma\sigma H^2/2$ and $\mu\sigma H^2$, so $\gamma>2\mu$ is also a sufficient strict example for small $H$. This difference is conditional on the input transfer-rate advantage. It is a deadline result, and neither identifies the cause of faster transport nor proves a perpetual-survival or universe-level conclusion.

<a id="TCA6.20-T-1068"></a>

## TCA6.20-T-1068 · A uniform oracle gap under finitely many paid full-support signals

Reviewed mathematical proof

**Assumptions**

Let $H>0$. Qualification is a static hidden bit with an interior prior. Observations have independent conditional error probability $0<\varepsilon<1/2$. There is one irreversible call, and a wrong call cannot be repaired. Tests take positive time $\Delta$ and incur a positive charge. Assume $E_0\ge c_U$, finite buffer and inflow, and independent hosting lifetime and completion clocks with positive finite rates.

Tests sequentially occupy the same service slot. Test fee $c_T$ and call fee $c_U$ are positive, and $r$ is the finite inflow rate. Outside the stipulated signal channel, clocks, balance and private seeds give no additional information about qualification.

**Statement**

Set $K_H=\min\{\lfloor H/\Delta\rfloor,\lfloor(E_0+rH)/c_T\rfloor\}$. Let $B_K$ be the minimum Bayes error for the two full-support prior-weighted signal laws and $g(H)=\sigma(1-e^{-(\sigma+D)H})/(\sigma+D)$. Then $\sup_\pi G_\pi(H)\le g(H)(1-B_{K_H})<g(H)$, where $g(H)$ is the full-information oracle value of immediate actual paid calling.

**Proof**

Write $g(h)=\sigma[1-e^{-(\sigma+D)h}]/(\sigma+D)$ and $w_H(t)=e^{-Dt}g(H-t)$ for $0\le t\le H$. The weight includes tool survival during pre-call time and successful actual completion against death. It strictly decreases and is zero after the deadline or on abandonment. A fully informed oracle can afford the correct immediate call and attains $g(H)$. For any ordinary policy the deadline and gross funding bound its test count by finite $K_H$. Overflow losses, the call charge, and interruptions only reduce that count, so ignoring them is a relaxation. Draw in advance $K_H$ hypothetical signals with the original conditional laws and let the actual path use a prefix. Giving the full sample for free with no delay can only help identify the correct recipe, since clocks, finances, and random seeds carry no additional qualification information. For any binary string the smaller of its two prior-weighted likelihoods is unavoidable classification error, and choosing the larger achieves equality. Grouping strings by their number $j$ of ones gives $B_K=\sum_{j=0}^K\binom Kj\min\{p(1-\varepsilon)^j\varepsilon^{K-j},(1-p)\varepsilon^j(1-\varepsilon)^{K-j}\}>0$. Both weighted likelihoods are positive for every finite string, and at $K=0$ the error is $\min(p,1-p)$. Independent randomization cannot improve the comparison. Run the policy hypothetically with a tool that survives to determine latent call time $T$ and recipe $A$ from the same signals, finances, and seeds. Actual paths reaching $T$ alive agree up to initiation; earlier deaths contribute zero. This construction gives $G_\pi(H)=E[1_{\{T\le H,A=\Theta\}} w_H(T)]$. Bound by $g(H)P(T\le H,A=\Theta)$. Filling in arbitrary classifications for abandonment or late paths permits the full-sample Bayes bound $1-B_{K_H}$. This delivers a strictly positive uniform gap $g(H)B_{K_H}$ after taking the supremum; it does not identify the optimal ordinary value.

<a id="TCA6.20-T-1070"></a>

## TCA6.20-T-1070 · An all-policy optimum using one paid test

Reviewed mathematical proof

**Assumptions**

Use TCA6.20-T-1068 with stationary signals and one irreversible terminal call. A test is paid before it starts and occupies the same server. The simple formula with accuracy .9 uses the symmetric prior.

**Statement**

For $p=1/2,\varepsilon=.1,H=1,D=.1,\sigma=4,\Delta=.2,c_T=c_U=1,E_0=B=2,r=.1$, the optimum is $\max\{g(1)/2,.9e^{-.02}g(.8)\}=.8282770295755745\ldots$ and the oracle value is $.9594412922909648\ldots$.

**Proof**

Any successful path by $H$ uses at most one test, because two tests and a call cost three while $E_0+rH=2.1<3$. Two tests followed by abandonment are feasible but have zero success value. Both immediate strategies are affordable. Paying one for a test at zero leaves balance $1.02$ at time $.2$ if the tool survives, sufficient for the call. Without a test, immediate choice of either recipe under the fair prior gives $G_0=.5g(1)$. With one immediate test followed by its recommended recipe, the success value is $G_1=.9e^{-.02}g(.8)$. Since the hidden state is static and the channel stationary, waiting changes no accuracy or number of fundable successful tests, while $w_H(t)$ falls strictly. Conditional on each signal, the best recipe is its recommendation, immediate continuation dominates delay, and abandonment cannot help. Randomization over feasible modes cannot beat their maximum. Thus the exact optimum is $\max(G_0,G_1)$, which is approximately $.8283$ compared with $.4797$ without a test and $.9594$ for the immediate full-information oracle. In the same affordable one-test setting with the symmetric prior, testing strictly beats immediate guessing precisely when $(1-\varepsilon)w_H(\Delta)>.5 w_H(0)$. Actual completion of the one call is required throughout.

<a id="TCA6.20-T-1073"></a>

## TCA6.20-T-1073 · A priced and lossy meter for actual bank information

Reviewed mathematical proof

**Assumptions**

Fix the R02 model. The meter takes actual time $m>0$ and costs $c_M$. Its correlation comes from the real account balance. Both routed repairs must fit the time and cash windows, and meter misreading is independent with probability $\eta$.

Both routes must meet $m+5\le7$ in the common window. The waiting threshold with the explicit linear expression $V_\eta=V_0-\eta\Delta$ concerns the strict report-routing region $h_0,h_1>0$ and $\eta<\eta_{\rm adopt}$.

**Statement**

The noisy paid bank reading has an exact report-adoption threshold and an exact waiting threshold for improving the specified continuation comparison.

**Proof**

Let $a_{zg}$ denote the joint weighted coefficient for true report $z$ and program $g$, and let $\sigma=s^3$ for the R02 discount $s\in(0,1)$. Misreading replaces each $a_{zg}$ by $(1-\eta)a_{zg}+\eta a_{1-z,g}$. The maximum over the two programs separately at each observed report therefore gives meter amplitude $G=s^mV_\eta$. Write $h_0=a_{00}-\sigma a_{01}$ and $h_1=\sigma a_{11}-a_{10}$. When both are positive, the two intended strict choices require $(1-\eta)h_0-\eta h_1>0$ and $(1-\eta)h_1-\eta h_0>0$. This is equivalent to $\eta<\min(h_0,h_1)/(h_0+h_1)$. In this regime $V_\eta=V_0-\eta s^2(h_0+h_1)$. For the three fixed comparisons let $M=\max(F,D,B)$. There is strict amplitude improvement exactly when $V_\eta>M$ and $0<m<\log(V_\eta/M)/(-\log s)$. The source's payable exact example takes $s=391/400$, write loss $w=1/100$, $\eta=1/100$, and $s^m=999/1000$. Substitution gives $G>F,B,D$ by the registered positive rational differences. A strictly higher lowest-hazard amplitude gives sufficiently late finite survival improvement. A route exceeding its time or cash guard cannot use this equality.

<a id="TCA6.20-T-1078"></a>

## TCA6.20-T-1078 · Paid transfer and release, acquisition range, and the capacity limit for high-fidelity timing

Reviewed mathematical proof

**Assumptions**

Fix net baseline inflow $h_0$ and positive holding rates per bit $\rho_s,\rho_t$ at source and target. There is no extra holding reserve. Payments accumulate from zero, and the old and new slots physically coexist until release.

**Statement**

The maximum affordable precision of the incremental transfer protocol and the condition for improving acquisition range are $B_X=\max\{0,\lfloor(h_0-\rho_s)/\rho_t\rfloor\}$ and $B_X>B_{\rm keep}$ exactly when $\rho_t(B_{\rm keep}+1)\le h_0-\rho_s$.

**Proof**

With $k$ already transferred bits, the source-bit purchase has net inflow $h_k=h_0-k\rho_t$. After that bit is active, accumulating the transfer package has inflow $g_k=h_0-k\rho_t-\rho_s$. The trial target slot is charged from the start of transfer until actual release, so simultaneous holding requires $o_{k+1}=h_0-(k+1)\rho_t-\rho_s\ge0$. The first two inflows must be strictly positive to accumulate the positive packages. The last residual can be zero because the transfer is already paid for. Since both holding rates are positive, $o_{k+1}\ge0$ implies $h_k,g_k>0$. Thus bit $k+1$ is affordable precisely under the last inequality, giving the stated bound including the zero case. In the source-only keep protocol, each new bit leaves a strictly positive inflow, yielding $B_{\rm keep}=\max\{0,\lceil h_0/\rho_s\rceil-1\}$. The transfer range strictly improves exactly when bit $B_{\rm keep}+1$ is affordable. The registered priced example improves the range from one bit to four with a positive genuine exit. Its lattice-timed repairs still yield zero permanent survival.

<a id="TCA6.20-T-1086"></a>

## TCA6.20-T-1086 · Paid fixed comparison and strict loss from informed rewriting in the registered example

Reviewed mathematical proof

**Assumptions**

Freeze the source's positive-mass example, the common initially failed body and mode 0, and both fixed policies AUTO and PAID_FIX_0. Both actually pay for the same audit, installation, and holding and coincide until the first live COMMIT.

**Statement**

Informed rewriting is strictly worse at horizon 10, both for survival probability and for restricted mean survival, even against the actual same-cost and same-time audit/installation comparison.

**Proof**

In the source example only live commits to mode 1 generate different subsequent trajectories. PAID_FIX_0 actually completes ONE at time 9, while AUTO makes no second body intervention before time 12. On initially failed paths, the failed-live body weights at 9 following respectively correct or incorrect first repair are $7e^{-9}$ and $e^{-9}$. Weight those atoms by the actual joint report law and unnormalized installation probabilities. With $W=7\sum_DJ_H^0(0,D)\alpha_D(1)+\sum_DJ_H^0(1,D)\alpha_D(1)>0$, equipment survival to 9 contributes another $e^{-9}$, and a correct ONE of probability $r_0$ adds $(t-9)e^{-(t-9)}$ after time 9. Thus the difference is $r_0W(t-9)e^{-(t+9)}$ for $9\le t\le 10$ and zero before. At 10 it equals $r_0We^{-19}$. Integrating from 9 to 10 gives $r_0We^{-18}(1-2/e)>0$. This requires no access to the hidden installed mode by the fixed policy.

<a id="TCA6.20-T-1087"></a>

## TCA6.20-T-1087 · An exact structural region where fixed ONE beats paid cyclic feedback

Reviewed mathematical proof

**Assumptions**

The source begins in actual mode $P0$. Use the common rates $\kappa=\theta=\beta=r>0$, real macro price-time unit $a$, and $s=ra\ge1$. The ONE error probability is at most $1/2$ in every hidden environment. The common input may have any joint distribution of environment, live body state, and installed mode.

**Statement**

The fixed ONE flow has strictly greater lifetime mean than the specified paid rewrite flow on the entire structural domain.

**Proof**

Set $x=e^{-s}$ and let $u_i$ be the genuine repair probability in mode $i$. The common body semigroup is $e^{-rt}((1,rt),(0,1))$. The first repair contribution from $(G,B)$ is $D_i=(u_i/r)x^{2k_i}(k_i s,1)^\top$, with $k_0=2,k_1=5$. The paid rewrite cycle has live exit row mass at most $Sx^7$ in mode 0 and $Sx^{10}$ in mode 1, with write-survival mass $S\le1$. Since $\max D_i\le2s x^4/r$, all feedback contributions after the first cycle are bounded by $2sSx^{11}/[r(1-Sx^7)]$ or $2sSx^{14}/[r(1-Sx^7)]$, respectively. In initial mode 0 the first repair contribution is shared. The fixed flow's second repair contributes at least $(2s+1)x^8/(4r)$, because its failed-body row contributes $(u_0/r)[1+(2s-1)u_0]x^8$ and $u_0\ge1/2$, while its good-body row is larger. Using $Sx^3/(1-Sx^7)<16/127$ gives a strict mean margin $(126s+127)x^8/(508r)$. In initial mode 1, the fixed flow's first repair contributes at least $x^4/(2r)$ and the paid flow's first repair at most $5s x^{10}/r$. Including its remaining bound yields a margin greater than $3413 x^4/(8128r)$, using $se^{-6s}<1/64$, $se^{-10s}<1/1024$, and $1-Sx^7>127/128$. Both margins are pointwise in the actual scientific entrance, so any common mixture also has a strict mean margin under the same fixed policy.

<a id="TCA6.20-T-1093"></a>

## TCA6.20-T-1093 · Lossy inheritance of a feedback table and the direction of its successor value

Reviewed mathematical proof

**Assumptions**

Fix the hidden environment, the same genuine body and cost-time exit, and the same priced table family for the ordinary, reverse, and two constant request maps. Lossy installation retains its unnormalized exit mass.

**Statement**

The ordinary and reversed Boolean feedback tables have exact two-cycle value conditions for beating both actual constant request maps.

**Proof**

Let $\Delta_b$ be the actual successor-value change from requesting 1 instead of 0 conditional on true outcome $b$, incorporating the body transition and the difference between signed live successor measures $\gamma_1-\gamma_0$. Let $W_d$ be the sum of $\Delta_b$ with the true joint weights of $b$ and observed report $d$. Write $Q$ for the common live acquisition and installation prefactor. Relative to constant 0, the ordinary table differs only on report 1, so $M_F-M_{B0}=QW_1$. Relative to constant 1, it differs only on report 0, so $M_F-M_{B1}=-QW_0$. For a positive prefactor, strict improvement over both constants is therefore equivalent to $W_1>0>W_0$. Reversing the table exchanges $W_0$ and $W_1$, giving the corresponding reverse inequalities. The actual symmetric lossy-write relation is $\gamma_1-\gamma_0=\xi(-1,+1)$ with the physical attenuation factor $\xi$. Retaining this difference in $\Delta_b$ preserves write loss. When mixing hidden states the differences are integrated under the common joint law before comparing, without assigning a constant policy information it does not observe.

Use the actual body exit row $A_b=e_zA_U(u_i)R_bA_U(s_i-u_i)$ and $\Delta_b=\sum_{z',j}(A_b)_{z'}[\gamma_1(j)-\gamma_0(j)]F_{H,z',j}$. The physical write difference is $\xi(-1,+1)$, with $\xi=(1-w\delta_C)(1-2v)(1-2w+w\delta_C)$ and no presumed sign.

<a id="TCA6.20-T-1094"></a>

## TCA6.20-T-1094 · Net value of a priced reverse feedback rule against genuinely skipping the audit

Reviewed mathematical proof

**Assumptions**

Fix a single hidden environment, common initial state, two paid cycles, and a preassigned horizon $H^*=10$. The same primitive price family applies. The cheaper constant controller genuinely omits one AUDIT.

The numerical region uses initially failed body state, mode 0, $r=a=1,\zeta=.01,\varepsilon=0$, BODY/field ONE error .25, vote error .01, audit error .25, and the source section 7 formation, SET, and strict funding guards. Take $0<\alpha,d\le10^{-5}$. The constant-request laws for $B_q,B_q^+$ agree only after averaging nominal constant tables over the common lossy setup kernel, not by forcing actual requests to agree for each corrupted table.

**Statement**

There is a nonempty positive-price, positive-loss domain in the registered source where the paid reverse rule improves restricted mean survival at 10 against either genuinely audit-skipping constant request.

**Proof**

Let A be the reverse-feedback flow, $B_q$ the true audit-skipping constant flow, and $B_q^+$ the same fixed request with the audit paid and performed but ignored. At the common origin, put $G_q=m_A(10)-m_{B_q^+}(10)$ and $E_q=m_{B_q}(10)-m_{B_q^+}(10)$. Then $m_A(10)-m_{B_q}(10)=G_q-E_q$. The actual unnormalized initial-setting and stage transport keep the common loss-weighted request distribution for $B_q,B_q^+$ while shifting their first and second paid times by the saved charge and duration. In the source's initial-$B$ subdomain, bounding the exponential prefactor shifts, changes of the body-state factor, and finite-horizon endpoint shifts gives $|E_q|\le12.51024\alpha+6.648d$, where $\alpha$ is the corresponding paid capture delay and $d$ one audited service duration. The actual same-price comparison has full-mean margin greater than $0.00297432$ for both requests. Its two passive tails after the last paid intervention contribute at most $1861/750000$ to the absolute difference between full and restricted means. Thus $G_q>18487/37500000>0.0004929866$. With $0<\alpha,d\le10^{-5}$, $|E_q|\le0.0001915824$, so the actual net margin exceeds $0.0003014042$ for both fixed requests. This is the registered two-cycle finite thin-domain certificate and does not extend to other sources or entire-horizon FSD.

<a id="TCA6.20-T-1095"></a>

## TCA6.20-T-1095 · Inherited-table direction controls whether a two-cycle gain persists to the third call

Reviewed mathematical proof

**Assumptions**

Fix $H$, the initial mode $i$, prices, times, and the physical COPY live row sum. Vary only the routing direction $\chi$ of the first TABLE operation. Preserve the genuine second SET and third BODY.

**Statement**

The third-call restricted-mean difference is affine in the first inherited-table direction. A paid directional example gives positive two-cycle differences but a negative three-cycle difference against B00.

**Proof**

Conditional on actual first and second report addresses, the first physical request uses $\gamma_{t_{a_1}}$, and the genuine later request that enters the third BODY has mass $\bar\gamma+\chi(t_{a_2}-1/2)(\gamma_1-\gamma_0)$. All other factors, including actual prices, body kernels, and the live COPY sum, are fixed in the comparison. Summing this product over the true joint table law retains its same-address moment rather than multiplying the two marginal table probabilities. The resulting third contribution is affine in $\chi$ and the first two contributions do not use this direction. Hence $\Delta_3=A_3+B_3\chi$. An affine function has its minimum on a closed interval at an endpoint, giving the robust strict criterion $\min(A_3+B_3a,A_3+B_3b)>0$ for $\chi\in[a,b]$. The bound source's outward rational evaluation of the registered paid instance gives $\Delta_2>0$ against both references and $\Delta_3<-0.0014019701249$ against B00. Only the third body call consumes the first inherited bit, so this does not contradict the two-cycle value calculation.

<a id="TCA6.20-T-1096"></a>

## TCA6.20-T-1096 · Paid finite calibration changes an independent future copy law

Reviewed mathematical proof

**Assumptions**

The reference, comparison observation, and future copy coins have the conditional independence specified by the source. The two hidden environments have mirrored directions $h_H=\pm c$. The common calibration policy observes the actual report without observing $H$. Flag installation is lossy and its price is charged to the common ledger.

**Statement**

Paid calibration gives a squared conditional direction for the next independent copy. In the mirrored pair, with probabilities $\pi$ and $1-\pi$ and the source's positive direction factors, it strictly improves the copy direction over both same-price fixed requests exactly when $a^S b_M c>|2\pi-1|$.

**Proof**

Represent an XOR error by its sign, $(-1)^{\rm error}$. Conditional independence makes the direction of the comparison report equal to the product of the pilot direction $h_H$, reference direction $a_H^S$, and comparison direction $b_M$. The physical flag write retains live mass $S_F$ and multiplies the sign moment by $\kappa_F$. An independent later copy supplies another factor $h_H$ and the read/print factor $\kappa_{RT}$. Summing over the actual output flag therefore gives $S_F\kappa_F\kappa_{RT}a_H^S b_M h_H^2$. In the mirror case the common calibrated direction is $S_F\kappa_F\kappa_{RT}a^S b_M c^2$. Either fixed report request $q$ has direction $S_F\kappa_F\kappa_{RT}(-1)^q c(2\pi-1)$. Comparing with the larger of the two yields the claimed strict criterion. This is a statement about next-copy direction. Restricted mean survival and a cheaper controller that actually skips calibration require their own paid exit kernels.

<a id="TCA6.20-T-1097"></a>

## TCA6.20-T-1097 · Overwriting a report from an already corrected channel can reverse the direction and lower net value

Reviewed mathematical proof

**Assumptions**

Use the adverse-direction actual CODE channel, a positive-direction reference, and the registered positive write and running directions. The second probe reads the currently corrected channel. RET retains the existing flag without paying for a second update under the same price family.

**Statement**

Treating a corrective report from the current channel as an absolute replacement can reverse future copy direction. There is a positive-price and positive-loss domain in which the fixed overwrite flow strictly loses to retention in restricted mean survival.

**Proof**

Encode XOR signs by $(-1)^{\rm bit}$. The current flag direction $m_1$ is negative in an adverse CODE environment. The second replacement update has negative orientation factor $q_O$. Hence the overwrite flag moment $m_2=m_1q_O$ is positive. A future copy multiplies by the original negative CODE moment, producing adverse direction, while RET's single negative flag gives positive direction. In the mirrored equally likely environments with moments $\pm c$, RET preserves a contribution proportional to $h_H^2$, while OVR gives $h_H^3$, whose symmetric mean is zero. In the registered common limit the actual same three-cycle kernel gives $m_{{\rm RET},3}(10)-m_{{\rm OVR},3}(10)=B_A\chi_R>0$, where $B_A>0.0027972345532257191$ and $\chi_R=(49/50)^2(499/500)(999801/999999)>0$. Both paid policies have finite atomic and body kernels continuous in the common price-age and hazard family. Strict capacity and material slack keep the same routes admissible for small positive prices and losses, so the strict difference persists there. This does not use the limit as an actual zero-price action.

<a id="TCA6.20-T-1107"></a>

## TCA6.20-T-1107 · Full survival dominance of the specified paid fixed-request flow over feedback

Reviewed mathematical proof

**Assumptions**

Use the same paid origin and same report cost contract for two fixed flows with different initial nominal request routing. The actual local and shared successor laws are conditionally ordered, all histories meet the paid resource guards, and BODY resets are harmless.

**Statement**

The fixed request flow C first-order stochastically dominates the specified feedback flow F at every horizon. The restricted mean is strictly larger at the preassigned horizon $d_I+4$.

**Proof**

Couple the genuinely initialized nominal modes by quantiles, giving $\sigma_C\ge\sigma_F$ with positive probability of strict inequality. At every cycle entrance induct on coordinatewise order of actual local words, shared word and nominal mode, and on the body order. Conditional permission probabilities increase with the old words, so shared uniforms order the actual surviving permissions, and shared remaining lifetimes and restoration coins preserve inclusion of all useful F endpoints in C. The source certifies enough service and payment room on every history, so the latter's extra endpoints do not crowd out shared ones. Quantile coupling of each conditional successor word preserves local, shared, and nominal order because the actual transition rows are monotone in the ordered input. Shared deterioration and challenge marks preserve the body order, as do common and extra harmless repairs. The induction orders survival at all intermediate times. For strictness, the source constructs an unselected positive-mass physical history with C's shared word open, F's closed, the old permission actually persisting, and the shared-route restoration attempt failing on F. A subsequent extra C repair can restore a still-live failed body. A later common challenge kills F before any new deterioration of C with positive probability on an open time interval inside the stated horizon. Integration yields the strict restricted-mean difference. The quantile construction couples laws, not identical physical flip inputs.

<a id="TCA6.20-T-1111"></a>

## TCA6.20-T-1111 · First-divergence survival and a common restricted mean for the legal same-price fixed two-group flow

Reviewed mathematical proof

**Assumptions**

Use the common R40 origin and genuinely legal same-price two-group control $C_2$. The first differing endpoint is $t_*=81/16$. The RAW branch that fails to activate the second group has actual unselected mass $17/50$. The common body has failed-live mass $b_*>0$ immediately before that endpoint. Assume the harmless repair success probability $\pi>0$ and positive body rates.

**Statement**

The fixed two-group flow has a strict survival gain immediately after the first differing endpoint and a strict restricted-mean gain at the preassigned horizon $163/32$.

**Proof**

For $0<\delta<1/16$ the only difference is one actual BODY at $t_*$. The fast RAW branch has the same intervention as $C_2$ and the slow branch lacks it. On success this BODY moves mass $\pi b_*$ from failed to good without changing instantaneous survival. If $F_G(s)$ is passive survival from good, the exact increment from the original origin is $q_{C_2}(t_*+\delta)-q_R(t_*+\delta)=(17/50)\pi b_*[F_G(\delta)-e^{-\theta\delta}]>0$. The bracket equals $\theta(e^{-\kappa\delta}-e^{-\theta\delta})/(\theta-\kappa)$ when unequal, and $\theta\delta e^{-\theta\delta}$ at equality. The curves agree before $t_*$, so integration of the positive difference up to $H=t_*+1/32=163/32$ gives strict restricted-mean gain. The right derivative of the difference is $(17/50)\pi\theta b_*$. This proves the fixed early-window comparison.

<a id="TCA6.20-T-1113"></a>

## TCA6.20-T-1113 · Full survival dominance and strict permanent gain from a genuine three-point replacement

Reviewed mathematical proof

**Assumptions**

Use the common R40/R41 capital contract without half-damage, positive rates $\kappa,\theta$, independent harmless BODY of success probability $1/2$, the legal initial state, and the actual deployment multiplicities. Engineering words and schedules are independent of body hazards and keep the registered costs and residual work.

**Statement**

The fixed two-group policy weakly dominates RAW at every horizon and has strictly greater permanent survival for every $\kappa,\theta>0$.

**Proof**

Write $P_t=((a_t,r_t),(0,c_t))$ for the passive live kernel and $T=((1,0),(1/2,1/2))$ for a single BODY. Since $a_t+r_t-c_t=\theta r_t/\kappa\ge0$, the coordinate order on total live mass and good mass, $(q,g)$, is preserved by $P_t$ and $T$, and an additional BODY is nonnegative in this order. The genuine dyadic deployment schedules have only one type of unmatched RAW multiplicity: a double use at $s$ compared with actual single uses at $s-\delta,s,s+\delta$ on the fixed side. RAW has just advanced passively by $\delta$ from its preceding BODY, so at $s-\delta$, its true row $(g,b)$ satisfies $b\ge (R/A)g$ with $A=a_\delta$, $R=r_\delta$. Lower the fixed-side entrance to this actual RAW row for the comparison. For $0\le h<\delta$, expansion of $(TP_\delta T-P_\delta T^2)P_h$ yields live difference $\theta R[(2a_h+r_h)b-r_hg]/(4\kappa)$. Because $r_h/a_h$ increases in $h$, this is nonnegative. Immediately after the third single, the difference matrix is $D_3=TP_\delta TP_\delta T-P_\delta T^2P_\delta$. Its total-mass column is $\theta R(-R,2A+R)^\top/(4\kappa)$ and its good-mass column has positive entries $R(A+C+R)/4$ and $[(2A-C)^2+2R(2A+C)+R^2]/8$, where $C=c_\delta$. The entrance inequality makes both mass differences strictly positive for any positive RAW live entrance. The $(q,g)$ order is therefore restored after each replacement, and induction over real finite windows gives all-horizon survival order. On the first strict branch of actual probability $17/50$, let $\alpha$ be the smaller of the two positive mass differences at the third use. Removing $\alpha$ good mass from the fixed side preserves the order and its removed mass can continue on the same fixed schedule. The real fixed tail after this endpoint has positive survival at least $e^{-13\kappa/16-9\kappa\theta/4}$ from good, by the finite waiting segment followed by the actual squared-gap bound. Thus $J_{C_2}-J_R\ge(17/50)\alpha e^{-13\kappa/16-9\kappa\theta/4}>0$.

<a id="TCA6.20-T-1114"></a>

## TCA6.20-T-1114 · A two-BODY action-direction limit for an ordinary report table in one environment

Reviewed mathematical proof

**Assumptions**

Use the R23 single hidden environment and same-price two-cycle request family. The first true reset orders the subsequent body rows by their failed-to-good mass ratios, mode 1 deploys no earlier than mode 0, transmission direction is $\xi\ge0$, and report error is at most $1/2$. Both body rates are positive.

**Statement**

For each preassigned survival horizon, restricted mean horizon, or full mean query, the ordinary report table cannot strictly beat both same-price constant requests.

**Proof**

Write $r_t,c_t$ for the good-to-failed and failed-to-failed entries of the passive live kernel. Under each of the three query types, a later correct repair in mode $j$ has a nonnegative benefit column $D_j=B_j(r_{u_j},c_{u_j})^\top$ with its own actual remaining-window coefficient $B_j\ge0$. The ratio $r_t/c_t$ is increasing in $t$. Therefore $D_{1,G}D_{0,B}-D_{0,G}D_{1,B}\ge0$ when $u_1\ge u_0$. The only potentially mixed signs of $D_1-D_0$ are then nonnegative in the good coordinate and nonpositive in the failed coordinate. The first failed request has at least as great a failed-to-good mass ratio as a genuine successful reset, so the two continuation action gains $\Delta_0,\Delta_1$ cannot have $\Delta_0<0<\Delta_1$. For the ordinary report map, its differences against constant 0 and constant 1 are proportional to $W_1$ and $-W_0$, with $W_0-W_1=(1-2a_H)[(1-p)\Delta_0-p\Delta_1]$. If both $\Delta_b$ share a sign, the two weighted averages cannot have $W_1>0>W_0$. In the remaining mixed case $\Delta_0\ge0\ge\Delta_1$, the displayed difference is nonnegative, excluding those strict inequalities again. The argument applies separately to the true query coefficients for $q$, $m$, and full mean. It does not select one constant for all horizons.

<a id="TCA6.20-T-1115"></a>

## TCA6.20-T-1115 · A common paid READ/VOTE family where an ordinary report map beats both constants across hidden environments

Reviewed mathematical proof

**Assumptions**

Use two hidden environments with a single genuinely paid READ/VOTE/PRINT family, one fixed nonuniform prior, and public observation-based policies. The finite actual blueprint length is $K$, and the common readout is preassigned $m(10)$.

Use the common primitive family $e_g=.01,e_b=.25$, with VOTE and PRINT flip rates .01. Conditional on $H$, READs are independent, $r_0(H)=1-e_H$, $r_1(H)=.99-.98(3e_H^2-2e_H^3)$, and a required READ/PRINT blueprint bit is correct with probability $c(e_H)=.99-.98e_H$.

**Statement**

In the registered mixed-environment example, the ordinary report map strictly exceeds both same-price fixed requests in restricted mean survival.

**Proof**

Write $d=10^{-6}/(K+1)$, $l=8d$, and $x=8-11d$. The actual second deployment has finite-window action ratio $k_H=(r_1(H)/r_0(H))e^{-0.02-0.01(0.01-6d)}K_0(x-0.01)/K_0(x)$, with $K_0(x)=1-(1+x)e^{-x}$. Let $X_H=1.01k_H-1$, $Y_H=k_H-1$ and let $e_H$ be the registered one-read error. Its same-price true joint report weights give $U_H=(1-e_H)^2(X_H+lY_H)+e_H^2Y_H$ and $V_H=e_H(1-e_H)(X_H+lY_H+Y_H)$. The actual positive physical factor is $C_*Z_H$ with $Z_H=(1-e_H)^2(0.99-0.98e_H)^K(1-2e_H)$. The source bounds the exponentials by a positive Taylor sum with rational upper remainder, yielding $0.979<k_g<0.981$ and $1.092<k_b<1.096$ and hence $10U_g+U_b<-0.0238$, $10V_g+V_b>0.0333$. Choose the common prior $\pi_g=10Z_b/(Z_g+10Z_b)$. The difference from fixed 0 is $C_*Z_gZ_b(10V_g+V_b)/(Z_g+10Z_b)>0$. The difference from fixed 1 is its positive prefactor times $-(10U_g+U_b)>0$. All policies use this same prior without observing the hidden label. The result concerns the specified finite query and same-price reference family.

<a id="TCA6.20-T-1116"></a>

## TCA6.20-T-1116 · Long paid blueprints can make genuinely skipping the audit strictly better

Reviewed mathematical proof

**Assumptions**

Use common physical READ prices and completion ages, a given actual blueprint of length $K\ge2000$, and the stated payment allowances. The actual setup and material payment guards must remain feasible. Both policies use the same $m(10)$ query.

**Statement**

The audit-skipping flow has a strict finite restricted-mean advantage when the paid long blueprint sufficiently attenuates the second BODY contribution.

**Proof**

The actual early BODY timing shift under the registered AUDIT saving gives a first-intervention restricted-mean gain greater than $10^{-9}/(K+1)$, with setup and passive tails included. Formation of the feedback flow's first genuine successor needs the $K$ required correct READ/PRINT outcomes. Conditional on the hidden environment, those independent atoms succeed with probability $c(e_H)^K\le0.9802^K$. All other required engineering and live-body factors are at most one. At most one additional BODY can follow in the two-cycle experiment, so its contribution to $m(10)$ is at most $10(0.9802)^K$. The skipped-audit flow's own later harmless contribution is nonnegative. The net therefore exceeds $10^{-9}/(K+1)-10(0.9802)^K$. Since $0.9802^K<e^{-0.0198K}$ and $(K+1)e^{-0.0198K}$ decreases for $K\ge2000$, it suffices that $10e^{-39.6}<10^{-9}/2001$, as given by the endpoint bound. This proves strictness in the stated range under the original fixed paid policies.

Let $d=10^{-6}/(K+1)$ and let the actual saved capture time be $\alpha=(c_R+R_{\rm hold}d)/h\ge10^{-8}/(K+1)$. The source uses initial failed state, $\kappa=\theta=a=h=1$, $\zeta=.01$, $0<u_A,\tau_A\le1.1$, $0<d_{\rm INIT}\le.01$, and setup survival $S_H\ge.9$ for each environment. Put $T'=10-d_{\rm INIT}$ and $L(y)=1-(1+y)e^{-y}$. The first BODY contribution is $r_0(H)e^{-2u-\zeta\tau}L(T'-u)$. Skipping the audit reduces both $u$ and $\tau$ by $\alpha$. Monotonicity of $L$ and $e^{2.01\alpha}-1\ge2.01\alpha$ give a gain bounded below using $r_0\ge.75$, $L(8.89)>.99$, and $e^{-2.211}>.1$. The common setup factor exceeds .8, so the origin-based first gain is greater than $.1\alpha\ge10^{-9}/(K+1)$.

<a id="TCA6.20-T-1117"></a>

## TCA6.20-T-1117 · Fixed two-group dominance with shared capital damage and actual paid stopping

Reviewed mathematical proof

**Assumptions**

Use R42 shared actual half-damage of capital, bank and energy, with genuine low-scale STOP and subsequent passive body continuation. Keep the original paid deployment times, positive rates, and uniform success probability $\pi=1/2$.

Start at $x_0=2^{k_0}$ with $k_0\ge1$, $y_0=x_0/2$, Bank=E=$x_0$, $a_0=1$, and $U_0=G$. The common paid report kernel is $((.4,.6),(.34,.66))$. At the period boundary after actual repair, writing and return, the common Bernoulli bit $Z$ with probability $p$ halves the stipulated engineering dimensions without directly changing the body. At scale $x=1$, RAW pays for actual STOP and the same body continues passively.

Use the iid period-end damage marks of R42, independent of the report coins and of future body and repair randomness.

**Statement**

The fixed two-group flow dominates RAW in survival at every horizon for every $p\in[0,1]$, with a strict finite restricted-mean gain at 6. For $p<1$ it also has strictly greater permanent survival. At $p=1$ both permanent probabilities vanish.

More precisely for $p<1$, if $\alpha_x>0$ is the removable good mass of the actual strict window, $J_{C_2}-J_{\rm RAW}\ge(17/50)(1-p)^3\alpha_x\exp[-\kappa(1-3/(8x_0))-9\kappa\theta/(2x_0(1-p))]>0$.

**Proof**

On a common potential engineering history, the two scales update by factors $2^{a-Z}$ and $2^{1-Z}$. Their ratio is a nondecreasing dyadic power, equal to one only while actual phases agree. Once the fixed scale is at least twice RAW, the fixed old and new grids contain the RAW single BODYs, except for a RAW double whose true fixed replacement consists of the three points of TCA6.20-T-1113. The paid phases and ordinary passive interval before the RAW window preserve that theorem's entrance inequality. Common damage comes after the cycle's actual interventions and acts identically on the body. Before actual RAW STOP no further paid old BODY can complete, and its passive continuation preserves the order. Induction gives full survival order and integration over the common histories preserves it. For $p<1$, the history with $a_1=0$ and no first two losses has positive mass and a strict three-point window before 6. At $p=1$, the same word branch gives a fixed extra BODY after actual RAW STOP when starting at the smallest scale, or a strict actual three-point window at larger scales, again before 6. For strict permanent gain when $p<1$, retain the longer finite branch of probability $(17/50)(1-p)^3$ with its first three losses absent. After the three-point window remove $\alpha_x>0$ good mass from the fixed-side difference while preserving the residual order. That mass can remain good to the true boundary 6 at cost factor $e^{-\kappa(1-3/(8x_0))}$. From the true scale $8x_0$, the expected squared attempt gaps are at most $3/[x_0(1-p)]$. Jensen and the harmless-repair bound give a positive continuation factor $e^{-9\kappa\theta/[2x_0(1-p)]}$. The product proves strict permanent gain while all other histories have nonnegative differences.

<a id="TCA6.20-T-1120"></a>

## TCA6.20-T-1120 · Strict RAW survival dominance with a paid isolated power supply and the same finite source

Reviewed mathematical proof

**Assumptions**

Both fixed flows use the same finite gross fuel, common origin, and newly specified physical isolated-supply contract. The fast and slow successors genuinely pay for work and cancel work they cannot complete. Source depletion and the eventual body functional cutoff occur at distinct times.

Take $p=0$, $\kappa,\theta>0$, $\pi=1/2$, and the common origin $x_0=2,y_0=1,a_0=1,U_0=G,B_0=E_0=2$. The two-unit periods and the paid report kernel $T=((.4,.6),(.34,.66))$ are common. The capturable gross supply is $F=(51/4)\gamma$, where $\gamma=8+m_0>0$ and the actual output rate while the source is active is $\gamma x$. The common isolated buffer has initial charge $.1$, leakage rate $.1$ and body load $.1$. The extra charge while the source runs is $.03$ per unit time. Once it ceases, the buffer pays the body load and the contact maintenance rate $.01$. There is no already formed bridge from the engineering domain to the body's load or the source-powered service clock.

**Statement**

In this conditional finite-source comparison, RAW first-order stochastically dominates the fixed two-group policy, strictly on the window between their functional cutoffs. The common restricted mean at the later cutoff is the full mean and is strictly greater for RAW.

**Proof**

After the shared prefix ending at 4, the fast flow has no new BODY and actual cutoff $d_f$. The slow flow has one additional harmless BODY at $t_B$ and a later cutoff $d_s>d_f$. Before $d_f$, the additional BODY only moves live failed mass to good on success and cannot reduce total live mass under the body law. At every $d_f\le t<d_s$, the fast curve is zero, while the slow curve is positive from its remaining funded power and positive passive live mass. At or after $d_s$ both curves are zero. The actual word branch yields unnormalized mixing coefficients $q_{\rm RAW}=(33/50)q_f+(17/50)q_s$, with $q_{C_2}=q_f$. Thus the strict dominance on the cutoff interval follows, and both full means equal the integrals through the preassigned $d_s$. Since the slow curve is nonincreasing, the integral difference is at least $(17/50)(d_s-d_f)q_s(d_s^-)>0$. All weights refer to the original physical origin.

The common point of comparison is after actual payment of the $.2$ isolation contact and its $.2$ work and duration, the $1/9$ charging input and the $1/180$ pump work. While the source runs, the additional $.03$ pays $1/90$ for leakage replenishment and $.01$ for contact maintenance, leaving actual waste $2/225$. The extra pump service is $1/1800$. The original leading phases remain feasible: after the initial payment the Bank input is $6x-.13$, and before filling its net rate is at least $5.8x-.13\ge5.7x$ for $x\ge2$. During pumping the residual rate exceeds $(6-800/171-.2)x-.13>1.02x$. This charge does not reduce engineering $E$, and the added service fits the strict original service margin. Thus the original BODY endpoints and the boundary balances $B'=E'=gx$ survive at every paid phase through time 4.

The two periods spend $12\gamma$, so $(3/4)\gamma$ remains. The third-period scales are 8 and 4. Consequently $T_f=131/32$, $T_s=67/16$ and the first old completion is $t_B=33/8$, with $T_f<t_B<T_s<4+1/4<5$. The fast branch completes no new BODY. The slow branch completes exactly one and prepays the next before losing the service clock. Neither new actor starts at 5. Unfinished work and its resources remain on the respective paid ledgers. After loss of source, $\dot v=-.11-.1v$ from $v(T_i)=.1$ gives the common $b=10\log(12/11)$, so $d_i=T_i+b$ and $d_s-d_f=3/32$.

Writing $P(h)=e^{Ah}$ for $A=\begin{psmallmatrix}-\kappa&\kappa\\0&-\theta\end{psmallmatrix}$ and $w_4=(1,0)C_{2,1}(2)C_{4,2}(2)$, the fast branch for $t\ge4$ is $\mathbf1_{t<d_f}w_4P(t-4)\mathbf1$. The slow branch uses the same expression with cutoff $d_s$ up to $t_B$, then $\mathbf1_{t<d_s}w_4P(t_B-4)T_\pi P(t-t_B)\mathbf1$, with $T_\pi=\begin{psmallmatrix}1&0\\\pi&1-\pi\end{psmallmatrix}$. For $t_B<t<d_f$ its excess is $\pi[w_4P(t_B-4)]_B(\kappa\int_0^{t-t_B}e^{-\kappa u}(e^{-\theta(t-t_B-u)}-e^{-\theta(t-t_B)})\,du+e^{-\kappa(t-t_B)}(1-e^{-\theta(t-t_B)}))>0$. Equivalently the factor in parentheses is the difference of survival from good and failed-live body states. This gives strictness on the full interval $(t_B,d_s)$. The resulting mean lower bound is $(51/1600)q_s(d_s^-)$, using the interval of length $3/32$ and the slow-branch weight $17/50$.

<a id="TCA6.20-T-1123"></a>

## TCA6.20-T-1123 · Full survival dominance of paid same-contact calibration over the specified blind RAW flow

Reviewed mathematical proof

**Assumptions**

Compare the two fixed R53 policies under all original admission and payment conditions. Engineering transitions can be monotonically coupled. Their active scale ratios are powers of four, and the comparison keeps the actual old actuators, coincident intervention multiplicities and paid STOP followed by passive body continuation.

**Statement**

The calibrated RAW flow first-order stochastically dominates the specified blind flow, with a strict gain at $H_0=643/128$.

**Proof**

Monotone coupling of the actual word rows gives $a_L\ge a_F$, so their exponent difference increases by either zero or two and active strict scale ratios are powers of four. For the slower active scale $x$ and $\tau=1/(2x)$, old and current single-completion grids are contained in the faster actual grids. The old actuator stops at its own real retirement endpoint. If the slower old/current pair makes a double completion at $s=1+\tau$, the faster actual current actuator supplies three distinct replacements at $s-\delta,s,s+\delta$ with $\delta=\tau/4$. The slower last genuine BODY is at least $\delta$ before the early point, so its true live row meets the entrance inequality of TCA6.20-T-1113. That result gives nonnegative $q$ difference throughout the window and restores the full $(q,g)$ order afterward. Other matched or additional harmless events, and actual STOP with a passive body tail, preserve the comparisons. Integrating over untouched engineering histories gives full survival dominance. The first strict branch has probability $689/1250-1/2=32/625$. It gives an extra calibrated BODY at $s_0=321/64$ and no other endpoint before $H_0=s_0+1/128$. If $b_s>0$ is the original failed-live mass just before $s_0$, the exact difference is $(32/625)(b_s/2)L_{1/128}>0$, where $L_h=\theta r_h/\kappa$ for the passive good-to-failed entry $r_h$.

<a id="TCA6.20-T-1124"></a>

## TCA6.20-T-1124 · Crossing survival curves for calibrated RAW and the legal fixed two-group policy that saves CAL

Reviewed mathematical proof

**Assumptions**

Use the common original R53 paid contract, same subject and origin, and the genuine fixed flows with two different final consumers. For the reverse numerical certificate set $\kappa=\theta=1$ and preassign horizon 6.

**Statement**

The two complete survival curves are incomparable for the registered unit-rate example. The calibrated RAW flow has a strictly smaller restricted mean through 6, despite its strict earlier survival advantage.

**Proof**

The first two paid schedules agree through time 4. Write $Q_x$ for the original common body prefix followed by the actual third-period schedule with scale $x$ and old scale 16. Then for $4\le t\le6$ the unselected actual difference is $D(t)=(32/625)Q_{32}(t)+(561/1250)Q_8(t)-Q_{16}(t)/2$. The only first extra completion is the $x=32$ current BODY at $s_0=321/64$. Before the next endpoint, at $H_0=s_0+1/128$ its positive survival increment is $(32/625)(b_s/2)L_{1/128}$ for any positive body rates. For rates 1, scale the live row by $e^t$. Passive gaps $\Delta$ update $\bar q\leftarrow\bar q+\Delta\bar g$ while leaving $\bar g$ fixed. Each actual BODY updates $\bar g\leftarrow(\bar q+\bar g)/2$ while preserving $\bar q$. Apply these exact rational operations to old times $j/(2y)$ through retirement, current times $1+j/(2x)$ through period end, and the common $7/4$ BODY, retaining multiplicities. The three branches have 51, 66, and 97 actions for $x=8,16,32$ respectively. The source's rational recurrence certificate gives $D(6)\in[-0.007952623883642,-0.007952623883641]$. For each passive gap $[s,t]$ with its own scaled starting row, integrate as $e^{-s}(\bar q+\bar g)-e^{-t}[\bar q+\bar g(t-s+1)]$. Combining coefficients over the paid schedules and bounding each exponential with the signed degree-41 and degree-40 Taylor sums gives $m_L(6)-m_C(6)\in[-0.003538821900862,-0.003538821900861]$. These opposite survival signs prove the stated incomparability at unit rates.

<a id="TCA6.20-T-1125"></a>

## TCA6.20-T-1125 · Strict full survival and permanent gain from paid CAL under the same fixed two-group consumer

Reviewed mathematical proof

**Assumptions**

Both policies use the same qualified paid $C_2$ final enable. Keep actual CAL installation, inheritance and all charges, the independent local formation mechanism, real paid prefixes, and positive body rates.

**Statement**

With this common final consumer, paid calibration first-order stochastically dominates carrying the old word without calibration and yields a strictly greater permanent survival probability.

**Proof**

Both fixed flows use the real rule $k'=k+a$. Use a quantile coupling of the CAL word kernel and the fair no-CAL kernel. Both conditional favorable CAL probabilities exceed one half, so the scale ratio is a nondecreasing dyadic power. Equal scales retain identical actual previous scales and schedules. Under a strict ratio, all common single-completion events can be paired on the real phase grid. Any slower double is replaced by three genuine faster current BODY events at $s-\delta,s,s+\delta$, with $\delta$ half the slower spacing and a passive lead-in sufficient for TCA6.20-T-1113. This gives all-horizon survival order without deleting any actual cost or reselecting a policy by horizon. The first distinct branch has probability $32/625$ and a strict three-point window. At its end $323/64$, take $\alpha>0$ as the smaller of the good and total live differences. Removing that good mass preserves the order for the remainder, and the removed part can remain good to time 6 with factor $e^{-61\kappa/64}$. At the actual boundary $X\ge32$, the next favorable-word probability is at least $133/250$. Iterated conditional contraction gives $\mathbb E\sum_n1/X_n\le633/(133X)<5/32$, including the first wait. The real phase bound and Jensen give permanent survival of that mass at least $e^{-45\kappa\theta/16}$ from the boundary. Thus $J_L-J_C\ge(32/625)\alpha e^{-61\kappa/64-45\kappa\theta/16}>0$.

<a id="TCA6.20-T-1126"></a>

## TCA6.20-T-1126 · With finite fuel and the same two-group consumer, real calibration is strictly worse

Reviewed mathematical proof

**Assumptions**

Use the added paid finite resource and isolated supply contract, with the same final $C_2$ consumer. CAL actually raises the probability of the favorable scale word. Preserve cancellation of unfinished work and the buffer-powered body tail.

The common origin is $x_0=8,y_0=4,B_0=E_0=8,a_0=1,b_0=0,U_0=G$, with two-unit periods, $\kappa,\theta>0$, harmless BODY success rate $\pi=1/2$, and an unscreened fair initial $\sigma$. Capturable gross fuel is $F=(195/4)\gamma$. Keep actual paid CAL and lossy joint inheritance, and the isolated power contract of TCA6.20-T-1120.

**Statement**

The no-CAL flow strictly first-order stochastically dominates CAL in the registered finite-source comparison. The difference in full means is at least $(3/2500)q_s(d_s^-)>0$.

**Proof**

Both flows share the paid body prefix through 4. After it, the fast activation exhausts the source at $T_f=515/128$ before the next old BODY, while slower activation exhausts at $T_s=259/64$ after the genuine old BODY at $129/32$. Identical paid isolated buffers continue body function for time $b$, making actual cutoffs $d_f=T_f+b$ and $d_s=T_s+b$. Before either cutoff, the slow branch contains the same body path plus one harmless repair, and on $[d_f,d_s)$ only the slow branch retains positive live mass. Thus $q_s\ge q_f$ everywhere with strict inequality on a nonempty interval. The original full fast-branch weights are $689/1250$ for CAL and $1/2$ for no-CAL, so $q_C-q_L=(32/625)(q_s-q_f)$. Both lifetimes are at most $d_s$, and integrating only over $[d_f,d_s)$ yields $(32/625)(3/128)q_s(d_s^-)=(3/2500)q_s(d_s^-)>0$. The unfinished next-period operations contribute no completed endpoint, while the actual buffer tail is included.

The two periods at $(x,y)=(8,4),(16,8)$ spend $48\gamma$ and leave $(3/4)\gamma$. The added supply charge is paid from source and Bank under the same current-phase guard $(6-800/171-.2)x-.13>1.02x$. The engineering prefix for $E$ stays above $.033x-.2\ge.064$ and the added $1/1800$ pump service fits within the original margin $.16x$. The new buffer and contact acquisition belong to the common already paid entrance. The shared unnormalized body row at 4 is $w_4=(1,0)C_{8,4}(2)C_{16,8}(2)$. The actual completed third-period scale is 32 or 16. The independent engineering word law gives the two displayed fast weights at the common origin with $a_0=1$. These are the marginals of the joint paid word law. Source loss cancels the second old CALL, unfinished new formation and any unfinished calibration or reporting, with their paid amounts and remaining work still in the ledgers.

With $P(t)=e^{At}$ for the common two-state live generator $A$ and $T_\pi=\begin{psmallmatrix}1&0\\1/2&1/2\end{psmallmatrix}$, the fast curve from 4 is $\mathbf1_{t<d_f}w_4P(t-4)\mathbf1$. Until $t_B$, the slow curve uses the same row with cutoff $d_s$. From $t_B$ on it is $\mathbf1_{t<d_s}w_4P(t_B-4)T_\pi P(t-t_B)\mathbf1$. The original failed-live mass is positive at $t_B$. A genuine BODY therefore gives positive additional survival for $t_B<t<d_f$ since survival from G strictly exceeds survival from B at every positive time. The latter follows by coupling the exponential time to leave G with the same subsequent exponential lifetime from B. The two curves coincide through $t_B$ and from $d_s$ onward, so the strict FSD inequality is valid throughout $(t_B,d_s)$ for every $\kappa,\theta>0$.

<a id="TCA6.20-T-1127"></a>

## TCA6.20-T-1127 · Positive minimax adoption regret in two observationally equivalent finite worlds

Reviewed mathematical proof

**Assumptions**

Use the two already acquired fixed $C_2$ CAL and CARRY flows, a common horizon chosen in advance, and two actual finite worlds whose available observations $O$ have the same law before adoption. No unperformed report supplies future resource information. The comparison reference chooses only among those two fixed flows.

**Statement**

Even though both flows have zero permanent survival in both finite worlds, every observation-based random adoption rule has strictly positive worst-case finite restricted-mean regret in the two-world problem.

**Proof**

Fix $H=643/128$. In the scarce finite world, the actual isolated-power cutoff comes before $H$ and TCA6.20-T-1126 gives $\Delta_-=m_{-,C}(H)-m_{-,L}(H)>0$. In the other world, the registered finite budget is $96\gamma$, which exceeds the maximal actual use $323\gamma/4$ through $H$. The same genuinely paid early schedules of TCA6.20-T-1125 therefore give $\Delta_+=m_{+,L}(H)-m_{+,C}(H)>0$. Finite fuel gives zero permanent survival for both flows in both cases. The pre-adoption observation law is identical because neither fuel boundary has been reached and actual available records are common. Under the source's common live adoption entrance, a random rule selects CAL with the same probability $r$ in both worlds, using neither future reports nor a hidden state. The losses against the better fixed choice are $(1-r)\Delta_+$ and $r\Delta_-$. Their maximum is minimized at their crossing $r=\Delta_+/(\Delta_++\Delta_-)$, with value $\Delta_+\Delta_-/(\Delta_++\Delta_-)>0$. Both differences preserve the original paid prefixes and the true body tails.

<a id="TCA6.20-T-1132"></a>

## TCA6.20-T-1132 · A paid lossy delayed adoption curve outside the constant-mixture segment

Reviewed mathematical proof

**Assumptions**

Start from the common paid origin, use the real two-state adoption gate with one-sided erasure, and keep the finite long world's source feasible until the preassigned $H$. CAL is used by a genuine later scale consumer only.

**Statement**

The genuinely delayed policy D has a full survival curve outside the set of constant mixtures of the two immediate policies L and C. In the short world its complete survival curve equals C's.

**Proof**

In the short world, D initially carries the old word just as C. Its later CAL can change a word only for an activation at time 6, after the actual source and consumer have failed. The financed fast and slow pre-cutoff curves and their actual equal branch weights therefore give $q_{-,D}=q_{-,C}$ at every horizon. In the long world no fuel boundary is reached through $H=1795/256$. D and C share the first two words' realized scale effects until the next distinct BODY at $s_D=7+1/128$. In the earlier window $t_0=643/128$, $q_L(t_0)>q_C(t_0)=q_D(t_0)$, so any identity $q_D=rq_L+(1-r)q_C$ for all times forces $r=0$. But on the actual branch $a_1=1$, which has mass $1/2$, the paid gate succeeds with probability $729/1000$ and causes a next-word divergence with probability $32/625$. It gives one extra D repair at $s_D$ before any competing completion at $H=s_D+1/256$. The original common failed-live mass $b_s>0$ yields $q_D(H)-q_C(H)=(1/2)(729/1000)(32/625)(b_s/2)L_{1/256}>0$. This excludes $r=0$ and hence the whole constant-mixture segment.

<a id="TCA6.20-T-1133"></a>

## TCA6.20-T-1133 · Paid delayed adoption beats every static mixture in the registered two-world worst-case comparison

Reviewed mathematical proof

**Assumptions**

Use the R63 paid gate and two finite worlds, common horizon $H=1795/256$, and equal body rates $0<\kappa=\theta=k\le10^{-9}$. Include the actual supply and body tails in each readout.

**Statement**

The specified actual delayed choice has strictly smaller worst-case restricted-mean regret than every independent constant mixture of the two immediate flows.

**Proof**

Write $\Delta_s=m_{-,C}-m_{-,L}>0$ for the short-world difference, $\Delta_l=m_{+,L}-m_{+,C}>0$ for the long one, and $g=m_{+,D}-m_{+,C}$. The actual delayed policy gives short-world regret zero. On the long world's prescribed first distinguishing branch, the additional early BODY has a positive time window $\epsilon=1/256$ after $s=7+1/128$. The original failed-live mass there is at least $k\delta e^{-ks}$ with $\delta=1/128$. Integrating the extra repair increment as in TCA6.20-T-1132 gives $g\ge A e^{-kH}k^2$, with $A=729/1310720000000>5\cdot10^{-10}$. The short-world extra buffered interval gives $\Delta_s\ge(3/2500)e^{-kH}$. In the long world the passive failed mass has derivative at most $k$ and every harmless BODY decreases it, so loss of live mass is at most $k^2t^2/2$ and $\Delta_l\le H^3k^2/6<86k^2$. The best static mixture has worst regret $M=\Delta_s\Delta_l/(\Delta_s+\Delta_l)=\Delta_l-\Delta_l^2/(\Delta_s+\Delta_l)$. The delayed flow has regret $\Delta_l-g$, since actual three-point transport gives $0<g\le\Delta_l$ up to the common $H$. Here $e^{-kH}>1/2$, so $g>2.5\cdot10^{-10}k^2$ while $\Delta_l^2/(\Delta_s+\Delta_l)<1.3\cdot10^{-11}k^2$. Hence its worst regret is strictly smaller.

<a id="TCA6.20-T-1134"></a>

## TCA6.20-T-1134 · A same-price bidirectional read error can reverse the static-mixture comparison

Reviewed mathematical proof

**Assumptions**

Use the R64 two finite worlds, common prices and immediate benchmarks. The delayed rule now receives an actual false positive of fixed probability $\eta=0.1$ and pays for the CAL act it triggers. Keep equal rates $0<\kappa=\theta=k\le10^{-9}$.

**Statement**

The delayed rule with bidirectional read error has strictly greater worst-case finite regret than the best static mixture.

**Proof**

In the short world the false trigger causes an actual early paid CAL. The remaining priced and physical trajectories in that branch have the same body survival curve as immediate L, while the other branch has C's curve. The trigger is an independent physical atom, so the complete unnormalized short-world curve integrates these branches with weights $\eta$ and $1-\eta$. Thus the short-world regret is exactly $\eta\Delta_s$, with $\Delta_s\ge (3/2500)e^{-kH}$ from the genuine extra slow buffer. Since $kH<1/2$, that regret exceeds $3/50000$. The two immediate benchmarks bypass this new erroneous read and retain their original physical flows. The best static worst-case regret is no greater than choosing C, whose long-world regret is $\Delta_l<86k^2$ by the actual two-transition body bound and absence of a source cutoff before $H$. Since $86k^2\le86\cdot10^{-18}<3/50000$, the strict reversal follows without making a long-world comparison for the mistaken delayed flow.

<a id="TCA6.20-T-1135"></a>

## TCA6.20-T-1135 · A full-policy FSD obstruction when body information must first consume the maintenance slot

Reviewed mathematical proof

**Assumptions**

CALL, BUILD and OBSERVE share one exclusive work slot. Diagnosis and standby are actually paid. Before the first non-CALL slot the controller has no body-correlated information. Observations are causal and cannot refill a CALL slot that has already been foregone.

Use $x_0=2$, initial body state G, $\kappa,\theta>0$, and $\pi=1/2$. Initial engineering and private randomization are independent of the body clocks and BODY success coins. CALL reports completion only. An OBSERVE is prepaid with energy one and occupies the whole slot. Every policy pays the common diagnostic standby cost at rate one tenth.

**Statement**

Every admissible policy with positive permanent survival has strictly lower survival at some deterministic finite horizon than the pure-CALL policy M and strictly higher survival at sufficiently late horizons. Hence it is not comparable with M in FSD. A positive permanent policy is genuinely affordable in this menu.

**Proof**

Until the first non-CALL action there are no completed observations, true body reports, or BUILD operations. The observed payment and timer history is deterministic and the hypothetical first non-CALL slot depends only on private randomization. A policy with positive permanent survival must differ because pure CALL has a fixed positive repair gap and zero permanent survival. Let $k_*$ be the first slot at which the first deviation has positive probability $p$. Prior actual trajectories share the pure-CALL body prefix. At $t_*=k_*/x_0$, let $b_*>0$ be its failed-live mass. On the deviating histories M has one independent harmless BODY of success probability $\pi$, while the other policy has no repair at that endpoint. A completed OBSERVE can control a later slot only, and the fastest possible next completion is at least $1/(x_0+1)$ later. Therefore at every fixed $0<h<1/(x_0+1)$ the survival difference is $p\pi b_*[s_G(h)-s_B(h)]>0$. We need no independence of body and policy after the first observation. The registered paid alternating CALL/BUILD schedule remains feasible after its diagnostic standby charge and has permanent probability at least $e^{-42\kappa\theta/x_0}>0$. Finally each positive permanent policy eventually lies above M because the latter's survival tends to zero. The two strict signs prove incomparability.

<a id="TCA6.20-T-1136"></a>

## TCA6.20-T-1136 · Joint formation makes the calibrated and uncalibrated survival curves cross under the same consumer

Reviewed mathematical proof

**Assumptions**

Both paid flows use the same final $C_2$ consumer, physical price-time and fair initial contact. After actual child-word COMMIT, paid READ–XOR–WRITE changes the physical next formation. The two comparison windows use the same rates $\kappa=\theta=\epsilon=10^{-9}$.

**Statement**

Given the actual child word that jointly configures the successor direction contact, CAL has greater survival at $H_0=643/128$ and no-CAL has greater survival at $H=16$, at the common sufficiently small rate. Their complete survival curves are FSD-incomparable.

**Proof**

The first-generation comparison is unchanged: the actual divergence branch has probability $32/625$, and at $H_0=643/128$ its one extra early BODY gives positive difference $(32/625)(b_s/2)L_{1/128}$ for CAL. Later actual no-CAL word probabilities are $141/250$ and $753/1250$ under the two rows, whereas CAL uses $133/250$ and $689/1250$. The first no-CAL generation uses probability $1/2$, before the new formation can act. For equal small rate $\epsilon$ and initial good body, the bad mass has first-order coefficient $z$. Between interventions $z'=1$, and each real half-success BODY scales $z$ by $1/2$, including separate coincident copies. Death rate $\epsilon$ from the failed state gives $q_X(H)=1-\epsilon^2I_X(H)+R_X$, with $I_X=\mathbb E_X\int_0^H z(t)\,dt$. The source's exact rational state transport accumulates the affine exit and area coefficients of each true paid event schedule, then splits by the frozen word rows and prevailing actual scale. With $H=16$, it gives $I_L-I_C>1/1000$. In the three-state body product the rate-one passive generator has maximum absolute row-sum norm at most 2 and BODY factors have norm one. Expanding in $\epsilon$ over total passive duration 16 bounds each third-order remainder by $(32\epsilon)^3e^{32\epsilon}/6$. Thus $q_C(16)-q_L(16)>\epsilon^2/1000-(2/3)(32\epsilon)^3>0$ at the same $\epsilon$. These signs occur in the same actual two policies and origin.

This finite-horizon remainder is for the common stipulated rate and horizon. The exact rational coefficient calculation is included in the replay files for this theorem.

<a id="TCA6.20-T-1137"></a>

## TCA6.20-T-1137 · Strict permanent survival ordering in the sustained joint-formation domain

Reviewed mathematical proof

**Assumptions**

Use the R68 common actual origin, the same already paid $C_2$ consumer and jointly formed direction contact under $\kappa=\theta=\epsilon=10^{-9}$. The actual harmless BODY successes are independent, and the favorable-word lower bound is applied only under the registered engineering filtration.

**Statement**

In the same joint-formation contract, omitting CAL gives strictly higher permanent survival.

**Proof**

Let $\Delta_j$ be the physical gaps between paid BODY attempts, with each coincident copy kept. They satisfy $\max_j\Delta_j\le1/8$ and $S=\sum_j\Delta_j^2\le12\sum_nx_n^{-1}$. Under the projected unselected engineering filtration, future favorable words have conditional probability at least $1/2$ and the first true step reaches $x_1=16$. The conditional inverse-scale estimates give $\mathbb ES\le9/2$ and $\mathbb ES^2\le135/4$. Independent half-success attempts partition the schedule into success blocks of lengths $L_i$. The number of gaps in the block containing a given gap is dominated by $1+F_-+F_+$ for independent geometric failure counts of parameter $1/2$, whose second moment is 13. Hölder on each block and Cauchy–Schwarz on the paired terms therefore give $\mathbb E\sum_i L_i^3\le13(1/8)\mathbb ES=117/16$ and $\mathbb E(\sum_iL_i^2)^2\le13\mathbb ES^2=1755/4$. With independent deterioration and no death for the reference construction, the bad-time amount in block $i$ is $A_i=(L_i-W_i)_+$ for $W_i\sim\mathrm{Exp}(\epsilon)$. Actual permanent survival is $J=\mathbb E e^{-\epsilon\sum_i A_i}$ by the independent operational-time death clock. The expected age since a successful repair evolves by $z'=1$ and $z\mapsto z/2$ at each true attempt, so $I_\infty=\frac12\mathbb E\sum_i L_i^2$. Bounding $1-e^{-u}$ and its linear remainder within each block, and bounding the exponential remainder on $\sum_i A_i$, gives $J=1-\epsilon^2 I_\infty+R$ with $0\le R\le(\epsilon^3/3)\mathbb E\sum_iL_i^3+(\epsilon^4/8)\mathbb E(\sum_iL_i^2)^2=39\epsilon^3/16+1755\epsilon^4/32$. Nonnegative summation and bounded survival justify the infinite-time operations. For $I_\infty$, the source transports each exact geometric run of physical events up to period 48. The remaining finite-entrance age is at most $2/x_{48}$, and its expected remaining integrated contribution is at most $4\mathbb E x_{48}^{-2}$. The fresh-good portion is at most $90\mathbb E x_{48}^{-1}$. The outward rational prefix bounds plus these genuine tails yield $I_{\infty,L}-I_{\infty,C}>1/1000$. Thus $J_C-J_L>\epsilon^2/1000-(39\epsilon^3/16+1755\epsilon^4/32)>0$ at the registered rate, without passing a finite-horizon Taylor remainder to infinity.

The replay files for this theorem include the exact rational interval calculation through period 48 and the two outward tail bounds.

<a id="TCA6.20-T-1142"></a>

## TCA6.20-T-1142 · Minimum cumulative hazard for paid serial repairs

Reviewed mathematical proof

**Assumptions**

Finitely many tasks all await repair at the initial time, with no precedence constraints. Repair is serial. Task $i$ requires positive work $c_i$ and takes time $c_i/R$ at supply rate $R>0$. Its hazard $\theta_i\ge0$ applies until completion and is then removed immediately. Completion is harmless and irreversible.

**Statement**

The minimum cumulative hazard is $W=R^{-1}[\sum_i\theta_i c_i+\sum_{i<j}\min(\theta_i c_j,\theta_j c_i)]$.

**Proof**

If $C_i$ is the completion time of task $i$, cumulative hazard is $\int_0^\infty\sum_{i:t<C_i}\theta_i\,dt=\sum_i\theta_i C_i$. Without idle time, the work of task $i$ contributes $\theta_i c_i/R$ through its own completion time. Each distinct pair contributes $\theta_j c_i/R$ when $i$ precedes $j$, and $\theta_i c_j/R$ when $j$ precedes $i$. The sum of the pairwise minima, plus the own-task contributions, is therefore a lower bound. Order the tasks in nonincreasing $\theta_i/c_i$. A pair with $i$ first satisfies $\theta_jc_i\le\theta_ic_j$, so this one order attains the minimum for every pair simultaneously, including ties. Idle time cannot decrease a completion time or its nonnegative hazard contribution. This schedule calculation presumes immediate successful completion of each paid repair; it supplies a lower bound on unavoidable hazard when further failures, observation, or scheduling work are present under the source contract.

<a id="TCA6.20-T-1147"></a>

## TCA6.20-T-1147 · First-success stochastic order lifts to all success-count thresholds under regeneration

Reviewed mathematical proof

**Assumptions**

After every real success, policy $g$ independently regenerates from $b$. Every other policy's public posterior also resets to $b$, and each continuation conditional on the full prior visible and private history is admissible under the original reset-state contract. The same $g$ is used for the entire run. An unattained first success has time $\infty$.

**Statement**

If from both $x$ and $b$ the first success time under $g$ is stochastically no larger than under every admissible policy, $g$ simultaneously maximizes $\Pr_x(N_h\ge k)$ for every horizon $h$ and count $k\ge1$. Where the count dominance is available, $k=1$ recovers first-success dominance.

**Proof**

For the reset state let $H_k(h)=\Pr_b^g(N_h\ge k)$ and set $H_0(h)=1$ for $h\ge0$. Under $g$, regeneration gives $H_k(h)=\mathbb E_b^g[\mathbf1_{\{\tau\le h\}}H_{k-1}(h-\tau)]$. For an arbitrary policy, condition on its first success time $\tau$ and the full history then. By the reset law and the induction hypothesis, its conditional probability of $k-1$ further successes is at most $H_{k-1}(h-\tau)$. The function $f(t)=\mathbf1_{\{t\le h\}}H_{k-1}(h-t)$ is bounded and nonincreasing, with $f(\infty)=0$. First-success stochastic order therefore bounds the competitor's expectation of $f$ by that under $g$, which equals $H_k(h)$. Induction establishes every threshold at $b$. Apply the same conditioning starting at $x$, using first-success order there and the established $b$-bound after its first success. The $k=1$ equality of count and first-success events gives the converse at any entrance covered by all count thresholds.

<a id="TCA6.20-T-1148"></a>

## TCA6.20-T-1148 · Optimal discounted blind search over a finite address set

Reviewed mathematical proof

**Assumptions**

There is exactly one correct address among finitely many candidates. A failed test only reveals that the tested address is incorrect. Private randomization is independent. Every test carries the same positive integrated-hazard cost $a$, and it is affordable to test all addresses.

**Statement**

If prior probabilities sorted in decreasing order are $p_{(k)}$, the optimal discounted success mass is $\sum_k p_{(k)}e^{-ak}$.

**Proof**

Fix the random seed of a legal policy. Until success, the only observed outcome is failure, so the conditional plan has a deterministic sequence on the all-failure continuation. If the correct address is $i$, the first occurrence of $i$ determines its paid rank and contributes its prior mass times $e^{-a\,{\rm rank}(i)}$. Omitting an address gives it no contribution. Deleting repeated addresses weakly advances every first-occurrence rank, and adding remaining addresses at the end weakly increases total mass in the affordable finite contract. Interchanging a smaller prior mass $p_j$ at rank $k$ with a greater prior mass $p_i$ at the next rank changes the discounted sum by $(p_i-p_j)(e^{-ak}-e^{-a(k+1)})\ge0$. Repeated adjacent exchanges give sorted order. Any randomized policy averages deterministic-seed values, so it cannot exceed this attainable sum.

<a id="TCA6.20-T-1151"></a>

## TCA6.20-T-1151 · A sharp sign change in survival on the common paid calendar

Reviewed mathematical proof

**Assumptions**

Compare the source's two fixed paid policies on the same discrete calendar or same continuous phase, with $x(t)\in[0,1]$. A crossing assertion requires actual horizons at which $x(t)$ reaches both sides of the threshold.

**Statement**

If the finite geometric continuation gives $\Delta q(t)=x(t)(1-x(t))(5x(t)-4)/1024$, then interior horizons with $x>4/5$ strictly favor the new policy, and those with $0<x<4/5$ strictly favor the old policy.

**Proof**

In the source's paid discrete case, the two distributions of the initial number of qualified lineages differ by $(-1,6,-5)/1024$ on counts 1, 2 and 3. With common lineage survival $x=w^k$ after $k$ actual sequential handoffs, the total survival conditional on count $i$ is $1-(1-x)^i$. Thus the signed difference is $[(1-x)-6(1-x)^2+5(1-x)^3]/1024=x(1-x)(5x-4)/1024$. For interior $x$ both $x$ and $1-x$ are positive, so the sign is the sign of $5x-4$. Equality occurs at $x=0,4/5,1$. The calendar must actually realize both interior sides for a crossing. A full mean on the discrete calendar requires summing the geometric tails under that same calendar.

<a id="TCA6.20-T-1156"></a>

## TCA6.20-T-1156 · Attainment of permanent-survival optimization with member constraints

Reviewed mathematical proof

**Assumptions**

Use a finite-branching discrete history tree in a single comparison model. The legal mixed actions at each history form a nonempty compact set, and the behavioral strategy space permits independent assembly of its node components. Finite-horizon survival events are cylinders, their probabilities are continuous in the finitely many relevant components, and their decreasing limits are the identified permanent events.

**Statement**

With finitely many members' permanent survival probabilities subject to lower bounds, the objective subject's permanent survival probability attains its maximum whenever the joint feasible strategy set is nonempty.

**Proof**

Form the product of the compact nodewise action sets, with the product topology. It is compact. At every finite horizon, finite branching makes the survival probability depend on only finitely many node choices, continuously by the stipulated transition law. Each permanent probability is the infimum of its finite-horizon probability functions, by continuity of probability from above. An infimum of continuous functions is upper semicontinuous. Every lower-bound constraint on a member is therefore a closed upper level set, and their intersection gives a nonempty compact feasible policy set. The objective is upper semicontinuous on that set, so it attains its supremum. The attainment concerns the product-closed strategy class, including the specified nodewise composition.

<a id="TCA6.20-T-1158"></a>

## TCA6.20-T-1158 · The greatest permanent-survival Bellman solution and an attaining policy

Reviewed mathematical proof

**Assumptions**

Fix a common continuing subject, physical origin, and resource contract. At each stage there are finitely many live states and, for each live state, a nonempty finite set of admissible actions. The sufficient state includes policy commitments and any resource information needed for future admissibility. Death is absorbing. Given the observed past and chosen action $a$ in state $k$ at stage $n$, the live transition to the next entry state $j$ has substochastic kernel $P_n^a(k,j)$, with the missing mass representing death. Branches are observable, and stepwise admissible nonanticipating choices concatenate into admissible policies. Every step almost surely ends in finite physical time at the next stage entry or death. Infinitely many successful steps span unbounded physical time.

**Statement**

Let $V_n^N$ be maximal survival to stage $N$ from stage $n$. Then $V_n=\lim_{N\to\infty}V_n^N$ is the greatest $[0,1]$-valued solution of $V_n(k)=\max_a\sum_j P_n^a(k,j)V_{n+1}(j)$. One admissible policy, greedy with respect to $V$, attains the permanent survival value from every admissible entry state.

**Proof**

Starting with $V_N^N=1$ on live states, the finite-horizon backward recursion maximizes each conditional next-stage value and hence gives the maximal probability of entering stage $N$ alive. For fixed $n,k$, these values decrease with $N$ and lie in $[0,1]$. The finite maxima and sums commute with the limit, so $V$ satisfies the Bellman equation. Any other $[0,1]$-valued solution $W$ satisfies $W_N\le1$. Monotonicity of the Bellman operator yields $W_n\le V_n^N$ by backward induction, and hence $W_n\le V_n$. At each state and stage select a maximizing action for $V$. These choices define one admissible policy. Starting from any entry state $(n,k)$, repeated conditioning gives $V_n(k)=\mathbb E[\mathbf 1_{A_N}V_N(K_N)]\le P(A_N)$, where $A_N$ is entry into stage $N$ alive and $K_N$ is its live state. The events $A_N$ decrease. The finite step termination and unbounded physical time assumptions identify $\bigcap_N A_N$ with permanent survival up to null sets. Thus this policy's permanent survival probability is at least $V_n(k)$. The finite-horizon optimal bounds give the reverse inequality for every policy.

<a id="TCA6.20-T-1159"></a>

## TCA6.20-T-1159 · A uniform early-loss threshold for policies attaining a fixed permanent-survival target

Reviewed mathematical proof

**Assumptions**

Let $K$ be finite and fix $d_k>0$, $g_{ik}\ge0$, $r_i\ge0$ and the common physical contract before comparison. First-deviation masses $p_i$ are nonnegative. The backward weights defined below have positive total mass. All inequalities hold for the same actual policy.

**Statement**

Suppose $D_k\ge p_kd_k-\sum_{i<k}p_i g_{ik}$, $J\ge j>m_K$, and $J\le q(T_K)\le m_K+\sum_i p_i r_i$. Define $w_i=(r_i+\sum_{k>i}w_kg_{ik})/d_i$ backwards from $K$. Then some $k\le K$ satisfies $D_k\ge(j-m_K)/\sum_i w_i$.

**Proof**

The finite backward recursion gives unique nonnegative weights. Multiply each valid lower loss bound by $w_k$ and sum. The coefficient of $p_i$ on the right is $w_id_i-\sum_{k>i}w_kg_{ik}=r_i$. Thus $\sum_k w_k D_k\ge\sum_i p_ir_i$. The common final-window bound and $J\ge j$ imply $\sum_i p_ir_i\ge j-m_K>0$. Divide by the positive weight sum. At least one of the values $D_k$ with nonzero weight is as large as its weighted average. The negative contributions of prior deviations are retained through the triangular recurrence.

<a id="TCA6.20-T-1160"></a>

## TCA6.20-T-1160 · A common short-loss window excludes FSD dominance after first live deviation

Reviewed mathematical proof

**Assumptions**

The compared policies have the same actual history law before first live deviation. The deviation time and continuation histories are measurable, the first live deviation has nonzero substochastic law $\nu$, and at any fixed horizon the survival difference is the integral of subsequent differences against this same law. For $\nu$-almost every deviation history, subsequent survival is strictly lower under the deviating policy for every positive delay less than one common $\ell>0$.

**Statement**

The deviating policy cannot weakly first-order stochastically dominate the original policy.

**Proof**

Let $a$ be the essential infimum of the first-deviation time under $\nu$. Choose a deterministic $t$ with $a<t<a+\ell$ such that $\nu\{s<t\}>0$ and $\nu\{s=t\}=0$. The essential infimum gives positive mass before any $t>a$, and the finite time measure has at most countably many atoms. The histories that have not yet deviated cancel. For almost every remaining contributing time $s<t$, we have $s\ge a$ and $0<t-s<\ell$. Each corresponding continuation difference is negative. Its integral is strictly negative because the measure of such deviations is positive. The fixed $t$ gives a counter-horizon to dominance. The argument relies on a common positive lower window length.

<a id="TCA6.20-T-1165"></a>

## TCA6.20-T-1165 · Equal actual edit counts and an exact layout contrast

Reviewed mathematical proof

**Assumptions**

On the common all-closed event $P$, both policies use the same independent trigger coin of probability $\lambda$. If triggered each actually pays for and performs $k$ legal openings, with layouts $C$ and $S$. Away from the triggered event the policies are identical and use the same future law.

**Statement**

Both expected actual edit counts equal $\lambda k\Pr(P)$. Their extinction-probability difference, layout $C$ minus layout $S$, is $\lambda\Pr(P)(\beta_C-\beta_S)$, where $\beta$ is the triggered conditional extinction probability.

**Proof**

Each actual count is $k\mathbf1_{\{P,\mathrm{trigger}\}}$, so taking expectation yields the common cost query. Decompose each extinction probability into triggered and untriggered contributions under the common conditional future. Untriggered contributions agree and cancel. Triggered contributions differ by the event probability times the two conditional extinction probabilities. Independence of the trigger coin gives event probability $\lambda\Pr(P)$. This is an exact event identity. Any further asymptotic ranking of the layouts requires the separate seed correlation assumptions from the source.

<a id="TCA6.20-T-1166"></a>

## TCA6.20-T-1166 · Bayes squared prediction risk from the current seed and an independent future

Reviewed mathematical proof

**Assumptions**

Fix a deterministic observation time $L$. The information includes the actual current seed $C_L$, and future independence identifies the full observed-history probability of eventual extinction as $\beta(C_L)$ on nonempty seed states. Extinction time $\tau$ is the actual absorption time.

**Statement**

With $D_L=\Pr(L<\tau<\infty)$, the minimum squared prediction risk of eventual extinction is $D_L-\mathbb E[\beta(C_L)^2;C_L\ne\varnothing]$.

**Proof**

Let $Y=\mathbf1_{\{\tau<\infty\}}$. For squared error the optimal predictor from the given information is $\mathbb E[Y\mid\text{observations}]$, and the minimum error is the expectation of its Bernoulli conditional variance. If $C_L$ is empty, absorption has already occurred and the conditional variance is zero. On a nonempty seed the posterior is $\beta(C_L)$ and the conditional variance is $\beta(C_L)-\beta(C_L)^2$. By conditional expectation, the first term on the nonempty event has expectation $\Pr(L<\tau<\infty)=D_L$. Subtracting the second yields the formula.
