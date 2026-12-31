# Corollary 14.13. — Recursively enumerable relations and R

**Label:** Corollary 14.13.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L391)

**Status:** Solved

A weakly defined relation is recursively enumerable by 14.6 and recursive axiomatizability of $R$. For the converse let $A\subseteq\omega^m$ be recursively enumerable. There exists a recursive relation $B(\bar x,t)$ such that $A(\bar x)$ iff $\exists t\,B(\bar x,t)$, using a computation witness. The characteristic function of $B$ is recursive and hence syntactically definable in $R$ by 14.11. Proposition 14.2 gives a syntactic relation definition $\theta(\bar x,t)$.

If $\bar a\in A$, a standard witness gives the theorem $\exists t\theta(\bar{\mathbf a},t)$. If $\bar a\notin A$, every standard instance $\neg\theta(\bar{\mathbf a},\mathbf n)$ is a theorem. By $\omega$-consistency of $R$, the existential sentence cannot be a theorem. This proves the weak definition for arbitrary finite arity, extending the unary argument of 14.8.
