# §6.3. Herbrand's Theorem

**Label:** Section 6.3, orthogonal idempotents (a)–(d)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch06-s03-herbrand-s-theorem.tex#L9)

## Solution

Write $e_\chi=|G|^{-1}\sum_{g\in G}\chi(g)g^{-1}$.

**(d)** In $e_\chi\sigma$ substitute $g=\sigma h$. The summand becomes $\chi(\sigma)\chi(h)h^{-1}$, proving $e_\chi\sigma=\chi(\sigma)e_\chi$.

**(a), (b)** Applying (d) to each term gives

$$e_\chi e_\psi=\frac{e_\chi}{|G|}\sum_{g\in G}\psi(g)\chi(g)^{-1}.$$

The sum is $|G|$ for identical characters and zero otherwise by character orthogonality. This proves idempotence and pairwise orthogonality.

**(c)** The coefficient of $g^{-1}$ in the sum of all $e_\chi$ is $|G|^{-1}\sum_\chi\chi(g)$. It equals one for the identity and zero for every other element because characters of a finite abelian group separate points and multiplication by a character permutes the dual group.

Consequently $m=\sum_\chi e_\chi m$ for every module element. If $\sum e_\chi m_\chi=0$, multiplication by $e_\psi$ isolates $e_\psi m_\psi=0$, proving directness. Relation (d) gives the claimed simultaneous eigenvalues on each summand.
