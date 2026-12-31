# Monomial representation over a subgroup.

**Label:** Monomial representation over a subgroup.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s13-ss02-representations-by-permutations-of-cosets.tex#L74)

**Status:** Solved

Choose right coset representatives $x_i$ and write uniquely $x_i g=h_i(g)x_{i\pi(g)}$ with $h_i(g)\in H$. Expanding $x_i gg'$ in two steps gives

$$h_i(gg')=h_i(g)h_{i\pi(g)}(g'),\qquad \pi(gg')=\pi(g)\pi(g').$$

Let $M(g)$ have its sole nonzero entry in row $i$ at column $i\pi(g)$, equal to the basis element $h_i(g)$ of $\mathbf Z[H]$. In the product $M(g)M(g')$, the only contribution in that row is therefore the product in the displayed order at column $i\pi(gg')$. Thus $M(g)M(g')=M(gg')$, including when $H$ is nonabelian. Since $M(1)=I$, each $M(g)$ is invertible.

If $M(g)=I$, every $i$ is fixed and every $h_i(g)$ equals the identity of $H$ by linear independence of the group-ring basis. Hence $x_i g=x_i$ and $g=1$. This proves injectivity.
