# Lemma 25.20. — Extending the source of a positive map

**Label:** Lemma 25.20.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s03-positive-sentences.tex#L16)

**Status:** Solved

Combine the elementary diagram of $A$ with all $\neg\theta(\bar b)$ for positive $\theta$ false of the indicated tuples in $B$, using disjoint names. For a finite list collect all $B$-names into one tuple and write its requirements as $\bigwedge_i\neg\theta_i(\bar b)$. If no tuple in $A$ realized them, then $A\models\forall\bar x\bigvee_i\theta_i(\bar x)$. This positive sentence would hold in $B$, contradicted by $\bar b$. Thus finite requirements are realized already in $A$.

Compactness and renaming yield $A'\succcurlyeq A$. Let $g(b)$ be the interpretation of the corresponding new name. Distinct $b,c$ have the requirement $\neg(g(b)=g(c))$ since equality is atomic, so $g$ is injective. Every positive assertion false in the named $B$ remains false in the named $A'$, giving the required direction of positive transfer by contraposition.
