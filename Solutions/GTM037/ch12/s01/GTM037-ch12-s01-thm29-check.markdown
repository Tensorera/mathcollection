# Theorem 12.29. — Logical representation

**Label:** Theorem 12.29.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L523)

**Status:** Solved

For each $a\in A$ choose a positive integer $m_a$ with $\Delta a\subseteq\{0,\ldots,m_a-1\}$. Such an integer exists by local finite dimensionality, and the least one can be used. Construct a language with no operation symbols and a separate relation symbol $R_a$ of arity $m_a$ for every $a$.

Assign $f(R_a)=a$. Proposition 12.28 gives a homomorphism $g:\mathfrak M_\varnothing^{\mathcal L}\to\mathfrak A$ with $g([R_a v_0\cdots v_{m_a-1}])=a$. Thus $g$ is onto. Let $I=g^{-1}(0)$. Proposition 12.18 identifies $\mathfrak A$ with $\mathfrak M_\varnothing^{\mathcal L}/I$. By 12.25 this quotient is isomorphic to $\mathfrak M_\Gamma^{\mathcal L}$ for $\Gamma=\{\theta\in\operatorname{Sent}_{\mathcal L}:-[\theta]\in I\}$. Composing the isomorphisms proves the theorem.
