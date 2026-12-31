# V§1 Lemma 1.13, verification of the quantifier equivalences

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s01-first-order-languages-first-order-structures-and-satisfaction.tex#L353-L363)

**Label:** V§1 Lemma 1.13, verification of the quantifier equivalences

**Status:** Solved

Fix a nonempty structure with universe $A$ and an assignment outside $x$. Let $P,Q\subseteq A$ consist of the values of $x$ satisfying $\Phi_1,\Phi_2$, respectively. Universal quantification tests whether a truth set is $A$, and existential quantification tests whether it is nonempty.

The intersection $P\cap Q$ is $A$ exactly when both are $A$. The union $P\cup Q$ is nonempty exactly when at least one is nonempty. These give the first two laws. A formula with no free $x$ has truth set either $A$ or $\varnothing$, so either quantifier leaves its truth value unchanged. If $x$ is not free in $\Phi_2$, considering separately $Q=A$ and $Q=\varnothing$ proves both the universal-disjunction and existential-conjunction laws. Complementing truth sets gives $\neg\forall x\Phi\sim\exists x\neg\Phi$ and $\neg\exists x\Phi\sim\forall x\neg\Phi$.

For implication the truth set is $(A\setminus P)\cup Q$. If $P$ is constant in $x$, both quantifiers give a true implication when $P=\varnothing$ and the corresponding quantifier on $Q$ when $P=A$. This proves the first two implication laws. If $Q$ is constant, both quantified implications are true when $Q=A$. When $Q=\varnothing$ their truth conditions are respectively $P=\varnothing$ and $P\ne A$, which are exactly the negations of $\exists x\Phi_1$ and $\forall x\Phi_1$. This proves the other two.

For a fresh $y$ and capture-free substitution, induction on formulas gives the same truth value for $\Phi(x)$ with $x=a$ and $\Phi(y)$ with $y=a$, keeping the other free variables fixed. Quantifying over all $a$ or some $a$ gives the last two laws.

**Source qualification.** The renaming must also avoid capturing pre-existing free occurrences of $y$ by the new outer quantifier. If the printed proviso is read only as forbidding capture of the substituted occurrences inside the matrix, it is insufficient. For example $\forall x(x=y)$ is false on a two-element universe for every assignment to $y$, whereas $\forall y(y=y)$ is true. Choosing a fresh variable avoids both hazards.
