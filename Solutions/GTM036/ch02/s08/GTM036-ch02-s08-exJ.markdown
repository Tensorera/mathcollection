# GTM036 · 8J

- **Statement:** [ch02-ex05-problems.tex · 8J](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex05-problems.tex)
- **Status:** Solved

(a,b) Each seminorm is a finite maximum of compact supremum seminorms pulled back by derivative maps, and dominates each of those constituents. This proves both initial topology descriptions. Cubes of integer radius contain every compact eventually. Their seminorms for the allowed integer orders form a countable separating family (include order zero), proving local convexity and metrizability by 6.7. On the smooth space $q_K^{(m)}(D^p f)\le q_K^{(m+\vert p\vert)}(f)$ by commutation of derivatives.

(c) By 8I each derivative of a Cauchy net has a continuous compact-uniform limit $g_p$. Whenever the next order is allowed, integrate on a coordinate segment and pass to limits by uniform convergence there to get
```math
g_p(x+te_j)-g_p(x)=\int_0^t g_{p+e_j}(x+se_j)\,ds.
```
The fundamental theorem and induction identify all required derivatives of $g_0$, giving convergence in every defining seminorm.

(d) Vanishing outside $K$ is closed by point evaluations, hence gives a complete subspace. Derivatives also vanish outside, so testing on $K$ suffices. Apply (b) for the remaining Fréchet properties.

(e) Multiply by smooth cutoffs equal to one on increasing cubes and supported in slightly larger cubes. For example use products of $\theta((r+1)^2-x_j^2)$ with $\theta(t)=h(t)/(h(t)+h(1-t))$, $h(t)=e^{-1/t}$ for positive $t$ and zero otherwise (all derivatives decay at zero from the right). The products with the function eventually agree with every derivative on each fixed compact. The base and maximality argument of 8I(c) applies with the ambient smooth topology as lower bound and the Fréchet stages as restrictions. Finally inverse images of base sets under differentiation are convex circled and meet each stage in a neighborhood by (b) and preservation of support, proving continuity.
