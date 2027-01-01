# 13.2.3(5) (verification following (13.2.9))

**Label:** 13.2.3(5) (verification following (13.2.9))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s02-operators-of-type-p-q.tex#L98-L118)

For the sigma-finite spaces under discussion, joint measurability and the measurable-parameter integral theorem give measurability of $T_Nf(y)=\int_X K_N(x,y)f(x)\,d\mu(x)$. Indeed apply Tonelli to the positive and negative parts of both real and imaginary parts. Each section is absolutely integrable by Hölder, using boundedness of $K_N$ for $q=1$ and its sectional $L^{q'}$ assumption otherwise.

The claimed boundedness uniformly in $y$ does not follow from the printed sectional finiteness condition on an infinite-measure input space. Take $X=Y=\mathbb Z$ with counting measure, and for all $N$ put $K_N(x,y)=1$ when $1\leq x\leq y$ and zero otherwise. This kernel is bounded and every section belongs to every finite $L^p$. Yet $f(x)=1$ belongs to $L^\infty$ and $T_Nf(y)=\max(y,0)$ is unbounded. Even for finite $q>1$, take $f(x)=1/x$ for positive integers and zero elsewhere. Its partial harmonic sums are unbounded although $f\in\ell^q$.

The corrected assertion follows from $\sup_y\|K_N(\cdot,y)\|_{q'}<\infty$, since Hölder then bounds $\|T_Nf\|_\infty$ by that supremum times $\|f\|_q$. This uniform condition is automatic for bounded kernels when $q=1$ or when $\mu(X)<\infty$. In particular the book's preceding restriction of the working domain to $L^1$ suffices for boundedness on that domain.
