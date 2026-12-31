# Theorem 4.8 (i)–(ii)

**Label:** Theorem 4.8 (i)–(ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-remarks.tex#L38-L52) · [Definition 4.8](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L208-L212)

Let $A_i$ be the atoms of $\mathcal A$, put $q_i=E(\chi_{A_i}\mid\mathcal F)$, and write $s(t)=-t\log t$ with $s(0)=0$.

**(i)** If each atom is $\mathcal F$-measurable modulo zero, then $q_i=\chi_{A_i}$ almost everywhere, so all entropy terms vanish. Conversely zero entropy forces the nonnegative functions $s(q_i)$ to vanish almost everywhere, hence $q_i\in\{0,1\}$ almost everywhere. For $F_i=\{q_i=1\}\in\mathcal F$, the conditional expectation identity gives $m(A_i\cap F_i^c)=\int_{F_i^c}q_i\,dm=0$ and $m(F_i\setminus A_i)=\int_{F_i}(1-q_i)\,dm=0$. Thus all atoms, and therefore all their unions, lie in $\mathcal F$ modulo zero.

**(ii)** Since $\int q_i\,dm=m(A_i)$, strict concavity gives $\int s(q_i)\,dm\le s(m(A_i))$, with equality exactly when $q_i$ is almost everywhere constant. Equality of the finite entropy sums forces equality for each index. Then $q_i=m(A_i)$ almost everywhere, so $m(A_i\cap F)=m(A_i)m(F)$ for all $F\in\mathcal F$. Finite unions give independence. Conversely independence gives those constant conditional expectations by their defining integral identities, proving equality of entropies.

The symbol $\mathcal A\in\mathcal F$ on line 40 signifies inclusion modulo zero, as supported by the proof and Definition 4.5. Literal membership or literal inclusion need not follow from a zero conditional entropy.
