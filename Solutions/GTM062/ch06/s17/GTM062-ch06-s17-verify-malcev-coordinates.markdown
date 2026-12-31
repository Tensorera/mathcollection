# Existence and uniqueness of Mal'cev coordinates.

**Label:** Existence and uniqueness of Mal'cev coordinates.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L54)

**Status:** Solved

Let $G=G_1>G_2>\cdots>G_{s+1}=1$ be the given series with infinite cyclic factors, and choose $a_i$ whose image generates $G_i/G_{i+1}$. Set $x_1=x$. Since $G_1/G_2$ is infinite cyclic, there is a unique integer $t_1$ for which $x_1G_2=a_1^{t_1}G_2$. Thus $x_2=a_1^{-t_1}x_1\in G_2$.

Proceed recursively. Given $x_i\in G_i$, there is a unique integer $t_i$ satisfying $x_iG_{i+1}=a_i^{t_i}G_{i+1}$. Then $x_{i+1}=a_i^{-t_i}x_i\in G_{i+1}$. At the last step $x_{s+1}=1$. Reversing the equalities $x_i=a_i^{t_i}x_{i+1}$ gives $x=a_1^{t_1}\cdots a_s^{t_s}$.

At every stage the quotient determines the integer uniquely, so two expressions for $x$ have the same first exponent, then the same second exponent after cancelling the common first power, and so on. Conversely every integer tuple defines such a product. Hence the coordinate map $G\to\mathbf Z^s$ is bijective, in particular injective as required by the definition of a coordinate system.
