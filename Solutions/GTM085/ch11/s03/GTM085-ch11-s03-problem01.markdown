# 11.3.4, Problem 1

**Label:** 11.3.4, Problem 1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L147-L151)

Yes. Take $Q=\{3^j:j\geq0\}$. For a polynomial $P=\sum a_j e_{3^j}$, uniqueness of base-three digits shows that $3^i+3^j=3^k+3^l$ only for equal unordered pairs. Hence $\|P\|_4^4\leq2(\sum|a_j|^2)^2$. Interpolation gives $\|P\|_2\leq\|P\|_1^{1/3}\|P\|_4^{2/3}$, whence $\|P\|_2\leq\sqrt2\|P\|_1$.

Apply this to the Fejér means of $f$. They have spectrum in $Q$ and are bounded in $L^1$ by $\|f\|_1$. Fatou's lemma on their squared Fourier coefficients yields $\sum_n|\widehat f(n)|^2\leq2\|f\|_1^2$. Riesz–Fischer and Fourier uniqueness therefore give $f\in L^2$. Each class on which $\widehat f$ is nonzero is finite and active, so 11.3.2 supplies its idempotent in the algebra. Summing the corresponding coefficient times each class idempotent converges in $L^2$ by Parseval and hence in $L^1$. This proves the requested existence without requiring a classification of such sets.
