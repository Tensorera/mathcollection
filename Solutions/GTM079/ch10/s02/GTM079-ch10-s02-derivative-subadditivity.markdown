# §10.2 Subadditivity of logarithmic derivative norms

**Label:** §10.2 Subadditivity of logarithmic derivative norms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L8-L24)

Repeated application of the chain rule gives $D(T^n)_x=DT_{T^{n-1}x}\cdots DT_x$. Operator norms satisfy $\|BA\|\leq\|B\|\|A\|$, giving the product bound in the source. Equality can fail, since for $A=\operatorname{diag}(2,1)$ and $B=\operatorname{diag}(1,2)$ the Euclidean operator norms are both two but $\|BA\|=2$.

With $f_n(x)=\log\|D(T^n)_x\|$ and $\log0=-\infty$, the factorization $D(T^{n+k})_x=D(T^k)_{T^nx}D(T^n)_x$ gives $f_{n+k}\leq f_n+f_k\circ T^n$. Compactness and continuity of $DT$ bound $f_n^+$ by $n\log^+\sup_x\|DT_x\|$. A critical point can give $f_1=-\infty$, and even finite logarithms need not have integrable negative parts. If the norms multiplied exactly and the one-step norm were bounded away from zero, the logarithms would form ordinary sums of a bounded function and Birkhoff's theorem would apply directly. The subadditive theorem removes these two restrictions.
