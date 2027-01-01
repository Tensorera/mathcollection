# GTM064 · Chapter 3 · 3.1 (monotone decomposition)

- **Label:** 3.1 (monotone decomposition)
- **Statement:** [§3.1, line 69](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch03-s01-definition-and-first-properties-of-convolution.tex#L69)
- **Status:** Solved

For real $h\in L^1$ choose real continuous periodic $u_j$ with $\|u_j-h\|_1\le2^{-j}$, using continuous density and taking real parts. Set $u_0=0$ and $v_j=u_j-u_{j-1}$. Then $\sum_{j\ge1}\|v_j\|_1<\infty$, by the triangle inequality applied to the errors for $j\ge2$.

Define $h_1=\sum_jv_j^+$ and $h_2=\sum_jv_j^-$, with $v^+=\max(v,0)$ and $v^-=\max(-v,0)$. Both are increasing limits of nonnegative continuous partial sums, and their integrals are finite by monotone convergence. The differences of the partial sums telescope to $u_j$, converging in $L^1$ to $h$ and almost everywhere to $h_1-h_2$. Uniqueness of the limit in measure gives $h=h_1-h_2$ almost everywhere.

For the convolution application the two sides of (3.1.1) are bilinear, so decomposing real and imaginary parts reduces to nonnegative increasing approximations. For such approximations monotone convergence applies in the defining integral for fixed $x$, since translations and reflection preserve null sets. The $L^1$ convergence of the convolutions gives an almost everywhere convergent subsequence, identifying the monotone limit with the convolution class. Line 69 calls (3.1.1) an inequality although the assertion used here is an equality.
