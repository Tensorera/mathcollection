# 3.4

**Label:** 3.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch03-s01-ex01-exercises.tex#L26)

## Solution

Factor the fundamental discriminant as $D=d_1\cdots d_s$ with one $p^*=(-1)^{(p-1)/2}p$ per odd prime divisor and, for even $D$, the remaining factor in $\{-4,8,-8\}$. This follows from the squarefree radicand discriminant formula. The corresponding quadratic fields have pairwise coprime conductors $|d_j|$ by Exercises 2.1, 2.2 and the explicit modulo-eight action. The product of their characters cuts out $K$, since the product of the square roots is $\sqrt D$. Thus Exercise 3.3 gives $M=\mathbb Q(\sqrt{d_1},\ldots,\sqrt{d_s})$ when infinity may ramify. Each local character is independently selectable, giving degree $2^s$ over $\mathbb Q$.

For imaginary $K$, take $L=M$. For real $K$ take $L=M^+$. Explicitly retain the square roots of all positive factors and, if there is a negative factor $d_j$, adjoin $\sqrt{d_jd_k}$ for every other negative factor $d_k$. These generators are real and recover $M$ on adjoining $\sqrt{d_j}$, so generate its real subfield.

The everywhere unramified abelian extension $L/K$ lies in the Hilbert class field. Thus $[L:K]\mid h(K)$. This degree is $2^{s-1}$ in the imaginary case and either $2^{s-1}$ or $2^{s-2}$ in the real case, according as $M$ is real or imaginary. For real $s=1$ the stated weaker bound is vacuous, and $[L:K]=1$.
