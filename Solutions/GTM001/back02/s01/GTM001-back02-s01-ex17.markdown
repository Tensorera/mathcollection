# GTM001 · Problem List · (17)

**Status** Solved

**Source** [Problem List (17)](../../../../ConvertedLatex%28EN%29/GTM001/chapters/back02-problem-list.tex#L129)

The two rules in Chapter 12 are modus ponens and generalization. For nonempty forcings, with $\mathcal P\Vdash$ meaning that **every condition** forces the sentence, $\vdash^2$ preserves both rules. $\vdash^1$ preserves generalization but fails modus ponens in general. The same answers hold for truth in every generic extension, though the two conventions differ on logical axioms.

There is an ambiguity beyond the mismatched closing bracket. Definitions 19.1–2 have a condition $p$ on the left, and 19.7 uses a condition in a particular generic filter. None specifies the operation of passing to a poset on the left in line 129. Fix the Chapter 18 ground $M$ and take posets in $M$. Use sentences in the common language, or interpret open formulas by universal closure.

**All conditions.** Write $B_\sigma(\mathcal P)=\{p\in P:p\Vdash\sigma\}$. The exact propositional rules for computing these sets, with implication as in Chapter 19 Exercise 1, are
$$
B_{\sigma\land\tau}=B_\sigma\cap B_\tau,\qquad
B_{\sigma\lor\tau}=B_\sigma\cup B_\tau,\qquad
B_{\neg\sigma}=\{p:[p]\cap B_\sigma=\varnothing\},\qquad
B_{\sigma\to\tau}=B_{\neg\sigma}\cup B_\tau.
$$
Unlimited existential and universal quantification use union and intersection over term instances by 19.2. Test equality to $P$ for some poset or for every poset, respectively. In particular reflexivity gives $B_\sigma\cap B_{\neg\sigma}=\varnothing$, so modus ponens holds at a common condition and therefore universally. Conjunction introduction likewise holds universally. Both relations admit conjunction elimination and disjunction introduction. Generalizing a sentence adds a vacuous variable, so every instance is the original sentence. For open formulas one may quantify over all term assignments at each condition, giving the same generalization argument by 19.2.

For failure with separate witnesses take $\sigma$ to be $\mathbf 0\in\mathbf G$ and $\bot$ to be $\mathbf 0\in\mathbf 0$. On the singleton poset $\{0\}$ the only condition forces $\sigma$, and on $\{1\}$ the only condition forces $\neg\sigma$, hence $\sigma\to\bot$. Indeed the unique generic in each case is the entire singleton, so apply 19.7 to these limited sentences. No condition forces $\bot$ by 19.1(6). This also refutes conjunction introduction for $\vdash^1$ using $\sigma,\neg\sigma$.

Even $\vdash^2$ need not include excluded middle on this reading. Use the poset with greatest element $2$ and incomparable stronger elements $0,1$. The filters $\{2,0\}$ and $\{2,1\}$ are generic since every dense set contains both minimal elements. By 19.7 the common condition $2$ can force neither $\sigma$ nor its negation, hence cannot force their disjunction. The same example defeats the first logical axiom of Chapter 12 with both variables replaced by $\sigma$, by expanding the arrows.

**Every generic extension.** Now the universal relation preserves all finitary classical consequences by soundness in each extension. The existential relation preserves all single-premise consequences by retaining the poset, but the singleton examples still defeat modus ponens and conjunction introduction. Even for ordinary set-theoretic sentences one can use $V=L$ over $M_0$ in this semantic argument. Trivial forcing preserves it. Finite binary strings ordered by extension add a real different from each ground real, since strings disagreeing with any fixed ground real and strings of arbitrarily prescribed minimum length form dense sets. The ordinals are unchanged, so the constructible hierarchy is unchanged by absoluteness of its recursion. Thus the latter forcing validates $\neg(V=L)$ and hence $(V=L)\to\bot$.

**Other conventions.** Testing only a greatest condition on posets having one gives the all-conditions result by monotonicity (19.3). Testing for *some* condition would instead test $B_\sigma\ne\varnothing$, a different operation already on the three-element example for $\sigma$. Finally, if the empty order is admitted under either universal-within-poset convention, it witnesses every $\vdash^1$ sentence vacuously and imposes no constraint on $\vdash^2$. Thus a convention is essential.
