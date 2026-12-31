# I§4 Theorem 4.2, verification of completeness

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s04-complete-lattices-equivalence-relations-and-algebraic-lattices.tex#L12-L16)

**Label:** I§4 Theorem 4.2, verification of completeness

**Status:** Solved

Suppose every subset of $P$ has an infimum. For $A\subseteq P$ let $U$ be its set of upper bounds and put $s=\bigwedge U$. Each $a\in A$ is a lower bound of $U$, so $a\le s$. Thus $s\in U$. By its definition $s\le u$ for every $u\in U$, proving $s=\bigvee A$.

Conversely suppose every subset has a supremum. Let $D$ be the set of lower bounds of $A$. Each $a\in A$ bounds $D$ above, hence $t=\bigvee D\le a$. Therefore $t\in D$, and every member of $D$ lies below $t$. This gives $t=\bigwedge A$.

The arguments include $A=\varnothing$. In the first direction $\bigwedge\varnothing$ is a greatest element and $\bigwedge P$ is a least element. In the second direction $\bigvee\varnothing$ and $\bigvee P$ supply the least and greatest elements respectively.
