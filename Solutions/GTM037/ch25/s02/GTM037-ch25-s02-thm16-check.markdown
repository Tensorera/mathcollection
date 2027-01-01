# Theorem 25.16 — Directed unions and universal-existential axioms

**Label:** Theorem 25.16

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s02-universal-existential-sentences.tex#L16)

**Status:** Solved

(i) implies (ii). For $\forall\bar x\exists\bar y\,\theta$ with quantifier-free $\theta$, each tuple $\bar x$ in a directed union lies in one member. Witnesses there remain witnesses in the union by quantifier-free absoluteness. An increasing countable chain is directed, giving (iii).

For (iii) implies (i), let $T$ be the universal-existential consequences of $\Gamma$, and take $A\models T$. First find $B\supseteq A$ satisfying $\Gamma$ and all universal sentences with parameters true in $A$. Indeed, inconsistency with this universal diagram would give a finite conjunction $\forall\bar y\,\theta(\bar a,\bar y)$ whose negation follows from $\Gamma$. Since the names are fresh, $\Gamma\models\forall\bar x\exists\bar y\,\neg\theta(\bar x,\bar y)$, contrary to $A\models T$. The diagram includes all atomic and negated atomic facts, so compactness gives the required extension after renaming.

Next the elementary diagram of $A$ is consistent with the ordinary diagram of $B$ over the same names for $A$. Any finite diagram fragment on new elements of $B$ has a quantifier-free conjunction $\eta(\bar a,\bar b)$. If $A$ lacked witnesses, the universal sentence $\forall\bar y\,\neg\eta(\bar a,\bar y)$ would transfer to $B$, a contradiction. Thus compactness gives $A'\supseteq B$ with $A\preccurlyeq A'$.

Repeat these two steps since $A'\models T$. We get $A=A_0\subseteq B_0\subseteq A_1\subseteq B_1\subseteq\cdots$ with $A_i\preccurlyeq A_{i+1}$ and $B_i\models\Gamma$. The common union models $\Gamma$ by (iii) applied to the $B_i$, and is an elementary extension of $A$ by the elementary chain theorem. Hence $A\models\Gamma$. The reverse inclusion of model classes follows from the definition of $T$.
