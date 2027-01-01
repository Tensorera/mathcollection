# Theorem 4.22

**Label:** Theorem 4.22

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L191-L199)

The rates $h(T,\mathcal A_n)$ are nondecreasing by refinement and bounded above by $h(T)$, allowing infinity. Let $L$ be their limit. The collection $\mathcal B_0=\bigcup_{n\ge1}\mathcal A_n$ is an algebra because any finite list of its members belongs to a common $\mathcal A_n$. Its generated sigma-algebra agrees with $\mathcal B$ modulo zero by hypothesis.

Theorem 4.21 therefore computes $h(T)$ as the supremum of the rates of finite algebras $\mathcal C\subseteq\mathcal B_0$. Each such $\mathcal C$ has only finitely many members, so a largest among their required indices gives $\mathcal C\subseteq\mathcal A_N$ for some $N$. Consequently $h(T,\mathcal C)\le h(T,\mathcal A_N)\le L$. Taking the supremum gives $h(T)\le L$. The reverse inequality was already established, proving equality including the infinite case.
