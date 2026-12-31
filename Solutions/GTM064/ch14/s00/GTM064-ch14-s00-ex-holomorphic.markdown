# GTM064 · Appendix D · Appendix D (D.5) (holomorphy)

- **Label:** Appendix D (D.5) (holomorphy)
- **Statement:** [Appendix D, line 49](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch14-normalsize-appendix-d-5ex-huge-a-weak-form-of-runge-s-theorem.tex#L49)
- **Status:** Solved

Fix $t\in\mathbb C\setminus K$ and let $d=\operatorname{dist}(t,K)>0$, using compactness. For $0<|h|<d/2$ the functions $f_{t+h}$ are defined on $K$, and

$$\frac{f_{t+h}(z)-f_t(z)}h=-\frac1{(t+h-z)(t-z)}.$$

Subtracting $-(t-z)^{-2}$ gives a remainder $h/((t+h-z)(t-z)^2)$ of uniform norm at most $2|h|/d^3$. Hence the difference quotients converge in $C(K)$ to $z\mapsto-(t-z)^{-2}$. Applying the continuous complex-linear functional $F$ gives

$$\phi'(t)=-F\bigl(z\mapsto(t-z)^{-2}\bigr).$$

This derivative exists at every point of the open complement of $K$, proving the holomorphy asserted after (D.5).
