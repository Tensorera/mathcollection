# Theorem 30.10 — Omega completeness and the countability hypothesis

**Label:** Theorem 30.10

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L261)

**Status:** Solved

For a countable expanded language, let $\psi(x)$ be consistent with the theory in the sense that $\Theta\cup\{\exists x\psi(x)\}$ is satisfiable. Suppose it forces every member of $\Delta$. Then $\Theta\models\forall x(\psi(x)\to N(x))$ and $\Theta\models\neg\psi(c_i)$ for every $i$. Deductive closure and omega completeness imply $\Theta\models\forall x(N(x)\to\neg\psi(x))$, contradicting consistency of $\psi$. Thus the omission condition of 27.4 holds, and an omitting model is an omega-model since $\Gamma\subseteq\Theta$.

The unrestricted language claim is false. Introduce unary predicates $P_\alpha$ for $\alpha<\omega_1$. Take the deductive closure of $\forall xN(x)$ together with the requirements that the $P_\alpha$ be nonempty and pairwise disjoint, imposing no restrictions on the constants beyond $N(c_i)$. This has a model on $\omega_1$ using singleton predicates. If every $\varphi(c_i)$ follows, choose a name absent from $\varphi$. Its interpretation can be changed to any element in every model of the generating axioms, so $\forall x\varphi(x)$ follows. The theory is omega-complete. Nevertheless every model has uncountably many elements in $N$, which cannot be exhausted by countably many names. The countability restriction of 27.4 is essential here.
