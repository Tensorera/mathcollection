# Theorem 8.5 (i), (ii), (iv)

**Label:** Theorem 8.5 (i), (ii), (iv)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L61)

**Status:** Solved

**(i)** Every atomic sentence has length one. Negation adds one symbol to its operand and implication adds one symbol to the combined lengths of its two operands. Thus positive length holds by structural induction.

**(ii)** Let $D$ consist of the atoms and all expressions obtained by applying one of the two constructors to sentences. Every member of $D$ is a sentence. Conversely $D$ contains every atom and is closed under the constructors, since members of $D$ are themselves sentences. Minimality of the set of sentences gives the reverse inclusion.

**(iv)** An atom begins with a symbol of $P$, a negation begins with $n$, and an implication begins with $c$. These alternatives are disjoint. A negation has a uniquely determined operand by deletion of its initial symbol. If $c\alpha\beta=c\gamma\delta$ with the four operands sentences, then $\alpha$ and $\gamma$ are prefixes of the same remaining string. If their lengths differed, one would be a proper initial segment of the other, contrary to (iii). Thus $\alpha=\gamma$ and cancellation gives $\beta=\delta$.

In the proof of (iii) on line 61, the lower bounds $1<j$ and $1<k$ exclude a one-letter first operand. With zero-based positions they must allow $j=1$ and $k=1$. The prefix argument works unchanged with these bounds corrected.
