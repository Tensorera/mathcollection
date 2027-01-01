# Lemma 9.9

**Label:** Lemma 9.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s03-the-variational-principle.tex#L10-L36)

Set $Z=\sum_i e^{a_i}$ and $q_i=e^{a_i}/Z$. With zero-probability terms interpreted by continuity, the difference between the right and left sides of the claimed inequality is

$$\sum_{p_i>0}p_i\log(p_i/q_i).$$

By $-\log t\geq1-t$ this is at least $\sum_{p_i>0}(p_i-q_i)=\sum_{p_i=0}q_i\geq0$. Since every $q_i>0$, equality first requires every $p_i>0$. Equality in the logarithm inequality then requires $q_i/p_i=1$ for every $i$. Conversely $p_i=e^{a_i}/Z$ makes the difference zero. This also establishes the equality criterion when the original probability vector was allowed zero entries.
