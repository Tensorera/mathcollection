# GTM176 · Exercise 6.27

- **Statement:** [ch06-s07-closed-geodesics.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s07-closed-geodesics.tex)
- **Status:** Solved

Let $\sigma$ be a loop based at $x$. If $[\sigma]=1$ in $\pi_1(M,x)$, a path homotopy from $\sigma$ to the constant loop is a homotopy through loops, so $\sigma$ represents the trivial free homotopy class.

Conversely let $H:[0,1]\times[0,1]\to M$ satisfy $H(s,0)=\sigma(s)$, $H(s,1)=q$ (constant) and $H(0,t)=H(1,t)$. Let $\alpha(t)=H(0,t)$, a path from $x$ to $q$. The boundary of the square, traversed as bottom, right side, top reversed, left side reversed, is contractible in the square, so its image is null-homotopic: $\sigma\cdot\alpha\cdot c_q\cdot\alpha^{-1}\sim c_x$. So $[\sigma]=[\alpha\cdot\alpha^{-1}]=1$. $\blacksquare$
