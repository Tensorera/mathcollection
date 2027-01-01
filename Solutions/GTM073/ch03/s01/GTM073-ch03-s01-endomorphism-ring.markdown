# Example. End A.

**Label:** Example. End A.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch03-s01-rings-and-homomorphisms.tex#L78)

For $f,g\in\operatorname{End}A$ and $x,y\in A$, commutativity of addition in $A$ gives

$$\begin{aligned}(f+g)(x+y)&=f(x)+f(y)+g(x)+g(y)\\&=f(x)+g(x)+f(y)+g(y)\\&=(f+g)(x)+(f+g)(y).\end{aligned}$$

Thus $f+g$ is an endomorphism, as requested. Pointwise addition is associative and commutative, its zero is the constant zero function, and its inverse operation sends $f$ to $x\mapsto-f(x)$, also an endomorphism.

Composition of endomorphisms is associative, closed and has identity $1_A$. Evaluating at $x$ gives $((f+g)h)(x)=f(h(x))+g(h(x))$ and $(h(f+g))(x)=h(f(x))+h(g(x))$, the latter by additivity of $h$. These are the two distributive laws. Hence $\operatorname{End}A$ is a ring with identity under the stated operations.
