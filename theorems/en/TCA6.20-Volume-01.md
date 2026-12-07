# 01 · Objects, identity and inheritance

TechCore Algebra Theorem Library · TCA6 v6.20

- [TCA6.20-T-0021](#TCA6.20-T-0021)
- [TCA6.20-T-0023](#TCA6.20-T-0023)
- [TCA6.20-T-0051](#TCA6.20-T-0051)
- [TCA6.20-T-0054](#TCA6.20-T-0054)
- [TCA6.20-T-0067](#TCA6.20-T-0067)
- [TCA6.20-T-0094](#TCA6.20-T-0094)
- [TCA6.20-T-0096](#TCA6.20-T-0096)
- [TCA6.20-T-0097](#TCA6.20-T-0097)
- [TCA6.20-T-0100](#TCA6.20-T-0100)
- [TCA6.20-T-0105](#TCA6.20-T-0105)
- [TCA6.20-T-0109](#TCA6.20-T-0109)
- [TCA6.20-T-0112](#TCA6.20-T-0112)
- [TCA6.20-T-0113](#TCA6.20-T-0113)
- [TCA6.20-T-0119](#TCA6.20-T-0119)
- [TCA6.20-T-0132](#TCA6.20-T-0132)
- [TCA6.20-T-0136](#TCA6.20-T-0136)
- [TCA6.20-T-0143](#TCA6.20-T-0143)
- [TCA6.20-T-0144](#TCA6.20-T-0144)
- [TCA6.20-T-0155](#TCA6.20-T-0155)
- [TCA6.20-T-0156](#TCA6.20-T-0156)
- [TCA6.20-T-0172](#TCA6.20-T-0172)
- [TCA6.20-T-0320](#TCA6.20-T-0320)
- [TCA6.20-T-0321](#TCA6.20-T-0321)
- [TCA6.20-T-0326](#TCA6.20-T-0326)
- [TCA6.20-T-0344](#TCA6.20-T-0344)
- [TCA6.20-T-0347](#TCA6.20-T-0347)
- [TCA6.20-T-0354](#TCA6.20-T-0354)
- [TCA6.20-T-0371](#TCA6.20-T-0371)
- [TCA6.20-T-0372](#TCA6.20-T-0372)
- [TCA6.20-T-0407](#TCA6.20-T-0407)
- [TCA6.20-T-0448](#TCA6.20-T-0448)
- [TCA6.20-T-0451](#TCA6.20-T-0451)
- [TCA6.20-T-0454](#TCA6.20-T-0454)
- [TCA6.20-T-0458](#TCA6.20-T-0458)
- [TCA6.20-T-0469](#TCA6.20-T-0469)
- [TCA6.20-T-0496](#TCA6.20-T-0496)
- [TCA6.20-T-0601](#TCA6.20-T-0601)
- [TCA6.20-T-0625](#TCA6.20-T-0625)
- [TCA6.20-T-0645](#TCA6.20-T-0645)
- [TCA6.20-T-0789](#TCA6.20-T-0789)
- [TCA6.20-T-0790](#TCA6.20-T-0790)
- [TCA6.20-T-0882](#TCA6.20-T-0882)
- [TCA6.20-T-0887](#TCA6.20-T-0887)
- [TCA6.20-T-0962](#TCA6.20-T-0962)
- [TCA6.20-T-1119](#TCA6.20-T-1119)

<a id="TCA6.20-T-0021"></a>

## TCA6.20-T-0021 · Factoring actual evaluation through equality of output and its image

Whole-theorem Lean verification

**Assumptions**

The actual domain only contains specification-term occurrences that meet the actual-occurrence and full qualification gates, with outputs classified under the frozen TechCore equivalence relation. If domain elements are bare terms, any two of their eligible certificates must yield the same output class, making $e$ single-valued. Alternatively, use term occurrences equipped with an eligible certificate and designated output port, so that the class is specified for each domain element.

**Statement**

Let $T^{\rm act}$ be the eligible domain of actual terms and let $\mathcal K^{\rm act}$ be the set of equivalence classes of actual TechCores. For a single-valued evaluation $e:T^{\rm act}\to\mathcal K^{\rm act}$, put $s\sim_e t$ exactly when $e(s)=e(t)$. Then
$$
T^{\rm act}\xrightarrow{q}T^{\rm act}/{\sim_e}
 \xrightarrow{\tilde e}\operatorname{im}e
 \xrightarrow{\iota}\mathcal K^{\rm act},
\qquad e=\iota\tilde e q,
$$
where $q$ is surjective, $\tilde e$ is bijective, and $\iota$ is the inclusion.

**Proof**

Equality is an equivalence relation, and its pullback along $e$ is therefore the equivalence $\sim_e$. The quotient map $q:t\mapsto[t]_{\sim_e}$ is surjective. Define $\tilde e([t]_{\sim_e})=e(t)$. For a different representative $s\sim_e t$, the values coincide by definition, so the map is well-defined. Given $k\in\operatorname{im}e$, there exists $t$ with $e(t)=k$, so $\tilde e([t])=k$, proving surjectivity. If $\tilde e([s])=\tilde e([t])$, then $e(s)=e(t)$, so $[s]=[t]$, proving injectivity. The inclusion $\iota$ leaves image elements unchanged. Thus for every $t$, $e(t)=\iota(\tilde e(q(t)))$.

<a id="TCA6.20-T-0023"></a>

## TCA6.20-T-0023 · Weak congruence and strong congruence for the kernel of a partial homomorphism

Whole-theorem Lean verification

**Assumptions**

Fix single-valued partial algebras $\mathcal A,\mathcal B$ over the same many-sorted signature. A family $f_c:A_c\to B_c$ preserves definedness and values forward. Define $a\mathrel{\ker f_c}b\iff f_c(a)=f_c(b)$. Domain reflection means that definedness of $\omega^\mathcal B(f\vec a)$ implies definedness of $\omega^\mathcal A(\vec a)$. A strong partial congruence combines weak output congruence and saturation of source domains.

**Statement**

For a forward partial homomorphism $f:\mathcal A\to\mathcal B$, the sortwise kernel $\ker f$ always satisfies weak output congruence. It is a strong partial congruence exactly when the source operation domains are saturated under $\ker f$. Domain reflection by $f$ suffices for that saturation.

**Proof**

The kernel is the pullback of equality along each $f_c$ and is therefore an equivalence relation. If $\vec a,\vec b$ are in the kernel coordinatewise, then $f\vec a=f\vec b$. When both original inputs are defined, forward preservation gives
$$
 f_d(\omega^\mathcal A(\vec a))=\omega^\mathcal B(f\vec a)
 =\omega^\mathcal B(f\vec b)=f_d(\omega^\mathcal A(\vec b)).
$$
Thus the output pair belongs to the kernel, proving weak congruence. It follows that the kernel is strong exactly when the remaining condition of source-domain saturation holds.

Suppose further that $f$ reflects definedness. For kernel-equivalent inputs $\vec a,\vec b$, if $\omega^\mathcal A(\vec a)$ is defined, forward preservation gives definedness at $f\vec a$. The target input at $f\vec b$ is identical, so it too is defined, and reflection gives definedness at $\vec b$. Interchanging the tuples proves the reverse implication and hence saturation. The additional source assumption that equal target tuples have the same definedness is automatic because they are a single input of the same partial function.

<a id="TCA6.20-T-0051"></a>

## TCA6.20-T-0051 · A stationary nondecreasing cumulative count is pathwise constant

Whole-theorem Lean verification

**Assumptions**

The cumulative count $N_t$ is nonnegative, nondecreasing in time, and right-continuous. For every $t\ge0$, its marginal law equals that of $N_0$.

**Statement**

With probability one $N_t=N_0$ holds simultaneously for all $t\ge0$. Stationarity of a full system containing the actual cumulative count excludes positive additions.

**Proof**

The function $g(n)=1-e^{-n}$ is bounded and strictly increasing on the count's nonnegative range. For any fixed $t$, $g(N_t)-g(N_0)\ge0$, and its expectation vanishes by equality in law. Thus the difference is zero almost surely and strict monotonicity gives $N_t=N_0$. Intersect the probability-one events at rational times and apply right-continuity. No finite mean of the count is required. For the boundary example, start a symmetric two-state configuration process from its uniform law and admit marks with positive probability into the history. Configuration remains stationary while the count can grow. A system may be stationary on an absorbing count layer after exhausting its eligible types.

<a id="TCA6.20-T-0054"></a>

## TCA6.20-T-0054 · Conservative extension by the carrier-constitutive TechCore predicate

Reviewed mathematical proof

**Assumptions**

Freeze the implementation card $\Pi=(W,\mathcal B,\tau,\mathcal E,\mathcal I,\mathcal V,\varepsilon)$, specifying the observation window, boundary, task, environment, admissible interventions, verification rules and error budget. Fix the common subject $U$ as a parameter of the old-language contract. Take an existing ordinary TechCore $\kappa$ and carrier $c$. Use the old language to express eligibility for a defined admissible ablation, grounding, realization, a boundary-maintenance receipt, the distance between outcome laws under ablation, and token continuation. The ablation must be feasible under $\Pi$, and its measurement scale and comparison laws must be specified in advance.

**Statement**

These old-language conditions define $\mathsf{CarrierConstitutive}_{\Pi,\varepsilon}(\kappa,c)$. The definitional extension is conservative over the original signature. The truth of this predicate is a role relative to the carrier and implementation card. One TechCore can be constitutive in one carrier and merely hosted in another. Hosting alone does not imply the constitutive role.

**Proof**

With the old parameter $U$ fixed, let $\Phi_U(\kappa,c,\Pi)$ be the conjunction of old-language ablation eligibility, $\mathsf{CoreGrounds}(\kappa,c,U)$, $\mathsf{Realize}(c,\kappa,U)$, $\mathsf{BoundaryMaintenanceReceipt}_{\Pi}(\kappa,c)$, $\mathsf{TokenContinuation}_{\Pi,\varepsilon}(c)$, and
$d(\mathcal L(Y\mid do(\kappa\text{ present}),\Pi),\mathcal L(Y\mid do(\kappa\text{ ablated}),\Pi))>\varepsilon$. Express the comparison using eligibility and the old-language outcome-law relations, requiring relational witnesses for both comparison laws. Interpreting the new predicate by the truth of $\Phi_U$ gives every old model its unique expansion. Replacing each atom of the new predicate by $\Phi_U$ eliminates the new predicate recursively in every expanded formula. Every old-language consequence of the expansion therefore already holds in the original theory. The definition leaves the R34 CarrierCoreAnchorRecord in its original role.

For a countermodel use the same TechCore algorithm $\kappa$ in two carriers. In $c_1$ it controls the boundary and has the required receipt and valid token continuation. Let the observed boundary readout be constantly one while the algorithm is present and constantly zero under admissible ablation. With total variation as distance and $0\le\varepsilon<1$, the distance is one. In $c_2$ the same algorithm is an offline tool. The readout stays constantly one under both interventions, so the distance is zero. Alternatively $c_2$ lacks the boundary-maintenance receipt for that algorithm. The TechCore identity thus permits two different roles. If a legitimate ablation, substitution, natural deactivation or compensation experiment cannot supply the evidence, the causal contribution remains open. The extension does not force a witness.

<a id="TCA6.20-T-0067"></a>

## TCA6.20-T-0067 · Actual-history prefixes are monotone with original version tags

Whole-theorem Lean verification

**Assumptions**

Fix an actual event stream and retain its event-time identity, congruence, and operation versions $\xi(e)$. For a qualifying generation of $\kappa$ in the event's original version $v$, use the tagged identity $(v,[\kappa]_{\equiv_v})$. Let $\mathbb K^{hist}_{\le t}$ be the set of these tagged identities with an actual generation witness at or before $t$, the disjoint union of the witnessed identities within each version. Repeat occurrences of the same class within a version count once. This comparison preserves earlier event records and their original tags.

**Statement**

Two cutoffs $t\le t'$ of one actual history satisfy $\mathbb K^{hist}_{\le t}\subseteq\mathbb K^{hist}_{\le t'}$. Inclusion is strict exactly when $(t,t']$ contains a qualifying historical item novel under deduplication by its original version.

**Proof**

Take $z=(v,[\kappa]_{\equiv_v})\in\mathbb K^{hist}_{\le t}$. It has an actual qualifying generation witness $e\le t$ with $\xi(e)=v$. The same $e$ satisfies $e\le t'$ and retains its tag, so $z\in\mathbb K^{hist}_{\le t'}$. If the later set has an element $z$ absent from the earlier set, its witness must lie in $(t,t']$, and the earlier prefix has no witness of the same tagged identity. Conversely, any such witness in the interval contributes a tagged identity to the later prefix that is absent from the earlier prefix, giving strict inclusion.

<a id="TCA6.20-T-0094"></a>

## TCA6.20-T-0094 · The permutation quotient preserves copy degree

Whole-theorem Lean verification

**Assumptions**

Fix a single input type $a$. At each degree $n$, allow only the $S_n$ permutations of slots for copies of that type. The full quotient is $\operatorname{Sym}(a)=\coprod_{n\ge0}a^n/S_n$.

**Statement**

The degree $\deg([z_1,\dots,z_n])=n$ is well-defined on each orbit. Permutation alone identifies no states of different degrees and does not decide whether actual outputs at different degrees have the same TechCore identity.

**Proof**

Each $g\in S_n$ permutes coordinates inside the same $a^n$, including the empty tuple for $n=0$. All representatives of an orbit therefore lie in this component. The coproduct components are disjoint, so the same orbit cannot contain both degree $n$ and degree $m$ when $n\ne m$. To identify such degrees as one parameter state requires a separate admissible functional or idempotent quotient, or type transport. Counting two actual outputs as different TechCores further requires actual evaluation and the relation $\equiv_\chi^K$.

<a id="TCA6.20-T-0096"></a>

## TCA6.20-T-0096 · Finite set support is the square-free layer of multiplicities

Whole-theorem Lean verification

**Assumptions**

Let $\mathsf{Mult}(E)=\mathbb N_0^{(E)}$ be the finite-support multiplicity monoid and let $\mathcal P_{\rm fin}(E)$ be the finite subsets. Define $\iota(S)=\sum_{a\in S}\delta_a$ and $\sigma(\mathbf n)=\{a:n_a>0\}$.

**Statement**

$\sigma\circ\iota=\operatorname{id}$, and $\iota\circ\sigma(\mathbf n)=\mathbf n$ if and only if each $n_a$ is zero or one. The support sets are the Booleanized image obtained by imposing $\delta_a+\delta_a=\delta_a$.

**Proof**

The positive coordinates of $\iota(S)$ are exactly $S$, so $\sigma\iota(S)=S$. The composition $\iota\sigma$ sets positive coefficients to one and leaves zero coefficients at zero, giving precisely the square-free fixed points. The support of a sum is the union of supports. Thus $\sigma$ is a surjective homomorphism to finite sets under union, with $\sigma(2\delta_a)=\sigma(\delta_a)$. Conversely, modulo the least monoid congruence generated by these identities, each positive multiple of $\delta_a$ can be reduced repeatedly to $\delta_a$. Every multiplicity vector then reduces to the representative $\iota(\sigma(\mathbf n))$. Each generating relation preserves support, so the congruence classes are exactly the vectors of equal support. Square-free representatives are generally not closed under the original addition, as $\delta_a+\delta_a=2\delta_a$ whenever $a\in E$.

<a id="TCA6.20-T-0097"></a>

## TCA6.20-T-0097 · Orbit invariance under admissible structural automorphisms

Whole-theorem Lean verification

**Assumptions**

Let $G=\operatorname{Aut}(\mathcal C)$ act on $\operatorname{Assign}(\mathcal C,\mathsf{Tok}^{\sharp})$. The partial composition specification satisfies the stated equivariance law. Each admissible automorphism preserves whether the composition is defined and preserves the TechCore identity class of every defined output.

**Statement**

The TechCore identity class of a partial composition depends only on the $G$-orbit of the token assignment. The partial output descends uniquely to the orbit quotient.

**Proof**

If $a$ and $a'$ lie in the same orbit, choose $g\in G$ with $a'=ga$. Equivariance first gives definedness at $a$ if and only if at $a'$, so the domain is a union of orbits. For a domain orbit, choose any representative and use its output TechCore class as the quotient value. Equivariance makes this independent of the representative. Since the quotient projection is surjective, all domain values are forced by the representatives, which proves uniqueness. Conversely, any partial output factoring through the orbit quotient must satisfy the two stated invariance conditions.

<a id="TCA6.20-T-0100"></a>

## TCA6.20-T-0100 · Bounds from witness orbits and TechCore identity fibers

Whole-theorem Lean verification

**Assumptions**

Fix $\chi,\mathbf B,R$. Let $\mathcal W_\chi(\mathbf B,R)$ be the admissible generation witnesses. The relation $\simeq_{\rm cfg}$ removes only admissible token relabelings and typed role-graph isomorphisms, retaining distinct realized generation paths. Suppose the output-class map $\pi_\chi$ is invariant under $\simeq_{\rm cfg}$. Put $\widetilde{\mathcal W}_\chi=\mathcal W_\chi/{\simeq_{\rm cfg}}$ and $W=|\widetilde{\mathcal W}_\chi|<\infty$. Under the descended map $\widetilde\pi_\chi$, each nonempty output TechCore identity fiber contains at most $L\in\mathbb N_{\ge1}$ witness orbits.

**Statement**

The number $Q_\chi^K(\mathbf B,R)$ of distinct output TechCore classes satisfies $\lceil W/L\rceil\le Q_\chi^K(\mathbf B,R)\le W$.

**Proof**

For a witness orbit $[w]$, set $\widetilde\pi_\chi([w])=\pi_\chi(w)$, which is well-defined by invariance. The orbit projection is surjective, so the images of $\pi_\chi$ and $\widetilde\pi_\chi$ coincide. Their nonempty output fibers correspond by their output TechCore classes. Let $Q$ count those fibers. They partition the witness orbits, and each size is between one and $L$. Summing gives $Q\le W\le LQ$, and integrality gives the ceiling bound. The empty domain gives $W=Q=0$. If each structural orbit has exactly one registered generation path, then $W$ reduces to the count of structural orbits. Without a bound $L$, any number of admissible witness orbits may all have one TechCore class, so $W$ alone yields no output-count bound growing with $W$.

<a id="TCA6.20-T-0105"></a>

## TCA6.20-T-0105 · Refining the resolution does not reduce the type count on a fixed output set

Whole-theorem Lean verification

**Assumptions**

On the same finite actual output set, freeze fine and coarse TechCore equivalence relations in advance, with fine equivalence included in coarse equivalence.

**Statement**

The fine-resolution TechCore type count satisfies Q_fine^K≥Q_coarse^K.

**Proof**

Send the fine class [w]_fine to [w]_coarse. Fine equivalence implies coarse equivalence, so the assignment is independent of the representative. Every coarse class has a representative w, and its fine class maps onto it, proving surjectivity. The finite cardinality inequality follows. The comparison fixes the actual output set. If a change in resolution also changes output eligibility or the output set, the count requires a new check.

<a id="TCA6.20-T-0109"></a>

## TCA6.20-T-0109 · Face-ring dimension measures maximum support size, while actual counting uses type multiplicities

Reviewed mathematical proof

**Assumptions**

Fix a finite hereditary eligibility complex Δ containing ∅ and its face ring k[Δ] over a field k. Under the same frozen evidence and TechCore equivalence, assign every distinct actual TechCore class to exactly one admissible support bin F∈Δ. Let μ(F) be the number assigned to F.

**Statement**

The largest admissible support size is the Krull dimension of k[Δ]. The actual type count is A_ont=Σ_{F∈Δ}μ(F). If μ(F)≤g for every F, then A_ont≤g f_face(1), where f_face(z)=Σ_{F∈Δ}z^{|F|}. Neither face-ring dimension nor face count alone determines A_ont.

**Proof**

For each facet F put P_F=(x_i:i∉F). A monomial lies outside P_F exactly when its support is contained in F, so I_Δ=∩_{F facet}P_F. Incomparability of facet complements makes the P_F the minimal coordinate primes. Their quotients are polynomial rings in |F| variables, and Krull dimension takes the largest of these dimensions. Unique assignment partitions the actual classes into the support bins, so their sizes sum to A_ont. The bound μ(F)≤g gives g|Δ|. One facet can carry arbitrarily many distinct output classes with the same admissible faces, changing A_ont without changing dimension or face count.

<a id="TCA6.20-T-0112"></a>

## TCA6.20-T-0112 · Support multiplicities and TechCore deduplication determine the type count

Reviewed mathematical proof

**Assumptions**

Fix actual qualified witnesses and TechCore equivalence. Assign each output class to a unique admissible support F and let μ(F) be the deduplicated size of its bin. If the task is to recover those bins from unlabelled witnesses, separately supply auditable equivalence tests or a normalization certificate.

**Statement**

The number of admissible supports alone does not determine the actual type count. Exact multiplicities give A=Σ_F μ(F), while μ(F)≤g only gives an upper bound g times the number of support bins. Executable normalization is one way of recovering bins from witnesses. Correct multiplicities already supplied can be counted directly.

**Proof**

Unique assignment partitions the output classes into disjoint bins. Summing their sizes proves the exact formula, and bounding each by g proves the upper bound. A fixed single support can yield one output class in one model and M distinct output classes in another, with unchanged support count. Choosing M=2^n gives exponential separation. If each support is already known to have one class and the classes are distinct across supports, counting supports is enough without a new normalization procedure. Without supplied equivalence evidence, a witness list does not establish distinct classes. Actual occurrence and `ComposeCore` eligibility are separate requirements.

<a id="TCA6.20-T-0113"></a>

## TCA6.20-T-0113 · Sufficient conditions for deciding frozen TechCore equivalence by normal forms

Reviewed mathematical proof

**Assumptions**

On admissible syntax with decidable equality, rewriting preserves typing, frozen boundaries, the definedness of the five gates and `EssentialUse`. Rewrite convertibility presents the frozen TechCore equivalence ≡^K exactly. Rewriting terminates and is confluent. An algorithm additionally needs an effective successor selector that detects when none exists, as in TCA6.20-T-0962.

**Statement**

Two admissible terms are TechCore-equivalent exactly when their unique normal forms coincide. The criterion is computable under the stated execution conditions.

**Proof**

Continue selecting a rewrite successor. Termination rules out an infinite sequence, so the process reaches an irreducible normal form. Confluence gives a common descendant of any two normal forms from the same term. Both are irreducible, so they coincide. A forward rewrite preserves the normal form, as does traversing it in reverse. A finite convertibility chain therefore preserves normal form. Conversely two reductions to the same normal form combine into a convertibility chain and exact presentation gives TechCore equivalence. Preservation of definedness keeps intermediate terms inside the frozen contract. An effective selector and no-successor check make normalization halt as an algorithm. Abstract termination and confluence alone give the mathematical criterion.

<a id="TCA6.20-T-0119"></a>

## TCA6.20-T-0119 · Actual support, species and face-ring series count different objects

Reviewed mathematical proof

**Assumptions**

Fix an atom base and actual qualified witnesses. Let μ_x(S) be the actual multiplicity assigned by the frozen rule to a nonempty essential support S, and set G_x(z)=Σ_{S≠∅}μ_x(S)z^{|S|}. Separately specify labelled or unlabelled architectures of a combinatorial species and a hereditary eligibility complex Δ containing ∅ on the finite atom base.

**Statement**

G_x, the species exponential or ordinary generating function, and the face-ring Hilbert series count actual support multiplicities, architectures, and exponent monomials on eligible supports, respectively. Coefficientwise conversion needs the applicable architecture assignment, support eligibility, type multiplicities and grading bridges.

**Proof**

By definition the coefficient of z^i in G_x sums actual multiplicities over i-element essential supports. A labelled species series counts labels with factorial normalization, while the unlabelled series counts architecture isomorphism classes. Neither is determined by the actual TechCore multiplicities. Every nonzero monomial of the face ring has a face as its support. For a fixed face F, every chosen variable can have any positive exponent, giving (z/(1−z))^{|F|}, and the empty face contributes one. Even a single eligible atom gives one nonempty support contributing only in degree one to G_x, while its Hilbert series has a term x^j in every degree. One face can also have two distinct actual output classes. Thus coefficientwise conversion requires an object, multiplicity and grading correspondence. A few matching coefficients or growth rates do not establish it.

<a id="TCA6.20-T-0132"></a>

## TCA6.20-T-0132 · CP-28: The cumulative ontological library is invariant under attrition at a fixed identity version

Reviewed mathematical proof

**Assumptions**

Fix the TechCore identity criterion and the version of the cumulative ontological library. Its A4 update is $\mathcal L_{t+1}^{\rm ont}=\mathcal L_t^{\rm ont}\cup B_t$, where $B_t$ contains only new entries that meet actual generation, deduplication, and recording requirements. Activity, calls, material, and task accounts are recorded separately.

**Statement**

In every model obeying this contract, token deactivation, ecological loss, aggregation, fragmentation, queue clearing, and failed calls cannot delete a previously qualified member of the cumulative ontological library.

**Proof**

The union update gives $\mathcal L_t^{\rm ont}\subseteq\mathcal L_{t+1}^{\rm ont}$. A transition involving only deactivation, queue clearing, or a failed call can have $B_t=\varnothing$. An aggregation or fragmentation event that actually generates a new TechCore equivalence class adds it through $B_t$, while every previous entry stays in $\mathcal L_t^{\rm ont}$. Transitivity of inclusion gives the result across all events and implies nondecreasing cardinality in the same account. A changed identity version or correction of an erroneous historical entry requires versioned correction and a verified transport. A noninjective reclassification can change the number of equivalence classes, so the fixed-version cardinality conclusion does not transfer to it.

<a id="TCA6.20-T-0136"></a>

## TCA6.20-T-0136 · CP-33: Compatibility for successive symmetry and concurrency quotients

Reviewed mathematical proof

**Assumptions**

Let $X$ be a common space of architectures or words. Let $G$ act on $X$, with orbit equivalence $\sim_G$, and let $\sim_I$ be trace equivalence generated by the permitted concurrent swaps. Retaining the original group action after taking the trace quotient requires it to descend to that quotient.

**Statement**

The descended action on the trace quotient is well-defined exactly when every group element preserves $\sim_I$. When it is defined, the further orbit quotient is the quotient by $\sim_G\vee\sim_I$. The jointly generated equivalence quotient is independent of the order in which the relations are added, even when a successive retained action is undefined.

**Proof**

The candidate action is $g\cdot[x]_I=[g x]_I$. Independence of the representative is exactly the implication $x\sim_I y\Rightarrow g x\sim_I g y$. When this holds the unit and composition laws descend. The orbit quotient then also identifies every $x$ with $gx$. It imposes precisely the equivalence closure generated by these two identifications, hence the join $\sim_G\vee\sim_I$. This is the least equivalence containing both relations, symmetric in their order. For a failure of descent take $X=\{1,2,3\}$, with the first quotient identifying $1,2$ and a group element swapping $2,3$. The representatives $1,2$ now map to different classes, so the swap does not descend. In the jointly generated equivalence, $1\sim2\sim3$, giving one class. Architecture and concurrency identities require a separate bridge before either quotient can be interpreted as TechCore equivalence.

<a id="TCA6.20-T-0143"></a>

## TCA6.20-T-0143 · Fiber identities for supports, architectures, and types (ES-05R)

Reviewed mathematical proof

**Assumptions**

For each nonempty support \(S\subseteq U_x\), let \(\mathscr W(S)=\{w\in\mathscr W_x:r(w)\text{ is defined and }s(r(w))=S\}\) be finite. Set \(K(S)=\{\kappa\in\overline{\mathcal K}_x:s(\kappa)=S\}\), and define \(q_S:\mathscr W(S)\to K(S)\) by \(q_S(w)=r(w)\). Count only witnessed types in \(\mu_x(S)\).

**Statement**

Put \(m_\kappa=|q_S^{-1}(\kappa)|\). Then \(\mu_x(S)=|\operatorname{im}q_S|=\sum_{\kappa\in K(S)}\mathbf1_{m_\kappa>0}\), \(|\mathscr W(S)|=\sum_{\kappa\in K(S)}m_\kappa\), and \(|\mathscr W(S)|-\mu_x(S)=\sum_{\kappa\in\operatorname{im}q_S}(m_\kappa-1)=\sum_{\kappa\in K(S)}(m_\kappa-1)_+\).

**Proof**

The nonempty fibers are disjoint and partition \(\mathscr W(S)\). Each fiber contributes \(m_\kappa\) witnesses and \(\mathbf1_{m_\kappa>0}\) types, whose difference is \((m_\kappa-1)_+\). Only finitely many terms are nonzero even for a larger codomain. If \(q:\{a\}\to\{1,2\}\) and \(q(a)=1\), the difference is zero, whereas summing \(m_\kappa-1\) over the whole codomain gives \(-1\). Thus the support multiplicity counts attainable types, with architectures or generation paths counted at the witness-fiber level.

<a id="TCA6.20-T-0144"></a>

## TCA6.20-T-0144 · Double Burnside formula for two commuting group actions

Reviewed mathematical proof

**Assumptions**

Finite groups \(G,H\) act on the same finite witness set \(\mathscr W\), relabeling atoms or occurrences and ports or architectures, respectively. For every \(g,h,w\) one has \(g(hw)=h(gw)\).

**Statement**

The rule \((g,h)w=g(hw)\) is a product-group action. There are bijections \((\mathscr W/G)/H\cong\mathscr W/(G\times H)\cong(\mathscr W/H)/G\), and the orbit count is \((|G||H|)^{-1}\sum_{g,h}|\operatorname{Fix}(g,h)|\).

**Proof**

Commutation gives the product action law and makes the \(H\)-action on \(G\)-orbits and the \(G\)-action on \(H\)-orbits well-defined. After taking both quotients, two witnesses are identified exactly when one is a \(gh\)-image of the other for some \(g,h\). Count pairs \(((g,h),w)\) with \((g,h)w=w\). Summing stabilizer sizes over points yields \(|G||H|\) per product-group orbit by orbit–stabilizer. Summing fixed-point counts over group elements and dividing by the group order gives the formula.

<a id="TCA6.20-T-0155"></a>

## TCA6.20-T-0155 · Three-step count of effective witnesses, architecture orbits, and TechCore types

Reviewed mathematical proof

**Assumptions**

A group \(G\) acts on a finite effective witness set \(\mathscr W\). The map \(q\) from witnesses to TechCore types is \(G\)-invariant. Let \(\bar q\) be the induced orbit map, and let \(\overline{\mathcal K}=\operatorname{im}\bar q\) contain exactly the actual TechCore identity classes covered by those witnesses.

**Statement**

For \(m_\kappa=|\bar q^{-1}(\kappa)|\), one has \(|\overline{\mathcal K}|=\sum_{\kappa\in\overline{\mathcal K}}\mathbf1_{m_\kappa>0}\le|\mathscr W/G|\) and \(|\mathscr W/G|-|\overline{\mathcal K}|=\sum_{\kappa\in\overline{\mathcal K}}(m_\kappa-1)\).

**Proof**

Invariance makes \(\bar q([w])=q(w)\) independent of the representative. This map is onto its specified image, so all fibers are nonempty and partition the orbit set. Summing fiber sizes counts orbits, while counting each fiber once counts types. Subtraction yields the collision correction. When \(G\) is finite, Burnside first gives the number of orbits, after which a noninjective \(\bar q\) still requires the TechCore fiber correction. If \(q\) changes within an orbit, any induced map would assign two values to that orbit. Keep additional labels or use a smaller group in that case.

<a id="TCA6.20-T-0156"></a>

## TCA6.20-T-0156 · Separate-ledger invariant for the cumulative ontological library and active frequency

Reviewed mathematical proof

**Assumptions**

Fix TechCore identity \(\equiv^K\). Let \(\tau_i^G\) record when type \(\kappa_i\) first passes the full actual-generation gate chain and TechCore identity adjudication. Set \(\mathcal L_t^{\rm ont}=\mathcal L_0^{\rm ont}\cup\{\kappa_i:\tau_i^G\le t\}\), with \(A(t)=|\mathcal L_t^{\rm ont}|\). In current carrier class \(c\), \(n_{ic}(t),x_{ic}(t)\) are type count and frequency. For fixed-width query windows, current recall has separate \(\mathrm{RecallFeasible}\) and \(\mathrm{RecallRealized}\) accounts.

**Statement**

If \(s\le t\), then \(\mathcal L_s^{\rm ont}\subseteq\mathcal L_t^{\rm ont}\) and \(A(s)\le A(t)\). Each of \(n_{ic},x_{ic},\mathrm{RecallFeasible},\mathrm{RecallRealized}\) can fall to zero.

**Proof**

Every type in the initial library remains. A later type qualifies for the library by \(s\) only if \(\tau_i^G\le s\le t\), so it also belongs to the library at \(t\). Inclusion gives cardinality monotonicity. Consider an already registered type \(i\). In the first query window, retain a usable archive and a qualified recall route, and complete one qualified recall. It leaves the only carrier of type \(i\) active at the end of that window. Both feasible and realized recall have positive readings for that window. Then let that carrier deactivate and let the archive and route become unavailable. In the second query window there is no alternative route, reactivation, or realized recall, so all four current readings can fall to zero. Keep a carrier of another type active in class \(c\) so the frequency denominator stays positive. The historical records of first entry and of the earlier recall both remain. Corrections to the type classification use a separate version ledger.

<a id="TCA6.20-T-0172"></a>

## TCA6.20-T-0172 · The first-generation lineage is a directed acyclic graph

Reviewed mathematical proof

**Assumptions**

Label each type node $k$ by its verified first generation time $\tau_k^G$. Edges run only from an actual first-generation source type $i_a$ to the new type $k$, and each satisfies $\tau_{i_a}^G<\tau_k^G$.

**Statement**

The first-generation type graph $\mathcal D_t$ at any time has no directed cycle.

**Proof**

A cycle $k_0\to k_1\to\cdots\to k_m=k_0$ would force $\tau_{k_0}^G<\tau_{k_1}^G<\cdots<\tau_{k_m}^G=\tau_{k_0}^G$, impossible. Same-type copying, horizontal transfer and later regeneration belong to the token event graph. Inserting such edges can remove the strict time constraint and admit cycles. A jointly generated batch requires a verified strict within-batch order before the conclusion can apply to its type edges.

<a id="TCA6.20-T-0320"></a>

## TCA6.20-T-0320 · M14-R36-ET-INTERNAL-CORE-EQUALITY-01: Equal Earth-region eligibility of dinosaur and human TechCores

Reviewed mathematical proof

**Assumptions**

Fix a diachronic Earth region $R_E$ covering each actual period, with one qualification boundary, termination object, and evaluation contract. Let candidates $K_D,K_H$ concern the non-avian dinosaur and human branches respectively. Require both to meet the same $\mathsf{CoreQual}$, have actual A3 Earth receipts and actual space–time support, and admit historical embeddings and type-preserving embeddings into the full Earth path. For comparisons by origin relabeling alone, additionally fix invariance of $T_E$ under permutations that leave all consequences unchanged.

**Statement**

For both candidates, the Earth-region ontology, history, and evaluation-input indicators equal one, so $\mathsf{Compat}_{T_E}(K_D)=\mathsf{Compat}_{T_E}(K_H)=1$. Under the additional relabeling invariance, permuting the origin labels alone also preserves the Earth evaluation of a fixed complete consequence.

**Proof**

Each ontology indicator reads the common qualification predicate and is therefore one. The actual qualified receipt and the history embedding give each candidate a legitimate history input, so both history indicators are one. The type-preserving actual-path embeddings give evaluation-input indicators one. Earth compatibility is defined by conjunction of those three indicators, giving the equality. Label invariance is used only when comparing the same fixed complete consequences under a pure relabeling. None of these premises makes the periods simultaneous or derives equal TechCore identity, function, generative mechanism, lifetime law, or net effect. Equal input access for local T contracts uses the separate tagged coproduct admission rule.

<a id="TCA6.20-T-0321"></a>

## TCA6.20-T-0321 · M14-R36-ET-LOCAL-T-EQUAL-COMPAT-01: Equal admissibility to Earth evaluation for dinosaur and human local contracts

Reviewed mathematical proof

**Assumptions**

Fix the diachronic region, the Earth evaluation-input contract, and qualifying local evaluation contracts $\mathfrak T_D,\mathfrak T_H$ for the dinosaur and human branches. Use a coproduct that preserves contract, termination object, and origin tags. The common admission rule does not exclude these qualifying components by species, era, carrier, or level name.

**Statement**

Each local contract enters Earth evaluation through its canonical type-preserving injection, so $\mathsf{TSeat}_E(\mathfrak T_D)=\mathsf{TSeat}_E(\mathfrak T_H)=1$.

**Proof**

For $i=D,H$, let $U_i$ be its local outcome space and $\mathfrak C_i$ its contract. The Earth input domain contains each labeled component $U_i\times\{\mathfrak C_i\}$. The coproduct injection sends each $u$ into its own origin-tagged component and retains the contract distinctions. Both inputs qualify and the common admissibility rule accepts both tags, so both injections are legal. By the TSeat definition each indicator is one. This compares access alone. It does not put the two local evaluation values on the same type or scale, and supplies no order-preserving bridge for their Earth outcome laws.

<a id="TCA6.20-T-0326"></a>

## TCA6.20-T-0326 · M14-R36-TN-REGTEQ-01: Equal typed regional admission of every qualifying local evaluation contract

Reviewed mathematical proof

**Assumptions**

In a fixed region $R$, index the qualifying internal local evaluation contracts by $J$. For each $i\in J$ give its outcome space $U_{n_i,i}$ and local termination and evaluation contract $\mathfrak C_{n_i,i}$. The unified rule uses a typed coproduct and does not exclude qualifying components by species, era, carrier, or level name.

**Statement**

For every $i,j\in J$, $\mathsf{TSeat}_R(\mathfrak T_{n_i,i})=\mathsf{TSeat}_R(\mathfrak T_{n_j,j})=1$. Each is supplied by the canonical injection that retains the respective contract tag.

**Proof**

Construct the input domain as $\bigsqcup_{i\in J}(U_{n_i,i}\times\{\mathfrak C_{n_i,i}\})$, retaining the disjoint-union index to avoid accidental identification of distinct components. Each local outcome $u$ has the canonical injection $\kappa_i(u)=(i,u,\mathfrak C_{n_i,i})$. Local qualification and the common rule with no origin-based exclusion make each injection admissible. By the definition of $\mathsf{TSeat}_R$ each indicator is one, giving equality for every pair. The construction preserves distinct termination objects, local readouts, and types. It provides neither functional equivalence nor a common evaluation scale, and does not transport arbitrary local improvements to regional evaluation.

<a id="TCA6.20-T-0344"></a>

## TCA6.20-T-0344 · Completeness and indispensability within a fixed binary label language

Reviewed mathematical proof

**Assumptions**

Fix a common event domain D and two exhaustive, mutually exclusive binary labelings A:D→{COL,SEP} and B:D→{TERM,OPS}. For each axis there are two events with the same label on the other axis but different labels on that axis. Minimality is relative to the language that may retain or drop the given binary labels.

**Statement**

The joint labeling covers D and neither axis can be dropped under the stated comparison. When only two diagonal combinations occur, either label determines the other. A single four-valued label can recode the same joint readout if such recoding is allowed.

**Proof**

Each labeling gives one value per event, so every event receives a unique pair and the four possible cells partition the domain, allowing empty cells. After dropping A, the two witness events with shared B and differing A are indistinguishable. B alone cannot recover the pair. Interchanging the axes gives the second necessity. Conversely, if only (COL,TERM) and (SEP,OPS) occur, either coordinate determines the other on the attained image, so the irreducibility premise fails. Encoding the four pairs by four distinct symbols instead uses one variable, showing that minimality depends on the fixed language. The claim concerns this event domain and its specified labels. Cross-domain HBOM reduction requires its own bridges.

<a id="TCA6.20-T-0347"></a>

## TCA6.20-T-0347 · Joint spectral projections and fixed-marginal coupling of two axes

Reviewed mathematical proof

**Assumptions**

Fix a common finite nonnegative measure, positive total S, a unit-preserving bridge and four structurally nonempty joint cells, which may have zero mass under the normalized measure. The binary readouts R,T are given by commuting self-adjoint involutions, R²=T²=I. On the common normalized measure the readouts take values ±1. Put p=P(R=+1) and q=P(T=+1).

**Statement**

Pₛₜ=¼(I+sR)(I+tT) for s,t∈{−1,+1} are four pairwise orthogonal spectral projections summing to I. With fixed marginals, the normalized joint table in +,− order is (pq+δ,p(1−q)−δ;(1−p)q−δ,(1−p)(1−q)+δ). Its determinant is δ, and Cov(R,T)=4δ. The range of δ is [max(0,p+q−1)−pq,min(p,q)−pq]. Independence of the binary readouts is equivalent to δ=0.

**Proof**

Each (I+sR)/2 is a projection by self-adjointness and R²=I. Opposite-sign projections multiply to zero and sum to I. The same holds for T. Commutativity makes each product self-adjoint and idempotent. Distinct joint signs give a zero product, and the four products sum to I. If the upper-left cell is x, fixed marginals force the other cells to be p−x,q−x,1−p−q+x. Write x=pq+δ and compute the determinant x(1−p−q+x)−(p−x)(q−x)=x−pq=δ. Since R=2·1{R=+1}−1 and similarly for T, covariance equals 4(x−pq). Nonnegativity of the four cells gives the stated Fréchet range. At δ=0 every cell is its marginal product, and independence implies the same. With p=q=1/2, the uniform table gives δ=0 and the table with both diagonal cells 1/2 gives δ=1/4, so marginal information cannot determine coupling. This algebra does not establish a real HBOM unit bridge or autonomous subsequent dynamics.

<a id="TCA6.20-T-0354"></a>

## TCA6.20-T-0354 · Four nonimplications among history, activity, smoothing and new TechCores

Reviewed mathematical proof

**Assumptions**

Fix distinct readouts for event-history measure μ_hist, active-object measure μ_active, the smoothing kernel and observed field, the model-identification target, and the identity equivalence relation for an OrdinaryTechCore. Verified new occurrences and deactivations of earlier objects can be posted in one time slot.

**Statement**

An increase in history does not ensure an increase in activity. The same smoothed field does not ensure the same microhistory. Field convergence does not ensure model identification. High local density does not ensure a new OrdinaryTechCore.

**Proof**

First add one verified object and deactivate two previous ones in the same slot. The historical ledger expands by the new occurrence, while the active count falls by one. Second, on a domain with a≠b use a smoothing kernel identically one. The distinct unit-event histories δₐ and δᵦ both give a field identically one. Third, parameterize two models by those different fixed microstate paths. Their fields are the same constant at every time and converge, yet the full observed field path law cannot identify the parameter. Fourth, repeatedly deploy the same registered TechCore in one local window. Instance density can become arbitrarily high, but every deployment has the same equivalence class and the class count is unchanged. These constructions specify the separate readouts and show where a further bridge is needed.

<a id="TCA6.20-T-0371"></a>

## TCA6.20-T-0371 · Pseudometric from positive semidefinite weights and its zero-distance quotient

Reviewed mathematical proof

**Assumptions**

Fix a provenance, role, and scale convention \((r,q)\), with feature map \(z:D\to\mathbb R^m\) on an object set \(D\). Let \(W=W_{r,q}\) be symmetric positive semidefinite and define \(d(a,b)=\sqrt{(z(a)-z(b))^\top W(z(a)-z(b))}\).

**Statement**

The function \(d\) is a pseudometric. With \(a\sim b\iff d(a,b)=0\), the rule \(\bar d([a],[b])=d(a,b)\) is a well-defined metric on \(D/{\sim}\).

**Proof**

Use the positive semidefinite square root to set \(u(a)=W^{1/2}z(a)\). Then \(d(a,b)=\|u(a)-u(b)\|_2\). The Euclidean norm gives nonnegativity, symmetry and the triangle inequality, and zero distance says \(u(a)=u(b)\). A different representative does not change \(u\), so the metric on classes is well-defined. Zero distance holds exactly within a class, proving definiteness there. Distinct objects with identical features, or features differing only in the null space of \(W\), need not be separated on \(D\). If an actual feature difference has negative quadratic form, this formula cannot even give a real distance. Compatibility with the causal TechCore identity relation in A1 requires a separate bridge.

<a id="TCA6.20-T-0372"></a>

## TCA6.20-T-0372 · Discrete relabeling invariance of a typed-graph statistic

Reviewed mathematical proof

**Assumptions**

Use a domain of typed graphs with type-preserving graph isomorphisms. Assume the statistic \(F\) factors through isomorphism classes as \(F(G)=\bar F([G])\).

**Statement**

For every type-preserving isomorphism \(\sigma:G\to\sigma G\), \(F(G)=F(\sigma G)\).

**Proof**

Isomorphic graphs are in the same equivalence class, so \(\bar F([\sigma G])=\bar F([G])\). Substitution proves invariance. A continuous one-parameter group, derivatives, a conserved current, or a Noether-type conclusion requires its own premises.

<a id="TCA6.20-T-0407"></a>

## TCA6.20-T-0407 · Scalar projection can forget word order and dependent trace information

Reviewed mathematical proof

**Assumptions**

Fix an alphabet $\Sigma$ and independence relation $I$ with two distinct dependent letters. Quotient free words by exchanging adjacent independent letters to make traces. Take the Parikh vector, total length, and scalar map $\pi_\lambda:\mathbb N_0\to M_\lambda$.

**Statement**

Equality after this projection does not in general give equal words, traces, actual paths or output TechCores. The last arrow is necessarily onto its own image.

**Proof**

The trace quotient is surjective by construction. Swaps preserve multiplicities, and any finite-support natural multiplicity vector can be arranged into a word, so the next arrow is surjective as well. For a nonempty alphabet, total length is onto the nonnegative integers. For distinct dependent letters $a,b$, $ab$ and $ba$ are unequal and cannot be converted by independent swaps. They have equal multiplicities and lengths, so every length-based scalar agrees. In a finite actual model, action $a$ resets a state bit to zero and $b$ sets it to one. Both words are allowed and verified. The two final states trigger distinct functions and receive distinct TechCore classes under the frozen criterion. Both actual paths and output classes therefore differ. The final image is at most countable, so it need not cover the full nonnegative real line. This example concerns this projection, while a scalar encoding more information about the path requires its own analysis.

<a id="TCA6.20-T-0448"></a>

## TCA6.20-T-0448 · Queue clearance preserves inclusion of the cumulative TechCore library

Reviewed mathematical proof

**Assumptions**

Fix the observation window, stock accounting and identity classification, with no recategorization corrections during the window. Distinguish service queue Qⱼ(t), activity or invocation readouts R,E, and the cumulative TechCore-history library Lᵒⁿᵗ(t) with type count A(t). Use A3 actual-occurrence witnesses and the A4 cumulative-prefix rule.

**Statement**

Qⱼ(t) clearing to zero means only that the corresponding service node currently has no backlog. Within the window Lᵒⁿᵗ(t)⊇Lᵒⁿᵗ(0) and A(t)≥A(0). Activity and invocation readouts may rise, fall or stay unchanged.

**Proof**

Service, rejection, cancellation and state reset update the queue of proposals or requests. Identities with earlier occurrence evidence belong to the starting prefix of the cumulative ledger. A4 updates only join qualified new identities, preserving the starting set at every step. Composition gives inclusion and nondecreasing cardinality. Successful calls during clearance can raise active use. Carrier deactivation while the backlog is cleared can reduce the active stock, and merely canceling requests can leave it unchanged. If service yields a verified first-occurring generation, A3 evidence permits an A4 increment. Queue count alone does not determine that increment.

<a id="TCA6.20-T-0451"></a>

## TCA6.20-T-0451 · Idempotence and flattening of hierarchical regional activity joins

Reviewed mathematical proof

**Assumptions**

Let {Rⱼ:j∈J} be a finite or countable family of regions. Each region has a finite or countable admitted carrier set C_{Rⱼ} with Boolean qualified in-region activity a_{c,Rⱼ}. All incidences share the same state process, time and process-measurability contract.

**Statement**

Boolean join is commutative, associative and idempotent, with unit zero. Pointwise, ∨_{j∈J}∨_{c∈C_{Rⱼ}} a_{c,Rⱼ}=∨_{(j,c)∈I}a_{c,Rⱼ}, where I={(j,c):c∈C_{Rⱼ}}. Repeated activity in overlapping regions does not increase the Boolean value.

**Proof**

At each (t,ω) both sides equal one exactly when an incidence from I equals one. Nested and flattened joins therefore agree. The corresponding set union is idempotent, commutative and associative, with the empty event giving zero. Countable union preserves the common measurability. If an active carrier belongs to two overlapping regions, arithmetic addition gives two while join gives one. If the same carrier satisfies membership in only one region, the incidences are zero and one. Preserve those regional qualifications until the join instead of replacing them with an unqualified global carrier predicate. Uncountable hierarchies still require a separate measurability witness or a countable determining family.

<a id="TCA6.20-T-0454"></a>

## TCA6.20-T-0454 · The winning label does not affect the instantaneous regional activity quotient

Reviewed mathematical proof

**Assumptions**

Freeze the finite or countable eligible carrier family $\mathcal C_R$, the RegionCard membership rule, and the ActiveRule before observing outcomes. Define $q_{c,R}^{\mathrm{act}}(x)=q_c^{\mathrm{act}}(x)\mathbf1\{\operatorname{Member}_{\mathfrak C_R}(c,R,x)\}$, with the required identity continuity, the effective bearing of a TechCore, capability thresholds, and receipt qualifications. Consider only allowed within-kind relabelings that preserve the family of eligible in-region activity indicators in this common Boolean readout.

**Statement**

The regional readout $q_R^{\mathrm{act}}(x)=\bigvee_{c\in\mathcal C_R}q_{c,R}^{\mathrm{act}}(x)$ is invariant under such relabelings. Defining $x\sim_R^{\mathrm{inst}}y$ by equality of $q_R^{\mathrm{act}}$ makes the readout well-defined on the instantaneous quotient. It records whether at least one eligible in-region carrier is active. States in the same class need not have the same future process law.

**Proof**

An allowed permutation gives a bijection between eligible active in-region carriers at the instant and their counterparts after relabeling. Nonemptiness is invariant, and Boolean OR is its indicator. Reflexivity, symmetry, and transitivity of equality give an equivalence relation, on which $[x]\mapsto q_R^{\mathrm{act}}(x)$ is well-defined. When substituting one eligible winner for another leaves at least one eligible in-region carrier active at that instant, both readouts are one. The comparison imposes no condition on the future generator. For example, take two states with just one eligible active carrier. Let absorption after its death occur at rate 1 in one state and rate 2 in the other. The initial readouts are both one, but the probability of remaining one at a positive time is $e^{-t}$ in one case and $e^{-2t}$ in the other.

<a id="TCA6.20-T-0458"></a>

## TCA6.20-T-0458 · The common-horizon failure-response quotient removes within-fiber pseudo-diversity

Reviewed mathematical proof

**Assumptions**

Freeze a standard Borel parameter space $\Theta$, its occupation law, a common shock space $(\Xi,\mathcal F,Q)$, and a preregistered countable dense horizon set $\mathcal H_d$. Let $r:\Theta\times\Xi\to\{0,1\}^{\mathcal H_d}$ be jointly measurable for the countable product sigma-field, with $r_h=1$ for survival or recovery by the frozen rule at horizon $h$. Define $\theta\sim\theta'$ exactly when $Q\{\xi:\exists h\in\mathcal H_d,\ r_h(\theta,\xi)\ne r_h(\theta',\xi)\}=0$. Use a separately registered finite or countable deployment family and a map to response classes, with evidence of actual copies, maintenance status, callability, and positive occupation mass.

**Statement**

The relation $\sim$ is an equivalence relation. The rule $\bar r([\theta])=[r(\theta,\cdot)]_Q$ descends to $L^0(Q;\{0,1\}^{\mathcal H_d})$ independently of the representative. At each horizon, unions for finitely or countably many deployed classes are also representative-independent in the measure algebra. Extra parameter distinctions within an existing fiber create no new effective response support. Changing weights, placement, or dependence among existing deployments can still change actual joint survival.

**Proof**

At each horizon the comparison event is measurable. Countability makes their union measurable, and if each horizon agrees almost surely their exceptional sets have a single null union. Reflexivity and symmetry are immediate. If $\theta\sim\theta'$ and $\theta'\sim\theta''$, the responses agree at all horizons outside the union of their two common null sets, giving transitivity. The random responses of two members of the same class agree outside the common null set, giving well-defined descent with distinct images for distinct fibers. At a fixed horizon, the symmetric difference of the deployment unions before and after replacement of representatives is contained in the union of their individual symmetric differences. The latter is null for finitely or countably many deployments, so coverage probabilities are invariant. Adding representatives within a fiber maps to the same random response class. New response support therefore requires crossing an existing fiber, though changes in actual deployment and dependence can change joint survival within the family of existing classes. Even a previously absent response class gives a strict gain in fixed-set coverage only if the class is actually deployed and covers previously uncovered shocks of strictly positive $Q$ mass. Uncountable unions lack this null-set property: every singleton in a continuous shock space is null, while their union can have full mass. The factorization also does not itself make the quotient standard Borel. Pushforward entropy requiring such structure needs a separately justified measurable quotient or a measurable finite or countable register of classes.

<a id="TCA6.20-T-0469"></a>

## TCA6.20-T-0469 · A finite counting-key pushout counts each matched boundary occurrence once

Whole-theorem Lean verification

**Assumptions**

Let $K_F,K_G$ be finite occurrence counting-key sets. Fix common boundary keys $B$ and injections $i_F:B\to K_F$, $i_G:B\to K_G$. Identify only the registered pairs $i_F(y),i_G(y)$. Extra evidence records do not constitute extra occurrence keys.

**Statement**

The pushout $K_F\sqcup_B K_G$ has one class per matched pair and one per unmatched singleton. It counts each identified boundary occurrence once and has size $|K_F|+|K_G|-|B|$. Payload constant on each class descends to the pushout.

**Proof**

Generate the relation $i_F(y)\sim i_G(y)$ on the disjoint union. The two injections ensure that distinct matching edges have no common endpoint, so each connected component is a single edge or an isolated vertex. Each edge reduces the count by one. Classwise constancy makes the payload independent of the chosen representative and permits aggregation. Without injectivity, two different boundary keys can share one left image and thereby collapse their two distinct right images.

<a id="TCA6.20-T-0496"></a>

## TCA6.20-T-0496 · Active mass and cumulative TechCore history under conservative binary fragmentation

Reviewed mathematical proof

**Assumptions**

Use a coagulation–fragmentation weak equation with nonnegative symmetric coagulation kernel K and fragmentation kernel F(x;dy,dz) supported on y+z=x. All used tests and time integrals are admissible, with no gel escape or boundary mass loss. Separately fix A3 actual-occurrence verification, the A1 same-TechCore criterion and A4 historical union rule.

**Statement**

The first active-cluster mass moment M₁ stays constant. A coagulation reduces count by one and a binary fragmentation increases it by one. The cumulative TechCore library satisfies Lᵒⁿᵗₛ⊆Lᵒⁿᵗₜ for s≤t, including when a current cluster measure or carrier is deactivated.

**Proof**

For φ(x)=x the coagulation difference x+y−x−y is zero, and the fragmentation difference y+z−x is zero by the support premise. Time integration of the admissible weak equation gives constant M₁. For φ=1 the jump differences are −1 and +1, so M₀′=−½∬K(x,y)cₜ(dx)cₜ(dy)+∫cₜ(dx)∫F(x;dy,dz), with a half for ordered coagulation pairs and each fragmentation counted once. The cumulative library is the union of opening history and TechCore classes actually realized and verified with identity deduplication. Enlarging (0,s] to (0,t] can add qualified events and does not remove earlier classes. Fragmentation, deactivation and carrier destruction affect the current state and active ledger. The active mass readout cannot replace cumulative history.

<a id="TCA6.20-T-0601"></a>

## TCA6.20-T-0601 · Monotonicity of cumulative TechCore history under union updates

Whole-theorem Lean verification

**Assumptions**

Fix OrdinaryTechCore identity, actually verified batch outputs B_t, and a common cumulative ledger. Update Aᵒⁿᵗ(t+Δt)=Aᵒⁿᵗ(t)∪B_t and write Nᵒⁿᵗ(t)=|Aᵒⁿᵗ(t)|.

**Statement**

Aᵒⁿᵗ(t)⊆Aᵒⁿᵗ(t+Δt) and Nᵒⁿᵗ(t+Δt)≥Nᵒⁿᵗ(t). With finite counts the increment includes only classes in B_t that were not previously posted.

**Proof**

Every old member remains in the union. Cardinality preserves inclusion. For finite counts split the union into the old set and the disjoint B_t∖Aᵒⁿᵗ(t) to obtain the increment identity. Iteration gives monotonicity across windows. Carrier deactivation or resource use can lower active replicas and output while leaving verified history intact. For example, the sole active carrier can become inactive while its previously realized class stays in history. Deactivation rates act on the current stock, with first-established historical identities retained.

<a id="TCA6.20-T-0625"></a>

## TCA6.20-T-0625 · Invariance of cumulative type counts under a fixed TechCore classification

Reviewed mathematical proof

**Assumptions**

Freeze the version, classifier, A1 TechCore equivalence and selector, using A3-verified actual events and the A4 cumulative first-posting history. Compare a fixed window and the same set of qualified events in that window, with carriers, replicas and evidence classified by their specified TechCore classes.

**Statement**

Repeated witnesses, physical replicas, and repeated realizations of an existing class do not raise the cumulative type count. Reordering the same qualified events leaves the final class set and its cardinality invariant. Additions arise from qualified classes appearing for the first time.

**Proof**

A1 assigns each qualified output an equivalence class. A3 determines event admissibility, and A4 takes the union of the event class sets with the opening history. Idempotence removes replays, multiple witnesses, and replicas of the same class. Associativity and commutativity make the final union invariant under the processing order. Different posting times can change intermediate prefixes, while this comparison fixes the window and its event set. In a finite register, adding a class increments the cardinality by one exactly when it was absent from the history. Choosing a representative support bucket within a class likewise leaves the cardinality of the entire quotient unchanged. Changing version, classifier, or equivalence changes the counting contract.

<a id="TCA6.20-T-0645"></a>

## TCA6.20-T-0645 · Finite diachronic stages do not ensure an infinite colimit in their category

Whole-theorem Lean verification

**Assumptions**

Fix a small stage diagram $H_0\to H_1\to\cdots$ and its ambient category. Each finite stage and connecting map is lawful. An infinite diachronic object additionally uses a ColimitCard specifying the ambient category, preservation of structure, eligibility of the result and existence of the colimit.

**Statement**

Stagewise admissibility does not ensure an infinite colimit in the given category.

**Proof**

In FinSet take $H_n=\{0,\ldots,n\}$ with inclusions. Compatible cocones to the two-element set correspond to all functions $\mathbb N_0\to\{0,1\}$ and there are infinitely many. If a finite colimit $L$ existed, its universal property would identify them with functions $L\to\{0,1\}$, of which there are finitely many. This is impossible. In Set the same diagram has the union as its colimit because each compatible family uniquely pastes to a map on the union. The category and result domain are thus real premises. Without the card the state is UDTTB-INFINITE-COLIMIT-OPEN.

<a id="TCA6.20-T-0789"></a>

## TCA6.20-T-0789 · Countable finite syntax can coexist with an uncountable modal domain

Reviewed mathematical proof

**Assumptions**

Finite terms use a countably coded signature and finitary syntax. Separately consider an object domain admitting the full powerset, a faithful encoding of every infinite binary sequence, or continuum many inequivalent parameters on one countable support.

**Statement**

Finite terms are at most countable while the modal domain constructed over them need not be. The full powerset of a countably infinite term set has $2^{\aleph_0}$ elements, and a domain faithfully encoding all binary sequences has at least that many.

**Proof**

Encode finite trees by finite strings of natural numbers to obtain countability. For a countably infinite term set, a bijection with $\mathbb N$ identifies its subsets with binary characteristic sequences, giving continuum cardinality. Even the two symbols zero and one give continuum many objects when every infinite positional sequence is allowed. A single countable support can also carry continuum many inequivalent real-parameter outputs, so counting supports does not bound support multiplicities. A finite term set has a finite powerset. These are formal cardinality examples. A countable atom set alone gives no countability claim about all actual TechCores of the universe.

<a id="TCA6.20-T-0790"></a>

## TCA6.20-T-0790 · Cantor diagonalization separates formal candidate capacity

Reviewed mathematical proof

**Assumptions**

Take a set $A$ and its full powerset $2^A$ as a formal candidate-support domain. Actual eligibility separately uses the specification, generation, essential-use and TechCore deduplication contracts.

**Statement**

$|A|<|2^A|$. This strict cardinality gap alone does not give possible specification, actual generation, novelty after deduplication, or complete knowledge of the extra candidates.

**Proof**

The singleton map $a\mapsto\{a\}$ is injective. If $s:A\to2^A$ were surjective, set $D=\{a:a\notin s(a)\}$. Any $d$ with $s(d)=D$ would satisfy $d\in D$ exactly when $d\notin D$, a contradiction. Hence the inequality is strict. Keep the same formal powerset but make singletons the only qualified necessary supports and give every other candidate no verified RealGen witness. This model permits the formal gap with no corresponding actual growth. Counting actual new TechCores additionally needs the ComposeSpec, RealGen, EssentialUse and distinct-identity gates.

<a id="TCA6.20-T-0882"></a>

## TCA6.20-T-0882 · W6-ST-07. coNP-completeness of TechCore identity in the Boolean-function model

Reviewed mathematical proof

**Assumptions**

Take two explicit Boolean circuits $C_1,C_2$ on the same input and output bits, freezing the narrow TechCore identity criterion as functional equality on all inputs, $\forall x\ C_1(x)=C_2(x)$.

**Statement**

With this functional definition, circuit TechCore identity is coNP-complete.

**Proof**

A certificate of distinctness is an input $x$ on which the outputs differ. Gate evaluation in topological order verifies this in polynomial time, giving coNP membership for identity. Given an instance $\varphi(x)$ of UNSAT, encode it as $C_1$ and use the constant-zero circuit $C_0$ with the same inputs. Equality on all inputs is equivalent to unsatisfiability of $\varphi$, yielding coNP-hardness by a polynomial many-one reduction. A real-system criterion that also reads constitutive templates, boundaries, verification semantics, and causal generation evidence uses a different signature and needs its own complexity result.

<a id="TCA6.20-T-0887"></a>

## TCA6.20-T-0887 · Quadratic worst-case query complexity of exact TechCore class counting with equality alone

Reviewed mathematical proof

**Assumptions**

There are $M\ge2$ labeled candidates. EQ-O tells only whether a specified pair is TechCore-equivalent and guarantees an equivalence relation. Class labels or complete fingerprints are unavailable.

**Statement**

Deterministic exact counting takes $\binom M2$ queries in the worst case. Randomized counting with constant worst-case error below one half also needs $\Omega(M^2)$ queries.

**Proof**

Compare each new item with the existing class representatives, at most $0+1+\cdots+(M-1)$ queries. On the all-distinct instance, any unqueried pair could be the unique merged pair with the same transcript but class count $M-1$, forcing all queries. For the randomized bound mix the all-distinct instance and an instance with one uniformly hidden merged pair with equal probability. A fixed rule using at most $q$ queries inspects at most $q$ pairs along the all-negative path, so it hits the merge with probability at most $q/\binom M2$. With no hit the transcripts agree, giving average error at least $(1-q/\binom M2)/2$. Averaging over the algorithm's random seed preserves the bound. Explicit class labels would permit direct deduplication and are a stronger input.

<a id="TCA6.20-T-0962"></a>

## TCA6.20-T-0962 · Executable normalization and decidability of relative TechCore equivalence

Reviewed mathematical proof

**Assumptions**

Rewrite finite syntax terms with decidable equality. Let $R$ be terminating and confluent. There is a total procedure that outputs a valid one-step successor or correctly reports none for each term. Each rewrite step preserves target equivalence $\equiv^K$, and $R$-convertibility is complete for TechCore equivalence, or completeness holds directly for equality of normal forms.

**Statement**

Iterative normalization reaches a unique normal form, and $s\equiv^K t$ if and only if $\mathrm{nf}_R(s)=\mathrm{nf}_R(t)$. Thus the target relation is decidable on this syntax. If the selected strategy makes at most $D(N)$ steps for inputs of size at most $N$, and each search, including the final no-successor check, takes at most $p(N)$, the two-input cost is $O((D(N)+1)p(N))$ plus normal-form comparison.

**Proof**

Call the total selector repeatedly. Infinite iteration would be an infinite rewrite sequence and contradict termination. The final term has no successor. Confluence makes any two reachable normal forms agree, since they admit a common successor and cannot be rewritten further. Forward and backward rewrite edges preserve normal form, so completeness implies equivalent TechCores have equal normal forms. Conversely, use equivalence preservation along the two reductions and symmetry and transitivity of the target relation. The algorithm normalizes both inputs and compares. An enumeration of successors and a decision procedure for whether a successor exists together suffice to build the selector. Return immediately on a negative decision and enumerate until the first result on a positive one. The quantity $p(N)$ must account for reachable intermediate sizes as well as the initial input size.

<a id="TCA6.20-T-1119"></a>

## TCA6.20-T-1119 · Fuel withdrawal history is necessary for the resource state in one finite world

Reviewed mathematical proof

**Assumptions**

Fix the actual finite source and legal RAW flow. There are two positive-probability, fully paid histories to time 8 with the same $x,y,a,U$, bank, energy and phases, and different remaining fuel.

Use the no-half-damage submodel $p=0$, with $x_0=2,y_0=1,a_0=1,U_0=G,B_0=E_0=2$, two-unit periods, common reported-word kernel $T=((.4,.6),(.34,.66))$, and gross fuel $72\gamma$. Read the old macrostate at actual time-8 handoff after completion but before the next payment.

**Statement**

The common old macrostate is insufficient to determine the next conditional resource law.

**Proof**

With the same initial stock $72\gamma$, the actual scale sequences in the two histories are $(2,4,4,8,16)$ and $(2,4,8,8,16)$. The first four periods last two time units each and actually consume $36\gamma$ and $44\gamma$. All intervening word transitions have positive probability and a common path with no body deterioration keeps the body good to 8 with positive probability. The actual compared boundary state is $(x,y,a,U,B,E)=(16,8,0,G,16,16)$ with the same active phases and payment ordering, but remaining stock $36\gamma$ versus $28\gamma$. During continuous operation the common current extraction is $16\gamma$, so exhaustion times are $41/4$ and $39/4$, respectively. At $t_*=49/5$ the previously higher-use history has actual flow zero even if operation stopped earlier. In the other history, no deterioration from 8 to $t_*$ has conditional probability $e^{-9\kappa/5}$ and permits the positive scheduled flow, so its expected actual output is at least $16\gamma e^{-9\kappa/5}$. The distinct conditional laws at the same macrostate require retaining remaining fuel, or equivalent withdrawal history.
