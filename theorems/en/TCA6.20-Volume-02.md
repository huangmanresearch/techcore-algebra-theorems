# 02 · Specification, composition and feasibility

TechCore Algebra Theorem Library · TCA6 v6.20

- [TCA6.20-T-0015](#TCA6.20-T-0015)
- [TCA6.20-T-0016](#TCA6.20-T-0016)
- [TCA6.20-T-0017](#TCA6.20-T-0017)
- [TCA6.20-T-0018](#TCA6.20-T-0018)
- [TCA6.20-T-0019](#TCA6.20-T-0019)
- [TCA6.20-T-0020](#TCA6.20-T-0020)
- [TCA6.20-T-0022](#TCA6.20-T-0022)
- [TCA6.20-T-0024](#TCA6.20-T-0024)
- [TCA6.20-T-0025](#TCA6.20-T-0025)
- [TCA6.20-T-0026](#TCA6.20-T-0026)
- [TCA6.20-T-0027](#TCA6.20-T-0027)
- [TCA6.20-T-0028](#TCA6.20-T-0028)
- [TCA6.20-T-0029](#TCA6.20-T-0029)
- [TCA6.20-T-0030](#TCA6.20-T-0030)
- [TCA6.20-T-0031](#TCA6.20-T-0031)
- [TCA6.20-T-0032](#TCA6.20-T-0032)
- [TCA6.20-T-0033](#TCA6.20-T-0033)
- [TCA6.20-T-0034](#TCA6.20-T-0034)
- [TCA6.20-T-0035](#TCA6.20-T-0035)
- [TCA6.20-T-0036](#TCA6.20-T-0036)
- [TCA6.20-T-0037](#TCA6.20-T-0037)
- [TCA6.20-T-0043](#TCA6.20-T-0043)
- [TCA6.20-T-0049](#TCA6.20-T-0049)
- [TCA6.20-T-0050](#TCA6.20-T-0050)
- [TCA6.20-T-0056](#TCA6.20-T-0056)
- [TCA6.20-T-0062](#TCA6.20-T-0062)
- [TCA6.20-T-0063](#TCA6.20-T-0063)
- [TCA6.20-T-0064](#TCA6.20-T-0064)
- [TCA6.20-T-0068](#TCA6.20-T-0068)
- [TCA6.20-T-0069](#TCA6.20-T-0069)
- [TCA6.20-T-0071](#TCA6.20-T-0071)
- [TCA6.20-T-0073](#TCA6.20-T-0073)
- [TCA6.20-T-0074](#TCA6.20-T-0074)
- [TCA6.20-T-0092](#TCA6.20-T-0092)
- [TCA6.20-T-0093](#TCA6.20-T-0093)
- [TCA6.20-T-0095](#TCA6.20-T-0095)
- [TCA6.20-T-0098](#TCA6.20-T-0098)
- [TCA6.20-T-0099](#TCA6.20-T-0099)
- [TCA6.20-T-0101](#TCA6.20-T-0101)
- [TCA6.20-T-0103](#TCA6.20-T-0103)
- [TCA6.20-T-0104](#TCA6.20-T-0104)
- [TCA6.20-T-0108](#TCA6.20-T-0108)
- [TCA6.20-T-0110](#TCA6.20-T-0110)
- [TCA6.20-T-0111](#TCA6.20-T-0111)
- [TCA6.20-T-0114](#TCA6.20-T-0114)
- [TCA6.20-T-0115](#TCA6.20-T-0115)
- [TCA6.20-T-0137](#TCA6.20-T-0137)
- [TCA6.20-T-0139](#TCA6.20-T-0139)
- [TCA6.20-T-0140](#TCA6.20-T-0140)
- [TCA6.20-T-0141](#TCA6.20-T-0141)
- [TCA6.20-T-0142](#TCA6.20-T-0142)
- [TCA6.20-T-0145](#TCA6.20-T-0145)
- [TCA6.20-T-0146](#TCA6.20-T-0146)
- [TCA6.20-T-0147](#TCA6.20-T-0147)
- [TCA6.20-T-0151](#TCA6.20-T-0151)
- [TCA6.20-T-0152](#TCA6.20-T-0152)
- [TCA6.20-T-0153](#TCA6.20-T-0153)
- [TCA6.20-T-0154](#TCA6.20-T-0154)
- [TCA6.20-T-0181](#TCA6.20-T-0181)
- [TCA6.20-T-0182](#TCA6.20-T-0182)
- [TCA6.20-T-0183](#TCA6.20-T-0183)
- [TCA6.20-T-0184](#TCA6.20-T-0184)
- [TCA6.20-T-0185](#TCA6.20-T-0185)
- [TCA6.20-T-0186](#TCA6.20-T-0186)
- [TCA6.20-T-0187](#TCA6.20-T-0187)
- [TCA6.20-T-0188](#TCA6.20-T-0188)
- [TCA6.20-T-0191](#TCA6.20-T-0191)
- [TCA6.20-T-0196](#TCA6.20-T-0196)
- [TCA6.20-T-0215](#TCA6.20-T-0215)
- [TCA6.20-T-0221](#TCA6.20-T-0221)
- [TCA6.20-T-0223](#TCA6.20-T-0223)
- [TCA6.20-T-0242](#TCA6.20-T-0242)
- [TCA6.20-T-0276](#TCA6.20-T-0276)
- [TCA6.20-T-0278](#TCA6.20-T-0278)
- [TCA6.20-T-0279](#TCA6.20-T-0279)
- [TCA6.20-T-0280](#TCA6.20-T-0280)
- [TCA6.20-T-0281](#TCA6.20-T-0281)
- [TCA6.20-T-0282](#TCA6.20-T-0282)
- [TCA6.20-T-0285](#TCA6.20-T-0285)
- [TCA6.20-T-0286](#TCA6.20-T-0286)
- [TCA6.20-T-0287](#TCA6.20-T-0287)
- [TCA6.20-T-0288](#TCA6.20-T-0288)
- [TCA6.20-T-0289](#TCA6.20-T-0289)
- [TCA6.20-T-0290](#TCA6.20-T-0290)
- [TCA6.20-T-0291](#TCA6.20-T-0291)
- [TCA6.20-T-0292](#TCA6.20-T-0292)
- [TCA6.20-T-0293](#TCA6.20-T-0293)
- [TCA6.20-T-0294](#TCA6.20-T-0294)
- [TCA6.20-T-0296](#TCA6.20-T-0296)
- [TCA6.20-T-0300](#TCA6.20-T-0300)
- [TCA6.20-T-0302](#TCA6.20-T-0302)
- [TCA6.20-T-0303](#TCA6.20-T-0303)
- [TCA6.20-T-0304](#TCA6.20-T-0304)
- [TCA6.20-T-0318](#TCA6.20-T-0318)
- [TCA6.20-T-0322](#TCA6.20-T-0322)
- [TCA6.20-T-0377](#TCA6.20-T-0377)
- [TCA6.20-T-0383](#TCA6.20-T-0383)
- [TCA6.20-T-0385](#TCA6.20-T-0385)
- [TCA6.20-T-0386](#TCA6.20-T-0386)
- [TCA6.20-T-0387](#TCA6.20-T-0387)
- [TCA6.20-T-0388](#TCA6.20-T-0388)
- [TCA6.20-T-0391](#TCA6.20-T-0391)
- [TCA6.20-T-0392](#TCA6.20-T-0392)
- [TCA6.20-T-0400](#TCA6.20-T-0400)
- [TCA6.20-T-0401](#TCA6.20-T-0401)
- [TCA6.20-T-0404](#TCA6.20-T-0404)
- [TCA6.20-T-0425](#TCA6.20-T-0425)
- [TCA6.20-T-0442](#TCA6.20-T-0442)
- [TCA6.20-T-0470](#TCA6.20-T-0470)
- [TCA6.20-T-0510](#TCA6.20-T-0510)
- [TCA6.20-T-0511](#TCA6.20-T-0511)
- [TCA6.20-T-0523](#TCA6.20-T-0523)
- [TCA6.20-T-0533](#TCA6.20-T-0533)
- [TCA6.20-T-0534](#TCA6.20-T-0534)
- [TCA6.20-T-0535](#TCA6.20-T-0535)
- [TCA6.20-T-0538](#TCA6.20-T-0538)
- [TCA6.20-T-0539](#TCA6.20-T-0539)
- [TCA6.20-T-0542](#TCA6.20-T-0542)
- [TCA6.20-T-0543](#TCA6.20-T-0543)
- [TCA6.20-T-0544](#TCA6.20-T-0544)
- [TCA6.20-T-0554](#TCA6.20-T-0554)
- [TCA6.20-T-0555](#TCA6.20-T-0555)
- [TCA6.20-T-0556](#TCA6.20-T-0556)
- [TCA6.20-T-0569](#TCA6.20-T-0569)
- [TCA6.20-T-0575](#TCA6.20-T-0575)
- [TCA6.20-T-0597](#TCA6.20-T-0597)
- [TCA6.20-T-0618](#TCA6.20-T-0618)
- [TCA6.20-T-0619](#TCA6.20-T-0619)
- [TCA6.20-T-0634](#TCA6.20-T-0634)
- [TCA6.20-T-0640](#TCA6.20-T-0640)
- [TCA6.20-T-0641](#TCA6.20-T-0641)
- [TCA6.20-T-0647](#TCA6.20-T-0647)
- [TCA6.20-T-0654](#TCA6.20-T-0654)
- [TCA6.20-T-0655](#TCA6.20-T-0655)
- [TCA6.20-T-0659](#TCA6.20-T-0659)
- [TCA6.20-T-0661](#TCA6.20-T-0661)
- [TCA6.20-T-0674](#TCA6.20-T-0674)
- [TCA6.20-T-0750](#TCA6.20-T-0750)
- [TCA6.20-T-0754](#TCA6.20-T-0754)
- [TCA6.20-T-0755](#TCA6.20-T-0755)
- [TCA6.20-T-0756](#TCA6.20-T-0756)
- [TCA6.20-T-0757](#TCA6.20-T-0757)
- [TCA6.20-T-0764](#TCA6.20-T-0764)
- [TCA6.20-T-0768](#TCA6.20-T-0768)
- [TCA6.20-T-0769](#TCA6.20-T-0769)
- [TCA6.20-T-0770](#TCA6.20-T-0770)
- [TCA6.20-T-0771](#TCA6.20-T-0771)
- [TCA6.20-T-0774](#TCA6.20-T-0774)
- [TCA6.20-T-0784](#TCA6.20-T-0784)
- [TCA6.20-T-0785](#TCA6.20-T-0785)
- [TCA6.20-T-0786](#TCA6.20-T-0786)
- [TCA6.20-T-0787](#TCA6.20-T-0787)
- [TCA6.20-T-0788](#TCA6.20-T-0788)
- [TCA6.20-T-0792](#TCA6.20-T-0792)
- [TCA6.20-T-0802](#TCA6.20-T-0802)
- [TCA6.20-T-0853](#TCA6.20-T-0853)
- [TCA6.20-T-0854](#TCA6.20-T-0854)
- [TCA6.20-T-0855](#TCA6.20-T-0855)
- [TCA6.20-T-0856](#TCA6.20-T-0856)
- [TCA6.20-T-0857](#TCA6.20-T-0857)
- [TCA6.20-T-0858](#TCA6.20-T-0858)
- [TCA6.20-T-0860](#TCA6.20-T-0860)
- [TCA6.20-T-0861](#TCA6.20-T-0861)
- [TCA6.20-T-0862](#TCA6.20-T-0862)
- [TCA6.20-T-0863](#TCA6.20-T-0863)
- [TCA6.20-T-0866](#TCA6.20-T-0866)
- [TCA6.20-T-0868](#TCA6.20-T-0868)
- [TCA6.20-T-0869](#TCA6.20-T-0869)
- [TCA6.20-T-0870](#TCA6.20-T-0870)
- [TCA6.20-T-0871](#TCA6.20-T-0871)
- [TCA6.20-T-0875](#TCA6.20-T-0875)
- [TCA6.20-T-0876](#TCA6.20-T-0876)
- [TCA6.20-T-0877](#TCA6.20-T-0877)
- [TCA6.20-T-0878](#TCA6.20-T-0878)
- [TCA6.20-T-0879](#TCA6.20-T-0879)
- [TCA6.20-T-0880](#TCA6.20-T-0880)
- [TCA6.20-T-0881](#TCA6.20-T-0881)
- [TCA6.20-T-0883](#TCA6.20-T-0883)
- [TCA6.20-T-0884](#TCA6.20-T-0884)
- [TCA6.20-T-0885](#TCA6.20-T-0885)
- [TCA6.20-T-0886](#TCA6.20-T-0886)
- [TCA6.20-T-0888](#TCA6.20-T-0888)
- [TCA6.20-T-0889](#TCA6.20-T-0889)
- [TCA6.20-T-0890](#TCA6.20-T-0890)
- [TCA6.20-T-0891](#TCA6.20-T-0891)
- [TCA6.20-T-0892](#TCA6.20-T-0892)
- [TCA6.20-T-0893](#TCA6.20-T-0893)
- [TCA6.20-T-0894](#TCA6.20-T-0894)
- [TCA6.20-T-0895](#TCA6.20-T-0895)
- [TCA6.20-T-0896](#TCA6.20-T-0896)
- [TCA6.20-T-0898](#TCA6.20-T-0898)
- [TCA6.20-T-0919](#TCA6.20-T-0919)
- [TCA6.20-T-0941](#TCA6.20-T-0941)
- [TCA6.20-T-0946](#TCA6.20-T-0946)
- [TCA6.20-T-0959](#TCA6.20-T-0959)
- [TCA6.20-T-1043](#TCA6.20-T-1043)
- [TCA6.20-T-1048](#TCA6.20-T-1048)
- [TCA6.20-T-1052](#TCA6.20-T-1052)
- [TCA6.20-T-1082](#TCA6.20-T-1082)
- [TCA6.20-T-1100](#TCA6.20-T-1100)
- [TCA6.20-T-1131](#TCA6.20-T-1131)
- [TCA6.20-T-1152](#TCA6.20-T-1152)

<a id="TCA6.20-T-0015"></a>

## TCA6.20-T-0015 · Freeness of the specification operad and the image of actual evaluation

Reviewed mathematical proof

**Additional assumptions.**

1. A family $G$ of colored generating interface graphs is given.
2. Permitted specification compositions are generated by substitution into acyclic rooted trees.
3. The legal standard trees are closed under allowed substitution, the unit, and the symmetric action. The unit, equivariance, and associativity of substitution are imposed through the coherent standard tree identifications.

**Conclusion A.** The tree isomorphism classes form the free colored operad $\mathsf F(G)$. **Conclusion B.** Let actual evaluation be single-valued on its certificate domain:

$$
\operatorname{ev}:\mathsf F(G)_{\mathrm{cert}}\to\mathcal K^{\mathrm{act}}
$$

As sets, the kernel classes are in bijection with the image. With closure under the allowed substitutions, substitution preservation, and the quotient definedness conditions for the partial operations, the bijection also identifies the corresponding partial operation structure:

$$
\operatorname{Im}(\operatorname{ev})
\cong
\mathsf F(G)_{\mathrm{cert}}/{\ker(\operatorname{ev})}.
$$

**Proof.** A generator assignment into a colored operad determines evaluation recursively by tree height, evaluating a tree by substituting the evaluations of the child trees into its root operation. The operad identity, equivariance, and substitution axioms make the evaluation invariant under the stated tree identifications. Every operad map extending the assignment must take these recursively specified values. The image decomposition is the map from an evaluation-kernel class to its unique evaluation, using TCA6.20-T-0021. This is a bijection onto the image. Where the certificate domain is closed under the permitted substitutions and the evaluation map preserves them, TCA6.20-T-0024 identifies the corresponding quotient structure on the image.

Status: `MODEL-CONDITIONAL`. The actual certificate domain generally fails closure under arbitrary tree substitutions, so the totality of actual TechCores has no automatic operad structure.

<a id="TCA6.20-T-0016"></a>

## TCA6.20-T-0016 · Operadic normal forms from convergent contraction rewriting

Reviewed mathematical proof

**Additional assumptions.**

1. The interface-tree rewrite presentation is finite and terminating on the quotient by the stated group action. One can decide whether a one-step successor exists and compute one if it does. The specified symmetry orbits of normal trees are effectively comparable.
2. The critical-tree enumeration covers every local peak up to the group action, including interaction across branches and compatibility with substitution and relabeling. All resulting peaks are joinable.
3. Rewriting preserves the gate-chain domain, the output color, and the TechCore equivalence class.

**Conclusion.** Every certified interface tree has a unique normal form modulo the group action. Equality in the target operad is decidable by normal-form comparison when the target congruence is the one generated by the presentation, or when completeness of the presentation for that congruence has been established.

**Proof.** Work in the fixed quotient domain. Coverage and joinability of the critical peaks give local confluence. The well-founded induction in AR-ST-12 applies to the terminating quotient reduction, so reduction is confluent. Termination gives a normal descendant, and confluence forces two normal descendants of the same term to coincide. Effective step detection and termination compute the normal form. Normal forms coincide exactly on rewrite convertibility. Completeness identifies convertibility with equality in the target, so comparing the forms decides target equality.

**Scope.** The corresponding first-order arguments in AR-ST-13 through AR-ST-15 require a critical-overlap theorem for trees in this setting. Preservation of TechCore equivalence alone gives only soundness. For instance, the empty rewrite system terminates and has no critical pairs, yet it cannot decide an additional target equation identifying two distinct generators.

Status: `MODEL-CONDITIONAL / CRITICAL-TREES-REQUIRED`.

<a id="TCA6.20-T-0017"></a>

## TCA6.20-T-0017 · Universal commutative monoid of partial composition

Reviewed mathematical proof

For a set $P$ with partial composition, take the free commutative monoid

$$
\mathbb N^{(P)}
$$

and impose all defined composition relations

$$
[a]+[b]=[c]
\quad
\text{when }a\otimes b\downarrow\text{ and }a\otimes b\equiv^Kc.
$$

Write $M(P)$ for the quotient monoid. The target $N$ is a commutative monoid written additively. When a source unit is specified and unit preservation is required, also impose the relation sending that unit to zero.

**Conclusion.** Every map $f:P\to N$ sending the defined compositions to addition, and preserving the unit when required, extends uniquely to a monoid homomorphism $M(P)\to N$.

**Proof.** The free commutative monoid gives a unique additive extension of $f$. It respects each composition relation exactly when $f(a)+f(b)=f(c)$ in that relation, and respects the unit relation exactly when the source unit maps to zero. Its kernel congruence therefore contains the congruence generated by all specified relations. It factors uniquely through the quotient.

Status: `MODEL-CONDITIONAL`. This construction can force commutativity and associativity, lose input direction and path dependence, compress a multi-output graph to one additive relation, conflate undefinedness and `StrictIncompat`, or collapse distinct TechCore classes upon group completion. For example, if $a\circ b=a$ and $a$ is identified with zero, the relation collapses $b$ to zero. The group completion $G(M(P))$ is therefore a coarse decategorification.

<a id="TCA6.20-T-0018"></a>

## TCA6.20-T-0018 · Five-gate fiber intersection for the domain of a partial operation

Whole-theorem Lean verification

**Assumptions**

Freeze the formal card, operation symbol, input sorts, and common base $B$. The gates check compatibility, constitutive use, actual generation, interface closure, and joint validation. Each certificate projection retains its input, interface graph, and boundary. The complete-witness contract is exactly compatibility of the five certificates at one common base point. Additional cross-certificate constraints must be encoded in the common base or lead to a separate appropriate subset of the fiber product. This statement assumes the complete fiber-product contract.

**Statement**

Fix an operation $\omega$. Let $B$ be the common base of input tuple, interface graph, and boundary, and represent the five gates by certificate maps $p_j:W_j\to B$. If the complete witness space is $W=\prod_{B,j=1}^{5}W_j$ and $D_j=p_j(W_j)$, then the domain projected to the common base is
$$
D_\omega=p(W)=\bigcap_{j=1}^5 D_j .
$$
For a specified base point $b$, the complete witness fiber is $\prod_{j=1}^5 p_j^{-1}(\{b\})$.

**Proof**

By definition,
$$
W=\{(w_1,\ldots,w_5)\in\textstyle\prod_jW_j:p_1(w_1)=\cdots=p_5(w_5)\}.
$$
The map $p$ sends the tuple to the shared projection. If $b\in p(W)$, a witness tuple projects to $b$ through each gate, so $b\in D_j$ for all $j$. Conversely, if $b$ belongs to all $D_j$, choose one certificate from each fiber $p_j^{-1}(\{b\})$. These five choices give a tuple at one common base point, hence a member of $W$ above $b$. This proves the equality pointwise. At fixed $b$, the definition identifies $p^{-1}(\{b\})$ with the ordinary product of the five fibers, which is empty if any participating fiber is empty.

<a id="TCA6.20-T-0019"></a>

## TCA6.20-T-0019 · Composition of forward certificate-preserving partial homomorphisms

Whole-theorem Lean verification

**Assumptions**

For each symbol $\omega:(c_1,\ldots,c_n)\to d$, a defined point of an algebra consists of an input tuple $\vec a$ and an eligible certificate $w$, with output $\omega^\mathcal A(\vec a,w)$. Forward certificate preservation means that for each source defined point $(\vec a,w)$ a target certificate $w'$ exists with $(f\vec a,w')$ defined for the same symbol and $f_d(\omega^\mathcal A(\vec a,w))=\omega^\mathcal B(f\vec a,w')$. The arrow consists of the sortwise maps. Certificate transport is a pointwise existence condition.

**Statement**

On a common many-sorted operation signature, if $f:\mathcal A\to\mathcal B$ and $g:\mathcal B\to\mathcal D$ are forward certificate-preserving partial homomorphisms, then their sortwise composite $g\circ f$ has the same property. Sortwise identities are such homomorphisms, so these maps form the arrows of a category.

**Proof**

Fix a source defined point $(\vec a,w)$. The property of $f$ gives $w'$ such that $\omega^\mathcal B(f\vec a,w')$ is defined and equals $f_d(\omega^\mathcal A(\vec a,w))$. Apply $g$ at this intermediate defined point. It gives a certificate $w''$ such that $\omega^\mathcal D(gf\vec a,w'')$ is defined and equals $g_d(\omega^\mathcal B(f\vec a,w'))$. Substitute the first identity to get
$$
(g_df_d)(\omega^\mathcal A(\vec a,w))=\omega^\mathcal D(gf\vec a,w'').
$$
The composite thus has the required certificate and preserves output. For an identity arrow, retain $w$ itself. Composition of the sortwise functions satisfies associativity and the two identity laws. Since identities and composites remain permitted arrows, these laws give the category.

<a id="TCA6.20-T-0020"></a>

## TCA6.20-T-0020 · Universal extension of valuations for locally well-formed specification terms

Whole-theorem Lean verification

**Assumptions**

The signature is a set-sized, finitary many-sorted signature. Variables are well-formed. For $\omega:(c_1,\ldots,c_n)\to d$, terms $t_i$ of the indicated sorts give the term $\omega(t_1,\ldots,t_n)$ of sort $d$ whenever its local port, color, and interface derivations pass. Rules are stable under legal term substitution. A source operation returns the composite whenever it remains well-formed. The target is a partial specification algebra of the same signature. Its interpretation has a unique value at each constructor-input tuple obtained recursively under $v$, including each well-formed nullary constant.

**Statement**

Let $T_\Xi^{\rm wf}(X)_c$ be the set of finite well-formed terms of sort $c$, generated from a family of sorted variables $X=(X_c)_c$ over a fixed specification signature. Fix a sort-preserving valuation $v:X\to U(\mathcal A)$. If the target interpretation is defined at every well-formed constructor reached under this valuation, there is a unique specification partial homomorphism $\widehat v:T_\Xi^{\rm wf}(X)\to\mathcal A$ extending $v$.

**Proof**

Use recursion on finite term height. Give a variable $x\in X_c$ the value $v_c(x)$. If a composite $t=\omega(t_1,\ldots,t_n)$ is well-formed, its children have lower height and already have values $a_i=\widehat v(t_i)$ of the correct sorts. By the target-definedness hypothesis at this valuation, $\omega^\mathcal A(a_1,\ldots,a_n)$ exists and is a unique value of sort $d$. Define $\widehat v(t)$ to be that value. If $n=0$, use the target's value for the constant directly. Structural induction covers every finite well-formed term. Each syntactic term has a fixed outer symbol and ordered children, so the map is single-valued. Its recursive definition at a defined source operation gives the partial homomorphism equality.

If $h$ is another extension, it agrees with $\widehat v$ on variables. Given agreement on $t_1,\ldots,t_n$, the homomorphism law gives
$$
h(\omega(\vec t))=\omega^\mathcal A(h(\vec t))
                =\omega^\mathcal A(\widehat v(\vec t))
                =\widehat v(\omega(\vec t)).
$$
Nullary terms are forced by the unique target constants as well. Induction yields agreement on every term, proving uniqueness.

<a id="TCA6.20-T-0022"></a>

## TCA6.20-T-0022 · Two descent criteria for partial operations on quotients

Whole-theorem Lean verification

**Assumptions.** Let $\omega:X\rightharpoonup Y$ be a partial operation. Let $q_X$ and $q_Y$ project inputs and outputs to their quotient classes. For a multi-input operation, $X$ is the tuple space and $q_X$ acts componentwise. The candidate output classes for an input class $s$ are the classes $q_Y\omega(x)$ for which $q_X(x)=s$ and $\omega(x)$ is defined.

**Statement.** In the existential interpretation, the quotient domain is $q_X(\operatorname{Dom}\omega)$. The quotient operation is well-defined on this domain iff all defined outputs from the same input class have the same output class. If definedness on the quotient must also reflect definedness at every original representative, the original domain must additionally be saturated along the fibers of $q_X$. Saturation together with equality of the classes of defined outputs is necessary and sufficient for this stronger interpretation.

**Proof.** The quotient graph collects every output class produced by a defined input in the given input class. It is the graph of a partial function exactly when any two such outputs agree as classes, which is the weak condition. The graph's domain is the image of the original domain. Reflection of definedness is therefore equivalent to $\operatorname{Dom}\omega=q_X^{-1}(q_X(\operatorname{Dom}\omega))$, precisely fiber saturation. Combining the two criteria gives the strong condition. For a counterexample, take equivalent inputs $a,b$ with the operation defined only at $a$. The existential quotient has a unique value, while quotient definedness does not imply original definedness at $b$.

<a id="TCA6.20-T-0024"></a>

## TCA6.20-T-0024 · Forward homomorphism factorization through an existential partial quotient

Whole-theorem Lean verification

**Assumptions**

Fix a many-sorted signature. Each symbol $\omega:(c_1,\ldots,c_n)\to d$ gives a single-valued partial function $\omega:\operatorname{Dom}\omega\subseteq\prod_i A_{c_i}\to A_d$. Where the original semantics uses certificates, the corresponding single-valued partial function is taken after ensuring certificate independence. Write $\vec a\sim_\theta\vec b$ for coordinatewise equivalence under the sortwise relations $\theta_c$, and $q_c$ for the respective quotient projections. A quotient operation is defined when at least one tuple of representatives is defined, and its output is the class of that representative's output. Weak output congruence makes the class independent of the defined representative chosen. Arrows preserve definedness and values forward.

**Statement**

Let $q:\mathcal A\to\mathcal A/\theta$ be the existential quotient defined using a defined representative whenever one exists, with $\theta$ satisfying weak output congruence. A forward partial homomorphism $f:\mathcal A\to\mathcal B$ has a unique forward factor $\bar f:\mathcal A/\theta\to\mathcal B$ satisfying $f=\bar f\circ q$ exactly when $\theta\subseteq\ker f$. For $\bar f$ to reflect domains as well, the precise extra condition is
$$
 \omega^\mathcal B(f\vec a)\downarrow
 \ \Longrightarrow\
 \exists\vec b\sim_\theta\vec a:\ \omega^\mathcal A(\vec b)\downarrow
$$
for each source representative tuple and each operation.

**Proof**

If the factor exists, $q_c(a)=q_c(b)$ forces $f_c(a)=f_c(b)$, proving $\theta_c\subseteq\ker f_c$. Conversely, define $\bar f_c([a])=f_c(a)$ sort by sort. The inclusion guarantees independence of representatives, and the map satisfies $f=\bar f q$ pointwise.

For forward preservation, suppose $\bar\omega([\vec a])$ is defined and choose $\vec b\sim_\theta\vec a$ with $\omega^\mathcal A(\vec b)$ defined. Then
$$
\bar f_d(\bar\omega([\vec a]))
=\bar f_d([\omega^\mathcal A(\vec b)])
=f_d(\omega^\mathcal A(\vec b))
=\omega^\mathcal B(f\vec b)
=\omega^\mathcal B(\bar f([\vec a])).
$$
The forward law for $f$ justifies the third equality and definedness of the target operation. The last equality follows from $\theta\subseteq\ker f$. Thus $\bar f$ is a forward partial homomorphism. Surjectivity of $q$ forces every factor to agree with $f(a)$ on each $[a]$, proving uniqueness. For reflection, definedness at $\bar f([\vec a])=f\vec a$ must imply that the quotient tuple $[\vec a]$ is defined. By the existential-domain convention, this is precisely existence of a defined source representative, giving the extra condition.

<a id="TCA6.20-T-0025"></a>

## TCA6.20-T-0025 · Arbitrary intersections of strong partial subalgebras and generated closure

Whole-theorem Lean verification

**Assumptions**

Fix a set-sized many-sorted ambient partial algebra $\mathcal A$. A sortwise subfamily $S=(S_c)$ is a strong partial subalgebra if every defined ambient operation with inputs in their respective $S_{c_i}$ returns an element of $S_d$, and its suboperation domain is exactly the ambient domain restricted to those inputs. Empty carriers are allowed subject to closure. Every defined nullary constant must be included. Define $\operatorname{Sg}(X)$ as the sortwise intersection of all strong partial subalgebras containing the sortwise subset family $X$.

**Statement**

Every sortwise intersection of strong partial subalgebras is a strong partial subalgebra. The operator $\operatorname{Sg}$ is extensive, monotone, and idempotent. It returns the least strong partial subalgebra containing $X$.

**Proof**

Let $(S^\alpha)_\alpha$ be a family of strong partial subalgebras and put $R_c=\bigcap_\alpha S^\alpha_c$ sortwise. Consider a defined ambient operation with inputs in $R$. Each $S^\alpha$ contains all inputs. Its closure therefore puts the output in every $S^\alpha_d$, hence in $R_d$. Assign to $R$ the ambient domain restricted to tuples of its inputs. Both conditions of a strong partial subalgebra hold. An empty intersection is the sortwise ambient algebra and also has the required property.

The family defining $\operatorname{Sg}(X)$ is nonempty because it contains the ambient algebra. Every member contains $X$, so their intersection does as well. The intersection is itself a strong partial subalgebra by the first argument and is included in every candidate. It is therefore the least one containing $X$. If $X\subseteq Y$, the candidate family for $Y$ is a subfamily of the one for $X$, giving $\operatorname{Sg}(X)\subseteq\operatorname{Sg}(Y)$. Since $\operatorname{Sg}(X)$ is already a strong partial subalgebra, it is a candidate when closing itself. Combining this inclusion with extensiveness gives $\operatorname{Sg}(\operatorname{Sg}(X))=\operatorname{Sg}(X)$.

<a id="TCA6.20-T-0026"></a>

## TCA6.20-T-0026 · Finite support of generated closure for finitary partial operations

Whole-theorem Lean verification

**Assumptions**

Fix a set-sized many-sorted ambient partial algebra $\mathcal A$. A sortwise subfamily $S=(S_c)$ is a strong partial subalgebra if every defined ambient operation with inputs in their respective $S_{c_i}$ returns an element of $S_d$, and its suboperation domain is exactly the ambient domain restricted to those inputs. Empty carriers are allowed subject to closure. Every defined nullary constant must be included. Define $\operatorname{Sg}(X)$ as the sortwise intersection of all strong partial subalgebras containing the sortwise subset family $X$. Every operation has finite arity. The carriers and the operation signature can be infinite.

**Statement**

If all ambient operations are finitary, then for every sortwise subset family $X$,
$$
 \operatorname{Sg}(X)
   =\bigcup_{\substack{F\subseteq X\\F\ {\rm finite}}}\operatorname{Sg}(F).
$$
Finiteness means finitely many elements counted over all sort labels. The union is sortwise. Every resulting element therefore belongs to a closure generated by a finite subset of the inputs.

**Proof**

For $F\subseteq X$, the strong partial subalgebra $\operatorname{Sg}(X)$ contains $F$, so the least such subalgebra $\operatorname{Sg}(F)$ lies inside $\operatorname{Sg}(X)$. Let $Y$ denote the union on the right. This gives $Y\subseteq\operatorname{Sg}(X)$. Each $x\in X$ belongs to $\operatorname{Sg}(\{x\})$, so $X\subseteq Y$.

Consider an ambient defined operation $\omega(y_1,\ldots,y_n)$ on inputs in $Y$. For every $y_i$ choose a finite $F_i\subseteq X$ with $y_i\in\operatorname{Sg}(F_i)$. Since $n$ is finite, $F=\bigcup_iF_i$ is finite. Monotonicity from the least-subalgebra property puts all $y_i$ in $\operatorname{Sg}(F)$. Its closure puts the output into $\operatorname{Sg}(F)\subseteq Y$. Use $F=\varnothing$ for a nullary operation. Giving $Y$ the restricted ambient domains makes it a strong partial subalgebra containing $X$. Consequently $\operatorname{Sg}(X)\subseteq Y$, which proves equality.

<a id="TCA6.20-T-0027"></a>

## TCA6.20-T-0027 · Contextual ideal generation and conditions for a Rees quotient

Reviewed mathematical proof

Given $X\subseteq T$, define

$$
\langle X\rangle_{\mathrm{ctx}}
=
\{C[x]:x\in X,\ C[x]\downarrow\}.
$$

**Conclusion A.** This is the least contextual ideal containing $X$.

**Proof.** The identity context gives $X\subseteq\langle X\rangle_{\mathrm{ctx}}$. Placing $C[x]$ into $D[-]$ gives the composite context $D[C[-]]$, so its value, whenever defined, belongs to the same set. Every contextual ideal containing $X$ contains all these values, which proves minimality.

**Conclusion B.** Suppose every sort $c$ has an absorbing element $0_c$ representing the collapsed class, with $0_c\in I_c$ for each collapsed component, and $I$ is a congruence-saturated sorted contextual ideal. Whenever a defined operation has an input in $I$, require its output to lie in the appropriate component of $I$. The sorted Rees relation collapses each $I_c$ to $0_c$ and makes each outside element a singleton. This relation is a strong partial congruence if and only if the operation domains are saturated under it.

**Proof.** Absorption supplies the weak congruence condition. If equivalent input tuples have a coordinate in $I$ and both operations are defined, both outputs lie in the same output-sort ideal class. If there is no such coordinate, the tuples agree coordinatewise, giving the same outputs. Strong partial congruence additionally requires equivalent tuples to agree in definedness. Adding domain saturation gives that condition, so AR-ST-05 constructs the Rees quotient. Conversely, definedness reflection by the strong Rees quotient implies domain saturation by TCA6.20-T-0022. For a counterexample to absorption implying saturation, collapse $I=\{a_0,a_1,b_0\}$ in a single sort and define a unary operation only by $f(a_0)=b_0$. The operation is absorbing on its defined ideal inputs, yet $a_0$ and $a_1$ have different original definedness. The existential weak quotient has a unique defined value on the collapsed class.

Status: A is `SAFE-THEOREM`. B is `SAFE-THEOREM / EXTRA-ZERO-STRUCTURE`.

<a id="TCA6.20-T-0028"></a>

## TCA6.20-T-0028 · Termination from a well-founded measure

Whole-theorem Lean verification

**Assumptions**

Let $T$ be the well-formed term set in a fixed domain and let $\to_R$ be the admissible rewrite relation on $T$. Fix a well-founded strict order $(W,\succ)$ and $\mu:T\to W$ such that $t\to_R u$ implies $\mu(t)\succ\mu(u)$.

**Statement**

Rewriting terminates on well-formed terms when every admissible step strictly decreases one common well-founded measure.

**Proof**

An infinite chain $t_0\to_R t_1\to_R\cdots$ would give $\mu(t_0)\succ\mu(t_1)\succ\cdots$, contrary to well-foundedness. Hence there is no infinite sequence of rewrite steps. Closure in the well-formed domain ensures that the measure is defined at every term of the hypothetical sequence.

<a id="TCA6.20-T-0029"></a>

## TCA6.20-T-0029 · Newman's lemma on a fixed partial domain

Whole-theorem Lean verification

**Assumptions**

Fix a well-formed domain $T$ and a rewrite relation $\to$ closed on it. Let $\to^*$ be its reflexive transitive closure and assume the strict descendant relation $\to^+$ is well-founded. Each one-step peak $u\leftarrow t\to v$ has a join $z$ in the domain.

**Statement**

A terminating and locally confluent rewrite relation on one well-formed domain is confluent.

**Proof**

Induct on the source term in the strict descendant order. Consider $u\leftarrow^*t\to^*v$. If either branch has length zero, the other endpoint is a join. Otherwise write the first steps $t\to u_1$ and $t\to v_1$. Local confluence gives $u_1\to^*z\leftarrow^*v_1$. At the smaller source $u_1$, induction joins $u$ and $z$ to $u'$. At $v_1$, induction joins $v$ and $z$ to $v'$. The term $z$ is also a strict descendant of $t$, because its path includes a first step. Apply induction once more to the peak from $z$ to $u',v'$. Its join joins $u,v$. Domain closure keeps every step within $T$.

<a id="TCA6.20-T-0030"></a>

## TCA6.20-T-0030 · The critical-pair criterion for the specified partial first-order rewriting systems

Reviewed mathematical proof

**Assumptions.**

1. $R$ is a finite many-sorted first-order left-linear term rewriting system.
2. Its rules are closed under substitutions and well-formed contexts, and preserve the domain.
3. Every critical pair arising from a nonvariable overlap is joinable.
4. Rewrites at parallel disjoint redexes preserve each other's definedness.

**Conclusion.** $R$ is locally confluent, and it is confluent if it also terminates.

**Proof.** Classify any one-step peak by the two redex positions. For the same position, the root overlap is an instance of a critical pair and joins by assumption 3. For strictly nested positions, extract the common substitution. A nonvariable overlap is a critical-pair instance. At a variable overlap, left linearity gives one occurrence of that variable on the outer left side. Rewriting it before the outer step gives an updated substitution. If the outer rewrite is taken first, reducing each residual copy of the same inner redex, or none if the variable is erased, reaches the same right-hand-side instance. Substitution and well-formed-context closure justify these instances. At disjoint positions, the two rewrite orders give the same term, with intermediate definedness ensured by assumption 4. Thus every one-step peak joins. AR-ST-12 gives confluence under termination.

Status: `SAFE-THEOREM / FIRST-ORDER-LEFT-LINEAR`. Interface graph rewriting, non-left-linear rules, and proof-dependent multivalued outputs require their own critical-overlap results.

<a id="TCA6.20-T-0031"></a>

## TCA6.20-T-0031 · Deciding conversion by normal forms of a convergent rewrite system

Reviewed mathematical proof

**Assumptions**

Fix one well-formed term domain. Rewriting preserves sorts and definedness, and is terminating and confluent. Conversion is the reflexive, symmetric, transitive closure of rewriting. For the algorithm, equality of finite terms is decidable and one can obtain a successor or determine there is none. To decide an external target relation, that relation must equal conversion.

**Statement**

Each term has one normal form $\operatorname{nf}(t)$. Two terms are convertible exactly when their normal forms agree. Effective successor selection and detecting irreducibility make conversion decidable.

**Proof**

Select a successor whenever one exists. Termination implies the chain ends at an irreducible term. If two irreducible descendants start at the same source, confluence gives a common descendant, and irreducibility forces equality. In one rewrite step both terms can reach the normal form of the target, so the normal form is invariant under every forward or reverse step and therefore under conversion. Conversely, two reductions to the same normal form give a conversion chain. The effective successor routine makes normalization executable. Equality of the outputs decides conversion.

<a id="TCA6.20-T-0032"></a>

## TCA6.20-T-0032 · Normal-form algebra is isomorphic to the presentation quotient

Reviewed mathematical proof

Under the assumptions of AR-ST-14, let

$$
\mathrm{NF}_R=\{t:t\text{ has no }R\text{-successor}\}.
$$

and define the partial operations on normal forms by

$$
\omega_{\mathrm{NF}}(n_1,\ldots,n_k)
:=
\operatorname{nf}_R(\omega(n_1,\ldots,n_k))
$$

whenever the original operation on the right is defined.

**Conclusion.** If $\leftrightarrow_R^*$ is a strong partial congruence, then

$$
T/{\leftrightarrow_R^*}
\cong
\mathrm{NF}_R
$$

as partial algebras.

**Proof.** Define

$$
\phi:[t]\mapsto\operatorname{nf}_R(t)
$$

It is well-defined and bijective by TCA6.20-T-0031 because every class contains exactly one normal form. On defined operations we have

$$
\begin{aligned}
\phi(\overline\omega([t_1],\ldots,[t_k]))
&=\phi([\omega(t_1,\ldots,t_k)])\\
&=\operatorname{nf}_R(\omega(t_1,\ldots,t_k))\\
&=\omega_{\mathrm{NF}}
(\operatorname{nf}_R(t_1),\ldots,\operatorname{nf}_R(t_k)).
\end{aligned}
$$

The last equality uses congruence to replace each input by its normal form without changing either definedness or the output class. Definedness is therefore also reflected, making the bijection an isomorphism of partial algebras.

Status: `SAFE-THEOREM`.

<a id="TCA6.20-T-0033"></a>

## TCA6.20-T-0033 · Existence of finite atomic decomposition under well-founded descent

Whole-theorem Lean verification

**Assumptions**

Under contract $\Xi$, an atom has no eligible nontrivial decomposition. Every non-atom has an eligible finite factor list whose recombination is legal under the same contract and returns the object. There is a fixed well-founded rank, and all factors in the chosen decomposition are strictly below their parent. The objects are eligible equivalence classes of actual TechCores. An admissible nontrivial decomposition has at least two factors, passes all five recombination gates, returns the original TechCore, and satisfies EssentialUse for each factor. Insertion of identity elements, duplicate tokens, or renaming that preserves TechCore identity alone does not count.

**Statement**

Each qualified object has a finite atomic decomposition tree under the given eligibility contract.

**Proof**

Induct on the rank of the root. An atom gives a one-node tree. For a non-atom choose an eligible factor list. Each factor has lower rank and hence, by induction, a finite atomic decomposition tree. Attach these trees to the root. There are finitely many factors and every subtree is finite. The resulting tree is finite and all leaves are atoms. Recombination certificates at all internal nodes refer to the same contract, making each step an eligible decomposition.

<a id="TCA6.20-T-0034"></a>

## TCA6.20-T-0034 · Uniqueness of the atomic multiset under coherent convergence modulo equivalence

Reviewed mathematical proof

**Assumptions**

Orient eligible factorization as rewriting and assume complete atomic forests are exactly the normal forms. Let $E$ be a coherence equivalence and assume the induced rewriting semantics is terminating and confluent modulo $E$. Its allowed permutations, associators, unit maps, and renamings that preserve TechCore identity preserve the multiplicity of each atomic class. Rewriting on the $E$-classes has a specified confluence semantics.

**Statement**

Any two complete atomic decomposition trees of an object have the same multiset of occurrences of atomic classes.

**Proof**

Take two complete trees for the same object. Both arise in finitely many steps and are normal modulo $E$. Confluence gives a common descendant class. Neither normal class has a strict successor, so the classes agree. Each generator of $E$ preserves the atomic multiset and the same invariance holds under inverse and composition. Thus the two trees have identical multiplicities of atomic classes.

<a id="TCA6.20-T-0035"></a>

## TCA6.20-T-0035 · Four-object rebracketing coherence from the pentagon

Reviewed mathematical proof

**Assumptions**

Let $\otimes$ be defined on all objects and contextual operations on both paths. On admissible triples take an invertible associator $\alpha_{a,b,c}:(a\otimes b)\otimes c\to a\otimes(b\otimes c)$. Assume the Mac Lane pentagon for this quadruple.

**Statement**

For a fixed quadruple, the two basic rebracketing paths from the left comb to the right comb yield the same map.

**Proof**

Suppress $\otimes$ in the tree labels. The two-step path $((ab)c)d\to(ab)(cd)\to a(b(cd))$ has composite $\alpha_{a,b,c\otimes d}\circ\alpha_{a\otimes b,c,d}$. The three-step path $((ab)c)d\to(a(bc))d\to a((bc)d)\to a(b(cd))$ has composite $(1_a\otimes\alpha_{b,c,d})\circ\alpha_{a,b\otimes c,d}\circ(\alpha_{a,b,c}\otimes1_d)$. The assumed pentagon is exactly equality of these composites. Invertibility gives the corresponding reversed comparison.

<a id="TCA6.20-T-0036"></a>

## TCA6.20-T-0036 · Universal property of the group completion of a commutative monoid

Reviewed mathematical proof

**Assumptions**

Let $M$ be a total commutative additive monoid with unit $0$. Put $(a,b)\sim(c,d)$ if some $e\in M$ satisfies $a+d+e=c+b+e$. Use componentwise addition on the quotient $G(M)$ of $M\times M$.

**Statement**

For every abelian group $H$ and monoid homomorphism $f:M\to H$, there is a unique group homomorphism $\bar f:G(M)\to H$ with $\bar f\circ\iota=f$, where $\iota(a)=[a,0]$.

**Proof**

Reflexivity uses $e=0$ and symmetry reverses the equality. Given also $c+q+v=p+d+v$, add the two equalities and regroup to get $a+q+w=p+b+w$ for $w=c+d+e+v$. This proves transitivity. Adding two witnessing equalities gives a witness for the sum of pairs, so addition descends. The unit is $[0,0]$ and $[b,a]$ is inverse to $[a,b]$ since $(a+b,b+a)\sim(0,0)$. Thus the quotient is an abelian group and $\iota$ preserves addition.

Define $\bar f([a,b])=f(a)-f(b)$. For equivalent pairs, cancel the term $f(e)$ in $H$ to see their differences agree. Taking differences componentwise shows additivity and $\bar f([a,0])=f(a)$. Every class is $[a,0]-[b,0]$, so any extension must take that class to $f(a)-f(b)$. This proves uniqueness.

<a id="TCA6.20-T-0037"></a>

## TCA6.20-T-0037 · Group completion of homogeneous scalar fusion

Reviewed mathematical proof

**Assumptions**

Use $A\oplus_\lambda B=A+B+\lambda AB$ on $\mathbb R_{\ge0}$. The group completion is the quotient of pairs under $(a,b)\sim(c,d)$ when some $e$ satisfies $a\oplus d\oplus e=c\oplus b\oplus e$.

**Statement**

For $\lambda>0$, the group completion of nonnegative homogeneous scalar fusion is isomorphic to $(\mathbb R,+)$, with $\iota(A)$ represented by $\log(1+\lambda A)$.

**Proof**

Expansion gives $1+\lambda(A\oplus_\lambda B)=(1+\lambda A)(1+\lambda B)$. Hence $\psi(A)=\log(1+\lambda A)$ sends fusion to addition. It is a bijection of the nonnegative ray onto itself with inverse $(e^x-1)/\lambda$, which also establishes the monoid laws. Send a pair class to $\psi(a)-\psi(b)$. Cancellation in nonnegative real addition means equality of differences holds exactly when $\psi(a)+\psi(d)=\psi(c)+\psi(b)$, equivalent to pair equivalence. The map is well-defined, injective, and takes componentwise sums to sums of differences. Every real $x$ is $\max(x,0)-\max(-x,0)$, so the map is onto. The value on $[A,0]$ is $\psi(A)$.

<a id="TCA6.20-T-0043"></a>

## TCA6.20-T-0043 · Formal novelty under regional fusion

Whole-theorem Lean verification

**Assumptions**

The regional specification sets $A_1,A_2$ have qualified 04B embeddings $j_1,j_2$ into one fixed closure contract $Cl$. A witness shows $z\in Cl(j_1A_1\cup j_2A_2)$ and $z\notin Cl(j_1A_1)\cup Cl(j_2A_2)$.

**Statement**

$Cl(j_1A_1)\cup Cl(j_2A_2)\subsetneq Cl(j_1A_1\cup j_2A_2)$, so $z$ is formally novel under this contract.

**Proof**

Monotonicity puts each separate closure inside the combined closure. The witness $z$ makes the inclusion strict. Preserve the closure-card hash, the hash of $z$, both source hashes, and the derivation log. For the boundary example, take one seed $a$ in one region and one seed $b$ in the other. Their unique compatible specification composes to $z$, yet the implementation stops for lack of power. The formal witness remains while qualified actual generation fails. The formal claim alone gives no numerical superadditivity, economic growth, or improvement under $T_0$.

<a id="TCA6.20-T-0049"></a>

## TCA6.20-T-0049 · Monotonicity of fixed weighted hyperedge certificates

Whole-theorem Lean verification

**Assumptions**

Fix finitely many certificate hyperedges $H$, each with fixed nonnegative weight $w_H$ and port eligibility $p_H\in\{0,1\}$ independent of the invoked set $A$. Let $Q^{cert}(A)=\sum_H w_Hp_H\mathbf1_{\{H\subseteq A\}}$.

**Statement**

For $A\subseteq B$, $Q^{cert}(A)\le Q^{cert}(B)$.

**Proof**

If a fixed $H$ is contained in $A$, it is contained in $B$. Thus each indicator is nondecreasing. Multiplication by a fixed nonnegative weight and summation preserve this inequality. If the port test for $H=\{a\}$ passes at $A=\{a\}$ and fails at $B=\{a,b\}$, eligibility depending on the invoked set can instead lower the value. Actual budgets and event kernels still determine qualified actual generation separately.

<a id="TCA6.20-T-0050"></a>

## TCA6.20-T-0050 · Supermodularity of fixed weighted hyperedge certificates

Whole-theorem Lean verification

**Assumptions**

Fix finitely many certificate hyperedges $H$, each with fixed nonnegative weight $w_H$ and port eligibility $p_H\in\{0,1\}$ independent of the invoked set $A$. Let $Q^{cert}(A)=\sum_H w_Hp_H\mathbf1_{\{H\subseteq A\}}$.

**Statement**

$Q^{cert}(A)+Q^{cert}(B)\le Q^{cert}(A\cup B)+Q^{cert}(A\cap B)$.

**Proof**

If $H$ is contained in both sets the two indicator sums are both two. If it is contained in exactly one, only the union contains it on the right, and both sums are one. Otherwise the left side is zero and the right side is nonnegative. Multiply by the fixed nonnegative weights and sum. With a single negative-weight edge $H=\{a,b\}$ of weight $-1$ and the two singleton sets, the inequality would read $0\le-1$. Set-dependent ports, dynamic costs, relabeling after outcomes, and capacity feedback require their own treatment. A larger certificate value does not identify actual generation, qualified new-TechCore intensities, economic output, or survival FSD. Actual entries need a specification, physical realization and occurrence, verification, and deduplication.

<a id="TCA6.20-T-0056"></a>

## TCA6.20-T-0056 · Instantaneous safety and the viability kernel

Reviewed mathematical proof

**Assumptions**

Fix the admissible controls, state dynamics, and instantaneous safe set $K$. The viability kernel consists of those initial states admitting a control that keeps the entire stated horizon or all future time inside $K$. The horizon includes its initial time.

**Statement**

The viability kernel is contained in $K$, and the inclusion can be strict.

**Proof**

Every viable initial state lies in $K$ at the initial time, proving inclusion. With no control, $b'=-1$, and $K=\{b>0\}$, the state $b(0)=1$ is safe initially but exits $K$ at time one. It is outside the viability kernel for all future time or for any specified horizon including that exit. The result is relative to the fixed boundary and control set.

<a id="TCA6.20-T-0062"></a>

## TCA6.20-T-0062 · Arbitrary intersections of closed sets on a fixed card are closed

Whole-theorem Lean verification

**Assumptions**

Fix a set-valued working domain $K$ and a common closure card's family $\mathcal O$ of finitary partial operations of positive arity. For $o\in\mathcal O$, its arity is $n_o$, its domain is $D_o\subseteq K^{n_o}$, and its values lie in $K$. A subset $A\subseteq K$ is closed if $o(\vec x)\in A$ for every $o$ and every $\vec x\in A^{n_o}\cap D_o$. For descent from a presentation to a quotient, require the domain to be saturated under equivalent input tuples and legal outputs to remain in the same equivalence class. These conditions make the quotient operations well defined.

**Statement**

For every set-indexed family $(A_i)_{i\in I}$ of sets closed on the same card, $\bigcap_{i\in I}A_i$ is closed. The empty intersection is $K$.

**Proof**

Put $A=\{x\in K:\forall i\in I,\ x\in A_i\}$. Take any $o$ and $\vec x\in A^{n_o}\cap D_o$. For each $i\in I$, every input belongs to $A_i$ and the common legal operation yields $o(\vec x)\in A_i$. This holds for every $i$, so the output is in $A$. If $I=\varnothing$, then $A=K$ and every legal output is still in $K$.

<a id="TCA6.20-T-0063"></a>

## TCA6.20-T-0063 · The three laws of a fixed closure operator

Whole-theorem Lean verification

**Assumptions**

Fix a set-valued working domain $K$ and a common closure card's family $\mathcal O$ of finitary partial operations of positive arity. For $o\in\mathcal O$, its arity is $n_o$, its domain is $D_o\subseteq K^{n_o}$, and its values lie in $K$. A subset $A\subseteq K$ is closed if $o(\vec x)\in A$ for every $o$ and every $\vec x\in A^{n_o}\cap D_o$. For descent from a presentation to a quotient, require the domain to be saturated under equivalent input tuples and legal outputs to remain in the same equivalence class. These conditions make the quotient operations well defined.

Write $\mathfrak C$ for the family of closed sets. Let $C(S)=\bigcap\{A\in\mathfrak C:S\subseteq A\}$. The candidate family is nonempty since $K$ is closed. An intersection of closed sets is closed: every legal tuple in the intersection lies in each member, so its output lies in each member. Take the empty intersection to be $K$. Thus $C(S)$ is the least closed set containing $S$.

**Statement**

$S\subseteq C(S)$; if $S_1\subseteq S_2$ then $C(S_1)\subseteq C(S_2)$; and $C(C(S))=C(S)$.

**Proof**

Every candidate contains the seed $S$, so their intersection contains $S$. If $S_1\subseteq S_2$, then the closed set $C(S_2)$ contains $S_1$, giving $C(S_1)\subseteq C(S_2)$ by minimality. Using $C(S)$ as seed, extensivity gives $C(S)\subseteq C(C(S))$. Since $C(S)$ is itself closed, minimality gives the reverse inclusion, hence equality.

<a id="TCA6.20-T-0064"></a>

## TCA6.20-T-0064 · The complete lattice of closed sets and its rooted subfamily

Whole-theorem Lean verification

**Assumptions**

Fix a set-valued working domain $K$ and a common closure card's family $\mathcal O$ of finitary partial operations of positive arity. For $o\in\mathcal O$, its arity is $n_o$, its domain is $D_o\subseteq K^{n_o}$, and its values lie in $K$. A subset $A\subseteq K$ is closed if $o(\vec x)\in A$ for every $o$ and every $\vec x\in A^{n_o}\cap D_o$. For descent from a presentation to a quotient, require the domain to be saturated under equivalent input tuples and legal outputs to remain in the same equivalence class. These conditions make the quotient operations well defined.

Write $\mathfrak C$ for the family of closed sets. Let $C(S)=\bigcap\{A\in\mathfrak C:S\subseteq A\}$. The candidate family is nonempty since $K$ is closed. An intersection of closed sets is closed: every legal tuple in the intersection lies in each member, so its output lies in each member. Take the empty intersection to be $K$. Thus $C(S)$ is the least closed set containing $S$.

**Statement**

On a fixed set-valued card, $(\mathfrak C,\subseteq)$ is a complete lattice with meet $\bigcap_i A_i$ and join $C(\bigcup_i A_i)$ for each set-indexed family. For a fixed $\kappa_0\in K$, closed sets containing $\kappa_0$ also form a complete lattice, with bottom $C(\{\kappa_0\})$.

**Proof**

The intersection is closed and lies in each $A_i$. Any common lower bound is contained in that intersection, which is therefore the greatest lower bound. The closure of the union is closed and contains each $A_i$. Any common closed upper bound contains the union and therefore contains its closure by minimality. Thus this closure is the least upper bound. The empty meet is $K$, and closure of the empty union, $C(\varnothing)$, is the bottom.

In the rooted subfamily a nonempty intersection contains the root, as does the empty meet $K$. The union of any nonempty family contains the root, so its closure does as well. The least rooted upper bound for the empty family is $C(\{\kappa_0\})$. Every rooted join can be written as $C(\{\kappa_0\}\cup\bigcup_i A_i)$.

<a id="TCA6.20-T-0068"></a>

## TCA6.20-T-0068 · Exact condition for strict closure growth under seed addition

Whole-theorem Lean verification

**Assumptions**

Fix a set-valued working domain $K$ and a common closure card's family $\mathcal O$ of finitary partial operations of positive arity. For $o\in\mathcal O$, its arity is $n_o$, its domain is $D_o\subseteq K^{n_o}$, and its values lie in $K$. A subset $A\subseteq K$ is closed if $o(\vec x)\in A$ for every $o$ and every $\vec x\in A^{n_o}\cap D_o$. For descent from a presentation to a quotient, require the domain to be saturated under equivalent input tuples and legal outputs to remain in the same equivalence class. These conditions make the quotient operations well defined.

Write $\mathfrak C$ for the family of closed sets. Let $C(S)=\bigcap\{A\in\mathfrak C:S\subseteq A\}$. The candidate family is nonempty since $K$ is closed. An intersection of closed sets is closed: every legal tuple in the intersection lies in each member, so its output lies in each member. Take the empty intersection to be $K$. Thus $C(S)$ is the least closed set containing $S$.

**Statement**

For every $S\subseteq K$ and $\eta\in K$, $C(S)\subsetneq C(S\cup\{\eta\})$ if and only if $\eta\notin C(S)$.

**Proof**

As $S\subseteq S\cup\{\eta\}$, the least closed superset of the larger seed is a closed superset of the old one, so $C(S)\subseteq C(S\cup\{\eta\})$. If $\eta\notin C(S)$, extensivity makes $\eta\in C(S\cup\{\eta\})$, giving strict inclusion. If $\eta\in C(S)$, then $C(S)$ is already a closed set containing the enlarged seed. Minimality gives $C(S\cup\{\eta\})\subseteq C(S)$, hence equality. This gives the converse.

<a id="TCA6.20-T-0069"></a>

## TCA6.20-T-0069 · Adding an already derivable seed leaves closure unchanged

Whole-theorem Lean verification

**Assumptions**

Fix a set-valued working domain $K$ and a common closure card's family $\mathcal O$ of finitary partial operations of positive arity. For $o\in\mathcal O$, its arity is $n_o$, its domain is $D_o\subseteq K^{n_o}$, and its values lie in $K$. A subset $A\subseteq K$ is closed if $o(\vec x)\in A$ for every $o$ and every $\vec x\in A^{n_o}\cap D_o$. For descent from a presentation to a quotient, require the domain to be saturated under equivalent input tuples and legal outputs to remain in the same equivalence class. These conditions make the quotient operations well defined.

Write $\mathfrak C$ for the family of closed sets. Let $C(S)=\bigcap\{A\in\mathfrak C:S\subseteq A\}$. The candidate family is nonempty since $K$ is closed. An intersection of closed sets is closed: every legal tuple in the intersection lies in each member, so its output lies in each member. Take the empty intersection to be $K$. Thus $C(S)$ is the least closed set containing $S$.

**Statement**

For $S\subseteq K$ and $\eta\in C(S)$, $C(S\cup\{\eta\})=C(S)$.

**Proof**

Since $S\subseteq S\cup\{\eta\}$, every closed set containing the enlarged seed also contains $S$. Minimality gives $C(S)\subseteq C(S\cup\{\eta\})$. Extensivity gives $S\subseteq C(S)$, and $\eta\in C(S)$ by hypothesis. Thus $C(S)$ is itself a closed set containing the enlarged seed, giving the reverse inclusion by minimality. The two inclusions give equality.

<a id="TCA6.20-T-0071"></a>

## TCA6.20-T-0071 · Supermodularity of a fixed static interface-certificate score

Whole-theorem Lean verification

**Assumptions**

Fix the certificate hypergraph $\mathcal H\subseteq\mathcal P(N)\setminus\{\varnothing\}$ and fixed finite nonnegative real weights $w_H$ before observing outcomes. Hold identity, compatibility, strict incompatibility, essential use, boundary, and certificate deduplication fixed across the comparison. The version and the pre-outcome certificate assessment are fixed as well.

**Statement**

On the finite ground set $N$, the function $F(A)=\sum_{H\in\mathcal H,\,H\subseteq A}w_H$ is supermodular. Equivalently, for $A\subseteq B\subseteq N$ and $x\in N\setminus B$, $\Delta_xF(A)\le\Delta_xF(B)$, where $\Delta_xF(S)=F(S\cup\{x\})-F(S)$.

**Proof**

If $x\notin S$, every certificate already contained in $S$ cancels in the difference. A certificate enters precisely when it contains $x$ and $H\setminus\{x\}\subseteq S$. Thus
$$
\Delta_xF(S)=\sum_{H\in\mathcal H:\,x\in H,\ H\setminus\{x\}\subseteq S}w_H.
$$
For $A\subseteq B$, the first index family is contained in the second. Nonnegative weights give the marginal inequality. For the set-function form, enumerate $U\setminus V$ for any $U,V\subseteq N$. Add its elements successively to prefixes beginning at $U\cap V$ and at $V$. Each former prefix is contained in the latter, so summing the marginal inequalities gives $F(U)-F(U\cap V)\le F(U\cup V)-F(V)$.

<a id="TCA6.20-T-0073"></a>

## TCA6.20-T-0073 · Seed cardinality determines neither closure nor actual reachability

Whole-theorem Lean verification

**Assumptions**

Take $K=\{a,b,c\}$, with the sole formal partial operation $o:\operatorname{Dom}(o)=\{a\}\to K$, given by $o(a)=c$ and undefined at $b,c$. Let $S=\{a\}$ and $T=\{b\}$. Closure is the least rule-closed superset of the seed. For an execution countermodel, the two initial TechCore inventories are the singleton sets $\{a\}$ and $\{b\}$, respectively, have one unit of resource, and may take at most one step. The action producing $c$ is available only with $a$ and spends the unit. Inaction is allowed and has the common outcome symbol $z_0\ne c$.

**Statement**

There are equal-cardinality seeds $S,T$ on one fixed card with different closures and different closure sizes. In an execution model with the same resources and horizon, equal-cardinality initial sets of TechCores can also yield different reachable outcome sets.

**Proof**

Any closed set containing $a$ must contain $c$ by the only rule. The set $\{a,c\}$ itself is closed, so $C(S)=\{a,c\}$. The only rule is inapplicable at $b$, so $\{b\}$ is closed and $C(T)=\{b\}$. Both seeds are singletons, yet the closure cardinalities are two and one.

With $a$, an executable path can choose inaction or legally spend the unit to obtain $c$, giving reachable outcomes $\{z_0,c\}$. With $b$, the only eligible path is inaction, giving $\{z_0\}$. This is the required counterexample under a common budget and horizon.

<a id="TCA6.20-T-0074"></a>

## TCA6.20-T-0074 · Monotonicity in the composition horizon

Reviewed mathematical proof

**Assumptions**

Fix the initial state $z$, disturbance $u$, and the same transition and resource contract. Composition reachability uses at most $h$ actual transitions, each satisfying the compatibility, composition specification, actual TechCore composition, essential use, and TechCore-equivalence deduplication requirements, with costs, queues, reliability and collisions accounted for. Zero-step reachability is allowed. The original statement also allows holding in place, which is dispensable for an at-most horizon.

**Statement**

$\mathfrak C^{\rm cur}(z,u)\subseteq\mathfrak C^{\rm comb}_h(z,u)\subseteq\mathfrak C^{\rm comb}_{h+1}(z,u)$. An exactly-$h$ interpretation requires a valid holding or equivalent padding condition for the corresponding inclusions.

**Proof**

The zero-step path puts $z$ into the reachable set. Taking the union of current capability sets at all reachable states and then its downward closure therefore includes $\mathfrak C^{\rm cur}(z,u)$. Every path of at most $h$ steps is also of at most $h+1$ steps, and unions and downward closure preserve inclusion. For an exact-step counterexample, let the only action carry a safe initial state $a$ to an unsafe state $b$ and disallow holding. The safe zero-step path exists, whereas the safe one-step path does not. The inclusions concern capability among the allowed choices. Actual states under compulsory resource consumption require their own transition accounting.

<a id="TCA6.20-T-0092"></a>

## TCA6.20-T-0092 · Adding one TechCore type with multiple effective copy states

Whole-theorem Lean verification

**Assumptions**

Use the complete, fully separable counting model of CMX-ST-12 with no further collisions in the effective quotient. On the same frozen boundary let $A_m$ be the size of the nonempty theoretical envelope for the old $m$ types. An independent new type has $e_{m+1}$ positive effective copy states. They are distinguishable in the effective quotient, and each can combine with every admissible old choice.

**Statement**

Then $A_{m+1}+1=(A_m+1)(1+e_{m+1})$, so $A_{m+1}-A_m=e_{m+1}(A_m+1)$. If $e_{m+1}=1$, then $A_{m+1}=2A_m+1$ for the nonempty count, and $\bar A_{m+1}=2\bar A_m$ including the empty combination. Multiple positive effective states give a multiplier above two in the count including the empty state.

**Proof**

In this model every new combination corresponds to a unique pair. Its first coordinate is an old combination, including the empty one, and its second is the zero state or a positive effective state of the new type. Full separability gives surjectivity, and the absence of additional collisions gives injectivity. Counting pairs gives $(A_m+1)(1+e_{m+1})$ with exactly one empty combination. Remove it and subtract $A_m$ to obtain the increment. Substitution of $e_{m+1}=1$ gives the doubling case, while $e_{m+1}>1$ gives the greater multiplier.

<a id="TCA6.20-T-0093"></a>

## TCA6.20-T-0093 · Combination increment from one extra copy-budget layer of an existing type

Whole-theorem Lean verification

**Assumptions**

Use the fully separable model with the same frozen equivalence and boundary. Existing type $i$ has copy budget $B_i$ and $e_i(B_i)$ positive effective states. Change that budget alone to $B_i+1$, with the other positive state counts $e_j$ fixed.

**Statement**

$\Delta_i A_{\max}=[e_i(B_i+1)-e_i(B_i)]\prod_{j\ne i}(1+e_j)$. If the new layer is equivalent to an old state the increment is zero. If it produces one new effective state, it opens $\prod_{j\ne i}(1+e_j)$ formal combination opportunities.

**Proof**

The old and new theoretical envelope sizes including the empty state are $(1+e_i(B_i))P$ and $(1+e_i(B_i+1))P$, with $P=\prod_{j\ne i}(1+e_j)$. Full separability lets each other type's effective state or zero state combine independently with the choice for type $i$, with distinct outcomes in the counted quotient. Subtraction cancels the constants, and removing the same empty state on both sides leaves the formula unchanged. With equivalence and boundary fixed, a new state in an old class adds no quotient class. One new class pairs once with each of the $P$ choices for the other types.

<a id="TCA6.20-T-0095"></a>

## TCA6.20-T-0095 · Universal property of the free commutative monoid

Whole-theorem Lean verification

**Assumptions**

Let $E$ be the generator set and $\mathsf{Mult}(E)=\mathbb N_0^{(E)}$ the pointwise additive monoid of finite-support natural multiplicities. Let $\delta_a$ be the vector with coefficient one at $a$ and zero elsewhere. Take any commutative monoid $M$ and map $f:E\to M$.

**Statement**

There is a unique homomorphism $\widehat f:\mathsf{Mult}(E)\to M$ with $\widehat f(\delta_a)=f(a)$. Its value is $\widehat f(\mathbf n)=\sum_{a\in\operatorname{supp}\mathbf n}n_a f(a)$, where $n_a f(a)$ is repeated addition.

**Proof**

The support is finite, associativity and commutativity make the sum independent of order, and the empty sum is the identity of $M$. Extend by zeros on the finite union of the supports for $\mathbf n$ and $\mathbf m$. The identity $(n_a+m_a)f(a)=n_a f(a)+m_a f(a)$ and commutation of the summands give $\widehat f(\mathbf n+\mathbf m)=\widehat f(\mathbf n)+\widehat f(\mathbf m)$. A unit multiplicity has value $f(a)$. Every homomorphism with those unit values must have the displayed formula since $\mathbf n=\sum_a n_a\delta_a$. This proves uniqueness. Application to an actual cost or port load requires that quantity to be additive.

<a id="TCA6.20-T-0098"></a>

## TCA6.20-T-0098 · Burnside's formula for the number of unlabeled specifications

Whole-theorem Lean verification

**Assumptions**

Let a finite group $G$ act on a finite set $X$ of eligible configurations, preserving eligibility. Put $\operatorname{Fix}(g)=\{x\in X:gx=x\}$.

**Statement**

The number of unlabeled specification orbits is $|X/G|=|G|^{-1}\sum_{g\in G}|\operatorname{Fix}(g)|$. Correspondence with actual output TechCores also depends on configuration conditions, realized generation paths and collisions of TechCore identity.

**Proof**

Count $A=\{(g,x)\in G\times X:gx=x\}$ in two ways. Fixing $g$ gives $|A|=\sum_g|\operatorname{Fix}(g)|$. Fixing $x$ gives $|\operatorname{Stab}(x)|$ choices of $g$. The bijection between stabilizer cosets and the orbit $O$ of $x$ gives $|\operatorname{Stab}(x)|=|G|/|O|$. Hence each orbit contributes exactly $|G|$ to $|A|$. Divide by $|G|$ to prove the formula. Distinct orbits can produce the same output TechCore, and an orbit can have several actual outputs when the specification leaves continuous parameters or process branches open.

<a id="TCA6.20-T-0099"></a>

## TCA6.20-T-0099 · Finiteness of the minimal multiplicity antichain

Whole-theorem Lean verification

**Assumptions**

Use finitely many type dimensions $m<\infty$ and the coordinatewise order on $\mathbb N_0^m$. Let $\mathcal N_\chi(\kappa)$ be the nonempty set of multiplicity vectors realizing output TechCore $\kappa$ under the fixed criterion $\chi$.

**Statement**

$\mathbb N_0^m$ is well-quasi-ordered. Hence the minimal vectors of $\mathcal N_\chi(\kappa)$ form a finite antichain, which can have several elements.

**Proof**

An infinite sequence of natural numbers has a constant infinite subsequence if one value occurs infinitely often. Otherwise any finite range contains only finitely many terms, so one can successively choose a strictly increasing infinite subsequence. Apply this selection to each of the finitely many coordinates in turn. Taking a further subsequence preserves all earlier nondecreasing coordinates. In the final subsequence, every earlier term is coordinatewise at most every later term. This proves the well-quasi-order. Two distinct minimal elements cannot be comparable, so they cannot form an infinite set. Every vector also lies above a minimal one, since following strictly smaller vectors strictly reduces the sum of coordinates. The set $\{(2,0),(0,3)\}$ is a possible minimal set. With infinitely many types, the distinct unit vectors give an infinite antichain.

<a id="TCA6.20-T-0101"></a>

## TCA6.20-T-0101 · Ultimate periodicity of a finite contextual quotient

Whole-theorem Lean verification

**Assumptions**

Fix the admissible one-hole contexts and their domain, output TechCore class, failure, necessity and resource responses. Copy counts are contextually equivalent under ∼ if their responses agree in every such context. Admissible contexts are closed under adding a fixed number of copies and admissible substitution. For any admissible C and t≥0, the shifted context C_t[u]=C[u+t] is therefore admissible. Assume ℕ₀/∼ is finite.

**Statement**

There exist r₀≥0 and p≥1 such that n∼n+p for every n≥r₀.

**Proof**

If r∼s, test r and s in C_t for each admissible C. The responses of C[r+t] and C[s+t] agree, so r+t∼s+t and ∼ is an additive congruence. The infinite sequence [0],[1],… in the finite quotient contains [r]=[s] with r<s. By the additive congruence, [r+t]=[s+t] for every t≥0. Put r₀=r and p=s−r. Every n≥r can be written r+t, so [n]=[n+p]. The period concerns the responses under the frozen contexts, and raw copy counts may still increase.

<a id="TCA6.20-T-0103"></a>

## TCA6.20-T-0103 · Product counting of effective copy states

Whole-theorem Lean verification

**Assumptions**

There are m basic TechCore types, with e_i positive effective states in type i relative to its zero-copy baseline. In the frozen fully separable model, joint equivalence is exactly coordinatewise equivalence. Every nonzero state tuple is feasible and gives one output TechCore class, distinct nonzero tuples give distinct classes, and role graphs give no further outputs at a fixed state. The all-zero tuple alone corresponds to the empty baseline.

**Statement**

The count including the empty state is ∏_i(1+e_i), and the nonempty count is ∏_i(1+e_i)−1. If all e_i=1, the nonempty count is 2^m−1. If the counts 0,…,B_i each give distinct effective states in every type i, then e_i=B_i and the nonempty count is ∏_i(B_i+1)−1.

**Proof**

Coordinate i has one zero state and e_i positive states. The product of these choices enumerates the joint effective states by separability. Feasibility, single-valuedness, absence of collisions and absence of further role outputs make the nonzero tuples correspond bijectively to nonempty output classes. Multiply the coordinate counts and remove the unique all-zero tuple for the nonempty count. The two cases follow by substitution.

<a id="TCA6.20-T-0104"></a>

## TCA6.20-T-0104 · The exact marginal count from one more copy of an existing type

Whole-theorem Lean verification

**Assumptions**

Fix the TechCore card χ, total resource ceiling R and at-most copy budget B. Raise coordinate i by one, keeping old witnesses and their output identities unchanged. Let W_old be the old witnesses and W_new the witnesses newly admitted by the increase. The output TechCore class map is π_χ, and the output sets are finite.

**Statement**

The marginal count is Δ_iQ_χ^K=|π_χ(W_new)∖π_χ(W_old)|≥0. It can be zero, one or greater than one.

**Proof**

The expanded witness set contains the old set and splits into it and the new layer. Its image is the union of their images. Removing the old count leaves precisely those new-image classes outside the old image. An empty or entirely colliding layer adds zero. Exactly one unseen class adds one. Distinct admissible role graphs can produce several such classes at the same new count. The extra copy itself belongs to the existing TechCore type, so it does not contribute a separate mandatory increment.

<a id="TCA6.20-T-0108"></a>

## TCA6.20-T-0108 · Four representations of a hereditary eligibility family

Reviewed mathematical proof

**Assumptions**

On a finite set V, freeze an eligibility family F⊆2^V that contains ∅ and is closed under taking subsets. Fix a coefficient field k and the constant coefficient group in use. For a nonconstant cellular sheaf also supply objects on the faces and coherent structure maps.

**Statement**

The eligibility family uniquely determines the minimal forbidden antichain, its Stanley–Reisner ideal and an abstract simplicial complex. The complex supports homology with the specified coefficients, or a cellular sheaf satisfying the separate sheaf conditions.

**Proof**

Finiteness gives an inclusion-minimal nonface inside every nonface. Heredity makes every superset of a minimal nonface forbidden. Thus the nonfaces are exactly the upward closure of their unique minimal antichain. For each minimal nonface N take the squarefree monomial x_N=∏_{i∈N}x_i. The ideal I_F they generate contains a monomial precisely when its support contains an N, so it uniquely encodes the forbidden supports. Containing ∅ and being downward closed make F a finite abstract simplicial complex, from which constant-coefficient homology is available. Nonconstant sheaves require coherent face maps separately. Taking the downward closure of a nonhereditary actual readout provides only a proxy complex.

<a id="TCA6.20-T-0110"></a>

## TCA6.20-T-0110 · Alexander duality encodes minimal deletions hitting every minimal nonface

Reviewed mathematical proof

**Assumptions**

Fix a finite eligibility complex Δ on V that contains ∅ and is hereditary. Let N(Δ) be its hypergraph of inclusion-minimal nonfaces. Starting from all of V, regard a deletion as successful when its complement is a face.

**Statement**

The Alexander dual ideal is I_Δ^∨=∩_{N∈N(Δ)}(x_i:i∈N). Its minimal squarefree monomial generators x_C correspond bijectively to inclusion-minimal deletion sets C that hit every minimal nonface. The smallest deletion cardinality is the least generator degree.

**Proof**

The squarefree monomial x_C belongs to (x_i:i∈N) exactly when C∩N≠∅. Membership in the intersection therefore means hitting every minimal nonface. By finite heredity, V∖C is a face precisely when it contains no minimal nonface, equivalently when C hits each one. Divisibility-minimal generators correspond to inclusion-minimal hitting sets. Taking the minimum degree gives minimum cardinality. If no deletion is required, the generator 1 corresponds to the empty deletion. Physical failure or cost interpretations require a separately established bridge.

<a id="TCA6.20-T-0111"></a>

## TCA6.20-T-0111 · Small treewidth makes counting tractable while the number of feasible supports can be exponential

Reviewed mathematical proof

**Assumptions**

Fix a finite conflict graph whose feasible supports are independent sets, with a given nice tree decomposition of width t. In the finite-domain extension assume variable domains of size at most q and that each constraint scope is contained in a bag.

**Statement**

Independent sets admit exact dynamic programming with at most 2^{t+1} table states per bag. The finite-domain CSP extension uses at most q^{t+1} states per bag. Treewidth zero is compatible with 2^n feasible supports on n vertices.

**Proof**

A table records the number of feasible choices in a processed subtree conditional on the selected vertices in its bag. The empty leaf counts one. Introducing a vertex tests its selection and bag conflicts. Forgetting it sums over its two choices. At a join fix the same bag choice and multiply the two subtree counts. The running-intersection property and edge coverage guarantee a forgotten vertex need not be revisited. For a CSP use bag assignments and test each constraint locally in one bag containing its scope. The empty-root entry gives the total, with encoding and arithmetic cost accounted for separately. Every subset of an edgeless graph is independent, proving the claimed separation.

<a id="TCA6.20-T-0114"></a>

## TCA6.20-T-0114 · Finitary rule closure is reached at stage ω

Reviewed mathematical proof

**Assumptions**

Fix a universe U and seed S₀⊆U. Every rule has finitely many premises, as either a defined finitary partial operation or a fixed-premise implication. Put P(S)=S∪{conclusions of rules whose premises all belong to S}.

**Statement**

P preserves unions of increasing countable chains. The union of the finite iterates from S₀ is the least fixed point containing S₀, and every member has a finite derivation witness.

**Proof**

Let S_n be increasing. An element of P(∪S_n) either is already in the union or uses a rule with finitely many premises. For a zero-premise rule take stage zero. Otherwise take the maximum of the stages at which the premises occur. The rule already applies at that finite stage, so its conclusion belongs to ∪P(S_n). Monotonicity gives the converse. For S_n=P^n(S₀), the union S_ω satisfies P(S_ω)=∪S_{n+1}=S_ω. Any fixed set containing the seed contains all S_n by induction, hence contains the union. Tracing a finite-stage derivation back by depth and choosing the finitely many premises at each vertex gives a finite tree. If one rule instead requires every natural number before producing a new element, successive generation n→n+1 from zero yields that new element only after stage ω.

<a id="TCA6.20-T-0115"></a>

## TCA6.20-T-0115 · When iterating a one-step rule on a finite universe gives a closure

Reviewed mathematical proof

**Assumptions**

Let U be an explicitly given finite set, and let P:2^U→2^U be monotone and inflationary, meaning S⊆P(S). Fix a seed S⊆U.

**Statement**

Iteration from S has at most |U|−|S| strict increases. The terminal P^∞(S) is the least fixed point containing S. The map P^∞ is inflationary, monotone and idempotent. If P is already idempotent, one application suffices.

**Proof**

Inflationarity gives S⊆P(S)⊆P²(S)⊆…. Every strict step adds a new element, while an equality repeats thereafter. Any fixed set containing S also contains each later iterate by monotonicity, hence contains the terminal value. The construction is inflationary by definition. Comparing iterates of two nested seeds proves monotonicity. Starting afresh from the terminal fixed point changes nothing, giving idempotence. If P²=P then P(S) is itself fixed. The round bound is relative to the explicit universe size and need not be polynomial in a succinct encoding length.

<a id="TCA6.20-T-0137"></a>

## TCA6.20-T-0137 · CP-34: Minimal forbidden supports and sheaf-cohomological obstructions

Reviewed mathematical proof

**Assumptions**

Fix a finite hereditary support family $X$ containing the empty set. Equip its admissible base complex with a cellular sheaf $\mathcal F$, restriction maps, and closed one-cochain gluing data $g\in Z^1(X;\mathcal F)$.

**Statement**

Minimal forbidden supports encode which supports are disallowed. On a fixed admissible base with specified affine gluing data, $[g]\in H^1(X;\mathcal F)$ encodes the global-potential obstruction for those data. These two diagnoses can coexist and do not determine each other.

**Proof**

In a finite hereditary family every disallowed set contains a minimal disallowed subset, and every set containing such a subset is disallowed. The minimal forbidden antichain thus determines support admissibility. For closed data $g$, a global potential $\delta^0x=g$ exists exactly when $g\in\operatorname{im}\delta^0$, that is, $[g]=0$. Fix the triangle boundary as the base, including its forbidden full triangle. For a rank-one rational local system with monodromy $1$, the one-loop differential is $1-1=0$, giving $H^1=\mathbb Q$. With monodromy $2$ the differential $2-1$ is invertible, giving $H^1=0$. Identifying fibers along a spanning tree leaves just this last loop-edge differential. The same base therefore permits different obstruction spaces. Conversely put the zero sheaf on the triangle boundary and the filled triangle. They have different forbidden supports and both have $H^1=0$. Even where $H^1\ne0$, the data $g=0$ admit a global potential, so the specified class governs the gluing test.

<a id="TCA6.20-T-0139"></a>

## TCA6.20-T-0139 · ES-01: Burnside orbit counting and the cycle index of a species

Reviewed mathematical proof

**Assumptions**

Fix a combinatorial species $\mathcal F$ on finite label sets, with a relabeling action of $S_n$ on the finite structure set $\mathcal F[n]$. Put $f_n=|\mathcal F[n]|$ and $\widetilde f_n=|\mathcal F[n]/S_n|$. Write $c_i(\sigma)$ for the number of $i$-cycles of $\sigma$, and define the formal cycle index $Z_{\mathcal F}=\sum_{n\ge0}(1/n!)\sum_{\sigma\in S_n}|\operatorname{Fix}_{\mathcal F[n]}(\sigma)|\prod_i p_i^{c_i(\sigma)}$.

**Statement**

The labeled exponential generating function is $\mathcal F(z)=Z_{\mathcal F}(z,0,0,\ldots)$. The unlabeled ordinary generating function is $\widetilde{\mathcal F}(z)=Z_{\mathcal F}(z,z^2,z^3,\ldots)$. Its coefficient at degree $n$ is $\widetilde f_n=(1/n!)\sum_{\sigma\in S_n}|\operatorname{Fix}_{\mathcal F[n]}(\sigma)|$.

**Proof**

Under the labeled substitution, only permutations all of whose cycles have length one survive, so only the identity contributes. It fixes every structure and gives $f_nz^n/n!$. Under the unlabeled substitution each monomial gets weight $z^{\sum_i i c_i(\sigma)}=z^n$. To compute its coefficient, count the pairs $(\sigma,a)$ with $\sigma a=a$. Counting by permutation gives the sum of fixed-point counts, and counting by structure gives $\sum_a|\operatorname{Stab}(a)|$. Each orbit has size $n!/|\operatorname{Stab}(a)|$ and all its stabilizers have that same order, so it contributes $n!$. Dividing by $n!$ gives the orbit count. Equivalently the cycle type $\lambda=1^{m_1}2^{m_2}\cdots$ has $n!/\prod_i i^{m_i}m_i!$ permutations, after accounting for cyclic starting points and reordering cycles of the same length. The labels are structure slots. Interpreting the orbit quotient as TechCore equivalence requires a separate semantic bridge.

<a id="TCA6.20-T-0140"></a>

## TCA6.20-T-0140 · ES-02: Automorphism correction and the limit of direct division by a factorial

Reviewed mathematical proof

**Assumptions**

The finite set $\mathcal F[n]$ of structures on $n$ labeled slots carries the relabeling action of $S_n$. Write $f_n$ for the labeled count, $\widetilde f_n$ for the orbit count, and $\operatorname{Aut}(a)$ for the stabilizer of an orbit representative $a$.

**Statement**

One has $f_n=\sum_{[a]}n!/|\operatorname{Aut}(a)|$ and $f_n/n!\le\widetilde f_n\le f_n$. Equality on the left holds exactly when all stabilizers are trivial, including vacuously for the empty family.

**Proof**

Fibers of $\sigma\mapsto\sigma a$ are cosets of the stabilizer, so each orbit has size $n!/|\operatorname{Aut}(a)|$. The orbits partition $\mathcal F[n]$, giving the first identity upon summing. Each orbit size is between $1$ and $n!$, giving the two inequalities. Left equality means $\sum_{[a]}1/|\operatorname{Aut}(a)|$ equals the orbit count. Since every summand is at most one, equality holds exactly when each summand equals one. For the complete undirected graph on $n\ge2$ vertices there is a single labeled structure whose stabilizer is all of $S_n$. Its orbit count is one and $f_n/n!=1/n!$.

<a id="TCA6.20-T-0141"></a>

## TCA6.20-T-0141 · ES-03: The exponential formula for labeled connected decompositions

Reviewed mathematical proof

**Assumptions**

Fix labeled species $\mathcal F$ and a connected species $\mathcal C$. Every $\mathcal F$-structure decomposes uniquely, compatibly with relabeling, into an unordered set of nonempty $\mathcal C$-components, and every such set uniquely reconstructs a structure. Thus $\mathcal F=\operatorname{SET}(\mathcal C)$ and $\mathcal C[\varnothing]=\varnothing$.

**Statement**

The exponential generating function is $\mathcal F(z)=\exp(\mathcal C(z))$. With $v$ marking the number of connected components, $\mathcal F(z,v)=\exp(v\mathcal C(z))$.

**Proof**

For a structure with $r$ components, first partition $[n]$ into ordered nonempty label blocks $(B_1,\dots,B_r)$ and place one connected structure on each. For sizes $n_1,\ldots,n_r$ there are $n!/(n_1!\cdots n_r!)$ label assignments, so the ordered-component exponential generating function is $\mathcal C(z)^r$. A legal unordered decomposition has exactly $r!$ orderings because its label blocks are disjoint and nonempty. Unique decomposition and reconstruction show that division by $r!$ counts precisely the structures with $r$ components. The case $r=0$ gives the empty structure. Multiplying by $v^r$ and summing gives $\sum_{r\ge0}v^r\mathcal C(z)^r/r!=\exp(v\mathcal C(z))$. Set $v=1$ for the univariate identity. The counting bijection requires uniqueness and the absence of extra component order.

<a id="TCA6.20-T-0142"></a>

## TCA6.20-T-0142 · Euler transform and inversion for unlabeled connected decompositions

Reviewed mathematical proof

**Assumptions**

Every unlabeled object decomposes uniquely into an unordered multiset of unlabeled connected types, and every such multiset gives an object. There are finitely many types \(c_m\) of each size \(m\ge1\), and sizes add. Write \(\widetilde{\mathcal C}(z)=\sum_{m\ge1}c_mz^m\) and \(\widetilde{\mathcal F}(z)=\sum_{n\ge0}f_nz^n\) for the total-object series, including one empty object.

**Statement**

\(\widetilde{\mathcal F}(z)=\prod_{m\ge1}(1-z^m)^{-c_m}=\exp(\sum_{j\ge1}\widetilde{\mathcal C}(z^j)/j)\). For \(n\ge1\), put \(B_n=n[z^n]\log\widetilde{\mathcal F}(z)\). Then \(B_n=\sum_{d\mid n}dc_d\) and \(c_n=n^{-1}\sum_{d\mid n}\mu_{\rm NT}(d)B_{n/d}\).

**Proof**

Each connected type of size \(m\) can occur with any nonnegative multiplicity independently and contributes \(\sum_{\ell\ge0}z^{m\ell}=(1-z^m)^{-1}\). Uniqueness makes the product count each object once. Its formal logarithm is \(\sum_{m,j\ge1}c_mz^{mj}/j\). Summing by \(j\) gives the exponential expression, and extracting degree \(n\) and multiplying by \(n\) gives the divisor sum. Apply number-theoretic Möbius inversion to \(a_d=dc_d\) and divide by \(n\). This inversion uses divisibility of positive integers. Source theorem ST-16 uses the Boolean subset lattice.

<a id="TCA6.20-T-0145"></a>

## TCA6.20-T-0145 · Labeled and unlabeled counts for partition architectures

Reviewed mathematical proof

**Assumptions**

Partition \(n\ge0\) labeled occurrence slots into unordered nonempty modules. The unlabeled version forgets all slot labels and carries no colors, ports, compatibility edges, or other additional structure.

**Statement**

The labeled count is \(B_n=\sum_{r=0}^n S(n,r)\), with \(\sum_{n\ge0}B_n z^n/n!=\exp(e^z-1)\). The unlabeled count is the integer-partition number \(p(n)\), with \(\sum_{n\ge0}p(n)z^n=\prod_{m\ge1}(1-z^m)^{-1}\).

**Proof**

Sorting by the number \(r\) of blocks gives the sum of Stirling numbers of the second kind. A nonempty block has exponential generating function \(e^z-1\). Multiply \(r\) factors to distribute labels among ordered blocks and divide by \(r!\) to forget the order. Summing over \(r\ge0\) gives the exponential formula. After labels are forgotten, an isomorphism preserves the multiset of block sizes. Conversely, match blocks of equal size and choose a bijection within each matched pair to relabel one partition as the other. Thus unlabeled objects correspond bijectively to integer partitions. Each block size \(m\) has any nonnegative multiplicity and contributes the corresponding geometric factor. Both models count one empty partition at \(n=0\).

<a id="TCA6.20-T-0146"></a>

## TCA6.20-T-0146 · Counts of labeled and unlabeled tree architectures

Reviewed mathematical proof

**Assumptions**

Architectures are finite trees with fixed root and orientation conventions and unordered subtrees. There are no vertices shared across subtrees and no feedback. Let \(T\) be the exponential generating function for labeled rooted trees and \(t\) the ordinary generating function for unlabeled rooted trees.

**Statement**

\(\mathcal T=\mathcal X\cdot\operatorname{SET}(\mathcal T)\) and \(T=ze^T\), with \([z^n]T=n^{n-1}/n!\) for \(n\ge1\). The labeled unrooted count is \(n^{n-2}\) for \(n\ge2\). The unlabeled rooted series satisfies \(t(z)=z\exp(\sum_{j\ge1}t(z^j)/j)\).

**Proof**

Deleting the root leaves an unordered collection of rooted subtrees. Assigning disjoint label sets to them and forgetting order gives the exponential generating function \(ze^{T(z)}\). Lagrange inversion gives \([z^n]T=n^{-1}[u^{n-1}]e^{nu}=n^{n-1}/n!\). Each unrooted labeled tree on \(n\) vertices has exactly \(n\) distinct choices of a root, so divide by \(n\). In the unlabeled case the subtrees form a multiset of types. For \(t_m=[z^m]t\), this gives \(t=z\prod_{m\ge1}(1-z^m)^{-t_m}\). Taking the formal logarithm of the product and summing by \(j\) gives the stated Pólya equation. Shared subcomponents can produce directed acyclic graphs, and feedback can produce directed cycles. These require their own counting models.

<a id="TCA6.20-T-0147"></a>

## TCA6.20-T-0147 · Source-vertex recurrence for labeled directed acyclic graphs

Reviewed mathematical proof

**Assumptions**

Let \(d_n\) count simple labeled directed acyclic graphs on vertex set \([n]\), with \(d_0=1\). A source is a vertex of indegree zero.

**Statement**

For \(n\ge1\), \(d_n=\sum_{k=1}^n(-1)^{k+1}\binom nk2^{k(n-k)}d_{n-k}\).

**Proof**

In a nonempty finite directed graph with no source, following incoming edges backward from any vertex eventually repeats a vertex and gives a directed cycle. Thus every DAG has a source. If \(k\) specified vertices are all sources, there are no edges between them and no edges from the remaining vertices into them. Each of the \(k(n-k)\) outgoing edges to the remaining vertices may be chosen independently. Any DAG on the remaining vertices is allowed because the added sources cannot occur in a cycle. Apply inclusion–exclusion to the union of the events that vertex \(i\) is a source. Unlabeled graphs can be counted by Burnside averaging over \(S_n\). Stabilizers can be nontrivial, so division by \(n!\) alone need not give the orbit count.

<a id="TCA6.20-T-0151"></a>

## TCA6.20-T-0151 · Partition function and exact zeros of the independent-support model

Reviewed mathematical proof

**Assumptions**

There are \(x\ge1\) atoms. Each can independently be included or excluded with local weights \(w_i y\) and 1, respectively, where \(w_i>0\). Every joint choice is allowed and its weight is the product of local weights.

**Statement**

\(Z_x(y)=\prod_{i=1}^x(1+w_i y)\), with all complex zeros at \(-1/w_i\) and each multiplicity equal to the number of corresponding factors. For \(w_i=\lambda\) throughout, the only zero location is \(-1/\lambda\), of multiplicity \(x\). For real \(y>0\), \(Z_x(y)>0\) and the logarithmic free potential is real analytic.

**Proof**

Sum the two states for each atom, then multiply those sums using the product rule for joint weights. The roots of the linear factors give all zeros and their multiplicities. Each positive real \(y\) has a small complex neighborhood on which the polynomial has no zero and therefore has a local analytic logarithm. Its restriction gives real analyticity on the positive axis. If only joint inclusion or joint exclusion of two unit-weight atoms is permitted, \(Z=1+y^2\) with zeros at \(\pm i\). Thus the zero locations above require the independent model and cannot be inferred in the presence of constraints, interactions, or TechCore identity collisions.

<a id="TCA6.20-T-0152"></a>

## TCA6.20-T-0152 · Large deviations of composition order in the homogeneous independent model

Reviewed mathematical proof

**Assumptions**

In the homogeneous independent model with empty support included, \(Z_x(y)=(1+\lambda y)^x\), with fixed \(\lambda,y>0\) as the integer \(x\to\infty\). Let \(K_x\) be the number of selected atoms, \(p=\lambda y/(1+\lambda y)\), and \(D(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p))\), extended continuously to the endpoints.

**Statement**

\(K_x\sim\operatorname{Bin}(x,p)\). If \(k_x/x\to q\in(0,1)\), then \(x^{-1}\log\Pr(K_x=k_x)\to-D(q\Vert p)\). The fractions \(K_x/x\) satisfy a large-deviation principle on \([0,1]\) at speed \(x\) with rate \(D(\cdot\Vert p)\), whose unique typical fraction is \(p\). Excluding empty support by conditioning on \(K_x\ge1\) preserves the rate and the typical fraction.

**Proof**

The total weight of order \(k\) is \(\binom{x}{k}(\lambda y)^k\). Dividing by \(Z_x\) gives the binomial mass. Stirling's formula gives \(\log\binom{x}{k}=x h(k/x)+O(\log(x+1))\) uniformly for \(1\le k\le x-1\), and the endpoints follow by substitution. Thus \(x^{-1}\log\Pr(K_x=k)=-D(k/x\Vert p)+O(\log(x+1)/x)\) uniformly on the grid. A closed-set upper bound follows by bounding at most \(x+1\) masses by the largest. For a nonempty relatively open set, take one grid sequence approaching any point in the set, use its mass for the lower bound, and optimize over the point. The unique zero \(p\) of \(D\) gives concentration. Conditioning subtracts \(x^{-1}\log(1-(1-p)^x)\to0\) and leaves the upper bound intact. For the lower bound choose grid points with \(k\ge1\), including \(k=1\) when approaching zero. The rate is unchanged.

<a id="TCA6.20-T-0153"></a>

## TCA6.20-T-0153 · Rate function and boundary concentration after proportional order truncation

Reviewed mathematical proof

**Assumptions**

Fix \(p\in(0,1)\) and \(0<\alpha\le1\). Let \(K_x\sim\operatorname{Bin}(x,p)\), set \(m_x=\lfloor\alpha x\rfloor\), and condition on \(K_x\le m_x\) as the integer \(x\to\infty\).

**Statement**

The conditional rate for \(K_x/x\) is \(I_\alpha(q)=D(q\Vert p)-\min_{0\le r\le\alpha}D(r\Vert p)\) on \([0,\alpha]\) and \(+\infty\) outside. The unique typical fraction is \(\min(p,\alpha)\). If \(\alpha<p\), for fixed \(j\ge0\) the ratio \(\Pr(K_x=m_x-j-1)/\Pr(K_x=m_x-j)\) tends to \(\rho_\alpha=\alpha(1-p)/[(1-\alpha)p]<1\). The conditional gap \(m_x-K_x\) converges to the geometric law with masses \((1-\rho_\alpha)\rho_\alpha^j\) and has bounded mean.

**Proof**

The binomial log mass at a grid point is \(-xD(k/x\Vert p)+O(\log(x+1))\), uniformly. The largest of at most \(x+1\) terms controls the total truncated mass, and its grid approximates every \(q\in[0,\alpha]\). Thus the normalized log mass tends to \(-\min_{[0,\alpha]}D\). Use the same maximum-term upper bound for closed sets and the mass along a truncated grid sequence approaching any point of a relatively open set for the lower bound. Subtract the log of the truncated mass to get the rate. Strict convexity and the unconstrained minimum at \(p\) give its unique minimizer. The adjacent ratio is \(k(1-p)/[(x-k+1)p]\), which gives the stated limit at \(k=m_x-j\). It increases with \(k\), so for \(\alpha<p\) a fixed \(\bar\rho<1\) bounds all \(k\le m_x\) for large \(x\). Put \(R_x(j)=\Pr(K_x=m_x-j)/\Pr(K_x=m_x)\), extended by zero for \(j>m_x\). Products of adjacent ratios give \(R_x(j)\to\rho_\alpha^j\) and \(R_x(j)\le\bar\rho^j\). Dominated convergence gives the normalized geometric limit, and \(\sum_jj\bar\rho^j<\infty\) bounds the conditional mean.

<a id="TCA6.20-T-0154"></a>

## TCA6.20-T-0154 · Finite polymer cluster expansion under the Kotecký–Preiss condition

Reviewed mathematical proof

**Assumptions**

Let \(\mathcal P_x\) be a finite polymer set with a symmetric, reflexive incompatibility relation \(\not\sim\). Its partition function is \(\Xi_x(z)=\sum_{\Gamma\ {\rm pairwise\ compatible}}\prod_{\gamma\in\Gamma}z_\gamma\), including the empty set. Assume there is \(a:\mathcal P_x\to(0,\infty)\) such that \(\sum_{\eta\not\sim\gamma}|z_\eta|e^{a(\eta)}\le a(\gamma)\) for every \(\gamma\). Use the ordered cluster convention below.

**Statement**

Put \(f_{ij}=-\mathbf1_{\gamma_i\not\sim\gamma_j}\) and \(\varphi^T(\gamma_1,\ldots,\gamma_n)=\frac1{n!}\sum_{H\ {\rm connected\ on}\ [n]}\prod_{\{i,j\}\in E(H)} f_{ij}\). The cluster series \(\sum_{n\ge1}\sum_{\gamma_1,\ldots,\gamma_n}\varphi^T\prod_i z_{\gamma_i}\), normalized at \(z=0\), converges absolutely. Its exponential is \(\Xi_x(z)\), hence \(\Xi_x(z)\ne0\). Activity neighborhoods with a common absolute majorant give analyticity. A cross-volume pressure limit requires an appropriate limiting family and control of the normalization.

**Proof**

Write \(\Xi_x\) as an ordered sum with \(1/n!\). The factor \(\prod_{i<j}(1+f_{ij})\) excludes incompatible pairs and repeated polymers. Expanding the product gives graphs, which split the labels uniquely into connected components. The exponential formula therefore identifies the formal logarithm with the connected-graph sum.

Fix an ordered polymer list and totally order its incompatibility edges. Apply Kruskal's algorithm to each connected subgraph to select a spanning tree \(T\). The graphs yielding \(T\) consist of \(T\) plus any subset of optional edges that occur later in the order than every edge on their endpoint path in \(T\). For such an optional edge, its endpoints are already joined by earlier tree edges when scanned, so the algorithm skips it. An added edge that precedes some edge on its tree path would meet endpoints that cannot yet be connected by the previously selected edges of \(T\), so it would prevent the algorithm from producing \(T\). Each interval's alternating sum is \((-1)^{n-1}(1-1)^k\), where \(k\) counts optional edges. Thus the absolute connected-graph sum is bounded by the spanning-tree count.

Fix root polymer \(\gamma\). Let \(U_d(\gamma)\) be the absolute sum of labeled trees of height at most \(d\), with weight \(|z_\eta|\) for each nonroot vertex, incompatibility along edges, and the reciprocal of the factorial of the number of nonroot labels. Taking the root's child subtrees as an unordered set and distributing labels gives \(U_0=1\) and \(U_{d+1}(\gamma)=\exp(\sum_{\eta\not\sim\gamma}|z_\eta|U_d(\eta))\). Induction using the hypothesis gives \(U_d(\gamma)\le e^{a(\gamma)}\), and then pass monotonically to the limit. Since the rooted \(1/(n-1)!\) dominates the cluster \(1/n!\), the total absolute cluster weight is at most \(\sum_\gamma |z_\gamma|e^{a(\gamma)}\). At activities \(tz\) this majorizes the series for \(|t|\le1\), so the sum is analytic inside the disk and continuous to its boundary. The formal exponential identity holds near the origin, extends analytically to \(|t|<1\), and holds at \(t=1\) by continuity. The same argument gives locally uniform convergence and analyticity in a complex activity neighborhood with a common majorant.

For the pressure boundary, take \(n\) polymers in volume \(n\), each incompatible only with itself, with \(a=1\) and two distinct activities \(r_1,r_2\in(0,e^{-1})\) alternating with the parity of \(n\). The common KP bound holds, but \(n^{-1}\log\Xi_n=\log(1+r_j)\) has two subsequential limits. [Kotecký–Preiss criterion](https://doi.org/10.1007/BF01211762)

<a id="TCA6.20-T-0181"></a>

## TCA6.20-T-0181 · EX-10: Minimal forbidden supports, deletions, and the dual resolution of a four-cycle

Reviewed mathematical proof

**Assumptions**

Let $\Delta=\langle12,23,34,14\rangle$ be the four-cycle, with field $\Bbbk$ and $S=\Bbbk[x_1,x_2,x_3,x_4]$. Minimal deletions are inclusion-minimal.

**Statement**

The minimal nonfaces are $13,24$, and the minimal covers are $12,14,23,34$. The dual ideal is $I_\Delta^\vee=(x_1x_2,x_1x_4,x_2x_3,x_3x_4)$, with minimal free resolution $0\to S(-4)\to S(-3)^4\to S(-2)^4\to I_\Delta^\vee\to0$.

**Proof**

Every nonface contains a diagonal. The two diagonals are disjoint, so a minimal cover chooses exactly one endpoint of each, giving the four listed pairs. The cover ideal is therefore $(x_1,x_3)(x_2,x_4)$. Each two-variable ideal has the Koszul relation and minimal resolution $0\to R(-2)\to R(-1)^2\to (u,v)\to0$. The total tensor complex over the field has no positive homology, and multiplication identifies its zeroth homology with the product ideal. The positive-degree differentials give minimality. Degrees two, three, and four have ranks four, four, and one, proving 2-linearity. The four-cycle is connected and every vertex link is nonempty, so it also satisfies the one-dimensional Reisner criterion. No physical deletion cost has been assigned to the atoms.

<a id="TCA6.20-T-0182"></a>

## TCA6.20-T-0182 · EX-11: The Alexander dual ideal of the triangle boundary

Reviewed mathematical proof

**Assumptions**

Let $S=\Bbbk[x_1,x_2,x_3]$ for any field $\Bbbk$, and take the complex $\langle12,13,23\rangle$. Minimal deletion means minimal by inclusion.

**Statement**

The sole minimal nonface is $123$, whose minimal covers are the three singletons. The dual ideal is $I_\Delta^\vee=(x_1,x_2,x_3)$ and has a 1-linear minimal resolution.

**Proof**

Every two-element set is a face, so the full three-element set is the sole nonface. Deleting any one point hits it, and the three singleton deletions are minimal. They are precisely complements of the facets, making the dual ideal the homogeneous maximal ideal. The variables form a regular sequence, and their Koszul complex resolves $\Bbbk=S/(x_1,x_2,x_3)$. Remove the final $S\to\Bbbk$ and augment the remaining resolution at its image $(x_1,x_2,x_3)$. The result is $0\to S(-3)\to S(-2)^3\to S(-1)^3\to(x_1,x_2,x_3)\to0$. Its positive-degree entries give minimality, and each free module degree is its homological index plus one. The three feasible deletions need not have equal physical losses.

<a id="TCA6.20-T-0183"></a>

## TCA6.20-T-0183 · EX-12: Maximum support size does not identify minimal forbidden-support covers

Reviewed mathematical proof

**Assumptions**

Fix a three-vertex set and a hypergraph of minimal forbidden supports. An admissible support contains no full hyperedge. Covers are inclusion-minimal, and the Alexander dual ideal is generated by monomials for all minimal covers.

**Statement**

The same maximum admissible support size can have different minimal covers and different dual ideals. The original example with one forbidden triple and three forbidden pairs shows different covers with different maximum support sizes.

**Proof**

Take $\mathcal N_A=\{12\}$ and $\mathcal N_B=\{12,23\}$. Both rule out the full triple and admit $\{1,3\}$, so both maxima are two. The first has minimal covers $\{1\},\{2\}$. In the second $\{2\}$ meets both edges, while omitting $2$ requires both $1,3$, giving minimal covers $\{2\},\{1,3\}$. The corresponding ideals are $(x_1,x_2)$ and $(x_2,x_1x_3)$. In the original examples $\{123\}$ has three singleton minimal covers and maximum admissible size two, while $\{12,13,23\}$ has three two-element minimal covers and maximum size one. Their dual generators have degrees one and two respectively, but their unequal maxima cannot witness loss of cover information at fixed maximum size.

<a id="TCA6.20-T-0184"></a>

## TCA6.20-T-0184 · FR-01: Exact squarefree monomial encoding of hereditary supports

Reviewed mathematical proof

**Assumptions**

Let $V$ be finite, let $\varnothing\in\mathcal F\subseteq2^V$, and set $S=\Bbbk[x_i:i\in V]$ over any field $\Bbbk$. Write $x_T=\prod_{i\in T}x_i$.

**Statement**

There is a unique squarefree monomial ideal $I\subseteq S$ with $x_T\notin I\Longleftrightarrow T\in\mathcal F$ exactly when $\mathcal F$ is closed under taking subsets.

**Proof**

For such an ideal, take $T\in\mathcal F$ and $U\subseteq T$. If $x_U\in I$, divisibility gives $x_T\in I$, a contradiction. Hence $U\in\mathcal F$. Conversely, for hereditary $\mathcal F$ define $I=(x_N:N\notin\mathcal F)$. Each nonface is a generator. If $T$ is a face, no nonface is contained in $T$, so no generator divides $x_T$. In a squarefree monomial ideal, membership of any monomial is determined by its squarefree support, since the generators have exponents zero or one. The stipulated data therefore determine the ideal uniquely. Its minimal generators are obtained by omitting nonface monomials divisible by a proper nonface monomial. A nonhereditary qualification family requires a different declared representation.

<a id="TCA6.20-T-0185"></a>

## TCA6.20-T-0185 · FR-02: The unique antichain of minimal nonfaces and the Stanley–Reisner ideal

Reviewed mathematical proof

**Assumptions**

Fix a finite simplicial complex $\Delta$ containing the empty face, its atom set $V$, and a field $\Bbbk$. A minimal nonface is a nonface whose every proper subset is a face.

**Statement**

The family $\mathcal N(\Delta)$ of minimal nonfaces is the unique antichain generating all nonfaces upward, and $I_\Delta=(x_N:N\in\mathcal N(\Delta))$. These monomials form the unique minimal monomial generating set.

**Proof**

Heredity makes nonfaces upward closed. Repeatedly remove vertices from a nonface while it remains a nonface, obtaining a minimal nonface. No two distinct minimal nonfaces contain one another. If an antichain $\mathcal A$ generates the same upward closure, each minimal nonface contains a member of $\mathcal A$ and by minimality equals it. Each member of $\mathcal A$ also contains a minimal nonface, and antichainness forces equality. Thus $\mathcal A=\mathcal N(\Delta)$. The equivalence $x_U\mid x_T$ exactly when $U\subseteq T$ identifies upward closure with generation of the ideal. The resulting generators have no divisibility among distinct entries and are therefore minimal. With no nonface the antichain is empty and the ideal is zero.

<a id="TCA6.20-T-0186"></a>

## TCA6.20-T-0186 · FR-03: Minimal-prime decomposition of a face ideal by facets

Reviewed mathematical proof

**Assumptions**

Let $\Delta$ be a finite complex and $S=\Bbbk[x_i:i\in V]$ over any field. For each facet $F$ write $P_F=(x_i:i\in V\setminus F)$.

**Statement**

The intersection $I_\Delta=\bigcap_{F\in\operatorname{Facets}(\Delta)}P_F$ is irredundant and its primes are precisely the minimal primes. The irreducible components are indexed by facets and have different dimensions when the facet sizes differ.

**Proof**

A monomial $m$ belongs to $P_F$ exactly when its support is not contained in $F$. Every face lies in a facet. Thus membership in all the $P_F$ is equivalent to nonface support, proving equality of the monomial ideals. Each $P_F$ is prime with quotient the polynomial ring on $F$. Distinct facets are incomparable by inclusion and so are their primes. For fixed $F$, the witness $x_F$ lies outside $P_F$ and belongs to every other $P_{F^{\prime}}$. No prime can therefore be omitted. Any prime containing $I_\Delta$ contains the product $\prod_F P_F$ and thus contains at least one $P_F$. This identifies all the minimal primes. The component dimension is $|F|$. A facet is inclusion-maximal, and a nonpure complex can have facets smaller than its largest faces.

<a id="TCA6.20-T-0187"></a>

## TCA6.20-T-0187 · FR-04: Krull dimension equals maximum admissible support size

Reviewed mathematical proof

**Assumptions**

Fix a finite hereditary complex $\Delta$ on an atom set $V$ of size $n$, over any field $\Bbbk$. Put $d=\max_{F\in\Delta}|F|$ and $S=\Bbbk[x_i:i\in V]$.

**Statement**

$\dim\Bbbk[\Delta]=d=\dim\Delta+1$, and $\operatorname{ht}I_\Delta=n-d$.

**Proof**

The minimal primes are $P_F=(x_i:i\notin F)$ over the facets $F$. The ring $S/P_F$ is a polynomial ring in $|F|$ variables, with Krull dimension $|F|$, and $P_F$ has height $n-|F|$. Each prime over $I_\Delta$ contains one of these minimal primes. Thus quotient dimension is the largest component dimension and ideal height is the smallest such prime height, giving $d$ and $n-d$. For $\Delta=\{\varnothing\}$ the quotient is a field, $d=0$, and the complex dimension is $-1$, so both formulas still hold. The result reads maximum support size under the fixed hereditary qualification. Actual composition requires a separate qualification bridge.

<a id="TCA6.20-T-0188"></a>

## TCA6.20-T-0188 · FR-05: Hilbert series and function by decomposition over faces

Reviewed mathematical proof

**Assumptions**

Use the standard grading on $\Bbbk[\Delta]=S/I_\Delta$, with variables of degree one. Let $f_{i-1}$ count faces of size $i$, with $f_{-1}=1$ and $d$ the maximum face size.

**Statement**

$\operatorname{Hilb}_{\Bbbk[\Delta]}(t)=\sum_{F\in\Delta}(t/(1-t))^{|F|}=\sum_{i=0}^{d} f_{i-1}t^i/(1-t)^i$. For $m\ge1$, $H_\Delta(m)=\sum_{i=1}^{d} f_{i-1}\binom{m-1}{i-1}$, and $H_\Delta(0)=1$.

**Proof**

The standard monomials form a $\Bbbk$-basis of the quotient. Partition them by their supports $F$. These supports are exactly faces. Variables in $F$ have positive exponent and those outside $F$ have exponent zero. Each present variable contributes $t+t^2+\cdots=t/(1-t)$. Multiplying and summing over faces gives the series. The empty support gives only the constant. For $|F|=i\ge1$, the degree-$m$ exponent lists are the ordered decompositions of $m$ into $i$ positive integers, counted by $\binom{m-1}{i-1}$ and zero for $i>m$. These coefficients count exponent configurations on admissible supports. Interpreting powers as repeated actual use or coefficients as counts of TechCore types requires a separate semantic contract.

<a id="TCA6.20-T-0191"></a>

## TCA6.20-T-0191 · FR-08: Face-ring tensor decomposition for joins on disjoint vertex sets

Reviewed mathematical proof

**Assumptions**

Fix finite complexes $\Delta,\Gamma$ on disjoint vertex sets over the same field $\Bbbk$. The join faces are exactly $F\cup G$ with $F\in\Delta$ and $G\in\Gamma$.

**Statement**

$\Bbbk[\Delta*\Gamma]\cong\Bbbk[\Delta]\otimes_\Bbbk\Bbbk[\Gamma]$. Hilbert series multiply and Krull dimensions add. The minimal graded resolutions give $\beta_{i,j}(\Delta*\Gamma)=\sum_{a+b=i,\ c+e=j}\beta_{a,c}(\Delta)\beta_{b,e}(\Gamma)$.

**Proof**

Let $S_\Delta,S_\Gamma$ be the disjoint-variable rings, with common ring their tensor product over $\Bbbk$. A support fails to lie in the join exactly when one of its restrictions is a nonface. Thus the join ideal is the sum of the two ideals extended to the common ring. The tensor quotient gives the natural isomorphism. Total tensor degree adds the degrees of both factors, so the Hilbert series multiply. The maximum join face size is the sum of the separate maxima, giving the dimension sum. Form the total tensor complex of the two minimal resolutions over the field. Künneth gives zero positive homology and the stated ring in degree zero. The differential matrices have entries in the common homogeneous maximal ideal because the factor differentials do, so the total resolution is minimal. Adding homological and internal degrees separately gives the Betti convolution. If only some cross-support combinations are admitted, the complex need not be the join and this decomposition need not apply.

<a id="TCA6.20-T-0196"></a>

## TCA6.20-T-0196 · FR-13: Alexander duality gives the cover ideal of the minimal-nonface hypergraph

Reviewed mathematical proof

**Assumptions**

Fix a finite hereditary complex $\Delta$ with variable set $V$ over $\Bbbk$. Let $\mathcal N(\Delta)$ be its hypergraph of minimal nonfaces. Covers are minimal by inclusion.

**Statement**

$I_\Delta^\vee=\bigcap_{N\in\mathcal N(\Delta)}(x_i:i\in N)=(x_{V\setminus F}:F\in\operatorname{Facets}(\Delta))$. The minimal generator monomials correspond bijectively to the minimal vertex covers of $\mathcal N(\Delta)$.

**Proof**

The squarefree monomial Alexander dual is the intersection of the variable primes $(x_i:i\in N)$ for the squarefree minimal generators $x_N$. A monomial lies in the intersection exactly when its support meets every $N$, so its support is a cover. Removing repeated exponents preserves the cover property, and divisibility-minimal monomials correspond to inclusion-minimal covers. For $C\subseteq V$, meeting all minimal nonfaces is equivalent to $V\setminus C$ containing none of them, or to that complement being a face. Complementation reverses inclusion, making complements of minimal covers precisely the facets. If there are no minimal nonfaces, the empty set is the unique minimal cover, the intersection is the entire ring, and the generator is $1$. These are support-deletion certificates under the fixed qualification. Costs, timing, and substitutions require their own intervention contract.

<a id="TCA6.20-T-0215"></a>

## TCA6.20-T-0215 · Descent for sections of a fixed bundle and for local vector bundles

Reviewed mathematical proof

**Assumptions**

Let X be Hausdorff with open cover {Uᵢ}. The section case has a fixed bundle E→X and continuous local sections that agree pointwise on overlaps. The vector-bundle case has topological vector bundles Eᵢ on Uᵢ and continuous fiberwise linear isomorphisms gᵢⱼ:Eⱼ→Eᵢ on overlaps satisfying gᵢᵢ=1, gⱼᵢ=gᵢⱼ⁻¹ and gᵢⱼgⱼₖ=gᵢₖ.

**Statement**

The sections give a unique global continuous section. The local vector bundles give a topological vector bundle realizing the descent data, unique up to the unique isomorphism preserving the local charts. Effective descent can hold without an everywhere nonzero section.

**Proof**

In the first case set s(x)=sᵢ(x) for x∈Uᵢ. Agreement makes the value independent of the chart. Continuity is local, s preserves the base, and the prescribed local values give uniqueness. In the second case take the disjoint union of the Eᵢ and identify eⱼ with gᵢⱼ(eⱼ). The cocycle reduces every identification chain to the single transition between its endpoints. Thus each Eᵢ injects with image all fibers over Uᵢ. The saturation of an open set is a union of open images under the overlap homeomorphisms, so the charts are open embeddings. Projection, addition, scalar multiplication and local triviality agree in the charts. Points in different fibers separate through the Hausdorff base. Distinct points in one fiber separate in a common open chart. Any other realization compatible with the charts induces a unique isomorphism by the quotient relation. On a nonempty triple overlap, if a transition composite acts by −1 where the identity is required, a nonzero real fiber element contradicts descent with those charts. The Möbius line bundle descends but its section values satisfy u(2π)=−u(0), which by continuity rules out an everywhere nonzero section. A TechCore application must verify that its three sets of objects and transitions fit this category.

<a id="TCA6.20-T-0221"></a>

## TCA6.20-T-0221 · The critical path determines recovery makespan with unlimited parallel resources

Reviewed mathematical proof

**Assumptions**

Fix the required service threshold and a finite precedence DAG $G_R$ of necessary tasks. Each task has deterministic duration $d_v\ge0$. A successor may start only when all predecessors are complete and have valid completion receipts. The durations include any time needed to secure those receipts. Tasks share a common time origin and have no competing parallel resource restriction.

**Statement**

The minimum recovery makespan is $T_{\rm rec}=\max_p\sum_{v\in p}d_v$, over directed task paths $p$, with value zero if there are no necessary tasks. With finite shared resources the same expression is a lower bound and need not be attainable.

**Proof**

Along any precedence path each task starts after the previous task finishes, so the sum of its durations bounds the makespan below. In topological order define $s_v=\max_{u\to v}(s_u+d_u)$, with empty maximum zero for a source. Induction gives $s_v+d_v$ equal to the longest path duration ending at $v$. Unlimited parallel resources allow each task to start at $s_v$ subject to the completed predecessor receipts, so the schedule is feasible and attains the largest finish time, equal to the largest path sum. For a counterexample, take two tasks of duration one with no precedence constraint, both requiring the same indivisible worker. With one worker the makespan is two and the path bound is one. Plans and starts do not supply completion receipts.

<a id="TCA6.20-T-0223"></a>

## TCA6.20-T-0223 · Maximum deliverable throughput and critical cuts in a time-expanded network

Reviewed mathematical proof

**Assumptions**

Fix a finite directed time-expanded network without gains and with finite nonnegative capacities. A single divisible commodity represents eligible deliveries to a fixed sink. Capacities describe verifiable on-time delivery. Edges barred by $\Gamma$ have zero capacity, and storage constraints are included. The comparison adds only one admissible positive-capacity edge with all old constraints fixed.

**Statement**

Maximum throughput over the window equals the minimum directed cut capacity. The new edge strictly raises maximum throughput if and only if it crosses every old minimum cut in the forward direction.

**Proof**

For any source–sink cut, conservation gives the flow value as flow out minus flow in, bounded by outgoing cut capacity. Feasible flows form a nonempty compact polytope, so the linear flow value attains its maximum. An augmenting source–sink path in the residual graph would allow increasing the flow by its positive bottleneck residual capacity, contradicting maximality. Take the vertices reachable from the source in the residual graph. This set excludes the sink. Every forward edge out of the set is saturated and every incoming edge has zero flow, since otherwise a residual edge would leave the set. The cut capacity is therefore the maximum flow value.

If the new edge fails to cross some old minimum cut forward, its capacity stays fixed and the maximum cannot increase. If all old minimum cuts are crossed forward, each receives a positive increment. All other cuts already exceeded the old value and lose no capacity. Since there are finitely many cuts, their new minimum strictly exceeds the old one. The equality with maximum flow proves strict improvement. An ineligible nominal edge does not have positive deliverable capacity under this contract. Multicommodity flow, shared capacity and complementary inputs require separate feasibility and representation results.

<a id="TCA6.20-T-0242"></a>

## TCA6.20-T-0242 · Spectral criterion for a fixed nonnegative input–output system

Reviewed mathematical proof

**Assumptions**

Fix a finite nonnegative matrix \(A=(a_{ij})\), whose entry is input \(i\) required per unit of activity \(j\), with units translated consistently and with one window's delivery, net-inventory, and balance contract. Final demand \(d\ge0\) is given, and total activity obeys \(x=Ax+d\). The units and fixed coefficients must be valid. Nonlinear substitution and dynamic stocks require further modeling.

**Statement**

A unique finite nonnegative solution exists for every \(d\ge0\) exactly when \(\rho(A)<1\). Then \(I-A\) is a nonsingular M-matrix and \(x=(I-A)^{-1}d=\sum_{k\ge0}A^k d\ge0\). A particular demand with zero components may have a nonnegative solution even when \(\rho(A)\ge1\).

**Proof**

If \(\rho(A)<1\), the finite-dimensional spectral radius formula gives a geometric bound on \(\|A^k\|\) using any rate strictly between \(\rho(A)\) and one. The Neumann series converges. Multiplying by \(I-A\) on either side telescopes and gives a two-sided inverse in the limit. Each term is nonnegative, so the solution exists, is unique, and is nonnegative. Conversely, if \(\rho(A)\ge1\), Perron–Frobenius gives a nonzero nonnegative left eigenvector \(v^\top A=\rho(A)v^\top\). For any strictly positive \(d\), a nonnegative solution would satisfy \((1-\rho(A))v^\top x=v^\top d>0\), while its left side is nonpositive. This proves necessity and is the standard nonsingular M-matrix criterion for \(I-A\). For the exceptional-demand boundary, \(A=\operatorname{diag}(2,0)\) and \(d=(0,1)\) still give the nonnegative solution \(x=(0,1)\).

The term \(A^k d\) accounts for length-\(k\) indirect input chains. The same form can represent local fixed coefficients in industries and ecological settings, while price units require translation before they serve as physical coefficients, and competition has its own account apart from nonnegative input dependence. The spectral test gives finite closure for the specified equation. Real persistence also depends on stocks, consequences, and evaluation targets.

<a id="TCA6.20-T-0276"></a>

## TCA6.20-T-0276 · The correspondence between closure operators and Moore families

Whole-theorem Lean verification

**Assumptions**

A closure operator $c:\mathcal P(E)\to\mathcal P(E)$ is extensive, monotone, and idempotent. A Moore family is a family $\mathcal M\subseteq\mathcal P(E)$ containing $E$ and closed under arbitrary set-indexed intersections. The empty intersection is $E$.

**Statement**

On any set $E$, closure operators $c$ and Moore families $\mathcal M$ correspond bijectively via $\operatorname{Fix}(c)=\{C\subseteq E:c(C)=C\}$ and $c_{\mathcal M}(X)=\bigcap\{C\in\mathcal M:X\subseteq C\}$.

**Proof**

Take an intersection $I$ of fixed points. Monotonicity puts $c(I)$ in each member, hence $c(I)\subseteq I$. Extensivity gives the reverse inclusion. Since $c(E)=E$, the fixed points form a Moore family. Conversely, $E$ is a candidate in the definition of $c_{\mathcal M}(X)$, and all candidates contain $X$, giving extensivity. Enlarging $X$ shrinks the candidate family and enlarges its intersection, giving monotonicity. The intersection belongs to $\mathcal M$ and is itself a candidate when used as the input. This gives idempotence.

For any $c$, the set $c(X)$ is a fixed point containing $X$. Every fixed point $C$ containing $X$ satisfies $c(X)\subseteq c(C)=C$ by monotonicity. This recovers $c$ from $\operatorname{Fix}(c)$. For any $\mathcal M$, each $C\in\mathcal M$ is fixed because it is one of its own candidates. Every fixed point belongs to $\mathcal M$ because every output does. Thus the two constructions are inverse.

<a id="TCA6.20-T-0278"></a>

## TCA6.20-T-0278 · Stabilization and minimality of a finite extensive monotone preclosure

Whole-theorem Lean verification

**Assumptions**

The working set $E$ is finite, and $P:\mathcal P(E)\to\mathcal P(E)$ is extensive and monotone. Pointwise domination $P\le c$ means $P(Y)\subseteq c(Y)$ for every $Y\subseteq E$. A closure operator is also idempotent.

**Statement**

Starting from $P^0(X)=X$, the iteration $P^{n+1}(X)=P(P^n(X))$ stabilizes after at most $|E|-|X|$ strict increases. Its stable value $P^\infty(X)$ defines the least closure operator that dominates $P$ pointwise.

**Proof**

Extensivity makes the iteration increasing. A strict step adds at least one previously absent element, so there are at most $|E|-|X|$ strict steps. Once two successive terms agree, all subsequent terms agree. The stable value is a fixed point of $P$ containing both $X$ and $P(X)$. Every iterate is monotone, so comparing two chains at a common round when both have stabilized gives monotonicity of the stable value. Iteration from a fixed point is constant, giving idempotence.

If a closure operator $c$ dominates $P$ pointwise, extensivity gives $P^0(X)\subseteq c(X)$. Given this inclusion at round $n$, we have $P^{n+1}(X)\subseteq c(P^n(X))\subseteq c(c(X))=c(X)$. Induction through stabilization gives $P^\infty\le c$.

<a id="TCA6.20-T-0279"></a>

## TCA6.20-T-0279 · Galois double derivation equals closure by support intersections

Whole-theorem Lean verification

**Assumptions**

Take an object set $G$ of equivalence classes of actual TechCores, an attribute set $E$, and a necessary support $s(\kappa)\subseteq E$ for each $\kappa\in G$ on one object card. For $X\subseteq E$ put $X'=\{\kappa:X\subseteq s(\kappa)\}$, and for $Y\subseteq G$ put $Y'=\bigcap_{\kappa\in Y}s(\kappa)$. The empty intersection is $E$. Derivation alternates according to the input side.

**Statement**

In a fixed support context, $\gamma(X)=X''$ is a closure operator on $\mathcal P(E)$. Its fixed points are exactly the intersections of supports over arbitrary object subfamilies, and $\gamma(X)$ is the intersection of the supports containing $X$.

**Proof**

Unpacking the definitions gives $X\subseteq Y'\Leftrightarrow Y\subseteq X'$, and both derivation maps reverse inclusion. Setting $Y=X'$ gives $X\subseteq X''$, and the corresponding argument gives $Y\subseteq Y''$. Applying two order reversals gives monotonicity. Applying a prime to $X\subseteq X''$ gives $X'''\subseteq X'$, while extensivity on the object set $X'$ gives the reverse. Thus $X'''=X'$ and $X''''=X''$, giving idempotence. Triple derivation also reduces to single derivation on the other side. By definition, $X''=(X')'$ is the intersection of all supports containing $X$. Every fixed point $C=(C')'$ is a support intersection. Conversely, every $Y'$ is fixed because $(Y')''=Y'$.

<a id="TCA6.20-T-0280"></a>

## TCA6.20-T-0280 · Completeness of the formal concept lattice

Whole-theorem Lean verification

**Assumptions**

Fix a context of objects $G$, attributes $E$, and incidence $I\subseteq G\times E$. For $Y\subseteq G$, let $Y'\subseteq E$ be the common attributes of its objects. For $X\subseteq E$, let $X'\subseteq G$ be the objects having every attribute in $X$. A formal concept $(Y,X)$ satisfies $Y'=X$ and $X'=Y$. Order concepts by inclusion of $Y$.

**Statement**

Formal concepts ordered by extent inclusion form a complete lattice. Extent meets are intersections and extent joins are double derivations of unions. Closed intents ordered by inclusion form the order dual, with intersections and double derivations of unions as their own lattice operations.

**Proof**

The antitone correspondence $Y\subseteq X'\Leftrightarrow X\subseteq Y'$ gives extensivity and monotonicity of double derivation on each side. Triple derivation equals single derivation, so double derivation is idempotent. Each closed extent $Y=Y''$ determines the unique concept $(Y,Y')$, and each closed intent $X=X''$ determines the unique concept $(X',X)$. On each side an intersection of closed sets is closed and is the greatest lower bound. Taking the double derivation of a union gives a closed upper bound contained in every closed upper bound by monotonicity. The empty meet of extents is $G$ and their empty join is $\varnothing''$, with the analogous formulas for attributes. Since derivation reverses order and its two directions are inverse on closed sets, intent inclusion gives the dual concept order.

<a id="TCA6.20-T-0281"></a>

## TCA6.20-T-0281 · Meets and joins in the complete lattice of closed sets

Whole-theorem Lean verification

**Assumptions**

Let $E$ be a set and $c:\mathcal P(E)\to\mathcal P(E)$ be extensive, monotone, and idempotent. A set $C$ is closed if $c(C)=C$. Take the empty intersection to be $E$ and the empty union to be $\varnothing$.

**Statement**

The fixed points of a closure operator $c$ form a complete lattice under inclusion. For every set-indexed family of closed sets $C_i$, the meet is $\bigwedge_i C_i=\bigcap_i C_i$ and the join is $\bigvee_i C_i=c(\bigcup_i C_i)$.

**Proof**

For $I=\bigcap_i C_i$, monotonicity gives $c(I)\subseteq C_i$ for every $i$, so $c(I)\subseteq I$, and extensivity gives equality. The empty intersection $E$ is closed as well. Every common lower bound lies in $I$, proving the meet formula. The set $c(\bigcup_i C_i)$ is closed by idempotence and contains each $C_i$. If $U$ is a common closed upper bound then monotonicity gives $c(\bigcup_i C_i)\subseteq c(U)=U$, proving the join formula. In particular, $c(\varnothing)$ is bottom and $E$ is top.

<a id="TCA6.20-T-0282"></a>

## TCA6.20-T-0282 · Generation by singleton closures and the atomistic condition

Whole-theorem Lean verification

**Assumptions**

Fix a set $E$ with an extensive, monotone, idempotent closure $c$. Order closed sets by inclusion. The bottom is $c(\varnothing)$, and joins are closures of set unions. A lattice atom covers the bottom.

**Statement**

Every closed set $C$ is the join of the singleton closures of its points, $C=\bigvee_{e\in C}c(\{e\})$. The closed-set lattice is atomistic exactly when every element above bottom is the join of the lattice atoms below it.

**Proof**

For every $e\in C$, monotonicity gives $c(\{e\})\subseteq c(C)=C$ and extensivity gives $e\in c(\{e\})$. These singleton closures therefore have union $C$, whose closure is $C$. If $\varnothing$ is itself closed, the empty join is $c(\varnothing)=\varnothing$. The bottom is always the empty join of atoms, so atomisticity requires checking only the elements above it.

Take $E=\{a,b\}$ and the closure generated by the sole rule $a\mapsto b$. The closed sets are $\varnothing,\{b\},\{a,b\}$. Its only atom is $\{b\}$, whose join cannot generate the top. The singleton closure $c(\{a\})$ is the top itself.

<a id="TCA6.20-T-0285"></a>

## TCA6.20-T-0285 · Correspondence between finite geometric lattices and matroid flat lattices

Reviewed mathematical proof

**Assumptions**

A finite lattice is geometric if every element is the join of its atoms below it and it is upper semimodular. Upper semimodularity means that if $x$ covers $x\wedge y$, then $x\vee y$ covers $y$. A matroid is specified by a nonempty hereditary family with augmentation. Its rank is the largest size of an independent subset, and flats are fixed points of rank closure $\operatorname{cl}(S)=\{e:r(S+e)=r(S)\}$.

**Statement**

A finite lattice $L$ is geometric exactly when it is isomorphic to the lattice of flats of a finite matroid. From a geometric lattice, take its atoms $A$ as the ground set and put $r(S)=h(\bigvee S)$, where $h$ is height above bottom. The flat corresponding to $x\in L$ is $\{a\in A:a\le x\}$.

**Proof**

Start with a finite matroid. Extend a basis of the intersection to a basis of the first set, then extend to a basis of the union using elements from the second set. The elements newly added in the second extension and the intersection basis form an independent subset of the second set. Therefore $r(F\cup G)+r(F\cap G)\le r(F)+r(G)$. Rank submodularity gives diminishing returns, so adding elements with zero marginal rank leaves their joint marginal rank zero. Thus rank closure is monotone and preserves rank, and a rank-preserving extension has the same closure. Strict inclusion of flats increases rank. For flats $F\subsetneq G$, an element $e\in G\setminus F$ gives an intermediate flat $\operatorname{cl}(F+e)$ of rank $r(F)+1$. Hence covers correspond exactly to unit rank differences. Meets are intersections and joins are closures of unions. If $F$ covers $F\cap G$, submodularity gives $r(F\vee G)\le r(G)+1$. Since $F\not\subseteq G$, the difference is one, proving upper semimodularity. Every element that is not a loop has a singleton closure that is a rank-one atom, and every flat is the join of the atoms it contains.

Conversely, take a finite geometric lattice. To see that saturated chain length is well defined, induct on interval size. Chains with the same first cover reduce to a smaller interval. If the first covers $a,b$ differ, they meet at the bottom of the interval, so by upper semimodularity $a\vee b$ covers each. Compare the original chains with chains routed through $a\vee b$ and then through the same tail. Induction in the smaller intervals shows that the original lengths agree. Every cover therefore increases $h$ by one. Join a saturated chain from $x\wedge y$ to $x$ termwise with $y$. Each cover step either stays fixed or gives another cover. Indeed the meet of the new chain element with the preceding image is one of the two original endpoints, and upper semimodularity applies when it is the lower endpoint. Hence $h(x\vee y)-h(y)\le h(x)-h(x\wedge y)$.

Take the atom set $A$ and define $r(S)=h(\bigvee S)$. It is normalized and monotone. Adding an atom below the current join leaves it unchanged, while adding any other atom gives a cover by upper semimodularity, so rank rises by one. Since $\bigvee(S\cap T)\le(\bigvee S)\wedge(\bigvee T)$, the height inequality gives submodularity of $r$. Define independent sets by $r(S)=|S|$. The unit increment bound gives heredity. If a smaller independent $I$ cannot add any element of $J\setminus I$, every such element has zero marginal rank. Submodularity keeps their joint increment zero, implying $|J|=r(J)\le r(I)=|I|$, a contradiction when $J$ is larger and independent. Thus the family is a matroid. A maximal independent subset of any $S$ has size $r(S)$ by the same zero marginal argument. An atom belongs to the rank closure of $S$ exactly when it lies below $\bigvee S$. Every flat is therefore the set of atoms below a lattice element, and every element is generated by its atoms below. These maps are inverse and preserve order.

The exchange rule also follows. If $y\in\operatorname{cl}(X+x)\setminus\operatorname{cl}(X)$, then $X+x$ must increase rank, since otherwise its closure would equal that of $X$. Thus $r(X+x+y)=r(X+x)=r(X)+1=r(X+y)$, so $x\in\operatorname{cl}(X+y)$.

<a id="TCA6.20-T-0286"></a>

## TCA6.20-T-0286 · Finite atomistic distributive lattices and distributive matroid flat lattices

Reviewed mathematical proof

**Assumptions**

Let $L$ be a finite distributive lattice in which each element is the join of the atoms below it, with the empty join the bottom. For the matroid application take the flat lattice of a finite matroid and assume it is distributive.

**Statement**

$L$ is isomorphic to the Boolean lattice of all subsets of its atoms. After removing loops and identifying parallel elements, a matroid with distributive flat lattice becomes free.

**Proof**

If an atom $p$ lies below $x\vee y$, distributivity gives $p=(p\wedge x)\vee(p\wedge y)$. Each meet is zero or $p$, so one is $p$. Induction shows that the atoms below a finite join of atoms are precisely the joined atoms. Mapping an atom subset to its join is therefore injective, surjective by atomisticity, and preserves and reflects inclusion, giving the Boolean lattice isomorphism. The flat lattice is unchanged up to isomorphism by deleting loops and identifying parallel classes. Its atoms are the elements of the simplified matroid. A Boolean lattice has full rank equal to its number of atoms, so the simplified ground set has rank equal to its cardinality. It is independent, making the matroid free.

<a id="TCA6.20-T-0287"></a>

## TCA6.20-T-0287 · Greedy optimality characterizes finite matroid independence

Reviewed mathematical proof

**Assumptions**

Let $E$ be finite and let $\mathcal I\subseteq\mathcal P(E)$ be nonempty and hereditary. The inclusion-maximal members of $\mathcal I$ are called bases. Matroid augmentation additionally requires that for $I,J\in\mathcal I$ with $|I|<|J|$, some element of $J\setminus I$ can be added to $I$ while preserving independence. Weights are additive over elements.

**Statement**

A nonempty hereditary family $\mathcal I$ on a finite ground set is a matroid independence family exactly when, for every real weight function and every tie-breaking order, scanning elements by decreasing weight and adding them whenever independence is preserved produces a maximum-weight basis. For nonnegative weights, optimality among all independent sets gives an equivalent characterization.

**Proof**

Assume augmentation. In each prefix $E_i$ of the scan order $e_1,\ldots,e_n$, the selected set $G\cap E_i$ is maximal independent in that prefix. Once a candidate is rejected, later additions cannot restore admissibility. Augmentation makes its size the prefix rank, at least as large as that of $B\cap E_i$ for any competing independent set $B$. Write $w_i=w(e_i)$. Summation by differences of successive weights gives
$$
w(B)=w_n|B|+\sum_{i=1}^{n-1}(w_i-w_{i+1})|B\cap E_i|.
$$
The first term agrees for any two bases because all bases have the same rank. The other coefficients are nonnegative, so greedy is at least as good as every basis. With nonnegative weights, the first term also respects the prefix bound for an arbitrary independent competitor. An empty ground set has just the empty basis.

Conversely, if augmentation fails, choose witnesses $I,J$ with $|I|<|J|$ and no element of $J\setminus I$ addable to $I$. Give weight $1+\epsilon$ to $I$, weight $1$ to $J\setminus I$, and zero to all other elements, with $0<\epsilon<1/(1+|I|)$. Greedy takes all of $I$ and rejects all of $J\setminus I$, so its final weight is $(1+\epsilon)|I|$. The weight of $J$ exceeds this by $|J|-|I|-\epsilon|I\setminus J|>0$. For the basis comparison, extend $J$ to a maximal independent set. Nonnegative weights preserve its advantage. This contradicts greedy optimality for all weights in either formulation.

<a id="TCA6.20-T-0288"></a>

## TCA6.20-T-0288 · Basis exchange for a fixed family of minimal complete supports

Reviewed mathematical proof

**Assumptions**

Fix a finite ground set $E$, one closure target or task $C$, and a candidate family $\mathcal B_C\subseteq\mathcal P(E)$ of minimal complete supports. Basis exchange says that for $B,D\in\mathcal B_C$ and $e\in B\setminus D$ there is $d\in D\setminus B$ with $(B\setminus\{e\})\cup\{d\}\in\mathcal B_C$. Finite-matroid independence contains the empty set, is hereditary, and satisfies augmentation.

**Statement**

For one output target $C$, the candidate family $\mathcal B_C$ of minimal complete supports is the full basis family of a finite matroid exactly when it is nonempty and satisfies basis exchange. The resulting independent sets are precisely the subsets of these supports.

**Proof**

Assume the candidate family is nonempty and satisfies exchange. It is an antichain. If $D\subsetneq B$, any $e\in B\setminus D$ would require an exchange element in the empty set $D\setminus B$. Starting with $B$, exchange an element outside $D$ whenever one remains. Each exchange preserves size and decreases the difference, eventually reaching a member contained in $D$. The antichain property makes it equal to $D$, proving equal size.

Let $\mathcal I$ be the collection of subsets of the given bases. It contains the empty set and is hereditary. If $I,J\in\mathcal I$ and $|I|<|J|$, choose $D\in\mathcal B_C$ containing $J$. Choose a base $B$ containing $I$ with maximum overlap with $D$. An element of $J\setminus I$ in $B$ would augment $I$. If none exists, then $|B\setminus D|=|D\setminus B|\ge |J\setminus I|>|I\setminus J|\ge |I\setminus D|$. Choose $e\in B\setminus D$ outside $I$ and exchange it for $d\in D\setminus B$. The new base still contains $I$ and has greater overlap with $D$, a contradiction. Thus $\mathcal I$ satisfies augmentation and its maximal independent sets are exactly $\mathcal B_C$.

Conversely, in a given matroid take bases $B,D$ and $e\in B\setminus D$. Augment $B\setminus\{e\}$ using the same-rank base $D$. The added element lies in $D\setminus B$, and the augmented independent set has full rank, so it is a basis.

<a id="TCA6.20-T-0289"></a>

## TCA6.20-T-0289 · Relationships among finite matroids, greedoids, antimatroids, and convex geometries

Reviewed mathematical proof

**Assumptions**

A simplicial complex contains the empty set and is hereditary. A greedoid contains the empty set and satisfies accessibility and augmentation. Accessibility permits deleting one element from each nonempty feasible set. Augmentation permits adding an element from a larger feasible set to a smaller one. An antimatroid contains the empty set and is accessible and union-closed. Its ground set is the union of its feasible sets, so the whole ground set is feasible. A convex geometry is a closure with $c(\varnothing)=\varnothing$ and anti-exchange. For distinct $x,y$ outside a closed $C$, anti-exchange requires that $y\in c(C+x)$ implies $x\notin c(C+y)$, with $C+x=C\cup\{x\}$.

**Statement**

A finite matroid independence family is both a simplicial complex and a greedoid. An antimatroid feasible family is a greedoid. On the same finite ground set $E$, the complements of convex-geometry closed sets form an antimatroid feasible family, and conversely. Each one-way implication can fail when reversed on its own. A family that is both a simplicial complex and a greedoid is a matroid by heredity and augmentation.

**Proof**

Matroid heredity gives a simplicial complex and deletion accessibility, and matroid augmentation gives greedoid augmentation. In an antimatroid, reverse an accessibility sequence to build any feasible $X$ from the empty set one element at a time. If $|X|>|Y|$, take the first element $x$ appearing outside $Y$. The union of $Y$ with the prefix through that element is $Y+x$, so union closure makes it feasible.

The complements of convex-geometry closed sets are union-closed. For a proper closed $C$, choose a cover $D$ of $C$ among closed sets. If $D\setminus C$ contained two distinct elements $x,y$, minimality would give $c(C+x)=D=c(C+y)$, contradicting anti-exchange. Thus a cover adds one element. Taking complements gives deletion accessibility. Closed $E$ and $\varnothing$ give feasible $\varnothing$ and $E$.

Conversely, the feasible complements of an antimatroid contain $E$ and $\varnothing$ and are intersection-closed. They define a closure by intersections. If $x,y$ outside a closed set $C$ mutually triggered each other, follow a feasible deletion sequence from $E\setminus C$ to the empty set. Immediately after the first deletion of one of $x,y$, the other remains in the current feasible set. Its complement is closed and contains $C$ and the deleted element but excludes the other, contradicting mutual triggering. This gives anti-exchange.

Three finite examples show failures in reverse. The hereditary family $\{\varnothing,\{a\},\{b\},\{c\},\{b,c\}\}$ fails augmentation between $\{a\}$ and $\{b,c\}$. The chain $\{\varnothing,\{a\},\{a,b\}\}$ is accessible and satisfies augmentation but is not hereditary. The greedoid $\{\varnothing,\{a\},\{b\}\}$ is not union-closed.

<a id="TCA6.20-T-0290"></a>

## TCA6.20-T-0290 · The unique extreme-point generator in a finite convex geometry

Reviewed mathematical proof

**Assumptions**

Let $c$ be a closure operator on a finite ground set $E$ with $c(\varnothing)=\varnothing$. For closed $D$ and distinct $x,y$ outside $D$, anti-exchange says that $y\in c(D\cup\{x\})$ implies $x\notin c(D\cup\{y\})$. Put $\operatorname{ex}(C)=\{x\in C:x\notin c(C\setminus\{x\})\}$. A generator $B$ has $c(B)=C$.

**Statement**

In a finite convex geometry, every closed set $C$ is generated by its extreme points $\operatorname{ex}(C)$. This set is its unique inclusion-minimal generator.

**Proof**

Every generator contains every extreme point. If an extreme point $x$ were absent from $B$, then $B\subseteq C\setminus\{x\}$, so monotonicity would put $x$ in $c(B)\subseteq c(C\setminus\{x\})$, a contradiction.

By finiteness choose an inclusion-minimal generator $B$ of $C$. Suppose $b\in B$ is not extreme. Let $D_0=c(B\setminus\{b\})$, which excludes $b$ by minimality. Add the elements of $C\setminus(D_0\cup\{b\})$ one by one, taking closure after each. The final closure contains $c(C\setminus\{b\})$, so there is a first step at which $b$ appears. Write $z$ for the element added then and $D$ for the preceding closed set. Both $b,z$ are outside $D$ and $b\in c(D\cup\{z\})$. Anti-exchange excludes $z$ from $c(D\cup\{b\})$. Yet $D\cup\{b\}$ contains $B$, so its closure contains $C$ and hence $z$, a contradiction. Thus $B$ contains only extreme points. Since every minimal generator also contains all extreme points, each equals $\operatorname{ex}(C)$.

<a id="TCA6.20-T-0291"></a>

## TCA6.20-T-0291 · Simultaneous exchange and anti-exchange force the identity closure on a finite ground set

Reviewed mathematical proof

**Assumptions**

The closure $c$ is extensive, monotone, and idempotent. Matroid exchange says $y\in c(S\cup\{x\})\setminus c(S)$ implies $x\in c(S\cup\{y\})$. Anti-exchange says that for distinct $x,y$ outside closed $S$, membership $y\in c(S\cup\{x\})$ implies $x\notin c(S\cup\{y\})$. Finite character means $c(X)$ is the union of $c(F)$ over finite subsets $F\subseteq X$.

**Statement**

On a finite ground set, a closure $c$ with $c(\varnothing)=\varnothing$ that satisfies both matroid exchange and convex-geometry anti-exchange has $c(X)=X$ for every $X\subseteq E$. The same conclusion holds on an infinite ground set if the closure has finite character.

**Proof**

For closed $S$ and $x\notin S$, extensivity gives $S\cup\{x\}\subseteq c(S\cup\{x\})$. If the closure also contained another $y\notin S\cup\{x\}$, exchange and $c(S)=S$ would give $x\in c(S\cup\{y\})$, contradicting anti-exchange. Thus adding one element to a closed set leaves it closed. Start at the closed empty set and add the elements of any finite set one at a time. Every finite set is closed, proving the finite-ground result. With finite character, taking the union of the closures of finite subsets gives $c(X)=X$ for all $X$.

<a id="TCA6.20-T-0292"></a>

## TCA6.20-T-0292 · Submodularity and rank closure of a finite matroid

Reviewed mathematical proof

**Assumptions**

Fix a finite ground set $E$ and a nonempty hereditary independence family $\mathcal I$ satisfying augmentation. Define $r(X)=\max\{|I|:I\subseteq X,\ I\in\mathcal I\}$ and $X+e=X\cup\{e\}$. Submodularity means $r(A)+r(B)\ge r(A\cup B)+r(A\cap B)$.

**Statement**

Finite matroid rank $r(X)$ is normalized, monotone, and submodular, with every single-element increment in $\{0,1\}$. The zero-increment set $c_r(X)=\{e:r(X+e)=r(X)\}$ defines a closure operator satisfying matroid exchange.

**Proof**

The empty set has rank zero. Enlarging $X$ enlarges the candidates for maximum independent size, giving monotonicity. Removing $e$ from a largest independent set in $X+e$ loses at most one element, so each increment is at most one. Augmentation lets us extend any independent set to a basis in its containing set, and all maximal independent sets there have size equal to rank. Extend a basis $I$ of $A\cap B$ to a basis $J$ of $A$, then to a basis $K$ of $A\cup B$. The elements of $K\setminus J$ all belong to $B\setminus A$, because $J$ is already maximal inside $A$. The set $(K\setminus J)\cup I$ is independent inside $B$, giving $r(A\cup B)-r(A)+r(A\cap B)\le r(B)$ and hence submodularity.

Rank closure is extensive because an existing member has zero increment. Submodular diminishing returns keeps any zero increment at zero on larger sets, so closure is monotone. Adding the elements of $c_r(X)$ to $X$ one by one leaves rank unchanged. If adding an element to $c_r(X)$ also leaves rank unchanged, monotonicity implies that adding it to $X$ does the same. It already belongs to $c_r(X)$, proving idempotence.

If $y\in c_r(X+x)\setminus c_r(X)$, then $r(X+x+y)=r(X+x)$ and $r(X+y)=r(X)+1$. Monotonicity and unit increments give $r(X+x+y)=r(X+y)$, so $x\in c_r(X+y)$, which is exchange.

<a id="TCA6.20-T-0293"></a>

## TCA6.20-T-0293 · Zero-marginal closure of a finite polymatroid and the exchange boundary

Reviewed mathematical proof

**Assumptions**

Let $E$ be finite and $f:\mathcal P(E)\to\mathbb R$ be monotone and submodular, so $f(A)+f(B)\ge f(A\cup B)+f(A\cap B)$. Subtracting a constant enforces $f(\varnothing)=0$ with all marginals unchanged. Write $X+e=X\cup\{e\}$.

**Statement**

A monotone submodular function $f$ on a finite ground set gives a zero-marginal closure $c_f(X)=\{e:f(X+e)=f(X)\}$. Even when $f$ is normalized, this closure can violate matroid exchange.

**Proof**

An element already in $X$ has zero marginal, giving extensivity. When $X\subseteq Y$, diminishing returns and monotonicity keep every zero marginal from $X$ at zero on $Y$, giving monotonicity of $c_f$. For any $z\in c_f(X)$, adding $z$ either to $X$ or to $X+e$ gives zero marginal. Add every element of $Z=c_f(X)$ in turn in each case, obtaining $f(Z)=f(X)$ and $f(Z+e)=f(X+e)$. Subtracting shows the marginal of $e$ agrees on $Z$ and $X$, so $c_f(Z)=Z$.

Take $E=\{a,b\}$ and let $f$ count covered objects, with $a$ covering $\{1\}$ and $b$ covering $\{1,2\}$. This is normalized, monotone, and submodular because a new coverage contribution for each object can only decrease as the existing set grows. Then $c_f(\varnothing)=\varnothing$, with $a\in c_f(\{b\})$ but $b\notin c_f(\{a\})$, violating exchange.

<a id="TCA6.20-T-0294"></a>

## TCA6.20-T-0294 · Optimal sorted chain marginals for a polymatroid

Reviewed mathematical proof

**Assumptions**

Let $E$ be finite and put $z(T)=\sum_{e\in T}z_e$. Define $P(f)=\{z\in\mathbb R_{\ge0}^E:z(T)\le f(T)\text{ for every }T\subseteq E\}$ and $B(f)=\{z\in P(f):z(E)=f(E)\}$. Order $\pi$ so $w_{\pi(1)}\ge\cdots\ge w_{\pi(n)}\ge0$, and write $S_k=\{\pi(1),\ldots,\pi(k)\}$ and $S_0=\varnothing$.

**Statement**

For a normalized, monotone, submodular capacity $f$ and nonnegative weights $w$, any order of decreasing weights gives a chain-marginal vector $z^\star_{\pi(k)}=f(S_k)-f(S_{k-1})$ maximizing $w^\top z$ over the polymatroid $P(f)$. It is a vertex, and it is integral when $f$ is integer-valued.

**Proof**

Monotonicity makes each coordinate of $z^\star$ nonnegative. For any $T$ and $\pi(k)\in T$, the background $T\cap S_{k-1}$ is contained in $S_{k-1}$. Diminishing returns gives $z^\star_{\pi(k)}\le f(T\cap S_k)-f(T\cap S_{k-1})$. Summing over $T$ telescopes to $z^\star(T)\le f(T)$. Thus $z^\star$ is feasible and satisfies $z^\star(S_k)=f(S_k)$.

For any feasible $z$, summation by weight differences yields
$$
w^\top z=\sum_{k=1}^{n-1}(w_{\pi(k)}-w_{\pi(k+1)})z(S_k)+w_{\pi(n)}z(E).
$$
All coefficients are nonnegative. Applying the prefix constraints termwise gives a bound attained by $z^\star$ in every term. If $z^\star$ were a nontrivial convex combination of two feasible vectors, equality in every prefix constraint would force both vectors to meet every prefix at equality. Successive differences uniquely specify each coordinate, so both vectors would equal $z^\star$, proving it is a vertex. Integer capacities give integer successive differences. On the empty ground set the only vector is zero.

<a id="TCA6.20-T-0296"></a>

## TCA6.20-T-0296 · Submodularity is characterized by second differences in every background

Reviewed mathematical proof

**Assumptions**

Let $E$ be finite and $f:\mathcal P(E)\to\mathbb R$. Define $m_f(T)=\sum_{R\subseteq T}(-1)^{|T|-|R|}f(R)$, write $S+i=S\cup\{i\}$, and set $\partial_{ij}f(S)=f(S+i+j)-f(S+i)-f(S+j)+f(S)$. Submodularity means $f(A)+f(B)\ge f(A\cup B)+f(A\cap B)$.

**Statement**

A set function $f$ on a finite ground set is submodular exactly when $\partial_{ij}f(S)\le0$ for every background $S$ and distinct $i,j$ outside $S$. Möbius coefficients of order three or higher can have either sign.

**Proof**

Apply submodularity to $S+i$ and $S+j$ to obtain $\partial_{ij}f(S)\le0$. Conversely, the condition says that a single-element marginal cannot increase when the background gains one element. Repeated enlargement gives diminishing returns for arbitrary nested backgrounds. Starting from $A\cap B$ and $B$, add the elements of $A\setminus B$ in the same order. Each increment on the smaller background is at least as large. Summing gives $f(A)-f(A\cap B)\ge f(A\cup B)-f(B)$, which is submodularity.

Boolean inversion gives $f(U)=\sum_{T\subseteq U}m_f(T)$. Direct substitution also proves this because summing alternately over the intermediate subsets containing a fixed $R$ leaves only $R=U$. When inserted into the second difference, only terms containing both $i,j$ remain, giving $\partial_{ij}f(S)=\sum_{D\subseteq S}m_f(D+i+j)$. For any $k\ge3$, take $|E|=k$, assign $-1$ to every size-two coefficient, choose $m_f(E)$ to be either $1/2$ or $-1/2$, and set the remaining coefficients to zero. Define $f$ by summing the coefficients over subsets. Each second difference is $-1$, or $-1+m_f(E)$ when the background contains all remaining elements. Both are negative, while the chosen order-$k$ coefficient can have either sign.

<a id="TCA6.20-T-0300"></a>

## TCA6.20-T-0300 · Counting all subsets generating one closed set by size

Whole-theorem Lean verification

**Assumptions**

Let $E$ be a finite ground set, $c$ a closure on $\mathcal P(E)$, and $L$ its closed-set lattice under inclusion. The Möbius kernel of $L$ is $\mathfrak m_L$. Let $z$ be a formal variable and include all subsets $X\subseteq E$ in $a_C$, including the empty set.

**Statement**

For a fixed closed set $C$, let $a_C(z)=\sum_{c(X)=C}z^{|X|}$. Then
$$
a_C(z)=\sum_{D\subseteq C,\ D\in L}\mathfrak m_L(D,C)(1+z)^{|D|}.
$$
Its value at $z=1$ counts all subsets generating $C$, and $[z^k]a_C(z)$ counts those of size $k$.

**Proof**

For closed $D$, extensivity and monotonicity with $c(D)=D$ give $c(X)\subseteq D$ if and only if $X\subseteq D$. Hence
$$
\sum_{C\subseteq D,\ C\in L}a_C(z)=\sum_{X\subseteq D}z^{|X|}=(1+z)^{|D|}.
$$
The last formula assigns a factor $1$ or $z$ to excluding or including each element of $D$. Möbius inversion of this finite lattice accumulation gives the formula, with all operations valid in the polynomial ring. Evaluation at $z=1$ and coefficient extraction give the respective counts.

<a id="TCA6.20-T-0302"></a>

## TCA6.20-T-0302 · A Carathéodory bound for finite abstract closure spaces

Reviewed mathematical proof

**Assumptions**

Fix a finite ground set $E$ and an extensive, monotone, idempotent closure $c$. Its Carathéodory number is the least nonnegative integer such that whenever $p\in c(X)$, there is a subset $Y\subseteq X$ with size at most that integer and $p\in c(Y)$.

**Statement**

On a ground set $E$ of size $n$, every closure operator has Carathéodory number at most $n$. Finiteness alone permits arbitrarily large necessary generators.

**Proof**

For any $p\in c(X)$, the candidate family $\{Y\subseteq X:p\in c(Y)\}$ is nonempty because it contains $X$, and it is finite. Take an inclusion-minimal candidate $Y$. Its size is at most $|X|\le n$, so the Carathéodory number exists and is at most $n$.

To test a bound independent of ground-set size, take any $m\ge1$, inputs $A=\{a_1,\ldots,a_m\}$, and an additional element $p$. Use the sole rule that adds $p$ once all of $A$ is present. This defines a closure because adding $p$ changes none of the prerequisites. Then $p\in c(A)$ and no proper subset of $A$ generates $p$. Every such witness must use all $m$ inputs.

<a id="TCA6.20-T-0303"></a>

## TCA6.20-T-0303 · Algebraicity and compact elements of a finite-character closure lattice

Reviewed mathematical proof

**Assumptions**

Let $E$ be a set and $c$ a closure operator satisfying $c(X)=\bigcup_{F\subseteq X,\ F\text{ finite}}c(F)$. Closed sets are ordered by inclusion, and arbitrary joins are closures of unions. A directed family is nonempty and every pair has a common upper bound in the family. A closed set $K$ is compact if containment in a directed join entails containment in one member.

**Statement**

The closed-set lattice of a finite-character closure is algebraic. Its compact elements are exactly the closures of finite sets, and every closed set is the directed join of these compact elements below it.

**Proof**

For a directed family of closed sets $\{D_i\}$ put $U=\bigcup_iD_i$. Any $x\in c(U)$ has a finite witness $F\subseteq U$ with $x\in c(F)$ by finite character. Directedness puts all of $F$ in some $D_j$, so $x\in D_j\subseteq U$. Thus $U$ is closed and is the directed join.

If $F$ is finite with $c(F)\subseteq\bigvee_iD_i=U$, then all of $F$ lies in one $D_j$ and $c(F)\subseteq D_j$, proving compactness. For any closed $C$, the family of closures of finite $F\subseteq C$ is directed because $c(F_1\cup F_2)$ bounds each pair within the family. Finite character gives $C$ as its directed join. If $C$ is itself compact, it is contained in some $c(F)$ from its own family, and $c(F)\subseteq C$, so $C=c(F)$. This proves both the compact-element characterization and algebraicity.

<a id="TCA6.20-T-0304"></a>

## TCA6.20-T-0304 · The regional kernel and admissible regrouping of a common event dictionary

Reviewed mathematical proof

**Assumptions**

Use a standard Borel feasible regional state space $E_R$ with the same shared state, port, resource budget and overlap conditions. Its typed event dictionary is a finite or countable disjoint union of local, interaction, common-shock and external events. Each key has one owner and receipt key, and each measurable subprobability kernel $Q_e$ stays in the feasible space. Put $q_e(z)=Q_e(z,E_R)$ and assume $\sum_e q_e(z)\le1$, with an initial law on $E_R$.

**Statement**

$K_R(z,A)=\sum_eQ_e(z,A)+(1-\sum_eq_e(z))\delta_z(A)$ is a normalized Markov kernel with a single global self-loop remainder. It determines a unique discrete path law with the strong Markov property. Admissible regrouping yields the same kernel and path law when it transports the same joint event kernels, shared resources and common shocks and fills the global remainder only once.

**Proof**

For each $z$, the nonnegative countable sum is a measure by exchanging the event sum with sums over disjoint sets. For each $A$, increasing measurable partial sums give measurability. The map $z\mapsto\delta_z(A)$ is measurable, and normalization forces the nonnegative remainder coefficient. Thus $K_R$ is a probability kernel. Iterating it with the initial law gives consistent finite-dimensional laws. The kernel extension theorem gives the unique path law on the standard Borel path space, with the Markov property from the final conditional kernel. For a discrete stopping time, apply the deterministic-time conditional law on each $\{\sigma=n\}$ and sum. This gives the strong Markov property and the restarted path law.

Regrouping the same dictionary leaves the nonnegative countable sum and the global remainder unchanged. Rebracketing a fixed finite sequence of composed kernels is also valid by Fubini. Both arguments require the same joint event dictionary, unique common shocks and shared eligibility. For a counterexample let a common shock jump from $z$ to $y$ with mass $1/4$ in a two-state model. Posting it in both groups and then re-normalizing by a new self-loop raises the jump probability from $1/4$ to $1/2$, despite preserving total mass one. Uncountably many events require a separate event measure and kernel integration contract.

<a id="TCA6.20-T-0318"></a>

## TCA6.20-T-0318 · M14-R36-ET-EXIT-OPPORTUNITY-01: Net capacity and opportunity-set inclusion after Earth exit

Reviewed mathematical proof

**Assumptions**

Fix the Earth comparison window, regional boundary, focal carrier $i$, action domain $\mathcal A_i$, typed requirement $\mathbf W_i(a,t)$, resource order $\preceq$, and compatibility predicate. Let $\mathbf b^0,\mathbf b^1$ be actually accessible net resource vectors before and after exit. The net account includes release of control, compatible recovery, restored capacity, unlocked interfaces, impact damage, irreversible losses, and new occupancy by other competitors.

**Statement**

If $\mathbf b^1\succeq\mathbf b^0$, then $\Omega_i(\mathbf b^0,t)\subseteq\Omega_i(\mathbf b^1,t)$. Inclusion is strict if there is a newly feasible action outside the old set. Exit alone does not guarantee a weak increase in net resources.

**Proof**

By definition $\Omega_i(\mathbf b,t)=\{a\in\mathcal A_i:\mathbf W_i(a,t)\preceq\mathbf b,\ \mathsf{Compat}_i(a,t)=1\}$. For any formerly feasible action, transitivity gives $\mathbf W_i(a,t)\preceq\mathbf b^0\preceq\mathbf b^1$. Its fixed compatibility predicate remains one, so it is feasible in the new set. A new element outside the old set makes inclusion strict. The net exit change is the sum of four release and recovery terms minus impact damage, irreversible loss, and added occupancy. For a single resource, let the old capacity be two, release one unit of control, and lose two units to impact, with all other terms zero. The new accessible quantity is one, ruling out a formerly feasible action requiring two. Even an expanded opportunity set does not establish adoption, reproductive success, actual TechCore novelty, or improved $T_E$.

<a id="TCA6.20-T-0322"></a>

## TCA6.20-T-0322 · M14-R36-ET-SMALL-NOVELTY-HIGH-LEVERAGE-01: An arbitrarily small new TechCore share can be essential for a new capability

Reviewed mathematical proof

**Assumptions**

Use a finite typed carrier model permitting nonadditive integration. Fix input and output capability tests and a pre-outcome $\texttt{GeneIdentityCard}$ giving functional boundary, resolution, inheritance map, identity distance, tolerance, ancestral domain, cutoff time, and negative control. Old and new identities in the construction are specified by the model, and all TechCores have equal weight in the share.

**Statement**

For every $\epsilon>0$ there is a finite model in which the new TechCore share is less than $\epsilon$, all old capabilities are retained, one capability is strictly gained, and deleting the new TechCore removes that gain.

**Proof**

Choose an integer $m\ge1$ with $m>\epsilon^{-1}-1$. Give each of $m$ old TechCores a binary input $x_j$ and old capability $f_j=x_j$. Add one equally weighted interface TechCore $g_*$ with binary input $x_*$, and define the new capability by $y=x_*\prod_{j=1}^m x_j$. At baseline all old inputs are one and $x_*=0$, so the old capabilities are present and $y=0$. In the new system set $x_*=1$, leaving all the old inputs and readouts unchanged. Now $y=1$. Removing $g_*$ sets its input back to zero with the rest fixed, making that interface essential to the added capability in this construction. The new share is $1/(m+1)<\epsilon$. This rules out a universal strictly positive minimum new share for every model of additional capability. It measures no real lineage share. Novelty remains open when the actual ancestral domain is incomplete, and an added capability does not by itself establish an improvement in $T_E$.

<a id="TCA6.20-T-0377"></a>

## TCA6.20-T-0377 · NT-MC-01: Foata layering for a finite trace

Reviewed mathematical proof

**Assumptions**

Let $\Sigma$ be a finite alphabet with fixed symmetric irreflexive independence relation $I\subseteq\Sigma^2$ and dependence relation $D=\Sigma^2\setminus I$. Adjacent swaps of independent letters generate trace equivalence.

**Statement**

Every nonempty trace has a unique Foata layer sequence $C_1\cdots C_m$. Each layer is a nonempty set of pairwise independent letters, and every event of a later layer depends on at least one event of the immediately preceding layer. Within-layer order is arbitrary.

**Proof**

For any representative word use occurrences as events, add a forward edge for every dependent ordered pair, and take transitive closure. An adjacent independent swap preserves all directed dependency edges. Let $h(v)=1+\max h(u)$ over direct dependency predecessors, with empty maximum zero. Every dependent pair has an edge in its original word order, hence different heights. Each height layer therefore consists of pairwise independent events. An event of height $k+1$ has a dependency predecessor of height $k$ by the attained maximum. Sorting by height, with arbitrary order within each layer, gives a linear extension of this poset. Successively move the first unmatched event of the target extension left into place. Any crossed event precedes it in the current extension and follows it in the target extension, so they are incomparable and have independent labels. These adjacent swaps connect the two extensions and show that the height order represents the same trace. Conversely in any proposed layer sequence with the stated conditions, each dependency predecessor lies in an earlier layer, so height in layer $k$ is at most $k$. For $k>1$, the required predecessor in layer $k-1$ and induction give height at least $k$. Thus the claimed layers are precisely the height layers. The empty trace has zero layers. Actual independence requires validation, and resource delays are not removed by the layering.

<a id="TCA6.20-T-0383"></a>

## TCA6.20-T-0383 · Every homomorphism into a commutative target factors through abelianization

Reviewed mathematical proof

**Assumptions**

Let $\Sigma^*$ be the free monoid on an alphabet $\Sigma$, let $M$ be a commutative monoid, and let $f:\Sigma^*\to M$ be a monoid homomorphism. Write $\operatorname{ab}(w)\in\mathbb N^{(\Sigma)}$ for the finitely supported vector of letter counts.

**Statement**

There is a unique monoid homomorphism $\bar f:\mathbb N^{(\Sigma)}\to M$ such that $f=\bar f\circ\operatorname{ab}$.

**Proof**

Commutativity gives $f(ab)=f(a)f(b)=f(b)f(a)=f(ba)$, and the equality persists after concatenating arbitrary contexts on both sides. Words with the same counts are related by adjacent transpositions that successively move the next letter of the target word into place. Set $\bar f((n_a)_a)=\prod_a f(a)^{n_a}$. The product is finite and independent of order, coordinatewise addition of counts multiplies products, and the zero vector yields the unit. Multiplying the letter images proves the factorization. Each finitely supported count vector is realized by a word, so $\operatorname{ab}$ is surjective and its factor map is unique. If an evaluation distinguishes order, resetting a binary state to zero and then to one gives the constant one, while the reverse order gives the constant zero. These actions exhibit an order distinction that the commutative count omits.

<a id="TCA6.20-T-0385"></a>

## TCA6.20-T-0385 · The minimal congruence for swapping independent letters

Reviewed mathematical proof

**Assumptions**

Let $\Sigma^*$ be the free word monoid, and let $I\subseteq\Sigma\times\Sigma$ be a given symmetric, irreflexive independence relation. Let $\equiv_I$ be generated by adjacent independent swaps in arbitrary left and right contexts, and let $\pi_I:\Sigma^*\to\mathbb M(\Sigma,I)$ be the quotient map.

**Statement**

The relation $\equiv_I$ is the smallest monoid congruence equating $ab$ and $ba$ for all $(a,b)\in I$. For any monoid $N$, a homomorphism $g:\Sigma^*\to N$ satisfying $g(a)g(b)=g(b)g(a)$ for each $(a,b)\in I$ factors uniquely through $\pi_I$ as a monoid homomorphism.

**Proof**

Take the reflexive, symmetric, transitive closure of all rewrites $xaby\leftrightarrow xbay$. Each rewrite allows arbitrary contexts, so entire rewrite sequences can be prefixed and suffixed by arbitrary words. The resulting equivalence is compatible with concatenation on both sides and is a monoid congruence. Any congruence containing the generating pairs contains each contextual rewrite and therefore each finite rewrite chain, proving minimality. The homomorphism $g$ agrees on both sides of each generating pair and hence of each contextual rewrite and each entire chain. Define $\bar g([w])=g(w)$. It is well-defined and preserves the product and unit. Surjectivity of $\pi_I$ gives uniqueness. The independence relation is a given input to this construction.

<a id="TCA6.20-T-0386"></a>

## TCA6.20-T-0386 · The dependent-pair projection criterion

Reviewed mathematical proof

**Assumptions**

Let $\Sigma$ be a finite alphabet and $I$ a symmetric, irreflexive relation. The dependence relation $D=(\Sigma\times\Sigma)\setminus I$ contains the diagonal. Write $\pi_A(w)$ for the result of deleting from $w$ all letters outside $A$, and $\equiv_I$ for the trace congruence generated by adjacent independent swaps.

**Statement**

For all words $u,v$, $u\equiv_I v$ if and only if $\pi_{\{a,b\}}(u)=\pi_{\{a,b\}}(v)$ for every $(a,b)\in D$. When $a=b$, equality of the projections is equality of the occurrence counts.

**Proof**

An adjacent independent swap leaves each dependent-pair projection unchanged, since such a projection retains at most one of the two swapped letters. Conversely the diagonal projections give the common count of every letter, so number same-letter occurrences by their order. The common projection for each pair of distinct dependent letters gives the relative order of any two corresponding occurrences. Same-letter dependence edges are fixed by occurrence numbers. Thus the two words give identical required directed edges and the same poset after transitive closure. Both words are linear extensions of that poset. To transform one extension to the other, move the first unmatched event of the target extension forward to its target position and repeat. If a crossed event were required to precede it, the target extension would be invalid. If the crossed event were required to follow it, the current extension would be invalid. Each crossed event is therefore incomparable. Occurrences with dependent labels always have an order edge, so every swap uses independent letters, yielding $u\equiv_I v$.

<a id="TCA6.20-T-0387"></a>

## TCA6.20-T-0387 · Traces correspond to labeled dependence posets

Reviewed mathematical proof

**Assumptions**

Fix a symmetric, irreflexive independence relation $I$ and its complement $D$. For a finite word $w=a_1\cdots a_n$, take each occurrence as a labeled event $i$. Add a forward edge for $i<j$ with $(a_i,a_j)\in D$ and then take the transitive closure to obtain the labeled poset $P(w)$.

**Statement**

Finite words $u,v$ represent the same trace if and only if $P(u)$ and $P(v)$ are label-preservingly isomorphic. The word representatives of a trace are exactly the sequences of labels read along the linear extensions of its poset.

**Proof**

An adjacent independent swap changes the relative order of only the two swapped events. Their labels are independent, so they have no dependence edge between them, and all generating edges and their transitive closure are preserved. Since the diagonal lies in $D$, occurrences of each label form a chain, and a label-preserving isomorphism respects their occurrence ranks. Conversely, use such an isomorphism to identify the events. The two words are then linear extensions of the same poset. Successively move the first remaining event of the target extension forward. Each crossed event occurs before it in the current extension and after it in the target extension, so the two are incomparable and their labels independent. After finitely many swaps the target word is reached, proving trace equivalence. The same exchange argument reaches any linear extension, and every representative preserves the poset. Since same-label events follow their chain in every extension, the label word determines every specific occurrence selected, giving a bijection between extensions and word representatives.

<a id="TCA6.20-T-0388"></a>

## TCA6.20-T-0388 · Sufficient conditions for safe concurrent swaps

Reviewed mathematical proof

**Assumptions**

Fix a trace congruence $\equiv_I$, a TechCore equivalence relation $\equiv^K$ on outputs, and an actual or specification-level partial evaluation $\operatorname{ev}:\operatorname{Dom}\subseteq\Sigma^*\to\mathcal A$. Require trace saturation of the domain. For every $x,y$ and $(a,b)\in I$, require the outputs of $xaby$ and $xbay$ to be TechCore equivalent whenever both terms are defined. When proof-relevant witnesses are retained, require acceptance certificates to transport along every such swap in either direction.

**Statement**

The evaluation descends uniquely to a partial evaluation $\overline{\operatorname{ev}}:\operatorname{Dom}/\!{\equiv_I}\to\mathcal A/\!{\equiv^K}$ on the trace monoid. Under the certificate transport condition, changing the representative also preserves existence of the required certificates.

**Proof**

Saturation makes every representative of a trace class defined, or every representative undefined. If one word of a trace class is defined, every elementary swap in a chain to any other representative stays in the domain. Apply contextual output equivalence at every step and transitivity at the end. Thus $[w]\mapsto[\operatorname{ev}(w)]$ is well-defined, and surjectivity of the domain projection onto its quotient makes it unique. These first two conditions suffice for a set-theoretic partial evaluation. If acceptance certificates must also be preserved, compose certificate transports along the chain. Each step preserves acceptance, so the new representative has a certificate. This argument preserves certificate existence and requires no equality of the objects transported along different chains. Without domain saturation, let $(a,b)\in I$ and let only $ab$ be in the domain. Then $ab$ and $ba$ have the same trace but different definedness. Even if both words are defined, inequivalent actual outputs defeat invariance under the swap.

<a id="TCA6.20-T-0391"></a>

## TCA6.20-T-0391 · Path identification in a quotient by a relation ideal

Reviewed mathematical proof

**Assumptions**

Let $kQ$ be the path algebra with left-to-right concatenation. For composable $\alpha,\beta$ and a path $\gamma$ parallel to $\alpha\beta$, let $J=\langle\alpha\beta-\gamma\rangle$ be the generated two-sided ideal and $A=kQ/J$. Use matrices acting on row vectors by right multiplication. A path from a vertex of dimension $d_i$ to one of dimension $d_j$ has a $d_i\times d_j$ matrix, so $M(pq)=M(p)M(q)$.

**Statement**

For parallel paths $p,q$, equality $[p]=[q]$ in $A$ is equivalent to $p-q\in J$. In particular, $[\alpha\beta]=[\gamma]$, and every matrix representation of $A$ satisfying the presentation has $M(\alpha)M(\beta)=M(\gamma)$. If actual evaluation is sound for $J$ on a common admissible domain, equality of quotient classes implies TechCore equivalence of the outputs.

**Proof**

The two-sided ideal makes the product compatible with changes of representative. If $x-x',y-y'\in J$, then $xy-x' y'=(x-x')y+x'(y-y')\in J$. Thus the quotient product inherits associativity. The additive quotient has kernel $J$, giving the criterion for equality of path classes. The generating difference lies in $J$, and so does $u(\alpha\beta-\gamma)v$ in any common composable context $u,v$. The relation is therefore preserved in such contexts. A representation preserves multiplication and gives the matrix equality. For actual evaluation, the compared paths must have a common applicable input and admissible evidence of actual evaluation. On that domain, if soundness $p-q\in J\Rightarrow\operatorname{ev}(p)\equiv^K\operatorname{ev}(q)$ is established, equality in the quotient gives TechCore equivalence. The actual domain, its evidence, and reverse completeness are separate obligations.

<a id="TCA6.20-T-0392"></a>

## TCA6.20-T-0392 · Boolean matrix powers detect the existence of paths

Reviewed mathematical proof

**Assumptions**

Let $B$ be the Boolean adjacency matrix of a finite directed graph on $n\ge1$ vertices. Matrix multiplication uses $\vee$ for addition and $\wedge$ for multiplication, with $B^0=I$, the Boolean identity matrix.

**Statement**

For each $m\ge0$, $(B^m)_{ij}=1$ if and only if an $i$-to-$j$ walk of length exactly $m$ exists. The reachability closure with zero steps allowed is $B^*=I\vee B\vee\cdots\vee B^{n-1}$.

**Proof**

For $m=0$, staying at the starting vertex is the only possibility, as given by the diagonal of $I$. Given the length-$m$ claim, $(B^{m+1})_{ij}=\bigvee_v((B^m)_{iv}\wedge B_{vj})$. The right side is one exactly when some length-$m$ walk reaches a vertex $v$ followed by an edge to $j$. This is the last-edge decomposition and proves the claim by induction. For a reachable pair, whenever a walk visits a vertex twice, remove the intervening closed segment. The endpoints are unchanged. Repetition of this deletion yields a simple path of length at most $n-1$. A vertex reaches itself by the zero-length path. This proves the finite Boolean disjunction. Exact-length walks may repeat vertices and edges, and Boolean powers detect existence.

<a id="TCA6.20-T-0400"></a>

## TCA6.20-T-0400 · Semiring matrix powers aggregate ordered path weights at a fixed length

Reviewed mathematical proof

**Assumptions**

Use a finite directed graph, semiring $\mathbb S$, and edge weights $\omega(e)\in\mathbb S$. Aggregate parallel one-step edges by semiring addition to obtain $A_{ij}$, with zero for no edge.

**Statement**

For $m\ge0$, $(A^m)_{ij}$ is the semiring sum of weights over all $m$-step walks from $i$ to $j$, with edge weights multiplied in walk order.

**Proof**

At $m=0$, the identity matrix counts the empty walk at each vertex, with empty product one. Given the statement for $m$, expand $(A^{m+1})_{ij}=\sum_k(A^m)_{ik}A_{kj}$ and distribute over the parallel edges in the last step. Each walk of length $m+1$ is uniquely determined by its penultimate vertex, length-$m$ prefix and final edge. No commutation of factors within a walk is needed. Ordinary arithmetic, Boolean, and min-plus semirings implement different readings. Actual probability semantics additionally require a joint path contract.

<a id="TCA6.20-T-0401"></a>

## TCA6.20-T-0401 · Min-plus closure gives shortest-path cost

Reviewed mathematical proof

**Assumptions**

Use a directed graph on $n$ vertices, with missing-edge cost $+\infty$ and the minimum of any parallel-edge costs in $C$. Min-plus addition is minimum and multiplication is ordinary addition. Fix $i,j$. The main case has nonnegative costs, or more generally no negative cycle reachable from $i$ and leading to $j$.

**Statement**

The $(i,j)$ entry of $C^*=I_{\min}\oplus C\oplus\cdots\oplus C^{\otimes(n-1)}$ is the shortest cost, where $I_{\min}$ is zero on the diagonal and infinity elsewhere. Unreachable pairs have cost $+\infty$, and a relevant negative cycle produces infimum $-\infty$ over finite walks.

**Proof**

Fixed-length shortest cost splits by the final edge, giving the min-plus recurrence. In the absence of a relevant negative cycle, every closed subwalk on an $i$-to-$j$ walk has nonnegative cost, since it decomposes into relevant simple cycles. Removing it cannot increase cost. Repetition gives a simple path with at most $n-1$ edges or, when $i=j$, an empty path. Minimizing over the finite family is exactly the stated matrix sum. If there is a relevant negative cycle, approach it, repeat it arbitrarily many times, and continue to $j$. The resulting costs tend to $-\infty$, so no finite walk realizes the infimum.

<a id="TCA6.20-T-0404"></a>

## TCA6.20-T-0404 · Input-output growth in a reducible graph uses relevant strongly connected components

Reviewed mathematical proof

**Assumptions**

Fix a finite weighted directed graph, source set $S$ and target set $T$. A strongly connected component is relevant if reachable from $S$ and able to reach $T$. Assign value $-\infty$ to lengths with no such walk.

**Statement**

If a relevant component contains a cycle, let $\lambda_{S,T}$ be the maximum cycle mean among them. The largest weight $W_n$ of length-$n$ walks from $S$ to $T$ then satisfies $\limsup_{n\to\infty}W_n/n=\lambda_{S,T}$. Without a relevant cycle the feasible lengths are bounded. An identical slope at every feasible length requires a further periodic reachability condition.

**Proof**

The condensation graph is acyclic, since a cycle of components would merge into one strongly connected component. Every $S$-to-$T$ walk visits only relevant components. Subtract $\lambda_{S,T}$ per edge. Its closed subwalks now have nonpositive weight, and deleting them gives a bounded-length simple path. Hence $W_n-n\lambda_{S,T}$ has a common upper bound. Conversely, choose a relevant cycle attaining the largest mean and fixed paths from $S$ to it and from it to $T$. Repeating the cycle $k$ times gives a length subsequence whose path weights are the fixed connecting weight plus $k$ times the cycle weight, attaining slope $\lambda_{S,T}$. Without a relevant cycle, any relevant walk is already simple and its length is at most the vertex count minus one. Other feasible lengths may not be able to visit the critical cycle, so the limsup need not be a full-sequence limit.

<a id="TCA6.20-T-0425"></a>

## TCA6.20-T-0425 · Conservation bottleneck and critical equality in a tandem system

Reviewed mathematical proof

**Assumptions**

Fix a lossless tandem without duplication. Each completed task visits each of m nodes once in order, and node j has long-run service capacity μⱼ. Let λ be external arrival rate and θ completion rate, with a finite opening job count. The stable-flow branch additionally uses common accounting for arrivals and completions and inventory change sublinear in time.

**Statement**

θ≤minⱼμⱼ. In stable flow θ=λ, giving λ≤μⱼ for every node. Strict inequalities require a more specific queueing or stability contract.

**Proof**

Match each completion in the window to its service at node j. Apart from finitely many jobs already served there before the window, these services fall within the window and are counted once. Thus the completion count is at most the service count at that node plus a finite boundary. Dividing by time and taking each node's capacity bound gives the minimum. Lossless inventory change is arrivals minus completions. Its vanishing rate gives θ=λ. For a counterexample to strictness, admit one deterministic job per slot and give each node exactly one service per slot, ordered after arrival. Stage the transfers so that, after the tandem fills, every node completes one job per slot on schedule. Waiting inventory stays bounded with λ=μⱼ. Random timing, blocking and finite buffers require their own analysis, and the capacity restriction alone is not sufficient.

<a id="TCA6.20-T-0442"></a>

## TCA6.20-T-0442 · Feasibility optimality of deterministic preemptive single-server EDF

Reviewed mathematical proof

**Assumptions**

A unit-speed processor serves finitely many jobs with fixed release times, absolute deadlines and processing requirements. Work can be split and preempted and resumed at zero cost. The only feasibility objective is to finish every job by its deadline. EDF always selects a released unfinished job with the earliest deadline, with consistent tie resolution.

**Statement**

If any feasible preemptive schedule completes every job by its deadline, EDF does as well.

**Proof**

For discrete slots, take a feasible schedule with a longest initial prefix matching EDF. At the first divergence, EDF's job A is released, while the feasible schedule serves B or idles. Move one later processing slot of A to the divergence. If it displaces B, move that B processing to A's old slot. B has already been released and has deadline no earlier than A. The moved slot is therefore timely, extending the matching prefix without violating feasibility. In continuous time use a workload interval. If EDF first misses at d, take the last uninterrupted busy interval [a,d] for jobs with deadline at most d. Jobs of that group released before a are already finished by a. Throughout the interval the processor serves only the group, yet work remains at d. Thus jobs released from a onward with deadlines at most d require more than d−a units, making every schedule infeasible, a contradiction. Nonpreemptive tasks, setup losses and multiple resources require separate results.

<a id="TCA6.20-T-0470"></a>

## TCA6.20-T-0470 · Opposite internal incidences cancel in the composite boundary flux

Whole-theorem Lean verification

**Assumptions**

Fix the same matched occurrence token, compatible units, and equal quantity $q$. Add the role incidences linearly under the same sign convention. The internal matching consists of a generation incidence $+q$ and a use incidence $-q$.

**Statement**

The internal pair contributes zero to the composite external net flux. The inventory counts the occurrence once, and the local records retain its two role incidences.

**Proof**

With the same quantity and unit, $(+q)+(-q)=0$, so the paired contributions disappear from the external boundary readout. Inventory is counted by the matched token class, while the two local roles retain separate incidences of that token. Subtracting numerical values in grams and kilograms without conversion, or combining incompatible sign conventions, invalidates the cancellation premise.

<a id="TCA6.20-T-0510"></a>

## TCA6.20-T-0510 · Cohomological obstruction to a linear interface correction

Reviewed mathematical proof

**Assumptions**

In a fixed linear sheaf cochain complex $\delta^1\delta^0=0$. Given a closed interface discrepancy $g\in\ker\delta^1$, seek a global correction $x$ with $\delta^0x=g$.

**Statement**

A correction exists exactly when $[g]=0\in H^1$. If one solution is $x_0$, all solutions are $x_0+\ker\delta^0$.

**Proof**

Closedness makes $g$ represent a class in $\ker\delta^1/\operatorname{im}\delta^0$. It is zero exactly when $g$ is in the image, hence has a preimage. Any two preimages differ by a kernel element and every such addition gives a solution. On an oriented triangle graph with constant coefficients take edge value one on one edge and zero on the other two. There are no 2-cells and the cochain is closed. A potential difference sums to zero around the cycle, while this cochain sums to one. Its obstruction is nonzero. A nonzero class rules out a global potential in the frozen linear or affine specification. The linear sheaf and discrepancy contract are separate inputs, while actual execution and a StrictIncompat determination require their own evidence.

<a id="TCA6.20-T-0511"></a>

## TCA6.20-T-0511 · Relative cohomology obstruction to extending a boundary section

Reviewed mathematical proof

**Assumptions**

Let $A$ be a subcomplex of the finite cell complex $X$ and restrict a fixed linear sheaf to it. Take a closed boundary zero-cochain $s\in H^0(A;\mathcal F|_A)$. Relative cochains are the kernel of restriction.

**Statement**

$s$ extends to a closed global section exactly when $\partial[s]=0$ in $H^1(X,A;\mathcal F)$. Once one extension exists, all others come from adding closed relative zero-cochains.

**Proof**

Cellwise restriction is onto and commutes with the differential, giving a short exact sequence with the relative kernel. The resulting long exact sequence contains $H^0(X;\mathcal F)\to H^0(A;\mathcal F|_A)\xrightarrow{\partial}H^1(X,A;\mathcal F)$. For any lift $\tilde s$, its differential restricts to zero and is closed, defining a relative class. Two lifts differ by a relative zero-cochain, so the class is independent of the lift. If the class is zero there is a relative $v$ with $\delta\tilde s=\delta v$, so $\tilde s-v$ is closed with the specified boundary data. A closed lift conversely makes the obstruction zero. The difference of two closed lifts is a closed relative zero-cochain. A nonlinear interface needs the corresponding nonabelian or stagewise obstruction theory. Actual generation requires A3 verification.

<a id="TCA6.20-T-0523"></a>

## TCA6.20-T-0523 · Global sections of an invertible connection sheaf are holonomy invariants

Reviewed mathematical proof

**Assumptions**

Use a connected graph with vector-space fibers over a field and invertible linear edge transports $T_e$, using $T_e^{-1}$ for the reverse edge and composition in traversal order. Fix a root $r$.

**Statement**

$H^0(G;\mathcal F)\cong\operatorname{Fix}\operatorname{Hol}_r=\{v\in V_r:T_\gamma v=v\ \text{for all root loops }\gamma\}$. In a disconnected graph take the product over components.

**Proof**

A global section satisfies $s_{\rm head}=T_e s_{\rm tail}$ on each edge. Tree traversal recovers it uniquely from the root and each root loop fixes its root value. Conversely, transport an invariant root vector to each vertex along any path. Two paths give the same vector because traversing one and returning along the reverse of the other is a root loop that fixes the vector. The extension is well-defined and obeys every edge constraint. Root restriction and extension are inverse. It also suffices to check fundamental loops given by nontree edges of a spanning tree, since these generate the loop transports. The reverse-path argument requires invertibility.

<a id="TCA6.20-T-0533"></a>

## TCA6.20-T-0533 · Selector-relative support and multiplicity decomposition

Whole-theorem Lean verification

**Assumptions**

Freeze the classifier, boundary, and generator presentation $G_x$ of object card $\chi$, with $|G_x|=x<\infty$. Let $K_x$ be the finite set of eligible types after quotienting by the frozen TechCore equivalence relation, and write $A_x=|K_x|$. For each $\kappa\in K_x$, take the sets of generator types present in minimal sufficient coalitions of eligible witnesses. Such a coalition suffices for the target and every proper subcoalition fails sufficiency. Let $\operatorname{MinSupp}_\chi(\kappa)$ be the family of inclusion-minimal type supports. AX-SUPP-NONEMPTY-R requires qualifying normalized witnesses, nonempty witness supports, and a nonempty minimal-support family. Freeze a selector $s_\chi(\kappa)\in\operatorname{MinSupp}_\chi(\kappa)$.

**Statement**

For each nonempty $S\subseteq G_x$, let
$$
\mu_{x,s}(S)=|\{\kappa\in K_x:s_\chi(\kappa)=S\}|,\qquad
\mu_x^{\rm inc}(S)=|\{\kappa\in K_x:S\in\operatorname{MinSupp}_\chi(\kappa)\}|.
$$
Then $A_x=\sum_{\varnothing\ne S\subseteq G_x}\mu_{x,s}(S)$. The intrinsic incidence count satisfies
$$
I_x=\sum_{\varnothing\ne S\subseteq G_x}\mu_x^{\rm inc}(S)
   =\sum_{\kappa\in K_x}|\operatorname{MinSupp}_\chi(\kappa)|\ \ge A_x.
$$
When $A_x$ is finite, $I_x=A_x$ holds exactly when every type has one minimal support.

**Proof**

For each nonempty $S$ put $B_S=s_\chi^{-1}(\{S\})$. The selector assigns exactly one support to every eligible type, so its fibers are pairwise disjoint and have union $K_x$. Taking cardinalities gives the first equality. For the intrinsic count take the incidence relation
$$
\mathcal I=\{(\kappa,S):\kappa\in K_x,\ S\in\operatorname{MinSupp}_\chi(\kappa)\}.
$$
Partitioning $\mathcal I$ by the second coordinate gives $\sum_S\mu_x^{\rm inc}(S)$. Partitioning by the first gives $\sum_\kappa|\operatorname{MinSupp}_\chi(\kappa)|$. The map $\kappa\mapsto(\kappa,s_\chi(\kappa))$ injects $K_x$ into $\mathcal I$, giving $I_x\ge A_x$. In the finite case every term $|\operatorname{MinSupp}_\chi(\kappa)|-1$ is a nonnegative integer. Their sum is zero exactly when each term is zero, proving the equality criterion.

<a id="TCA6.20-T-0534"></a>

## TCA6.20-T-0534 · Boolean envelope for nonempty supports and a type bound from fiber multiplicity

Lean verification of the revised statement

**Assumptions**

Freeze the classifier, boundary, and generator presentation $G_x$ of object card $\chi$, with $|G_x|=x<\infty$. Let $K_x$ be the set of eligible types after quotienting by the frozen TechCore equivalence relation, and write $A_x=|K_x|$. For each $\kappa\in K_x$, take the sets of generator types present in minimal sufficient coalitions of eligible witnesses. Such a coalition suffices for the target and every proper subcoalition fails sufficiency. Let $\operatorname{MinSupp}_\chi(\kappa)$ be the family of inclusion-minimal type supports. AX-SUPP-NONEMPTY-R requires qualifying normalized witnesses, nonempty witness supports, and a nonempty minimal-support family. Freeze a selector $s_\chi(\kappa)\in\operatorname{MinSupp}_\chi(\kappa)$. The proof uses only the fact that the selector assigns a nonempty subset of $G_x$ to every eligible type.

**Statement**

Put $\mu(S)=|\{\kappa\in K_x:s_\chi(\kappa)=S\}|$ and $B=\{S\subseteq G_x:S\ne\varnothing,\ \mu(S)>0\}$. Then $|B|\le2^x-1$. If every fiber has at most $g_{\max}<\infty$ types, then $A_x\le g_{\max}|B|\le g_{\max}(2^x-1)$. In particular the type bound $A_x\le2^x-1$ follows if every fiber has multiplicity at most one.

A support is occupied exactly when its multiplicity is positive. For each fixed $x\ge1$, allowing arbitrary multiplicities gives no uniform finite bound on $A_x$ depending only on $x$.

**Proof**

Subsets of $G_x$ correspond bijectively to binary vectors of length $x$, so there are $2^x$ subsets in all. After removing the empty set, $B$ is contained in the $2^x-1$ remaining candidates. Each type enters exactly one selector fiber, giving $A_x=\sum_{S\in B}\mu(S)$. Bounding each term by $g_{\max}$ and then applying the Boolean bound to $|B|$ proves the type bound. If $x=0$, the required nonempty support forces $K_x=\varnothing$ and both bounds are zero.

<a id="TCA6.20-T-0535"></a>

## TCA6.20-T-0535 · Cumulative novelty under a fixed classifier and the single-generator addition identity

Whole-theorem Lean verification

**Assumptions**

Fix the classifier, boundary, and TechCore equivalence. All sets are finite subsets of the same type domain. The cumulative set $K_t$ is the output image of all qualified actual events of the account up to $t$. The update exhausts new targeted event outputs and quotients by TechCore identity first. The single-generator case requires adding exactly one actual qualifying class $u\notin K_x$ to the presentation, with the remaining new types entered as composite outputs.

**Statement**

Let $O_t$ be all eligible actual output types from stage $t$ to $t+1$, $D_t=O_t\setminus K_t$, and $A_t=|K_t|$. The cumulative account $K_{t+1}=K_t\cup O_t$ satisfies $A_{t+1}=A_t+|D_t|$. For a presentation $G_{x+1}=G_x\sqcup\{u\}$ with one added generator, if $u\in D_x$, put
$$
\mathcal N_{x+1}^{\rm all}=K_{x+1}\setminus(K_x\cup\{u\}),\qquad
\Delta_x^{\rm all}=|\mathcal N_{x+1}^{\rm all}|.
$$
Then $A_{x+1}=A_x+1+\Delta_x^{\rm all}$. If AX-IMMIG-ESS further guarantees every novel composite has a qualifying constitutive witness using $u$, the EssentialUse-filtered count $\Delta_x$ may replace $\Delta_x^{\rm all}$.

**Proof**

The set identity $K_t\cup O_t=K_t\sqcup(O_t\setminus K_t)$ is disjoint. Taking cardinalities proves the general account equality. In the single-generator case $u\in D_x$, so $D_x=\{u\}\sqcup(D_x\setminus\{u\})$. The latter difference is exactly $\mathcal N_{x+1}^{\rm all}$. Substitution gives $A_{x+1}=A_x+1+\Delta_x^{\rm all}$.

Define $\mathsf W_{x+1}^{\rm ess}$ as the actual qualifying targeted witnesses in this stage whose input types lie in $K_x\cup\{u\}$, with an occurrence of type $u$ in at least one minimal sufficient coalition for the target. Evaluate these witnesses and quotient their output types, giving $\operatorname{ev}_\chi(\mathsf W_{x+1}^{\rm ess})$. Subtract $K_x\cup\{u\}$ from this image to get $\mathcal N_{x+1}$. Since it only contains eligible new event outputs of this stage and excludes old types and $u$, $\mathcal N_{x+1}\subseteq\mathcal N_{x+1}^{\rm all}$. AX-IMMIG-ESS gives the reverse inclusion by supplying a filtered witness for every remaining novel composite. Taking cardinalities and putting $\Delta_x=|\mathcal N_{x+1}|$ proves the filtered identity.

<a id="TCA6.20-T-0538"></a>

## TCA6.20-T-0538 · Deduplicated fusion with overlap, output collisions, and old-type hits

Lean verification of the revised statement

**Assumptions**

Compare all types in the same frozen quotient by TechCore equivalence. If object cards differ, first supply a common classification compatible with qualification and identification of equivalent TechCores. The sets $K,L,\widetilde Q$ are finite. The occurrence set $\widetilde Q$ preserves distinct interface, witness, or path labels; multiple target outputs of one physical process give separate elements. Projection to $Q$ counts each output type only once.

**Statement**

Let $K,L$ be existing type sets with $M=|K|,N=|L|,I=|K\cap L|$. Let $\widetilde Q$ be the occurrences of eligible targeted outputs with their labels retained and $Q$ its image under the quotient by TechCore equivalence. Define $C=|\widetilde Q|-|Q|$, $H=|Q\cap(K\cup L)|$, and $X=|Q\setminus(K\cup L)|$. Then
$$
 |K\cup L\cup Q|=M+N-I+|\widetilde Q|-C-H=M+N-I+X .
$$
If $M,N>0$, the ex post yield $\lambda_{KL}=X/(MN)$ gives $|K\cup L\cup Q|=M+N-I+\lambda_{KL}MN$.

The ideal count $|K\cup L\cup Q|=M+N+MN$ holds exactly when $X=MN+I$. If each pair contributes at most one labeled eligible occurrence and every occurrence comes from a pair, the ideal count is equivalent to disjoint old sets, one output per pair, no collisions, and no hits on existing types.

**Proof**

The disjoint decompositions $K=(K\setminus L)\sqcup(K\cap L)$ and $K\cup L=(K\setminus L)\sqcup L$ give $|K\cup L|=M+N-I$. Also
$$
 Q=(Q\setminus(K\cup L))\sqcup[Q\cap(K\cup L)] ,
$$
so $X=|Q|-H=|\widetilde Q|-C-H$. Finally $K\cup L\cup Q=(K\cup L)\sqcup[Q\setminus(K\cup L)]$. Taking cardinalities and substituting proves the identity. If $M,N>0$, the definition $X=\lambda_{KL}MN$ gives the yield form.

If the old sets are disjoint, each cross-system pair produces exactly one eligible output, and different pairs produce distinct types all outside the old union, then $I=0,|\widetilde Q|=MN,C=H=0$. This gives the ideal count $M+N+MN$.

Comparing $M+N-I+X$ with $M+N+MN$ gives the criterion $X=MN+I$. In the restricted pairing model, $X\le|\widetilde Q|\le MN$, so equality forces $I=0$ and equality in both steps. The first equality gives $C=H=0$ and the second gives exactly one occurrence per pair.

<a id="TCA6.20-T-0539"></a>

## TCA6.20-T-0539 · Commutative monoid of nonnegative homogeneous scalar fusion

Whole-theorem Lean verification

**Assumptions**

Fix $\lambda\ge0$ and define the homogeneous scalar operation $A\oplus_\lambda B=A+B+\lambda AB$ on $\mathbb R_{\ge0}$. Applying this as a model of actual fusion requires a separate contract for disjointness, completed deduplication, scalar sufficiency, and path independence, with the same fixed $\lambda$ at each step.

**Statement**

$(\mathbb R_{\ge0},\oplus_\lambda)$ is a commutative monoid with identity $0$.

**Proof**

For $A,B\ge0$ the quantity $A+B+\lambda AB$ is nonnegative, proving closure. The expression is symmetric in $A,B$, and $A\oplus_\lambda0=0\oplus_\lambda A=A$. For associativity, direct expansion of both parenthesizations gives
$$
 A+B+C+\lambda(AB+AC+BC)+\lambda^2ABC.
$$
Thus the operation is associative and commutative and has the stated identity. The expansion also covers $\lambda=0$, where the operation is addition.

<a id="TCA6.20-T-0542"></a>

## TCA6.20-T-0542 · Product and elementary-symmetric expansion for finitely many systems under homogeneous fusion

Whole-theorem Lean verification

**Assumptions**

Fix $\lambda\ge0$ and define the homogeneous scalar operation $A\oplus_\lambda B=A+B+\lambda AB$ on $\mathbb R_{\ge0}$. Applying this as a model of actual fusion requires a separate contract for disjointness, completed deduplication, scalar sufficiency, and path independence, with the same fixed $\lambda$ at each step. Every intermediate aggregate is combined by the very same homogeneous binary operation.

**Statement**

Let $A_1,\ldots,A_n\ge0$ with $n\ge1$. Iterated homogeneous fusion is independent of order and parenthesization. If $\lambda>0$, then
$$
\bigoplus_{i=1}^n A_i=\frac{\prod_{i=1}^n(1+\lambda A_i)-1}{\lambda}.
$$
For all $\lambda\ge0$ the equivalent expansion is
$$
\bigoplus_{i=1}^{n}A_i
=\sum_{\varnothing\ne I\subseteq\{1,\ldots,n\}}
 \lambda^{|I|-1}\prod_{i\in I}A_i ,
$$
where the factor with exponent zero is one when $\lambda=0$.

**Proof**

The fixed-parameter operation is symmetric. Expansion of either parenthesization of three inputs gives $A+B+C+\lambda(AB+AC+BC)+\lambda^2ABC$, hence associativity. Any finite combination can be brought to the same standard parenthesization by associativity, and reordered by commutativity. This proves independence of order and bracketing.

For $\lambda>0$, let $S_k$ be the iterated fusion of the first $k$ entries. The identity $1+\lambda(A\oplus_\lambda B)=(1+\lambda A)(1+\lambda B)$ gives $1+\lambda S_{k+1}=(1+\lambda S_k)(1+\lambda A_{k+1})$. From $S_1=A_1$, induction yields $1+\lambda S_n=\prod_i(1+\lambda A_i)$. Subtracting one and dividing by $\lambda$ gives the product formula. A term of the product expansion is indexed by the subset $I$ of factors from which $\lambda A_i$ was chosen, taking $1$ in all other factors. The empty-subset term is removed by subtracting one. Dividing the remaining terms by $\lambda$ yields $\lambda^{|I|-1}\prod_{i\in I}A_i$. At $\lambda=0$, fusion is ordinary addition and all terms except those indexed by singletons vanish, giving the same expansion.

<a id="TCA6.20-T-0543"></a>

## TCA6.20-T-0543 · Triplewise criterion for associativity of heterogeneous scalar fusion

Whole-theorem Lean verification

**Assumptions**

Give a finite, nonnegative rate map $\lambda:[0,\infty)^2\to[0,\infty)$, using the same rule for original inputs and intermediate aggregates. On a partial domain both composite expressions must first be defined. The stated global equivalence uses the nonnegative half-line.

**Statement**

Let $F(a,b)=a+b+\lambda(a,b)ab$. The operation is associative exactly when every triple $(a,b,c)$ satisfies
$$
\lambda(a,b)ab+\lambda(F(a,b),c)cF(a,b)
=\lambda(b,c)bc+\lambda(a,F(b,c))aF(b,c).
$$

**Proof**

Expand the left bracketing as $F(F(a,b),c)=F(a,b)+c+\lambda(F(a,b),c)cF(a,b)$. Substituting $F(a,b)$ gives $a+b+c$ plus the left side of the criterion. The right bracketing similarly gives $a+b+c$ plus the right side. Canceling the common term proves the equivalence for each triple and hence the associativity criterion.

<a id="TCA6.20-T-0544"></a>

## TCA6.20-T-0544 · An additive generating coordinate gives a globally associative fusion

Whole-theorem Lean verification

**Assumptions**

Let $h:[0,\infty)\to[0,\infty)$ be continuous, strictly increasing, and unbounded, with $h(0)=0$. The nonnegative-rate representation additionally requires the stated subadditivity, equivalent to the source condition $h^{-1}(h(a)+h(b))\ge a+b$.

**Statement**

Put $a\star_h b=h^{-1}(h(a)+h(b))$. Then $([0,\infty),\star_h)$ is a commutative monoid with identity $0$. If $h(a+b)\le h(a)+h(b)$ for all inputs, then for $a,b>0$ it takes the form $a\star_h b=a+b+\lambda_h(a,b)ab$, where $\lambda_h(a,b)=(a\star_h b-a-b)/(ab)\ge0$. On the axes one may set $\lambda_h=0$.

**Proof**

Strict increase gives injectivity. For each $y\ge0$, unboundedness gives a $b$ with $h(b)\ge y$, and the intermediate value theorem gives a preimage on $[0,b]$. Thus $h$ is bijective. The equality $h(a\star_h b)=h(a)+h(b)$ transports commutativity, associativity, and the identity of addition back through $h^{-1}$, with $h^{-1}(0)=0$. Monotonicity makes the extra subadditivity condition equivalent to $a\star_h b\ge a+b$. For positive inputs, division by $ab$ gives the nonnegative rate. If either input vanishes, the cross term vanishes.

<a id="TCA6.20-T-0554"></a>

## TCA6.20-T-0554 · Finite stabilization of extensive monotone one-step generation

Whole-theorem Lean verification

**Assumptions**

Let $\mathcal U$ be a finite candidate set and let $P:2^{\mathcal U}\to2^{\mathcal U}$ be a fixed one-step map satisfying $S\subseteq P(S)$ and $S\subseteq T\Rightarrow P(S)\subseteq P(T)$. Set $P^0$ equal to the identity.

**Statement**

For any $S_0\subseteq\mathcal U$, the iteration $S_{n+1}=P(S_n)$ grows strictly at most $|\mathcal U|-|S_0|$ times. Define $C(S)=P^\infty(S)=\bigcup_{n\ge0}P^n(S)$. Then $C$ is extensive, monotone, and idempotent, and $C(S)$ is the least fixed point of $P$ containing $S$.

**Proof**

Extensivity gives an increasing chain. Every strict step adds at least one new element, allowing at most $|\mathcal U|-|S_0|$ strict steps. Once $S_n=S_{n+1}$, the fixed map gives the same set thereafter. Thus $C(S)$ is the attained stable value and $P(C(S))=C(S)$. The zeroth term gives extensivity. If $S\subseteq T$, monotonicity implies the same inclusion at every iteration and hence between the unions. Starting from $C(S)$ yields the same set at each step, proving idempotence. If a fixed point $D$ contains $S$, induction gives $P^n(S)\subseteq P^n(D)=D$, so $C(S)\subseteq D$.

<a id="TCA6.20-T-0555"></a>

## TCA6.20-T-0555 · A nonempty coinductive recursion domain gives an infinite strict chain

Whole-theorem Lean verification

**Assumptions**

Use a transitive irreflexive extension relation $\prec$. A nonempty specification domain $D$ satisfies $\forall a\in D\ \exists b\in D:a\prec b$. Assume dependent choice or supply a successor selector.

**Statement**

From any prescribed $a_0\in D$ there is a chain $a_0\prec a_1\prec\cdots$ entirely in $D$ with distinct terms, so a finite domain cannot have this property.

**Proof**

Choose $a_0\in D$. Each chosen member has a strict successor still in $D$. Dependent choice or iteration of the selector gives the infinite chain. If $a_i=a_j$ with $i<j$, transitivity yields $a_i\prec a_j=a_i$, contradicting irreflexivity. Distinctness excludes a finite domain. The resulting path is in the specification model and does not certify actual execution or permanent survival.

<a id="TCA6.20-T-0556"></a>

## TCA6.20-T-0556 · König’s infinite-branch theorem for a finitely branching tree with a common root

Whole-theorem Lean verification

**Assumptions**

Depth zero is the root. Immediate successors are children one level deeper. Prefix closure keeps the path from each node to the root inside $T$. If no explicit selection function is given, use a fixed orderable code to select the first element of each nonempty finite set of children, or assume a principle sufficient for that successive choice.

**Statement**

A prefix-closed tree $T$ with common root $r$, a nonempty level at every finite depth, and finitely many immediate children at each node has an infinite branch from $r$, given a fixed ordering of node codes or an appropriate choice principle.

**Proof**

Call a node unbounded in descendant depth if it has descendants arbitrarily far below it. The nonempty levels and common root give this property to $r$. Every node with this property has a child with the property: otherwise the depths below each child would have finite bounds. The maximum of the finitely many bounds, plus one, would bound all descendant depths below the parent, a contradiction. Starting at the root, repeatedly select such a child using the fixed code or the choice principle. The successive one-step extensions form an infinite branch.

<a id="TCA6.20-T-0569"></a>

## TCA6.20-T-0569 · Hard-cap guard for single-step and batch new-TechCore flow

Reviewed mathematical proof

**Assumptions**

Fix a finite integer capacity M and cumulative count n≤M. A jump r≥1 posts r first-new classes, with nonnegative admissible rates. The single-step branch has r=1. The batch branch restricts whole outgoing jump edges at each state.

**Statement**

For single births it suffices to suppress the birth rate at n=M. With batch births all edges with n+r>M must have rate zero. Multiplication by 1{n<M} alone generally does not suffice.

**Proof**

Induct over jumps. With n≤M, a single birth below capacity leaves n+1≤M, and at capacity there is no outgoing birth. Each permissible batch edge has r≤M−n, so the same induction works. For a counterexample start at n=M−1 and post two new classes together. The indicator n<M is still one, yet the jump takes the count to M+1. Rate nonnegativity is a separate requirement. A negative unmodified mean-field factor cannot be an actual event intensity. Capacity and qualification use the fixed window and verification receipts.

<a id="TCA6.20-T-0575"></a>

## TCA6.20-T-0575 · Active minimum cuts govern the strict marginal return to interface capacity

Reviewed mathematical proof

**Assumptions**

Freeze a finite directed source–sink interface network with capacities $c_e\ge0$. Use maximum flow or minimum cut to read throughput, and consider only feasible one-sided perturbations $c+hu$ as $h\downarrow0$. The finite family $\mathcal A(c)$ consists of cuts with minimum current capacity.

**Statement**

For $C(c)=\min_S\sum_{e\in\partial^+S}c_e$, the right directional derivative is $\min_{S\in\mathcal A(c)}\sum_{e\in\partial^+S}u_e$. Increasing one edge has unit marginal effect exactly when it lies in every active cut, and zero otherwise.

**Proof**

Each inactive cut has a positive current gap, and the cut family is finite. For small enough positive $h$, no linear perturbation makes an inactive cut minimal. The lower envelope along this direction therefore has the smallest slope among current active cuts. For a single-edge unit direction the slopes are zero or one, which proves the criterion. Two equal-capacity edges in series each define a minimum cut. Increasing either alone leaves the other cut binding, while increasing both raises throughput. The capacity role of an actual interface needs evidence from interventions on the applicable standards, protocols, approvals, supply chains, or communication network.

<a id="TCA6.20-T-0597"></a>

## TCA6.20-T-0597 · Platform embeddings give a preorder and a partial order modulo mutual embedding

Reviewed mathematical proof

**Assumptions**

Fix the platform task, resolution, time window and eligibility. Write $\Pi_i\preceq\Pi_j$ if there is an embedding $\mathfrak C(\Pi_i)\hookrightarrow\mathfrak C(\Pi_j)$ preserving causal identity, relevant boundaries and realizability. Identity maps are admissible and these embeddings are closed under composition.

**Statement**

$\preceq$ is a preorder. Quotienting by mutual embedding gives a well-defined partial order.

**Proof**

Identity gives reflexivity and composition gives transitivity. Consequently mutual embedding is an equivalence relation. Given equivalent representatives at either end, compose the original one-way embedding with the two appropriate representative changes. This proves the quotient comparison is independent of representatives. Comparisons both ways now mean equality of classes, giving antisymmetry. A change in task or clock needs rechecking of preservation. Platforms can each have an eligible task the other lacks, so the theorem provides no universal total order.

<a id="TCA6.20-T-0618"></a>

## TCA6.20-T-0618 · Representation of aggregation by an additive generator

Reviewed mathematical proof

**Assumptions**

The admissible inputs and outputs of g lie in an ordered set I. A strictly monotone f:I→ℝ satisfies f(g(a,b))=f(a)+f(b) for the pairs considered. To construct the converse operation the sum for each admissible pair must belong to f(I).

**Statement**

For every admissible pair, g(a,b)=f⁻¹(f(a)+f(b)). Conversely, the formula defines an operation with additive generator f wherever the needed sums are in the image. If the whole image is closed under addition, the operation is commutative and associative on its full domain.

**Proof**

Strict monotonicity makes f invertible on its image. Apply the inverse to the generator equation. Applying f to the proposed formula verifies the converse. Under closure, f maps both sides of the commutation and associativity identities to the same real sum, and injectivity gives equality. Different generators give different operations. Examples are addition for f(x)=x, multiplication for f(x)=ln x on positive inputs, and log-sum-exp for f(x)=e^x on ℝ. If the image is [0,1), some pairs have a sum outside it. Computable aggregation alone does not determine a power sum. An explicit redundancy or complementarity interface has to specify the capacity, relation graph, or hyperedges it uses.

<a id="TCA6.20-T-0619"></a>

## TCA6.20-T-0619 · Power-sum characterization of strictly increasing homogeneous within-layer aggregation

Reviewed mathematical proof

**Assumptions**

Let g:[0,∞)²→[0,∞) be jointly continuous, commutative, associative, and strictly increasing in each argument, with zero as identity and degree-one common-scale homogeneity. The operation is within-layer and scalar, symmetric and decomposable, with no additional interface between replicas requiring its own representation.

**Statement**

For some ρ>0, g(a,b)=(a^ρ+b^ρ)^(1/ρ). Conversely, each power sum with ρ>0 satisfies the stated scalar operation conditions.

**Proof**

First construct a continuous additive generator. Fix a unit a₀>0. The n-fold aggregation map b↦n·b is continuous and strictly increasing, ranges from zero to infinity since n·b≥b, and hence gives a unique nth aggregation root of a₀. Aggregate m copies of that root for the rational copy m/n. Passing to a common denominator and using associativity, commutativity, and uniqueness of roots gives independence of the representation and addition of rational copies. For b>0, n·b tends to infinity, since any finite limit L would obey g(L,b)=L, contrary to strict increase and zero identity. Thus the 1/n roots tend to zero. For any x<y choose such a root h small enough that g(x,h)<y, and take the first k·h>x. This point lies in (x,y). The ordered rational copies are therefore dense. Order completion gives the continuous strictly increasing bijection f:[0,∞)→[0,∞) that sends a₀ to one and rational copies to their indices. Continuity gives f(g(x,y))=f(x)+f(y) on all inputs. For λ>0 set F_λ(u)=f(λ f⁻¹(u)). Homogeneity makes F_λ additive, and continuity gives F_λ(u)=c(λ)u. Composition gives c(λμ)=c(λ)c(μ). Taking logarithms on the log scale shows c(λ)=λ^ρ by the continuous Cauchy equation, and strict increase forces ρ>0. Consequently f(a)=f(1)a^ρ, which in the generator identity gives the formula. Conversely, conjugating addition by x↦x^ρ proves the scalar axioms and direct scaling gives homogeneity. If strict increase is dropped, max satisfies the other scalar conditions but is outside the finite positive ρ family.

<a id="TCA6.20-T-0634"></a>

## TCA6.20-T-0634 · Monotonicity of interface specification closure under a fixed deduplication baseline

Reviewed mathematical proof

**Assumptions**

Fix a common platform $\Pi$, specification and identity conventions, and comparison baseline $D=A\cup B$. For every relevant seed $S$ assume inclusion of the smaller interface closure in the larger one, $\operatorname{Cl}_{\Pi,I_1}(S)\subseteq\operatorname{Cl}_{\Pi,I_2}(S)$. Define new specifications as $\Delta_{\Pi,I_j}(A,B)=\operatorname{Cl}_{\Pi,I_j}(A\cup B)\setminus D$.

**Statement**

$\Delta_{\Pi,I_1}(A,B)\subseteq\Delta_{\Pi,I_2}(A,B)$. With the same type-count convention, $N(A\boxplus_{\Pi,I_2}B)\ge N(A\boxplus_{\Pi,I_1}B)$.

**Proof**

A new specification for the smaller interface is in its closure and outside $D$, hence in the larger closure and still outside $D$. Counting the same types gives the cardinality inequality. An A2 embedding preserving the old rules and their domains can prove the closure premise, since each valid step in an old derivation remains available in the larger interface. If the baseline changes, take $C_1=\{a,b\}$, $D_1=\{a\}$ and $C_2=\{a,b,c\}$, $D_2=C_2$. The closure expands but the new set falls from $\{b\}$ to the empty set. Actual reachability and net value require the corresponding execution, maintenance and congestion contracts.

<a id="TCA6.20-T-0640"></a>

## TCA6.20-T-0640 · Actual payment budgets bound cumulative type additions and active maintenance

Reviewed mathematical proof

**Assumptions**

Fix a common clock, resource unit, TechCore identity and first-posting contract. All usable opening resources, external inputs and regeneration enter one finite net budget $Q_\infty$, without duplicate payment entries. Each verified, first-posted new class has one actual generation payment of at least $c_N>0$. Maintenance is separately paid per unit of active replica time at rate at least $c_Z>0$. Use $N^{\rm ont}$ and $Z^{\rm act}$ for cumulative types and active replicas. A fixed finite reachable region may form part of the budget model.

**Statement**

Every $T$ satisfies $c_N(N_T^{\rm ont}-N_0^{\rm ont})+c_Z\int_0^T Z_t^{\rm act}dt\le Q_\infty$. Thus cumulative additions and total active replica time each have a common finite bound over horizons. Infinitely many actual additions, or unbounded maintenance time, require failure of at least one relevant cost-floor, net-budget or accounting premise.

**Proof**

Assign each A3-verified, A4 first-posted class to its unique actually paid generation entry and sum its cost lower bound. Integrate the separate maintenance floor against the active replica count. With no duplicate entries the two expenditures can be added, and the same net budget bounds their sum. Monotone passage in $T$ gives the long-run bounds, while cumulative history can retain existing classes. Without a uniform generation cost floor, one can add a type at integer time $n$ for cost $2^{-n}$ and keep its replica active only for $2^{-n}$ time units at unit maintenance rate. The total expense is finite and the type additions are infinite. If odd-index candidate costs shrink while even-index costs remain one, executing only the odd candidates shows that the full candidate sequence need not tend to zero. A finite region can also receive unlimited external input, so geometric finiteness cannot replace the net-resource bound. The source trichotomy of region expansion, all costs tending to zero, or nonintegrable supply does not follow from the inequality.

<a id="TCA6.20-T-0641"></a>

## TCA6.20-T-0641 · Strict expansion radius bound for a boundary-supplied spherical front

Reviewed mathematical proof

**Assumptions**

Fix a $d$-dimensional spherical readout $V(r)=c_dr^d$, $S(r)=dc_dr^{d-1}$, $r>0$. Boundary supply is the only input and equals $\bar\rho_R S(r)v_F$ with $\bar\rho_R>0$. Maintenance is $c_mV(r)$ with $c_m>0$. Strict expansion requires strictly positive supply after maintenance and $v_F\le v_{\rm causal}$.

**Statement**

Strict expansion needs $v_F>c_m r/(\bar\rho_R d)$ and hence $r<r^\star=\bar\rho_R d v_{\rm causal}/c_m$.

**Proof**

Insert the geometry into the strict supply inequality and divide by the common positive term $c_dr^{d-1}$. This gives $d\bar\rho_R v_F>c_m r$. The speed limit implies the strict radius bound. Equality at most covers maintenance. If an additional internal supply is $kr^d$ with $k>c_m c_d$, that term alone exceeds maintenance and the same balance does not impose the bound. Distributed fronts and other inputs require their own geometry and cost contracts.

<a id="TCA6.20-T-0647"></a>

## TCA6.20-T-0647 · Minimum-cut multicast capacity and simultaneous linear coding in a directed network

Reviewed mathematical proof

**Assumptions**

Take a finite directed noiseless network with one source, a nonempty finite sink set and integer capacities, expanded into unit parallel edges if needed. Internal nodes may code linearly. An acyclic graph has a topological order. For a cyclic graph give every edge an explicit unit delay and start with zero past signals.

**Statement**

The common rate reaches $r=\min_t\operatorname{mincut}(s,t)$ with simultaneous decoding over a sufficiently large finite field. Cut capacity is also an upper bound. The unit-delay cyclic model admits a fixed finite decoding delay.

**Proof**

All information seen by a sink must pass any corresponding cut, whose symbol count bounds the message dimension. In the delayed model a window of $N$ ticks carries at most $N$ times the cut capacity, and fixed decoding delay changes the endpoint by only a bounded number of ticks. Thus the same asymptotic upper bound applies. For $r=0$ the result is immediate. For each sink, integral max flow gives $r$ edge-disjoint unit paths. Routing just for that sink makes an $r$-minor of its transfer equal to one. With an acyclic graph, topological evaluation makes the selected minor a nonzero polynomial in the local coefficients. The product of all such minors is nonzero. A field larger than each variable degree permits a common nonzero evaluation by finite-field interpolation, giving full rank at every sink.

For cyclic graphs with unit delays, write $z$ for the delay and $zA$ for the edge-state transition. Zero history gives $(I-zA)^{-1}$ with denominator constant term one. The same single-sink routing makes the selected minor a nonzero delay monomial, so the general rational minor has a nonzero polynomial numerator. Take one nonzero $z$-coefficient of the product of these numerators and choose constant local coefficients over a large field so it stays nonzero. Every sink now has full rank over $\mathbb F(z)$. A rational left inverse has at most a finite-order pole at zero. Multiplying all decoders by a common $z^D$ makes them causal rational filters with fixed decoding delay. Zero-delay feedback may instead give nonunique simultaneous equations. Multiple sources, noise, adversarial transmissions, secrecy and TechCore identity each require their own hypotheses.

<a id="TCA6.20-T-0654"></a>

## TCA6.20-T-0654 · Cancellation and conditional inversion of homogeneous fusion

Reviewed mathematical proof

**Assumptions**

Freeze $\lambda\ge0$ and use $F(A,B)=A\oplus_\lambda B=A+B+\lambda AB$ on nonnegative numbers. Inversion data $T,B$ come from the same contract and satisfy $T=F(A,B)$.

**Statement**

For a fixed right input $C$, $A\oplus_\lambda C=B\oplus_\lambda C$ implies $A=B$. Given $T,B$, the unknown input is uniquely $A=(T-B)/(1+\lambda B)$.

**Proof**

Subtract to get $F(A,C)-F(B,C)=(A-B)(1+\lambda C)$. On the nonnegative domain the factor is at least one, so cancellation follows. Factoring $T-B=(1+\lambda B)A$ gives the inverse, which is nonnegative for data from the specified domain. In a signed extension that allows a zero factor, $\lambda=1,B=-1$ gives $F(A,B)=-1$ for every real $A$, destroying identification. Scalar inversion recovers a count. Physical separation, missing interfaces, and output identity require their own evidence.

<a id="TCA6.20-T-0655"></a>

## TCA6.20-T-0655 · Cross-system synergy share in homogeneous two-system fusion

Reviewed mathematical proof

**Assumptions**

Take $A,B\ge0$, $\lambda\ge0$, and positive total $T=A+B+\lambda AB$. In the homogeneous contract the inherited term is $A+B$ and the cross-system new term $\lambda AB$.

**Statement**

The synergy share is $s(A,B)=\lambda AB/(A+B+\lambda AB)$. For equal sizes $A=B=n>0$ this is $\lambda n/(2+\lambda n)$, tending to one at fixed $\lambda>0$. The cross-system term exceeds the inherited term exactly when $\lambda AB>A+B$, or $n>2/\lambda$ at equal sizes and positive rate.

**Proof**

Divide the cross term by the positive total. At equal sizes, substitution and cancellation of $n$ give the stated ratio and limit. A cross share above one half means $2\lambda AB>A+B+\lambda AB$, giving the criterion by rearrangement. At equal positive sizes and positive rate divide by $\lambda n$ for the threshold. At zero rate the share is zero whenever defined. A zero total supplies no share. Interpreting the cross term as actual deduplicated new types uses the original fusion contract for the cross and inherited components.

<a id="TCA6.20-T-0659"></a>

## TCA6.20-T-0659 · Algebraic laws of goal intersection in a common joint outcome space

Reviewed mathematical proof

**Assumptions**

Define goals on one joint outcome space $Y$. If member $i$ has its own outcome space $Y_i$, first supply a typed projection or bridge $p_i:Y\to Y_i$ and bring the goal back as $p_i^{-1}(\mathcal G_i)$. If goals are FSD upper sets, use a bridge preserving the relevant orders.

**Statement**

Noncompensatory conjunction is set intersection $\wedge$ of the typed goals. It is commutative, associative, and idempotent. The whole space is the identity and the empty set is absorbing.

**Proof**

At any $y\in Y$, membership in the intersection means that every constituent goal holds. Conjunction commutes, associates, and is unchanged by repetition, proving the three identities. Every point belongs to the full space and none to the empty set, giving the identity and absorbing laws. With monotone $p_i$ and upper set $\mathcal G_i$, $y'\succeq y$ and $p_i(y)\in\mathcal G_i$ imply $p_i(y')\in\mathcal G_i$, so the inverse image stays upper. Goals of different outcome types first require a common readout.

<a id="TCA6.20-T-0661"></a>

## TCA6.20-T-0661 · Finite-route certificates for global compatibility

Reviewed mathematical proof

**Assumptions**

Take a finite member set $S$, a finite candidate route universe $\Pi$, and acceptance indicators $a_{i\pi}=\mathbf1_{\{\pi\in\mathcal F_i\}}$. In the multiple-route branch a selected route can serve more than one member, and the relevant shared-resource conditions are exactly encoded by $Bx\le r$.

**Statement**

For $\Pi\ne\varnothing$, a single route acceptable to everyone exists exactly when $\max_{\pi\in\Pi}\prod_{i\in S}a_{i\pi}=1$. An empty universe has no route. Multiple routes are jointly compatible exactly when there is a binary vector $x$ with $\sum_\pi x_\pi a_{i\pi}\ge1$ for each $i$ and $Bx\le r$.

**Proof**

For each candidate $\pi$ the product equals one precisely when everyone accepts it. The maximum therefore tests existence. For a route selection use its indicator vector $x$. Each sum counts selected routes acceptable to member $i$, so the coverage inequality holds precisely when at least one of them serves $i$. The resource constraints certify feasibility. Conversely a feasible binary vector selects the routes at its one entries and satisfies both types of constraints. Three members with acceptance sets $\{a,b\},\{b,c\},\{a,c\}$ have pairwise intersections and empty total intersection. Pairwise compatibility therefore fails to certify a common global route.

<a id="TCA6.20-T-0674"></a>

## TCA6.20-T-0674 · Flag criterion for pairwise compatibility to imply global compatibility

Reviewed mathematical proof

**Assumptions**

Take a nonempty finite hereditary compatibility family $\mathcal C\subseteq2^V$ with actual vertices $V=\{i:\{i\}\in\mathcal C\}$. The one-skeleton has exactly the compatible pairs as edges.

**Statement**

Pairwise compatibility implies global compatibility exactly when $\mathcal C$ is the clique complex of its one-skeleton, equivalently when every minimal forbidden set has size two.

**Proof**

Heredity makes every compatible set a clique. The reverse requirement is precisely the clique-complex equality. An incompatible clique has a minimal incompatible subset by finiteness. Actual vertices exclude singleton obstructions and the clique property excludes pairs, so it has size at least three. Conversely any minimal forbidden set of size at least three has all pairs compatible but is itself incompatible. With no forbidden sets the condition holds vacuously. If a virtual vertex $a$ is allowed with $\mathcal C=\{\varnothing\}$, its pair test is vacuous but $\{a\}$ is incompatible. Infinite domains additionally need finite infeasibility witnesses. For example the family of finite subsets of an infinite set gives incompatible infinite sets without any minimal forbidden subset.

<a id="TCA6.20-T-0750"></a>

## TCA6.20-T-0750 · Theorem 90.1. Fixed points of fusion response on the capability lattice

Reviewed mathematical proof

**Assumptions**

For each ordered outcome type $P_i$, form its lattice $\operatorname{Down}(P_i)$ of lower sets under inclusion, and set $L=\prod_i\operatorname{Down}(P_i)$. The fusion-response operator $F:L\to L$ is monotone.

**Statement**

$\operatorname{Fix}(F)$ is a nonempty complete lattice in the inherited order, with least and greatest fixed points. If $L$ is finite, iteration $x_0=\bot$, $x_{k+1}=F(x_k)$ reaches the least fixed point in at most the lattice height.

**Proof**

Arbitrary unions and intersections of lower sets are lower sets, so $L$ is complete coordinatewise. Let $m$ be the infimum of the pre-fixed points $F(x)\le x$, a set containing the top. For each such $x$ we have $F(m)\le F(x)\le x$, so $F(m)\le m$. Monotonicity then gives $F(F(m))\le F(m)$, implying $m\le F(m)$. Thus $m$ is the least fixed point. For any family of fixed points, let $a$ be its supremum in $L$. The upper bound interval $[a,\top]$ is a complete lattice mapped to itself by $F$, since every member of the family is fixed. Applying the least fixed point argument in this interval gives the supremum in the fixed-point lattice. The dual construction gives the infimum. In a finite lattice the iteration from the bottom is increasing and bounded above by every fixed point, so it stops within the lattice height at the least one. The flip on a two-point lattice has no fixed point; the monotone identity operator can have many fixed points.

<a id="TCA6.20-T-0754"></a>

## TCA6.20-T-0754 · Theorem 91.2. A path-independent semilattice generated by closure

Reviewed mathematical proof

**Assumptions**

Route archives are subsets of a common universe. Use an extensive, monotone, idempotent closure $C$, with $A\star B=C(A\cup B)$ on closed archives.

**Statement**

The absorption law $C(C(A)\cup B)=C(A\cup B)$ holds. On closed archives, $\star$ is commutative, associative, and idempotent, so finite fusion is independent of bracketing.

**Proof**

Extensiveness gives $A\subseteq C(A)$, so monotonicity gives $C(A\cup B)\subseteq C(C(A)\cup B)$. Conversely, $C(A)$ and $B$ both lie in $C(A\cup B)$, and monotonicity and idempotence give the reverse inclusion. Thus $C(C(A\cup B)\cup D)=C(A\cup B\cup D)=C(A\cup C(B\cup D))$. Commutativity comes from union, and $A\star A=C(A)=A$ for a closed archive. A construction-tree-dependent or consumption-dependent operation can lose the common closure conditions, so this absorption argument for path independence no longer applies.

<a id="TCA6.20-T-0755"></a>

## TCA6.20-T-0755 · Theorem 91.3. Recovering capability from summaries requires factorization

Reviewed mathematical proof

**Assumptions**

On the domain of admissible fusion objects, the summary $s$ satisfies $s(A\star B)=s(A)\oplus s(B)$ for admissible merges, with $\oplus$ associative on the summaries used. The capability map $\mathcal J$ uses a common outcome type.

**Statement**

Every admissible bracketing of the same input sequence has the same final summary. Equality of summaries implies equality of capabilities throughout the admissible object domain if and only if there is a map $h$ on the image of $s$ with $\mathcal J=h\circ s$. Capability agreement across bracketings alone can hold even when the factorization fails.

**Proof**

Repeatedly applying the summary homomorphism expresses a bracketed summary as the $\oplus$ composition of the same summary sequence. Associativity gives equality. If $h$ exists, then $s(A)=s(B)$ gives $\mathcal J(A)=\mathcal J(B)$. If capability is constant on each summary fiber, define $h(z)$ as the unique capability value of the fiber at $z\in\operatorname{im}s$. This is well-defined and gives the factorization. A formulation in terms of all future contexts must include the identity context to read off this fiber condition directly. For a counterexample let fusion be set union, let $s$ be constantly zero, and take $\mathcal J(A)=A$. All bracketings already yield the same set and capability, but distinct sets have equal summaries, so no such $h$ exists.

<a id="TCA6.20-T-0756"></a>

## TCA6.20-T-0756 · Theorem 91.4. Injectivity characterizes exact reversible splitting

Reviewed mathematical proof

**Assumptions**

$\mu:A\times B\to C$ merges typed, ordered admissible pairs. If the contract restricts the permissible pairings, apply the same statement on the actual admissible subdomain.

**Statement**

There is a splitting map $\delta:\operatorname{im}\mu\to A\times B$ with $\delta\circ\mu=\operatorname{id}_{A\times B}$ if and only if $\mu$ is injective.

**Proof**

Given a left inverse, apply $\delta$ to $\mu(a,b)=\mu(a',b')$ to get $(a,b)=(a',b')$. Conversely, injectivity ensures that every output in the image has a unique preimage, which defines $\delta$. TechCore-deduplicating union can map both $(\{k\},\varnothing)$ and $(\varnothing,\{k\})$ to $\{k\}$, so it cannot recover the ordered inputs with their sources. If source tags, lineage, and construction witnesses provide unique preimages, the inverse reconstructs the inputs.

<a id="TCA6.20-T-0757"></a>

## TCA6.20-T-0757 · Core theorem 91.5. Context monotonicity transmits capability inclusion through fusion

Reviewed mathematical proof

**Assumptions**

Use the same outcome type, terminal object, and target card throughout each comparison. Across scales use the same order-preserving bridge fixed before outcomes. Each fusion context has an order-preserving map $M_C:\operatorname{Down}(P)\to\operatorname{Down}(P_C)$, with compatible types when the maps are used in sequence.

**Statement**

If $J_A\subseteq J_B\subseteq J_D$, then $M_C(J_A)\subseteq M_C(J_B)\subseteq M_C(J_D)$. Every finite type-compatible composition of these fusion contexts is order-preserving.

**Proof**

Apply $M_C$ to the two inclusions separately. For order-preserving $M$ and $N$ on compatible ordered domains, $X\subseteq Y$ implies $M(X)\subseteq M(Y)$ and then $N(M(X))\subseteq N(M(Y))$. Induction gives the conclusion for compositions. Free retention of old routes is a mechanism for establishing monotonicity. If a new partner route necessarily takes the unique resource of an old safe route, expanding the input can shrink the safe output capability. Changing the target card after observing the outcome takes the two values outside the original comparison contract.

<a id="TCA6.20-T-0764"></a>

## TCA6.20-T-0764 · A bounded incompatibility sufficient condition for polymer cluster expansions

Reviewed mathematical proof

**Assumptions**

Use a finite polymer set with symmetric incompatibility, and count each polymer as incompatible with itself. Each polymer has at most Δ+1 incompatible polymers including itself, and |z_γ|≤r. The partition function Ξ sums the activity products over compatible subsets including the empty configuration.

**Statement**

If er(Δ+1)≤1, the Kotecký–Preiss condition of ES-18 holds, the cluster expansion converges absolutely, and Ξ≠0.

**Proof**

Set a(γ)=1 in the Kotecký–Preiss criterion. At every root γ, Σ_{γ′∦γ}|z_{γ′}|e^{a(γ′)}≤er(Δ+1)≤1=a(γ), so ES-18 applies. The condition is sufficient. For one polymer with positive activity r>1/e the criterion fails, yet Ξ=1+r>0.

<a id="TCA6.20-T-0768"></a>

## TCA6.20-T-0768 · Janson–Harris bounds on the number of forbidden-pattern-free supports

Reviewed mathematical proof

**Assumptions**

Take a finite simple forbidden-pattern hypergraph (V,𝓑) with |V|=n. Include vertices independently with probability q∈[0,1] to form R_q. Let X=Σ_{B∈𝓑}1_{B⊆R_q}, μ=Σ_Bq^{|B|}, and Δ=Σ_{B≠C,B∩C≠∅}q^{|B∪C|}, counting ordered intersecting pairs.

**Statement**

∏_{B∈𝓑}(1−q^{|B|})≤P(X=0)≤min{1,e^{−μ+Δ/2}}. At q=1/2 the number of forbidden-pattern-free supports equals 2^nP(X=0), giving both count bounds by multiplying by 2^n and evaluating μ,Δ at q=1/2.

**Proof**

Each A_B={B⊈R_q} is decreasing in the Bernoulli product space, and its intersection with other decreasing events is decreasing. Iterating Harris positive association bounds the joint probability below by the product of P(A_B)=1−q^{|B|}. Apply Janson’s zero-count bound to the containment events. The joint probability for an ordered intersecting pair is q^{|B∪C|}, giving exponent −μ+Δ/2. Cap the bound by one. At q=1/2 each of the 2^n subsets has the same probability, giving the count. The endpoint cases q=0,1 also follow by continuity of the finite probabilities.

<a id="TCA6.20-T-0769"></a>

## TCA6.20-T-0769 · Appearance threshold for a fixed clique size in an independent-edge random graph

Reviewed mathematical proof

**Assumptions**

Fix r≥2. Let G(n,p) be the Erdős–Rényi graph with independent edges of probability p=p(n), and let Z_r count complete subgraphs on r vertices. Take n→∞.

**Statement**

E Z_r=binom(n,r)p^{binom(r,2)}. If p≪n^(−2/(r−1)), then Z_r=0 with high probability. If p≫that scale, then Z_r>0 with high probability.

**Proof**

A fixed r-set is a clique only if all binom(r,2) independent edges appear, yielding the mean. Below threshold the mean tends to zero, so Markov bounds P(Z_r≥1). Above threshold the mean diverges and the diagonal contribution to the relative variance is at most 1/E Z_r. Two r-sets sharing zero or one vertex use disjoint edge sets and hence are independent. Pairs sharing j vertices, 2≤j≤r−1, number O(n^{2r−j}) and have joint probability p^{2binom(r,2)−binom(j,2)}. Their relative contribution O(n^−j p^−binom(j,2)) tends to zero because −j+j(j−1)/(r−1)<0. Chebyshev then gives P(Z_r=0)→0. For r=2 only the diagonal term is needed. These two conclusions leave the critical window open.

<a id="TCA6.20-T-0770"></a>

## TCA6.20-T-0770 · Exact Möbius screening with a unique minimal support

Reviewed mathematical proof

**Assumptions**

Fix a finite atom set V and a map O(S) from supports to output classes under TechCore identity, with finite counts. The outputs are monotone under support inclusion. Every reachable output class y has a unique inclusion-minimal support M_y.

**Statement**

y∈O(S) exactly when M_y⊆S. With Q(S)=|O(S)| and e(S)=|{y:M_y=S}|, one has Q(S)=Σ_{T⊆S}e(T) and e(S)=Σ_{T⊆S}(−1)^{|S|−|T|}Q(T).

**Proof**

If y∈O(S), choose a support inside finite S that cannot be reduced further. Every proper subset of that support still lies in S, so it is globally minimal and equals the unique M_y. The converse is monotonicity. Partition outputs by their unique M_y to obtain the finite Boolean zeta transform. Substitution in the alternating sum gives coefficient Σ_{U⊆T⊆S}(−1)^{|S|−|T|} for each e(U), equal to one at U=S and zero otherwise by the binomial identity. With incomparable minimal supports this interpretation can fail. For one output present whenever a or b is present, Q({a})=Q({b})=Q({a,b})=1 and Q(∅)=0, giving coefficient −1 on {a,b}. It cannot count outputs or provide EssentialUse.

<a id="TCA6.20-T-0771"></a>

## TCA6.20-T-0771 · Monotone closure reachability under a succinct relation-circuit encoding

Reviewed mathematical proof

**Assumptions**

The input contains bit length m, a Boolean relation circuit E(u,v), and s,t∈V_m={0,1}^m. The circuit encodes edges without expanding the vertices. Iterate P_E(X)=X∪{v: there exists u∈X with E(u,v)=1} from {s}.

**Statement**

P_E is extensive and monotone. P_E^k({s}) is the set reachable from s using at most k edges. Deciding t∈P_E^∞({s}) is PSPACE-complete under polynomial-time reductions.

**Proof**

Extensiveness and monotonicity follow from the definition. Inductively, the next stage retains all previous nodes and takes one further step from them, producing exactly the indicated path set. Any reachable t has a path of length at most 2^m−1 after removing repeated vertices. Nondeterministically search with only current and next vertices, an O(m)-bit counter, and circuit-evaluation workspace, giving NPSPACE=PSPACE. Conversely take any deterministic polynomial-space decider. For a fixed input encode its configurations by m bits, with m polynomial in input length. A polynomial-size relation circuit tests legal single-step transitions. Add an edge from every accepting configuration to a reserved target and give invalid encodings no edges. The target is reachable from the initial configuration exactly when the machine accepts, and the circuit and encodings are constructible in polynomial time. A different succinct input format requires a fresh complexity argument.

<a id="TCA6.20-T-0774"></a>

## TCA6.20-T-0774 · Least and greatest closure solutions on a powerset

Reviewed mathematical proof

**Assumptions**

Let A be any set and F:2^A→2^A monotone for inclusion.

**Statement**

There is a least closure solution μF=⋂{X⊆A:F(X)⊆X} and a greatest closure solution νF=⋃{X⊆A:X⊆F(X)}. A closure solution here means a fixed point F(X)=X.

**Proof**

Arbitrary infima in the powerset are intersections and arbitrary suprema are unions, making it a complete lattice. Knaster–Tarski yields the two formulas. Directly, the image of the intersection is inside every pre-fixed set, hence inside the intersection. Monotonicity then makes that image pre-fixed, yielding the reverse inclusion. The union proof is dual. This argument needs neither finiteness nor countability, efficient enumeration, or decidable membership.

<a id="TCA6.20-T-0784"></a>

## TCA6.20-T-0784 · Algebraic-dcpo upgrade of W1 finitary specification closure

Reviewed mathematical proof

**Assumptions**

In the frozen set encoding, W1 generates specification closure $\operatorname{Sg}$ using finitary partial operations whose definedness and outputs are fixed by the ambient algebra. Order the resulting strong partial-subalgebra closed sets by inclusion.

**Statement**

$\operatorname{Sg}(X)=\bigcup_{F\subseteq_{\mathrm{fin}}X}\operatorname{Sg}(F)$. The closed-set lattice is algebraic as a dcpo, and its compact elements are exactly the finitely generated closed sets.

**Proof**

A specification output has a finite-depth defined term. Finite branching gives a finite leaf set, so a finite $F$ of generators supplies the term. Monotonicity gives the reverse inclusion. A directed union of closed sets is closed because all arguments of a finitary operation occur together in one member. Every closed $C$ is the directed union of $\operatorname{Sg}(F)$ for finite $F\subseteq C$. If a finitely generated closed set lies in a directed union, a single member contains its generators and hence their closure. Thus it is compact. Conversely compactness of $C$ makes one of its own finite approximations cover it. A compact element can have infinitely many specification consequences and several different finite generating sets. Finite formal generation gives no uniform actual cost. The actual TechCore layer requires certificates stable under the relevant directed limits.

<a id="TCA6.20-T-0785"></a>

## TCA6.20-T-0785 · One-step consequence with finite premises preserves directed unions

Reviewed mathematical proof

**Assumptions**

On one frozen base $A$, take rules $\Sigma=\{P_i\Rightarrow q_i\}$ with each $P_i$ finite. Define $T_\Sigma(X)=X\cup\{q_i:P_i\subseteq X\}$, with directed families nonempty.

**Statement**

$T_\Sigma$ is inflationary and monotone, preserves arbitrary directed unions, and is Scott-continuous. Its least fixed point is $\bigcup_{n<\omega}T_\Sigma^n(\varnothing)$.

**Proof**

Inflationarity and monotonicity follow from the rule formula. If a finite premise is contained in a directed union, each of its elements appears in a member and finitely many upper-bound steps put all of them in one member. The rule already fires there. An empty premise fires in every member. An element originally in the union also belongs to a member. Monotonicity gives the reverse inclusion. Apply preservation of unions to the iteration from empty to see that the omega-stage union is fixed. Every fixed point contains each finite stage, hence the union, proving leastness. The proof requires a common frozen qualification domain. A resource contract that changes old eligibility as candidates are added is not automatically this consequence operator.

<a id="TCA6.20-T-0786"></a>

## TCA6.20-T-0786 · Infinite premises can require iteration beyond the union of finite stages

Reviewed mathematical proof

**Assumptions**

Use monotone inflationary one-step consequence operators iterated from empty with unions at limits. Finitary means every triggering premise is finite, and omega continuity means preserving unions of increasing natural-number chains.

**Statement**

Finitary implies omega continuity, which implies closure ordinal at most $\omega$. Neither converse holds generally. An infinite premise can first produce a conclusion at $\omega+1$.

**Proof**

A finite premise contained in an increasing union is already contained in some stage. If the operator preserves such unions, the union of its finite bottom iterates is fixed. For a transfinite example seed $a_0$, add $a_{n+1}$ from $a_n$, and add $b$ only from all $\{a_n:n<\omega\}$. All $a_n$ are first assembled at stage $\omega$, and $b$ enters at $\omega+1$. This operator fails to preserve the finite-approximation union. For the first failed converse, use uncountable $U$ and $b\notin U$, adding $b$ only if $S\cap U$ is uncountable. Countable unions of countable sets are countable in ZFC, so increasing omega unions are preserved. No finite subset witnesses the added $b$ on $U$, so finite premises cannot express this one-step operator. For the second failed converse, retain only the rule requiring all $a_n$ and no seed. Empty is already fixed, although the same finite-approximation chain witnesses failure of union preservation.

<a id="TCA6.20-T-0787"></a>

## TCA6.20-T-0787 · Ideal completion by directed downsets and principal compact approximations

Reviewed mathematical proof

**Assumptions**

For a poset $P$, take nonempty directed downsets as ideals ordered by inclusion in $\operatorname{Idl}(P)$. The empty ideal may be adjoined as a bottom. Directed families themselves are nonempty.

**Statement**

$\operatorname{Idl}(P)$ is an algebraic dcpo. Principal ideals $\downarrow p$ are compact and every ideal is a directed union of the principal ideals it contains. The adjoined empty ideal is also compact.

**Proof**

A directed union is downward closed. Any pair of its elements lies jointly in a member ideal by directedness of the family, and has a common upper bound there. The union is therefore an ideal and is the supremum. If a principal ideal lies in a directed union, its generator $p$ lies in some member, whose downward closure contains the whole principal ideal. An ideal is the directed union of the principal ideals of its elements. Conversely, if a nonempty ideal is compact, one such principal ideal covers it and hence equals it. An adjoined bottom is compact. Interpreting this completion as an actual TechCore requires compatible specifications, existence of an actual limit, preservation of certificates and TechCore identity.

<a id="TCA6.20-T-0788"></a>

## TCA6.20-T-0788 · Finite terms over a countable finitary signature are at most countable

Reviewed mathematical proof

**Assumptions**

The atoms and operation symbols together are at most countable, each operation has finite arity, and terms use well-formed finite-depth syntax.

**Statement**

The set of finite terms is at most countable. An existing natural-number coding of the signature gives a direct coding in ZF.

**Proof**

Finite arity and depth imply finitely many nodes by induction on tree depth. Encode each label by a natural number and reserve symbols for brackets and child order. Writing the ordered tree in traversal order gives an injective code into finite strings of natural numbers, since the term is recoverable by parsing. Prime-power coding or iterated pairing injects these strings into the natural numbers without new enumerations at successive depths. The countable-union proof is also valid in ZFC. Quotienting finite terms only decreases cardinality. Infinite histories and modal parameters require separate counts.

<a id="TCA6.20-T-0792"></a>

## TCA6.20-T-0792 · Strict ordinal rank descent proves rewrite termination

Reviewed mathematical proof

**Assumptions**

For every allowed rewrite or decomposition step $a\to b$, a common ordinal rank strictly decreases: $\rho(b)<\rho(a)$.

**Statement**

There is no infinite rewrite chain. A uniform finite step bound, computability, and actual execution cost need separate results.

**Proof**

An infinite chain $a_0\to a_1\to\cdots$ would have a nonempty set of ordinal ranks with a minimum. At any occurrence of that minimum the next step has smaller rank, a contradiction. The argument uses only ordinal well-ordering. Arbitrarily long finite chains may still share a starting state: a root of rank $\omega$ can choose any natural rank as a successor, then decrement to zero. Termination gives no evidence that the steps can be executed physically.

<a id="TCA6.20-T-0802"></a>

## TCA6.20-T-0802 · Strict nonreturn when the feasible upper envelope lies below the sustained lower bound

Reviewed mathematical proof

**Assumptions**

Fix platform $\pi$ and the comparison window. Let $\mathcal U_{i,t}^{\pi,\mathrm{valid}}$ exhaust the receipt-qualified options for region $i$, including internal production, imports, substitution, recycling, migration, organizational reconstruction and maintenance. Define $\overline S_i^\pi(t)=\sup_{u\in\mathcal U_{i,t}^{\pi,\mathrm{valid}}}h_\pi(u)$. The old actual capability is upper-bounded over this domain, and the successor's actual capability has a separately certified sustained floor $\underline S_n^\pi(t)$.

**Statement**

If some $\eta>0$ satisfies $S_o^\pi(t)\le\overline S_o^\pi(t)\le\underline S_n^\pi(t)-\eta\le S_n^\pi(t)-\eta$ at every $t\ge\tau_d$, the old center cannot return. A pointwise strict gap suffices for nonreturn alone.

**Proof**

The old current option is covered by the envelope, so its actual capability is at most that upper value. The successor's actual value is at least its certified floor. Combining these with the strict gap gives $S_o^\pi(t)<S_n^\pi(t)$ at each time, ruling out the necessary return condition. A uniform positive gap gives a margin, while the strict comparison itself needs no uniform constant. Omitting an available import, substitute, or reconstruction can make the old actual value exceed the calculated envelope, invalidating the first inequality. Verify the feasible option domain independently of the outcome observed.

<a id="TCA6.20-T-0853"></a>

## TCA6.20-T-0853 · Unique minimal forbidden antichain of a finite hereditary support family

Reviewed mathematical proof

**Assumptions**

Let $U$ be finite and $\mathcal F\subseteq2^U$ downward closed. A forbidden support is one outside $\mathcal F$, with minimality by inclusion.

**Statement**

$\mathcal F$ is the family avoiding all minimal forbidden sets. These sets form its unique representing forbidden antichain.

**Proof**

Every infeasible set contains a minimal infeasible subset because finite descent terminates. Conversely a feasible set cannot contain an infeasible subset by heredity. Minimal forbidden sets form an antichain. If another antichain has the same avoidance family, it must cover each minimal infeasible set by one of its forbidden subsets. Minimality forces equality, and each member of that antichain is itself infeasible and hence contains a minimal forbidden set already in the antichain, ruling out any extra element. This proves uniqueness. If everything is feasible the antichain is empty. If nothing is feasible the minimum obstruction is $\varnothing$. Heredity of actual eligibility uses the frozen rule.

<a id="TCA6.20-T-0854"></a>

## TCA6.20-T-0854 · Deletion-stable eligibility and counterexamples to heredity

Reviewed mathematical proof

**Assumptions**

Freeze the object card and ground set. Compare hard-forbidden-set avoidance, nonnegative additive budgets and induced acyclicity, and also minimum size, minimum output, cycle existence and EssentialUse.

**Statement**

Forbidden-set avoidance, nonnegative budget ceilings and induced acyclicity are hereditary. Minimum size or output, cycle existence and witness-level EssentialUse need not be hereditary.

**Proof**

Deleting vertices cannot create a forbidden subset, increase a nonnegative bill, or create a directed cycle in an induced subgraph. In contrast a two-element minimum size rule, two units each producing one with a minimum output of two, and a lone directed triangle each fail after deletion. If two components are both necessary to realize a qualifying output, their joint event satisfies EssentialUse while a singleton cannot reproduce it. The original witness thus does not supply one for every subset. Adding an adapter, isolation or timing changes the object card and does not retroactively change failure or StrictIncompat under the old card.

<a id="TCA6.20-T-0855"></a>

## TCA6.20-T-0855 · Zykov–Turán support bound for a graph excluding a large clique

Reviewed mathematical proof

**Assumptions**

Use a finite simple $n$-vertex $K_{r+1}$-free graph with $1\le r\le n$. Every nonempty feasible support is a clique. For counting output types additionally use a common deduplicating selector and an output multiplicity cap $g$ per support bucket.

**Statement**

The number of nonempty cliques and of nonempty feasible supports is at most $\prod_{i=1}^r(1+n_i)-1$, where the part sizes $n_i$ sum to $n$ and differ by at most one. The count of outputs from these nonempty support buckets is bounded by $g$ times this expression.

**Proof**

Zykov's fixed-size clique theorem bounds each clique count by that in the balanced complete $r$-partite graph. There each part contributes either no vertex or one of its $n_i$ vertices. Multiply the choices and subtract the empty set. For integer part sizes $a\ge b+2$, shifting one vertex from the larger to the smaller increases their two-factor product by $a-b-1>0$, confirming the balancing criterion. Feasible supports form a subset of cliques. Distinct outputs can share the same support, so sum the multiplicity cap across the support buckets for the output bound.

<a id="TCA6.20-T-0856"></a>

## TCA6.20-T-0856 · Ramsey forcing under complete two-color pair classification

Reviewed mathematical proof

**Assumptions**

In the fixed boundary each pair of distinct vertices is either `Compat` or `StrictIncompat`, giving the two edge colors. $R(a,b)$ forces a clique of size $a$ in the first color or size $b$ in the second.

**Statement**

$R(a,b)\le R(a-1,b)+R(a,b-1)$ for $a,b\ge2$. Also $R(k,k)\le\binom{2k-2}{k-1}\le4^{k-1}$. Thus $n$ vertices contain a monochromatic clique of size at least $\lfloor\log_4n\rfloor+1$.

**Proof**

Fix a vertex among $R(a-1,b)+R(a,b-1)$ vertices. If its first-color neighborhood has at least $R(a-1,b)$ vertices, find a first-color $(a-1)$-clique and add the fixed vertex, or already have a second-color $b$-clique. Otherwise the second-color neighborhood has at least $R(a,b-1)$ and the symmetric argument applies. Starting from $R(1,b)=R(a,1)=1$, Pascal's identity gives $\binom{a+b-2}{a-1}$. The central coefficient is at most its row sum $2^{2k-2}$. Choose the stated $k$. An unresolved third color can take all the edges and remove the two-color forcing. Pairwise `Compat` gives a clique. Joint eligibility and `ComposeCore` require separate verification unless a flag condition already promotes every clique to a jointly qualifying support.

<a id="TCA6.20-T-0857"></a>

## TCA6.20-T-0857 · A Caro–Wei independent set gives a lower bound on feasible supports

Reviewed mathematical proof

**Assumptions**

Take a finite conflict graph $G$. The support family contains all subsets of some independent set attaining the Caro–Wei bound proved below. Feasibility of all independent sets suffices.

**Statement**

There is an independent $I$ with $|I|\ge\sum_v1/(d(v)+1)$. Under the support contract there are at least $2^{\sum_v1/(d(v)+1)}$ feasible supports, or this bound minus one if only nonempty supports count. For $n$ vertices of maximum degree at most $\Delta$, the count including the empty support is at least $2^{n/(\Delta+1)}$.

**Proof**

Uniformly permute the vertices. Select those that come first in their own closed neighborhoods. Adjacent vertices cannot both come before each other, so the selection is independent. A vertex is selected with probability the reciprocal of its closed-neighborhood size. The sum is the expected size, and some permutation attains it. The $2^{|I|}$ subsets of that set are all feasible. Bound each $1/(d(v)+1)$ below by $1/(\Delta+1)$ for the maximum-degree corollary. Without the higher-order qualification, an edgeless conflict graph can still admit only singletons and the empty set, giving $n+1<2^n$ for $n\ge2$.

<a id="TCA6.20-T-0858"></a>

## TCA6.20-T-0858 · Degeneracy bounds total and fixed-size clique support counts

Reviewed mathematical proof

**Assumptions**

A finite $n$-vertex graph has degeneracy at most $d$, giving an order by successively removing a vertex of current degree at most $d$. Qualifying supports inherit the bounds if each is a clique.

**Statement**

There are at most $n2^d$ nonempty cliques and at most $n\binom d{k-1}$ cliques of size $k$. If each feasible nonempty support has output multiplicity at most $g$, the number of TechCore types arising from these buckets is $A\le gn2^d$.

**Proof**

Each vertex has at most $d$ later neighbors in the removal order. A nonempty clique is uniquely specified by its earliest vertex and the remaining clique members, a subset of that later neighborhood. This injects the cliques into $n$ power sets of sets of size at most $d$. For a fixed size $k$ use only $(k-1)$-element subsets. Ignoring compatibility among the later members gives an upper bound. Summing output multiplicities over the qualifying support buckets gives the factor $g$ because deduplication across buckets can only decrease the count. A complete graph needs $d=n-1$, which varies with size.

<a id="TCA6.20-T-0860"></a>

## TCA6.20-T-0860 · Sauer–Shelah support count under a VC dimension bound

Reviewed mathematical proof

**Assumptions**

Take $\mathcal F\subseteq2^U$, $|U|=n$, of VC dimension at most $d$. The empty family may be assigned dimension $-1$. Heredity is required only for the membership interpretation of shattering.

**Statement**

$|\mathcal F|\le\sum_{i=0}^d\binom ni$. For fixed $d\ge1$, the largest nonempty support count also has order $n^d$. A nonempty hereditary family shatters $T$ exactly when $T\in\mathcal F$, so its VC dimension equals its maximum feasible cardinality. At maximum cardinality $d$, the number of nonempty supports is at most $\sum_{i=1}^d\binom ni$, and with at most $g$ inequivalent outputs per nonempty support their output count is bounded by $g$ times that sum.

**Proof**

Remove a point $v$ and form families $\mathcal F_0,\mathcal F_1$ from members without and with $v$, deleting it in the latter. The original count is the sum of their union and intersection counts. If the union shatters $T$, so does the original family. If the intersection shatters $T$, the original family can realize all traces on $T\cup\{v\}$ using the two copies, so the intersection dimension is at most $d-1$. Induct on $n$, using zero for an empty family and count one for the nonempty family on the empty ground set. Then combine the binomial sums by Pascal's identity. The family of all sets of size at most $d$ attains the bound. Under heredity a witness for the full trace $T$ contains $T$, making $T$ feasible, and conversely its subsets witness shattering. The empty set belongs to any nonempty hereditary family, so subtract one from the support bound. Summing the $g$-output bounds over the nonempty support buckets then gives the type bound.

<a id="TCA6.20-T-0861"></a>

## TCA6.20-T-0861 · A verified container cover transfers to a support count bound

Reviewed mathematical proof

**Assumptions**

Each feasible support lies in some member of a given finite container family $\mathcal C$. Containers may overlap.

**Statement**

$|\mathcal F|\le\sum_{C\in\mathcal C}2^{|C|}\le|\mathcal C|2^b$ when every $|C|\le b$. For ground-set size $n$, if $b\le(1-\varepsilon)n$ and $\log_2|\mathcal C|=o(n)$, then $|\mathcal F|\le2^{(1-\varepsilon+o(1))n}$.

**Proof**

Membership in a container places each support in $\bigcup_C2^C$. A cardinality union bound allows overlap, and the common size cap gives the second inequality. Multiplying $2^{o(n)}$ containers by $2^{(1-\varepsilon)n}$ gives the sparse-container conclusion. At fixed cardinality $k$ the same argument uses $\sum_C\binom{|C|}k$. The whole ground set alone is always one possible container, so the existence of a container cover does not give a nontrivial improvement or construct a useful cover.

<a id="TCA6.20-T-0862"></a>

## TCA6.20-T-0862 · Exact feasible-support counting from a supplied tree decomposition

Reviewed mathematical proof

**Assumptions**

Use a finite graph independent-set count or a finite-domain CSP with domain size at most $q$. Supply a nice tree decomposition of width $t$, or count its conversion cost, with each constraint scope contained in a bag. Track the bag total $b$ and constraint evaluation costs.

**Statement**

Exact dynamic programming uses at most $q^{t+1}$ states per bag, or $2^{t+1}$ for binary supports. The total table-state bounds are $O(bq^{t+1})$ and $O(b2^{t+1})$, respectively, becoming $O(nq^{t+1})$ and $O(n2^{t+1})$ when the normalized decomposition has $b=O(n)$ bags. Time also depends on $b$, constraint costs and integer bit operations. Small width does not bound the number of solutions by a small number.

**Proof**

Assign each constraint to one covering bag and check it once. The table counts valid extensions in the bag's subtree for each fixed bag assignment. Introduce a variable by restricting to a compatible child assignment. Forget a variable by summing over its values. At a join the child interiors have disjoint variables outside the shared bag. With its assignment fixed, extensions can be combined independently, so multiply their counts. Multiply by the local constraint indicators and read the total at an empty root. Running intersection prevents omitted cross-subtree variables or constraints. Use the actual post-conversion bag count, which gives a linear bag factor when it is $O(n)$. An edgeless graph has width zero and $2^n$ independent supports.

<a id="TCA6.20-T-0863"></a>

## TCA6.20-T-0863 · Hereditary resource budgets and an exponential-moment support bound

Reviewed mathematical proof

**Assumptions**

Use finite weights $w_i\in\mathbb R$, budget $B$, and feasibility $w(S)=\sum_{i\in S}w_i\le B$. For heredity assume all $w_i\ge0$.

**Statement**

Feasibility is hereditary under nonnegative weights. For arbitrary real weights and each $t\ge0$, $|\{S:w(S)\le B\}|\le e^{tB}\prod_i(1+e^{-t w_i})$, so the infimum over $t$ is also an upper bound.

**Proof**

Nonnegative terms make deletions unable to increase the bill. At each subset $\mathbf1_{\{w(S)\le B\}}\le e^{t(B-w(S))}$. On feasible sets the right side is at least one, and otherwise the indicator is zero. Sum over subsets and factor the binary choices by element, proving the product and then its infimum bound. For weights two and minus two and budget zero, the pair is feasible but deleting the negative term makes the singleton infeasible, showing the heredity premise is needed.

<a id="TCA6.20-T-0866"></a>

## TCA6.20-T-0866 · W2-17. First-moment unsatisfiability bound for random k-SAT

Reviewed mathematical proof

**Assumptions**

Fix $k\ge2$. On $n$ Boolean variables choose $m$ independent uniform $k$-clauses, each with $k$ distinct variables and independent fair literal signs. Take $m=\alpha n$, or its integer rounding. Let $Z$ count satisfying assignments.

**Statement**

$\mathbb EZ=2^n(1-2^{-k})^m$. If fixed $\alpha>\alpha_k^{(1)}:=\log2/[-\log(1-2^{-k})]$, the formula is unsatisfiable with probability tending to one.

**Proof**

For a fixed assignment, a clause fails only when all its signs make their literals false, an event of probability $2^{-k}$ regardless of the distinct chosen variables. Independent clauses give full satisfaction probability $(1-2^{-k})^m$. Sum the indicator expectations over $2^n$ assignments. The logarithm of the result is $n[\log 2+\alpha\log(1-2^{-k})]+O(1)$, tending to negative infinity under the strict threshold. Markov gives $P(Z\ge1)\le\mathbb EZ\to0$. This is a sufficient upper bound for unsatisfiability. A bounded-dependence local-lemma argument requires control of actual maximum dependency degree; the average dependency in the random model does not supply it.

<a id="TCA6.20-T-0868"></a>

## TCA6.20-T-0868 · W2-20. Giant components, cores, cliques, and outputs have different thresholds

Reviewed mathematical proof

**Assumptions**

Distinguish connectivity, $k$-cores, cliques, higher-order CSPs, realized ComposeCore, and the EssentialUse and TechCore novelty gates in the same candidate system. The random example uses the independent-edge model $G(n,c/n)$ with fixed $c>1$.

**Statement**

Passing one gate does not in general supply the other gates' witnesses. In particular, for fixed $c>1$ a linear-sized giant and absence of any four-clique can both hold with high probability.

**Proof**

The random graph giant theorem gives a linear component for $c>1$. Each four-clique requires six edges, so its expected count is $\binom n4(c/n)^6=O(n^{-2})$. Markov gives absence with high probability, and any larger clique would contain a four-clique. A deterministic path can be connected and have an empty 2-core; a four-cycle has nonempty 2-core and no triangle. For a higher-order CSP, make all pairs among three vertices admissible and explicitly forbid the triple, giving a clique that fails the joint constraint. Two models can share the same satisfiable specification and graph while one contains a qualified actual event and the other only the specification. Even a qualified realized result may have an already posted TechCore identity or remain attainable after deleting an input, so novelty or indispensability can fail.

<a id="TCA6.20-T-0869"></a>

## TCA6.20-T-0869 · W2-21. Hall criterion for directed permissions and splittable resources

Reviewed mathematical proof

**Assumptions**

Use a finite input support $S$, nonnegative integer demands $d_i$, and nonnegative integer capacities $c_j$ for a finite resource set $R$. Allocation requires a directed permission $i\to j$. A demand may be split into integer units in the common resource pool. Let $N^+(X)$ be the allowed out-neighborhood of $X\subseteq S$.

**Statement**

An integer allocation satisfies all demands if and only if $\sum_{i\in X}d_i\le\sum_{j\in N^+(X)}c_j$ for every $X\subseteq S$.

**Proof**

Necessity follows because $X$ can use only its allowed neighbors. Put $D=\sum_i d_i$ and build a network from the source to input $i$ with capacity $d_i$, along allowed arcs with capacity $D+1$, and from each resource $j$ to the sink with capacity $c_j$. If a cut leaves an allowed neighbor of its source-side inputs $X$ on the sink side, its capacity exceeds $D$. Otherwise its capacity is at least $D-\sum_{i\in X}d_i+\sum_{j\in N^+(X)}c_j\ge D$. Max-flow min-cut and integrality give an integer flow of value $D$, saturating every source arc, hence a valid allocation on the allowed arcs. When a task must be assigned whole to one resource, a single demand of 2 with two allowed resources of capacity 1 satisfies the Hall inequality but cannot be assigned. Timing or multicommodity constraints require their own feasible model.

<a id="TCA6.20-T-0870"></a>

## TCA6.20-T-0870 · W2-22. Single-deletion test for EssentialUse under monotone outputs

Reviewed mathematical proof

**Assumptions**

Count outputs by frozen TechCore identity classes. For each support $U$, let $\mathcal O(U)$ be its qualified outputs. Assume $\mathcal O(T)\subseteq\mathcal O(U)$ for every pair of nested supports $T\subseteq U$. Take a nonempty finite $S$.

**Statement**

Outputs for which every input is indispensable form $\mathcal E(S)=\mathcal O(S)\setminus\bigcup_{v\in S}\mathcal O(S\setminus\{v\})$. Hence $|\mathcal E(S)|\le|\mathcal O(S)|$, and with the same frozen event and deduplication domain, $A_{essential}\le A_{core}$.

**Proof**

If $y\in\mathcal O(S)$ is attainable on a proper subset $T$, select $v\in S\setminus T$. Monotonicity under $T\subseteq S\setminus\{v\}$ puts $y$ in that single-deletion output set. Conversely, a set obtained by deleting one input is itself a proper subset. Thus the single-deletion test is equivalent to unattainability on every proper subset. Filtering produces inclusion in the same deduplicated domain and the counting inequality. With nonmonotone outputs, a three-input $S$ and the empty set can yield $y$ while no two-input set can. Then all single-deletion tests pass although a proper subset works. Co-occurrence, adjacency, connectivity, and edge density do not furnish deletion witnesses.

<a id="TCA6.20-T-0871"></a>

## TCA6.20-T-0871 · W2-24. Multiplicity needed to bound outputs by feasible supports

Reviewed mathematical proof

**Assumptions**

In one frozen deduplication domain, assign each qualified new TechCore class to one feasible support by a predeclared rule. Let $\mathcal F_{sup}$ be the feasible support family and $\mu(S)$ the number of distinct new classes assigned to $S$.

**Statement**

$A=\sum_{S\in\mathcal F_{sup}}\mu(S)$. If $\mu(S)\le g$ for all supports, then $A\le g|\mathcal F_{sup}|$. Knowing only the support-family size does not bound $A$ in general without a multiplicity restriction or aggregate output budget.

**Proof**

The assignment partitions the new classes by support, so counting the disjoint parts gives the exact sum. Bound each term by $g$ to get the inequality. Conversely, use one support $\{1\}$. Under a contract where it can realize any prescribed number $M$ of distinct TechCore outputs, attach a qualified, previously unposted actual receipt to each result. Then $A=M$. Thus support-count bounds from Turán theory, VC bounds, containers, treewidth, or a random model require a multiplicity or aggregate budget to bound the number of distinct new classes.

<a id="TCA6.20-T-0875"></a>

## TCA6.20-T-0875 · W6-MC-04. Conditions for polynomial delay in ENUM-CORE

Reviewed mathematical proof

**Assumptions**

Candidate enumeration has polynomial delay, including its startup and termination. Each candidate has a complete TechCore canonical form of polynomial length computable in polynomial time. The candidate counts before the first new class, between consecutive new classes, and after the last new class until termination have a uniform polynomial bound. Alternatively retain the startup and internal bounds and provide a separate polynomial-time stopping test for absence of any unseen class. Empty output must be recognized in polynomial time.

**Statement**

Using canonical forms as keys and emitting a class on its first appearance gives polynomial-delay enumeration. An internal gap bound alone cannot guarantee polynomial termination delay.

**Proof**

For each candidate compute its key and look up and insert it in a binary trie, at a cost polynomial in key length and independent of the number of previously emitted classes. Completeness makes equal keys equivalent to the same TechCore, so each class is emitted exactly once. The product of the candidate delay and gap size is polynomial, including at termination. Under the stopping-test alternative, check after each emission whether any new class remains. For a counterexample, emit representatives of two new classes adjacently and then enumerate $2^n$ distinct witnesses of the first class before halting. A binary counter gives polynomial candidate delay and canonicalization is fast; the internal gap is zero and termination takes exponentially long. With equality-only EQ-O queries on $N$ pairwise distinct candidates, any unqueried pair could instead be the only equal pair without changing queried answers. Exact deduplication thus requires $\binom N2$ comparisons in the worst case.

<a id="TCA6.20-T-0876"></a>

## TCA6.20-T-0876 · W6-ST-01. Scan bounds for explicit binary and forbidden-pattern support validation

Reviewed mathematical proof

**Assumptions**

Use $n$ indexed atoms and candidate support $S$ of size $s$. The encoding is a random-access explicit CT2 compatibility table, explicit conflict adjacency lists, or an explicit forbidden family $\mathcal B$. Membership marking can be initialized in $O(n)$ time and space. $L_H$ counts the forbidden-set member entries and record headers.

**Statement**

CT2 checks $\binom s2$ entries in $O(s^2)$ time, plus $O(n)$ if initializing an $n$-bit table, and uses $O(n)$ extra space. After marking, the adjacency algorithm scans $\sum_{v\in S}\deg(v)$ entries. The forbidden-set check takes $O(n+L_H)$ time. Each is linear in the applicable explicit input bound.

**Proof**

For CT2 check every unordered pair in $S$ and reject on any disallowed entry. For conflict lists scan the listed neighbors of vertices in $S$ and test whether their other endpoint is marked. Every internal conflict is thus found. For forbidden patterns scan their member lists and reject if every member is marked, including an empty forbidden pattern. Accepting when no relevant obstruction is found matches the three explicit definitions. Record headers cover the cost of reading even empty lists. With a binary table and an omitted ternary rule, acceptance establishes pairwise compatibility only. Three allowed pairs and an independently forbidden triple give the distinction.

<a id="TCA6.20-T-0877"></a>

## TCA6.20-T-0877 · W6-ST-02. NP-completeness of circuit-encoded SUPPORT-VALID

Reviewed mathematical proof

**Assumptions**

The input includes an explicit Boolean circuit $C$, the supplied support $S$ and its membership bits $\chi_S$, and a polynomial-size witness-bit domain. Validity means $\operatorname{Valid}(S)\iff\exists y\ C(\chi_S,y)=1$.

**Statement**

Under this circuit encoding, SUPPORT-VALID is NP-complete.

**Proof**

Guess the witness $y$ and evaluate the gates in topological order to establish membership in NP. For a SAT formula $\varphi(y)$ take one atom $a$, fix $S=\{a\}$, and construct $C(z_a,y)=z_a\land\varphi(y)$. Its explicit encoding has linear size. With $z_a=1$ it is valid exactly if $\exists y\ \varphi(y)$, giving a polynomial many-one reduction and NP-hardness. The explicit binary-table model allows direct scanning of the specified support and does not include arbitrary witness circuits.

<a id="TCA6.20-T-0878"></a>

## TCA6.20-T-0878 · W6-ST-03. NP- and W[1]-completeness of conflict-graph COMPOSE-EXISTS

Reviewed mathematical proof

**Assumptions**

Given a finite simple undirected conflict graph $G_-=(V,E)$ and integer threshold $k$, supports are admissible precisely when they contain no internal conflict edge. There are no higher-order, resource, or physical realization gates in this model. Decide existence of an admissible $S$ with $|S|\ge k$.

**Statement**

This decision problem is NP-complete and is W[1]-complete parameterized by $k$.

**Proof**

A vertex list is checked for size and absence of internal edges in polynomial time, giving NP membership. View every INDEPENDENT-SET instance $(G,k)$ as the identical conflict-graph instance and conversely: the witnesses are exactly the same independent sets. At least $k$ is equivalent to an independent subset of exactly $k$. These identity reductions preserve both ordinary and parameterized complexity. Equivalently, graph complementation gives the direct equivalence with NP-complete CLIQUE and its $k$-parameter W[1]-complete form. When $k=1$ and a vertex exists, any singleton is feasible, so mere nonemptiness does not express the same complexity.

<a id="TCA6.20-T-0879"></a>

## TCA6.20-T-0879 · W6-ST-04. CSP dichotomy for a fixed finite constraint template

Reviewed mathematical proof

**Assumptions**

The domain $D$ is finite and the relation language $\Gamma$ is fixed and finite. An input consists solely of a conjunction of explicit constraints from $\Gamma$, and compilation preserves satisfiability. Any needed constants or pins are included in this fixed language as relations in advance.

**Statement**

The fixed-template satisfiability problem $\operatorname{CSP}(\Gamma)$ is in P or NP-complete. The classification concerns satisfiability for that template.

**Proof**

Turn the input variables into vertices of a finite relational structure, placing an ordered tuple in relation $R$ for each constraint $R(v_1,\ldots,v_j)$. An assignment satisfies all constraints exactly when it is a homomorphism into the fixed template $(D;\Gamma)$, and conversely a homomorphism supplies each tuple's satisfying values. The relation tables and signature are independent of the input, including pins if required and included in advance. The Bulatov–Zhuk finite-domain dichotomy therefore applies. Arbitrary circuits, variable relation languages, mixed existence and nonexistence gates, projected or TechCore counts, enumeration delay, sampling, and actual ComposeCore require their own models and proofs. [Bulatov](https://arxiv.org/abs/1703.03021) · [Zhuk](https://doi.org/10.1145/3402029)

<a id="TCA6.20-T-0880"></a>

## TCA6.20-T-0880 · W6-ST-05. ESSENTIAL-USE is in DP for general circuit output relations

Reviewed mathematical proof

**Assumptions**

On input $(\mathfrak I,S,o)$, $\operatorname{Ach}(S,o)$ is an NP predicate with polynomially verifiable witness, and $S$ is explicit. The single-deletion version of EssentialUse requires attainability on the given support and unattainability after deleting any input.

**Statement**

Single-deletion ESSENTIAL-USE belongs to DP. The version defined by unattainability on all proper subsets also belongs to DP.

**Proof**

The original attainability language $L_+$ lies in NP. The deletion language $L_{del}=\{(\mathfrak I,S,o):\exists v\in S\ \operatorname{Ach}(S\setminus\{v\},o)\}$ lies in NP as well: guess $v$ and an attainability witness after that deletion. Therefore $\mathrm{ESSENTIAL}=L_+\cap\overline{L_{del}}$ is in DP, the class of intersections of NP and coNP languages. In the all-proper-subsets version guess a bit vector for a proper subset in place of $v$, giving the same class upper bound. The two tests can disagree in the nonmonotone case: if $S=\{a,b\}$ and $\varnothing$ work but the two singletons do not, the single-deletion test passes and the proper-subset test fails. DP here is the Boolean complexity class.

<a id="TCA6.20-T-0881"></a>

## TCA6.20-T-0881 · W6-ST-06. ESSENTIAL-USE remains DP-complete for support-monotone attainability circuits

Reviewed mathematical proof

**Assumptions**

The input includes an explicit polynomial-size attainability circuit and existential witness bits, with attainability monotone under support inclusion. EssentialUse requires the target output to be attainable on the given support and unattainable after deleting any one input.

**Statement**

Under this encoding ESSENTIAL-USE is DP-complete even with two input elements.

**Proof**

Membership follows from W6-ST-05. For hardness take a SAT-UNSAT instance $(\varphi(x),\psi(y))$ on disjoint variables. SAT-UNSAT is DP-complete because for any $L=A\cap\overline B$ with $A,B\in\mathrm{NP}$, SAT-completeness converts the two memberships to two formulas, whose variables can be renamed to be disjoint. Fix support $\{a,b\}$ and output $o$, and use witness circuit $C(z_a,z_b,x,y)=z_a\land\varphi(x)\land(z_b\lor\psi(y))$. The two selection bits occur positively, ensuring monotonicity. Full support is attainable exactly when $\varphi$ is satisfiable. Support $\{a\}$ is attainable exactly when $\varphi\land\psi$ is satisfiable, while $\{b\}$ and the empty support always fail. On disjoint variables, original success and both deletion failures are therefore equivalent to $\operatorname{SAT}(\varphi)\land\operatorname{UNSAT}(\psi)$. The construction has polynomial size, giving a many-one reduction. One realized success witness certifies original attainability, while each deletion still carries its own counterfactual failure condition.

<a id="TCA6.20-T-0883"></a>

## TCA6.20-T-0883 · Exact #P-completeness of conflict-graph support counting

Reviewed mathematical proof

**Assumptions**

Use a finite simple conflict graph $G_-=(V,E)$. A support may not contain both endpoints of any forbidden edge. Include the empty set by default and use polynomial-time exact counting reductions.

**Statement**

COUNT-SUPPORT belongs to $\#\mathrm P$ and is $\#\mathrm P$-complete. Excluding the empty support subtracts one without changing exact hardness.

**Proof**

Nondeterministically guess one selection bit per vertex and scan every edge. Each legal support gives exactly one accepting path. Use the input graph of #IndependentSet directly as the conflict graph for a linear parsimonious reduction. The classical hardness of exact monotone 2-CNF counting also transfers directly: use a forbidden edge for each positive clause $(x_u\lor x_v)$ and select the vertices assigned false. Satisfying assignments and independent sets are in bijection. Unit clauses can be set true and their satisfied clauses removed in advance, retaining any remaining unconstrained variables as isolated vertices. If empty support is excluded, add one to recover the standard count. An edgeless graph has $2^{|V|}$ supports; hardness concerns general conflict graphs. [Valiant's exact counting theorem](https://doi.org/10.1137/0208032)

<a id="TCA6.20-T-0884"></a>

## TCA6.20-T-0884 · Parsimonious completeness of general witness counting

Reviewed mathematical proof

**Assumptions**

Use a finite Boolean circuit $C(z,y)$ whose $z$ bits select a support and whose $y$ bits encode the full witness. Count each accepting pair $(z,y)$ once.

**Statement**

COUNT-WITNESS is $\#\mathrm P$-complete, with a parsimonious reduction from $\#\mathrm{SAT}$.

**Proof**

Guess all bits and evaluate the circuit in polynomial time, with one accepting computation per accepting assignment. Given formula $\varphi(y)$, use $C(z_a,y)=z_a\land\varphi(y)$, which enforces one fixed support $z_a=1$. Each satisfying input of $\varphi$ extends uniquely, and dropping the forced bit recovers it. Thus fixing support alone does not remove hardness when the witness dimension may grow. Fixing witness dimension removes the mechanism of this reduction.

<a id="TCA6.20-T-0885"></a>

## TCA6.20-T-0885 · Projected support counts differ from full witness counts

Reviewed mathematical proof

**Assumptions**

For a Boolean validator $C(z,y)$ with support bits $z$ and witness bits $y$, a support qualifies if some $y$ satisfies $C(z,y)=1$. An ordinary witness dynamic program counts each complete accepting pair once.

**Statement**

COUNT-SUPPORT counts nonempty witness fibers, the $\#\!\cdot\mathrm{NP}$ interpretation of counting projected assignments under an NP predicate. Full witness counts do not generally equal it. They agree without projection or with exactly one witness per valid support.

**Proof**

For $W_z=\{y:C(z,y)=1\}$, the support count is $\sum_z\mathbf1_{\{W_z\ne\varnothing\}}$, while the complete-pair count is $\sum_z|W_z|$. The former tests one NP existential predicate per candidate. Let all $n$-bit supports qualify with $r$ unconstrained witness bits each. The counts are $2^n$ and $2^{n+r}$. An ordinary CSP table therefore sums the witness rows. Reading it as a support count requires witness uniqueness or a separately verified projection-deduplication algorithm.

<a id="TCA6.20-T-0886"></a>

## TCA6.20-T-0886 · Support count alone neither determines nor bounds the actual TechCore type count

Reviewed mathematical proof

**Assumptions**

Freeze TechCore identity, actual witness qualification, and disjoint support buckets. Let $\mathcal F$ be the occupied supports and $\mu(S)$ the number of distinct qualified output types in support $S$.

**Statement**

The total is $A=\sum_{S\in\mathcal F}\mu(S)$. Without a multiplicity bound no finite bound depends on $|\mathcal F|$ alone, and the count cannot be recovered exactly from it.

**Proof**

Count the disjoint buckets to obtain the sum. Hold the only support fixed as $\{1\}$. For any positive integer $M$, allow $M$ actual qualified witnesses with distinct interface outputs and pairwise distinct TechCore identities. The support count stays one and the type count is $M$. Two different $M$ with the same support decision table also rule out exact recovery. With a uniform bucket bound $g$, summation gives $A\le g|\mathcal F|$. Copies of one type do not increase the deduplicated bucket multiplicity.

<a id="TCA6.20-T-0888"></a>

## TCA6.20-T-0888 · Undecidability of finite-rule string rewriting with unbounded string length

Reviewed mathematical proof

**Assumptions**

Allow a finite alphabet and a finite set of directed local rewrite rules, with no global bound on string length. The input gives a start and target word and asks about finite-step reachability.

**Statement**

General rewrite reachability is undecidable.

**Proof**

Encode a Turing-machine configuration as $\vdash u q a v\dashv$, with unique control marker $q$ and the head reading $a$. After writing $b$ and moving right, use $qac\to bq'c$ for each tape symbol $c$, and at the right boundary use $qa\dashv\to bq'\square\dashv$. A left move uses $cqa\to q'cb$, and at the left boundary $\vdash qa\to\vdash q'\square b$. A stationary move uses $qa\to q'b$. Legal states therefore simulate actual steps and extend the tape as needed. Normalize halts to $q_h$. One may equivalently simulate a machine that halts only on acceptance. Only that marker starts cleanup with marker $H$. Cleanup deletes tape symbols on both sides of $H$, and $\vdash H\dashv\to h$ gives a fixed target. Tape and control symbols are disjoint, so induction shows that $h$ is reachable exactly when the simulated machine halts. A decision algorithm would decide halting. A specified finite state domain or effective finite depth bound can make the corresponding restricted problem decidable. Formal undecidability gives no direct conclusion about actual generation.

<a id="TCA6.20-T-0889"></a>

## TCA6.20-T-0889 · Explicit decreasing integer rank bounds reachability search depth

Reviewed mathematical proof

**Assumptions**

Rewrite states have a nonnegative integer rank $\rho$ that decreases by at least one at every step. For decision additionally compute the initial rank, decide state equality, and effectively produce each complete finite successor list.

**Statement**

Every path from $t_0$ has length at most $\rho(t_0)$. Under the decision premises, search to that depth. With branching at most $b$, there are at most $\sum_{j=0}^{\rho(t_0)}b^j$ search nodes.

**Proof**

A path of length $L$ has $\rho(t_L)\le\rho(t_0)-L$, with nonnegative final rank, so $L\le\rho(t_0)$. Recursively read the complete successor lists up to this depth and test the target at each node. Every reachable target appears in the finite tree, so the decision terminates. A successor generator that does not report completion may fail to justify exhaustion. The bound can be exponential in the numerical initial rank, so termination supplies no polynomial-time claim.

<a id="TCA6.20-T-0890"></a>

## TCA6.20-T-0890 · Exact independent-support counting with a supplied tree decomposition

Reviewed mathematical proof

**Assumptions**

Take a finite conflict graph and a supplied nice tree decomposition of width $t$ with $B$ bags. A bag state $A$ specifies the selected independent vertices in that bag. Conservative storage accounts for all retained tables.

**Statement**

Arithmetic time is $O(B2^{t+1}\operatorname{poly}(t))$ and conservative space $O(B2^{t+1})$ counters. Counters have at most $n+1$ bits. With a supplied decomposition the problem is FPT in $t$.

**Proof**

Each entry counts independent sets in the subtree intersecting the bag in $A$. An empty leaf has count one. At an introduce node, if the introduced vertex is in $A$, test conflicts with other selected bag vertices and read the child state without the new vertex. Connected occurrence bags ensure no edge to an already forgotten subtree vertex. At a forget node add the two child cases. At a join, the subtrees share just the boundary and have no cross edge outside it. Conditioning on $A$ gives the product of the two entries, without another factor for fixed bag vertices. Read the final count at the empty root. There are at most $2^{t+1}$ states per bag. Keeping every table gives the stated safe memory bound, whereas one table alone can omit concurrently retained siblings. An edgeless graph can have low treewidth and count $2^n$.

<a id="TCA6.20-T-0891"></a>

## TCA6.20-T-0891 · Exact counting for finite-domain unprojected CSP at bounded primal treewidth

Reviewed mathematical proof

**Assumptions**

Variables have finite domains of size at most $q$, and a width-$t$ tree decomposition of the primal graph is supplied. Every constraint scope is contained in a bag and can be checked effectively. The counted objects are full satisfying assignments.

**Statement**

There are at most $q^{t+1}$ states per bag. Arithmetic time is $O(|I|q^{t+1}\operatorname{poly}(t))$ when $|I|$ includes the supplied decomposition and local checks can be charged to the constraint input size, and conservative storage is the number of bags times one table. This gives FPT in $t+q$, or in $t$ for fixed $q$.

**Proof**

Assign each constraint to one bag containing its whole scope and test it there on the bag assignment. Conditional on the bag, subtrees interact only through the boundary. Introduce nodes restrict the assignment to the child, forget nodes sum over the forgotten variable's at most $q$ values, and join nodes multiply matching boundary entries. Induction gives the number of full satisfying extensions at every entry and the total at an empty root. Charge local updates and checks to bags and assigned constraints. Counts have $O(n\log(q+1))$ bits. If auxiliary variables only certify existence, full-assignment counting can repeat the same projection. Witness uniqueness or a dedicated projected-counting method then needs verification.

<a id="TCA6.20-T-0892"></a>

## TCA6.20-T-0892 · Branchwidth controls decision and exact counting of conflict-graph supports

Reviewed mathematical proof

**Assumptions**

Take a finite conflict graph with a supplied edge branch decomposition of width $b$, the largest middle vertex set at a tree edge. Write $t$ for treewidth. Handle isolated vertices in singleton bags.

**Statement**

With the usual small-graph conventions, $b\le t+1\le\max\{2,\lfloor3b/2\rfloor\}$. A supplied decomposition gives $2^{O(b)}\operatorname{poly}(n)$ time for decision and exact independent-support counting.

**Proof**

At each trivalent branch-tree node take the union of the three incident middle sets as a bag. A vertex in that bag has incident graph edges in at least two directions, so is counted in at least two of the middle sets, bounding the bag by $\lfloor3b/2\rfloor$. A leaf bag holds its edge endpoints, and isolated vertices get singleton bags. Each vertex occurs in a connected subtree spanning the leaves of its incident edges, which gives a tree decomposition. Conversely attach a leaf for each graph edge to a tree-decomposition bag containing its endpoints and split high-degree nodes into trivalent pieces with the same bag. Each middle vertex across a leaf cut belongs to the crossing bag or adjacent-bag intersection by connectedness, giving size at most $t+1$. Bag dynamic programming gives counting and decision, with a selected-size coordinate if required. The graph-width argument does not apply automatically to arbitrary higher-arity constraints.

<a id="TCA6.20-T-0893"></a>

## TCA6.20-T-0893 · Kernelization for independent supports parameterized by maximum degree and target size

Reviewed mathematical proof

**Assumptions**

Use a conflict graph with $n$ vertices, $m$ edges and maximum degree $\Delta$, and decide whether it has an independent support of size at least $k\ge1$.

**Statement**

Answer yes immediately if $n\ge k(\Delta+1)$. Otherwise the input itself is a kernel with fewer than $k(\Delta+1)$ vertices. Time $O(n+m)+2^{k(\Delta+1)}\operatorname{poly}(k,\Delta)$ gives FPT for $k+\Delta$.

**Proof**

Repeatedly select a vertex and delete it with its current neighbors. Future selected vertices never neighbor a previous choice. Each round deletes at most $\Delta+1$ vertices, so exhausting the graph selects at least $\lceil n/(\Delta+1)\rceil$ vertices. This certifies the yes threshold, which can be represented by a constant-size yes instance. Otherwise enumerate and check subsets of the parameter-bounded graph. With $k$ alone general independent set is W[1]-complete, and small average density does not bound maximum degree.

<a id="TCA6.20-T-0894"></a>

## TCA6.20-T-0894 · Binary forbidden sets already yield W[1]-hardness for target-size support decision

Reviewed mathematical proof

**Assumptions**

In a hereditary forbidden-set representation, a valid support contains none of the forbidden sets. Write $r$ for maximum forbidden-set size and $k$ for the target support size.

**Statement**

Even at $r=2$, the general problem is W[1]-hard in $k+r$. Assuming $\mathrm{FPT}\ne\mathrm{W[1]}$, bounding $r$ alone does not yield FPT.

**Proof**

Encode each edge of an arbitrary graph as a binary forbidden set. A qualifying size-$k$ support is exactly a size-$k$ independent set. This is a polynomial parameterized reduction to parameter $k+2$. Parameterized independent set inherits W[1]-hardness from clique by complementing the graph. Hardness of the reduction is unconditional. The FPT exclusion uses the separation assumption. A treewidth bound, a joint maximum degree bound, or another specified structure can separately restore tractability.

<a id="TCA6.20-T-0895"></a>

## TCA6.20-T-0895 · Exact conditional completion counts give uniform support self-reduction

Reviewed mathematical proof

**Assumptions**

Let $F\subseteq\{0,1\}^n$ be a finite qualifying family with exact queries $N(p)=|\{x\in F:x\text{ extends }p\}|$. Sampling requires a positive root count $N(\epsilon)$ and exact sampling from rational probabilities.

**Statement**

Choose the next bit to be one with probability $N(p1)/(N(p0)+N(p1))$. Traversing $n$ bits produces a uniform support with at most $2n$ conditional queries for $n\ge1$. A zero root count yields no sample.

**Proof**

The two child counts sum to the parent count. The first two queries test whether the root count is zero. From a positive node only a positive child is chosen with positive probability. For any legal leaf $x$ the product of path probabilities telescopes to $\prod_i N(x_{1:i})/N(x_{1:i-1})=1/N(\epsilon)$. Every admissible leaf has this probability and no inadmissible leaf is output. For $n=0$ query the root directly. A uniform integer draw can implement each rational proportion. An oracle counting complete witnesses instead weights supports by witness multiplicity. Approximate counts also do not supply these exact probabilities.

<a id="TCA6.20-T-0896"></a>

## TCA6.20-T-0896 · Exponential query bounds for sparse black-box support decision and relative counting

Reviewed mathematical proof

**Assumptions**

For any nonempty support $S\subseteq[n]$, an oracle returns only its eligibility bit. There are $N=2^n-1$ positions. The promised input is all zero or has exactly one unknown positive position. Use constant worst-case randomized error below one half.

**Statement**

Deterministic worst-case queries equal $N$ and randomized queries require $\Omega(N)$, with exhaustive search giving $\Theta(2^n)$. Relative-error counting with $\epsilon<1$ on counts zero and one inherits this bound.

**Proof**

Along an all-zero transcript, an unqueried position can hide the single positive bit, forcing every deterministic query. Mix the zero instance with a uniformly located positive bit at equal weights. A fixed rule with at most $q$ queries can hit at most $q$ positions along the all-zero branch. Hit probability is at most $q/N$ and without a hit the transcripts agree, giving mixture error at least $(1-q/N)/2$. Averaging over random seeds gives the same lower bound. Correct relative error below one forces zero on a zero count and a positive answer on count one, deciding existence. With a positive-density promise $\rho$, $q$ independent uniform queries miss with probability at most $(1-\rho)^q\le e^{-\rho q}$, a different regime.

<a id="TCA6.20-T-0898"></a>

## TCA6.20-T-0898 · Prefix-extension decision gives duplicate-free polynomial-delay enumeration

Reviewed mathematical proof

**Assumptions**

Represent supports by fixed-length bit strings of length $n>0$. An accurate prefix extension test taking at most $T_{\mathrm{ext}}$ decides whether the prefix has any legal completion.

**Statement**

Depth-first search over extendible subtrees enumerates exactly the legal supports without duplicates. The delay before the first output, between outputs and after the last output is $O(nT_{\mathrm{ext}})$ including linear output cost. The search stack has $O(n)$ depth.

**Proof**

Test each of the two child prefixes and prune those with no completion. Each legal bit string is a unique leaf, and all its prefixes remain. Between consecutive outputs, ascend to the nearest unvisited nonempty child subtree, then descend to a leaf. This traverses at most $2n$ levels with a constant number of tests per level. Startup and cleanup traverse at most $n$ levels, and a root test detects an empty family. For a conflict graph, a prefix with no conflict among selected vertices extends by filling the remaining bits with zero, so the test is polynomial. A full-candidate membership test alone does not justify pruning large empty prefix subtrees. In dimension zero, a single test decides whether to output the empty string.

<a id="TCA6.20-T-0919"></a>

## TCA6.20-T-0919 · Nagumo tangency for controlled viability

Reviewed mathematical proof

**Assumptions**

Let K⊆ℝ^n be nonempty and closed, U(z) nonempty compact, and f continuous and locally Lipschitz in state. The velocity map F(z)={f(z,a):a∈U(z)} is Marchaud: upper semicontinuous, nonempty compact convex-valued, and of at most linear growth. For each boundary point require F(z)∩T_K(z)≠∅, with contingent tangent cone T_K. Ordinary implementation additionally requires measurable selection of control witnesses for the velocities.

**Statement**

Every initial point in K has an absolutely continuous viable trajectory staying in K. Under the selection hypothesis it can be implemented by an ordinary measurable control.

**Proof**

At an interior point the tangent cone is the entire space. Apply Nagumo’s viability theorem for a closed set and Marchaud map. Its Euler construction uses tangency to take arbitrarily small steps with admissible velocity and correct them into nearby K points with error little-oh of the step size. With tolerance tending to zero, growth bounds give compactness of the approximate paths. Convex closed velocity values preserve the differential inclusion in the limit, closedness keeps the limit in K, and linear growth permits continuation. Along a viable z(t), select a control measurably from {a∈U(z(t)):f(z(t),a)=z′(t)}. Existence permits safe choices and unsafe choices: for K=[0,∞) and F≡[−1,1], zero velocity is viable, while negative velocity from zero immediately exits.

<a id="TCA6.20-T-0941"></a>

## TCA6.20-T-0941 · Finite type supports, occurrence multisets, and restricted integer partitions

Reviewed mathematical proof

**Assumptions**

Let the number of types $x$ and total occurrences $k$ be nonnegative integers. Types are labeled, and multisets ignore occurrence order. If type $i$ has an occurrence cap, write it as a nonnegative integer $b_i$. Forgetting type labels retains only the unordered shape of positive occurrence counts.

**Statement**

There are $\binom{x}{k}$ supports without repetition, zero if $k>x$. If repetitions are unrestricted and $x\ge1$, there are $\binom{x+k-1}{k}$ multisets of size $k$. When $x=0$, only the size-zero empty multiset exists. The generating function for all $x\ge0$ is $(1-z)^{-x}$. With occurrence caps, the multiset count is $[z^k]\prod_{i=1}^x(1+z+\cdots+z^{b_i})$. With unrestricted repetitions, the number of unlabeled shapes is the number $p_{\le x}(k)$ of partitions of $k$ into at most $x$ positive parts, with generating function $\prod_{j=1}^x(1-z^j)^{-1}$. Equality $p_{\le x}(k)=p(k)$ holds if and only if $x\ge k$. With caps, a nonincreasing shape $\lambda_1\ge\cdots\ge\lambda_\ell>0$ can be realized if and only if $\ell\le x$ and $\lambda_j\le b_{(j)}$ for $1\le j\le\ell$, where $b_{(1)}\ge\cdots\ge b_{(x)}$.

**Proof**

Count supports by selecting $k$ labels. A multiset is equivalent to a nonnegative integer vector with $\sum_{i=1}^x m_i=k$. For $x\ge1$, choose the $k$ star positions among the stars and $x-1$ bars to obtain the closed form. For $x=0$, check the empty vector directly. Multiplicity choices for different types are independent, so multiplication of the individual formal power series gives the unrestricted and capped formulas. Forgetting labels deletes zero counts and sorts positive counts. Every partition with at most $x$ parts can be assigned to distinct labels. Transposing Ferrers diagrams exchanges at most $x$ parts with part sizes at most $x$, giving the shape generating function. If $x<k$, the all-ones partition is excluded, so the count is strictly less than $p(k)$. With caps, the $j$ largest parts require $j$ different labels with capacity at least $\lambda_j$, so the $j$th-largest cap is at least $\lambda_j$. If these inequalities hold, pair the sorted lists term by term.

<a id="TCA6.20-T-0946"></a>

## TCA6.20-T-0946 · A linear alternative certificate under shared capacity and institutional prohibitions

Reviewed mathematical proof

**Assumptions**

A finite set of producers fixes input units, quality, delivery windows, target output, shared capacities, and $\Gamma$-admissible edges before outcomes. After retaining only admissible variables, write $z\ge0$ for joint inputs, $Bz\ge d$ for all typed demands, and $Az\le C$ for shared capacity. Inputs are divisible real quantities. For integer startup, nonconvex recipes, or decision-dependent windows or permissions, establish the linear representation separately.

**Statement**

Exactly one holds: (i) some $z\ge0$ meets $Bz\ge d$ and $Az\le C$; (ii) some $p,q\ge0$ obey $B^\top p\le A^\top q$ and $p^\top d>q^\top C$. The latter certifies infeasibility. Removing a prohibition or relaxing a capacity weakly enlarges the feasible set. Individual feasibility does not imply joint feasibility. Existing cost or utility comparisons are confined to jointly feasible choices.

**Proof**

If both held, weighting gives $p^\top d\le p^\top Bz\le q^\top Az\le q^\top C$, a contradiction. For completeness, introduce nonnegative demand excess and capacity slack $s,t$, writing $Bz-s=d,\ Az+t=C$ with block matrix $M$ and right-hand side $b=(d,C)$. The finitely many columns generate a closed convex cone $K$. For closure, pick a nonnegative representation of minimum support. If those columns were dependent, adjust coefficients along a null direction until at least one positive coefficient vanishes and none becomes negative, contradicting minimality. Thus $K$ is a finite union of closed cones generated by independent subsets of columns. If $b\notin K$, let $c_*$ be its nearest point in $K$ and set $y=c_*-b$. The first-order projection inequality gives $y^\top(c-c_*)\ge0$ for $c\in K$. Taking $c=0,2c_*$ shows $y^\top c_*=0$, giving $M^\top y\ge0$ and $y^\top b=-\|y\|^2<0$. The slack columns force $y=(-p,q)$ with $p,q\ge0$. The original columns give $B^\top p\le A^\top q$, and the strict negative pairing is exactly $p^\top d>q^\top C$. The relaxation inclusion follows by keeping the old variable assignments.

<a id="TCA6.20-T-0959"></a>

## TCA6.20-T-0959 · The zero-multiplicity boundary for finite and arbitrary supports

Reviewed mathematical proof

**Assumptions**

Let $A$ be an infinite well-orderable atomic basis with $|A|=\kappa$. Count in ZFC, or supply a family of injections from all support fibers into one fixed set $\Gamma$ with $|\Gamma|=\gamma$. Each qualifying type belongs to at least one of the nonempty support fibers being counted.

To obtain an injection of the deduplicated types into the product without global choice, supply a canonical supported representation for each type or a well-order of the tagged representations from which to pick the least one.

**Statement**

There are $\kappa$ finite nonempty supports and $2^\kappa>\kappa$ arbitrary nonempty supports. If type multiplicity per support is at most $\gamma$, the respective total bounds are $\kappa\gamma$ and $2^\kappa\gamma$. If $\gamma=0$, both are zero. If $\gamma>0$, these products respectively equal $\max(\kappa,\gamma)$ and $\max(2^\kappa,\gamma)$. Without representative choice, keep the product bound on the tagged representations and their surjection onto the deduplicated types. The injection bound on deduplicated types then requires the stated representative condition. Use the cardinal simplification under its applicable choice conditions.

**Proof**

Singletons give at least $\kappa$ finite nonempty supports. Sort each finite subset in the well-order on $A$ to inject into $\bigcup_{n\ge1}A^n$. Finite powers and a countable union for an infinite well-ordered cardinal give the reverse bound. Deleting the empty set leaves the infinite power-set cardinal unchanged, and Cantor gives strict inequality. Given an injection into $\Gamma$ for each fiber, their tagged disjoint union injects into the Cartesian product of the support set and $\Gamma$. A type with multiple supports can be assigned the first injected representative in a global well-order, or one can keep a surjection from the set of tagged representations onto the types. Both give the same bound in ZFC. For $\gamma=0$ each fiber is empty. When $\gamma>0$ and the support cardinal is infinite, multiplication of well-ordered cardinals gives the two maxima.

<a id="TCA6.20-T-1043"></a>

## TCA6.20-T-1043 · Source-SCC seeds and the set of recoverable states

Reviewed mathematical proof

**Assumptions**

Consider a finite nonempty directed graph with nonconsumptive single-input OR generation and positive live-edge weights. Disable subsequent shocks for the structural recovery test.

**Statement**

In a finite nonconsumptive OR generation graph, $\operatorname{Reach}(S)=V$ if and only if $S$ meets each source strongly connected component. Following an isolated single shock, full inventory is recoverable if and only if the shock's deleted set does not contain any source strongly connected component.

**Proof**

A source component has no edge entering from outside. If it has no internal seed, external copies cannot add the first member. Conversely, every condensation component has a source ancestor. A seed can fill its source component, and the condensation DAG can then be filled in topological order. The path sequence adds each missing node only once, requiring at most $N-|S|$ additions. Call full-reach states good. A bad state missing a source component remains bad under copying or deletion. A good proper state must have a live-to-missing edge, or its outgoing closure would equal itself. Therefore its total base replication rate $b(S)$ is between $w_*=\min_{e\in E}w_e$ and $W=\sum_{e\in E}w_e$. The positive minimum edge weight is used only when a good proper state exists. Such a state supplies a live-to-missing edge, so the edge set is nonempty. After shock $a$, the criterion is that $V\setminus D_a$ remains good, equivalently $C\not\subseteq D_a$ for every source $C$. If later shocks are switched off, the finite filling sequence with positive rates completes almost surely. Switching off shocks is distinct from requiring the original Poisson process to have no future shock.

<a id="TCA6.20-T-1048"></a>

## TCA6.20-T-1048 · Complexity bounds for structural and state-space algorithms

Reviewed mathematical proof

**Assumptions**

Use an explicitly given finite graph and $m$ explicit deletion sets in the unit-operation model. Symbolic bit complexity and input encodings are accounted for separately.

**Statement**

In the finite OR model, source SCCs require $O(N+|E|)$ time, the shock cover number can be computed in $O(2^m mN)$ elementary Boolean operations, and dense inversion on all proper states uses $O((2^N-2)^3)$ field operations.

**Proof**

Use Tarjan or Kosaraju to find source SCCs in $O(N+|E|)$. Boolean membership scans in $O(mN)$ test whether one shock clears a source. If so, return cover number $k_*=1$ and $J=0$. Otherwise enumerate type subsets by increasing cardinality from 2 through $m$, form their deletion-set unions, and report $k_*=k$ and $r=k-1$ on the first union covering any source SCC. If no union covers a source SCC, report that no finite cover exists. The direct bound is $O(2^m mN)$, with improved constants possible from bitsets. Only the order of risk is obtained from this cover procedure. The proper-state matrix has $2^N-2$ rows, and ordinary dense Gaussian elimination or inversion is cubic in that dimension over the field. The absorption method can recover the risk, leading coefficient, and time kernel. Neither method decides convergence for an arbitrary black-box infinite multiplier sequence.

<a id="TCA6.20-T-1052"></a>

## TCA6.20-T-1052 · AND closure and the exact barrier-hitting criterion

Reviewed mathematical proof

**Assumptions**

Let $V$ be finite, with nonempty input sets $P_e$ that omit their corresponding target. Generation retains existing inputs. Consumptive nets are outside this contract.

**Statement**

In a finite nonconsumptive AND recipe system, $\operatorname{cl}(X)=V$ if and only if $X$ meets every barrier. A barrier is a nonempty $B$ such that every recipe targeting $B$ uses at least one input in $B$.

**Proof**

If $X$ misses a barrier $B$, the first generation into $B$ would require an already present input in $B$, which is impossible. Conversely, if $Y=\operatorname{cl}(X)\ne V$, then $B=V\setminus Y$ is nonempty. Every recipe targeting $B$ has an input in $B$, since otherwise all inputs would lie in $Y$ and extend the closure. Thus $B$ is a barrier missed by $X$. The sufficiency argument relies on preservation of inputs, so it is not a result for general consumptive Petri nets.

<a id="TCA6.20-T-1082"></a>

## TCA6.20-T-1082 · Paid expansion of work ports, payment age, and an aggregate completion bound

Reviewed mathematical proof

**Assumptions**

Every physical completion has its own new nonrefundable payment of at least $c_*>0$, made at most $W$ time units before completion. Liquid balance is at most $B_l$, $A(s,t)$ measures actual inflow, and no initially prepaid work outside the account is allowed.

**Statement**

For any $a\ge0$ and $L>0$, arbitrary parallel ports satisfy $N[a,a+L]\le\lfloor (B_l+A(\max(0,a-W),a+L))/c_*\rfloor$.

**Proof**

Let $r=\max(0,a-W)$. Each completion in the queried window has its distinct payment in $[r,a+L]$. Choosing only those payments, their sum is at least $N[a,a+L]c_*$. Starting at the liquid balance just before $r$, account conservation and nonnegative ending balance imply that these payments total at most the initial $B_l$ plus actual inflow $A(r,a+L)$. Other outflows, holding expenses, failed work and overflow can only reduce the amount left for these payments. The integer floor gives the bound even when port occupancy overlaps. Older prepaid actions cannot yield a completion here under the age premise.

<a id="TCA6.20-T-1100"></a>

## TCA6.20-T-1100 · Three feasibility bounds for paid fixed-ratio capital repayment

Reviewed mathematical proof

**Assumptions**

Fix the reliable capital build and transfer schedule, finite service, upfront cash, holding costs and depreciation, and the same bank. A requested expansion factor must be in the actual request set and meet material eligibility.

**Statement**

The largest feasible fixed-ratio return scale is governed by the bank-repayment, upfront-cash, and physical-service bounds.

**Proof**

Let $x$ be current scale, $g$ the proposed multiplier, $K=bgx$ the successor cap, and $T_B<D$ the build-completion time. After the build, the uncapped balance solves $\dot y=r-ky$ from the transferred balance $B_T<K$. Thus $y(t)=e^{-k(t-T_B)}B_T+r\Phi_k(t-T_B)$, using $\Phi_k(u)=(1-e^{-ku})/k$ or $u$ at zero depreciation. If $y(D)\ge K$, necessarily $r>kK$, so the actual bank reaches $K$ and remains there while discarding the surplus. Conversely a full actual bank at $D$ requires $y(D)\ge K$. Substituting the actual start payment into the uncapped terminal identity gives $y(D)/x=R(b-\chi g-c)+E(h-pg-\rho_U/x)$ with $R=e^{-kD}$ and $E=\Phi_k(D-T_B)$. Solving $y(D)\ge bgx$ gives $g\le g_{\rm bank}(x)=[R(b-c)+E(h-\rho_U/x)]/[b+R\chi+Ep]$. Intersect with the prepaid cash cap $g_{\rm cash}=(b-c)/\chi$, the service cap $G_{\max}$, and actual material feasibility. The continuous permitted family takes the minimum active bound. A discrete family takes the greatest eligible request at or below it, if one exists.

<a id="TCA6.20-T-1131"></a>

## TCA6.20-T-1131 · Paid adaptive local testing requires order $x\log x$ work for a fixed series-conduction probability

Reviewed mathematical proof

**Assumptions**

New physical contacts are independently printed with defect probability $\epsilon\in(0,1)$. Local observations have bounded likelihood ratios and genuine positive per-test cost and work. Testing or replacement is chosen causally from the visible record. At final output the stipulated observation law factors the posterior over the retained contact versions, and no global continuity report is available.

**Statement**

A fixed positive conduction probability through $x$ serial contacts requires order $x\log x$ local testing work under a uniform path budget. A linear budget still yields exponential attenuation.

**Proof**

At a full observable record $h$, let $n_i$ be tests performed on the final retained version of contact $i$ and $B(h)$ be all paid tests. Then $\sum_i n_i\le B(h)$. Holding the realized independent random choices fixed, the adaptive decisions add no likelihood factor in the unobserved true contact states. Fresh replacements begin with the original prior, and after integrating discarded versions the final posterior factors under the premises. With maximum per-test log likelihood ratio $\ell>0$, the posterior defect odds of final contact $i$ are at least $[\epsilon/(1-\epsilon)]e^{-\ell n_i}$ and its defect probability is at least $\epsilon e^{-\ell n_i}$. Series conduction requires every contact to be good. Product factorization and convexity yield $P(\text{conduction}\mid h)\le\exp[-\epsilon\sum_i e^{-\ell n_i}]\le\exp[-\epsilon x e^{-\ell B(h)/x}]$. A path bound $B\le Cx$ gives an exponential upper bound in $x$. To achieve a conditional probability at least a fixed $s\in(0,1)$ requires $B(h)\ge(x/\ell)\log[\epsilon x/(-\log s)]$, whenever that bound is positive. The same inequality for a uniform path budget is necessary for unconditional output-and-conduction probability at least $s$, by integration. Each paid test has positive work, giving the stated asymptotic requirement.

<a id="TCA6.20-T-1152"></a>

## TCA6.20-T-1152 · An integer tail financing schedule that satisfies the forward payment constraint

Reviewed mathematical proof

**Assumptions**

The common BUILD requirements $M_n$ and payment units are fixed. This is a tail feasibility result. Any earlier finite prefix is solved backward using its actual reserve and payment requirements.

**Statement**

If positive integers $M_n$ satisfy $M_{n+1}\le RM_n$, $a,b\ge0$ and $bR<1$, choose $C\ge(a+b)/(1-bR)$. Then $\Gamma_n=\lceil CM_n\rceil$ satisfies $\Gamma_n\ge aM_n+b\Gamma_{n+1}$.

**Proof**

The ceiling gives $\Gamma_n\ge CM_n$ and $\Gamma_{n+1}\le C M_{n+1}+1\le C R M_n+1$. Thus $aM_n+b\Gamma_{n+1}\le(a+bRC)M_n+b$. Since $M_n\ge1$, this is at most $(a+bRC+b)M_n\le CM_n$ by the choice of $C$. The tail schedule therefore meets the recurrence. Given that first tail reserve, a finite earlier prefix can be solved by backward integer ceilings of each actual requirement, including the next required reserve. This calculation concerns the registered recurrence. Independent actual failure events and intermediate cash guards remain part of the complete paid process.
