# V§5 Lemma 5.11, verification of the permutation and commutation calculation

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s05-semantic-embeddings-and-undecidability.tex#L330-L376)

**Label:** V§5 Lemma 5.11, verification of the permutation and commutation calculation

**Status:** Solved

For $a\ne0$, the map $\rho$ is translation by $a$ on the subgroup $a\mathbb Z$ and the identity on its complement. Its inverse translates the subgroup by $-a$ and fixes the complement, so it is a permutation. Membership of $c$ in $a\mathbb Z$ is equivalent to that of $c+a$. Thus $\rho(c+a)=\rho(c)+a$ in both cases, giving $\rho\pi^a=\pi^a\rho$.

If the displayed centralizer inclusion holds, then $\rho\pi^b=\pi^b\rho$. Evaluating at $0$ gives $\rho(b)=b+a$. Since $a\ne0$, this forces $b\in a\mathbb Z$. Conversely $b=ka$ makes $\pi^b$ an integer power of $\pi^a$, so every permutation commuting with the latter commutes with the former.

**Source correction.** The comparison of the two cases of $\rho$ does not distinguish them for $a=0$. In that case $\pi^a$ is the identity. If $b\ne0$, the permutation $c\mapsto-c$ commutes with $\pi^0$ but does not commute with $\pi^b$, as evaluation at zero shows. Hence the inclusion forces $b=0$, exactly $0\mid b$. The case $b=0$ works for all $a$.
