# 7.1.2. Theorem. Extension from a basis

**Label:** 7.1.2. Theorem. Extension from a basis

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s07-ss01-free-abelian-groups.tex#L32)

**Status:** Solved

Let $G=\bigoplus_{i\in I}\mathbf Z x_i$ and let $A$ be abelian with generators $a_i$. Every $g\in G$ has unique finitely supported integer coefficients $n_i$. Define $f(g)=\sum_i n_i a_i$. This is well defined because the sum is finite and $A$ is abelian. If $h$ has coefficients $m_i$, then $g+h$ has coefficients $n_i+m_i$, so $f(g+h)=f(g)+f(h)$. The map sends each $x_i$ to $a_i$, and its image contains all the generators of $A$, proving surjectivity. Any homomorphism with these prescribed values must agree on every finite sum, proving uniqueness.

**Source qualification.** The wording 'any group' on line 32 must be read within the class of abelian groups in the theorem. An arbitrary nonabelian group cannot be generated as the image of an abelian group. For example, assigning two basis elements to $(12)$ and $(23)$ in $\mathbf S_3$ would require their noncommuting images to commute.
