# Global Class Field Theory (second form)

**Label:** Appendix, Global Class Field Theory (second form), norms of principal idèles

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/back01-s06-global-class-field-theory-second-form.tex#L17) · [Norm compatibility](../../../../ConvertedLatex%28EN%29/GTM083/chapters/back01-s06-global-class-field-theory-second-form.tex#L43)

## Solution

For $a\in k^\times$, its principal fractional ideal has finite support, so $a$ is a local unit at all but finitely many finite places. The diagonal family $(a)_v$ is consequently an idèle. The diagonal map is injective because each completion map is injective. Its image is discrete: require the finite components to be units and require $|x_v-1|_v<1$ at every infinite embedding. A principal idèle meeting these conditions has $a-1$ integral and, if nonzero, its absolute norm is a positive integer strictly less than one. Thus $a=1$. Translating this neighborhood isolates each principal idèle.

Now let $K/k$ be finite and $x\in K^\times$. The global norm is the determinant over $k$ of multiplication by $x$ on $K$. For each place $v$ of $k$, extension of scalars to $k_v$ preserves that determinant. The canonical decomposition

$$K\otimes_k k_v\simeq\prod_{w\mid v}K_w$$

makes the multiplication operator block diagonal, with blocks multiplication by $x$ on $K_w$. Their determinants multiply, giving

$$N_{K/k}(x)=\prod_{w\mid v}N_{K_w/k_v}(x)\quad\text{in }k_v^\times.$$

This includes the archimedean completions. The right side is exactly the $v$-component of the idèlic norm of the principal idèle of $x$. Hence norms of principal idèles are principal, and the norm descends to the quotient $C_K\to C_k$.
