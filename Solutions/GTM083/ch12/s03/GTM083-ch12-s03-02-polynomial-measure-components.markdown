# 12.2

**Label:** 12.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch12-s03-ex01-exercises.tex#L12)

## Solution

For the polynomial $g(T)=\sum_{n=0}^N a_n(1+T)^n$, the corresponding measure on the principal-unit group is $\sum_n a_n\delta_{\kappa_0^n}$. Under $x\mapsto\log_p(x)/\log_p(\kappa_0)$ it pushes forward to $\sum_n a_n\delta_n$ on $\mathbb Z_p$. Restriction to the unit group discards exactly the terms with $p\mid n$, including $n=0$.

Write $n=\omega(n)\langle n\rangle$ for each surviving integer. Its finite component contributes $\omega^\alpha(n)$ under the character $\omega^\alpha$, and its principal-unit component is $\kappa_0^{t_n}$ with $t_n=\log_p n/\log_p\kappa_0\in\mathbb Z_p$. The transform of this principal-unit point mass is $(1+T)^{t_n}$. Adding the contributions proves

$$\widetilde g_{\omega^\alpha}(T)=\sum_{\substack{0\le n\le N\\p\nmid n}}a_n\omega^\alpha(n)(1+T)^{\log_p n/\log_p\kappa_0}.$$

The generalized binomial series is integral because each $t_n$ lies in $\mathbb Z_p$.

## Source note

The subscript $\omega^a$ in the displayed target is read as $\omega^\alpha$, consistent with the component index and the summand.
