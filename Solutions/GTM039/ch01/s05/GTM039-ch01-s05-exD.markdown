# GTM039 · 1.5.D

- **Statement:** [ch01-s05-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s05-ex01-exercises.tex)
- **Status:** Solved

Let $e_0,e_1,\dots$ be an orthonormal base of $\mathcal H$ and $Se_n=e_{n+1}$. Then $S^\ast S=1$, and $E=1-SS^\ast$ is the projection on $\mathbb Ce_0$.

*$C^\ast (S)$ is irreducible.* Let $P$ be a projection commuting with $C^\ast (S)$. It commutes with $E$, so $Pe_0=PEe_0=EPe_0\in\mathbb Ce_0$, and $Pe_0=0$ or $Pe_0=e_0$. Then $Pe_n=PS^ne_0=S^nPe_0$, so $P=0$ or $P=1$.

*Structure.* As $E\in C^\ast (S)$ is compact and nonzero, $C^\ast (S)\supseteq\mathcal C(\mathcal H)$ (Corollary 2 of 1.4.2). Modulo $\mathcal C(\mathcal H)$ the images of $S$ and $S^\ast$ commute, because $S^\ast S-SS^\ast =E$. So $C^\ast (S)/\mathcal C(\mathcal H)$ is commutative, hence CCR. So $0\subset\mathcal C(\mathcal H)\subset C^\ast (S)$ is a composition series with CCR quotients, and $C^\ast (S)$ is GCR by Theorem 1.5.5.

*It is the canonical series.* $\mathop{\mathrm{CCR}}(C^\ast (S))$ consists of the elements that are compact in every irreducible representation. The identity representation is irreducible, so $\mathop{\mathrm{CCR}}(C^\ast (S))\subseteq\mathcal C(\mathcal H)$. On the other hand $\mathcal C(\mathcal H)$ is a CCR ideal. So $\mathop{\mathrm{CCR}}(C^\ast (S))=\mathcal C(\mathcal H)$. The quotient $C^\ast (S)/\mathcal C(\mathcal H)$ is commutative, so it is its own largest CCR ideal. Hence the canonical composition series is $\lbrace 0,\mathcal C(\mathcal H),C^\ast (S)\rbrace$. (The quotient is $C(\mathbb T)$, see Exercise 1.6.C.) $\blacksquare$
