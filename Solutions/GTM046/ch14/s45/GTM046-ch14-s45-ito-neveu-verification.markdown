# Using these properties, it suffices to go over the foregoing formal argument to verify that it is valid for $g \in C''_{0}$.

**Label:** Using these properties, it suffices to go over the foregoing formal argument to verify that it is valid for $g \in C''_{0}$.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch14-s45-markov-semi-groups.tex#L814-L870)

**Status:** Solved

Let $g,g',g''\in C_0(\mathbb R)$ and use the kernel $h_g$ of line 843. All three functions are bounded and uniformly continuous. Taylor's integral formula gives, for $y\ne0$, $h_g(x,y)=yg'(x)+(1+y^2)\int_0^1(1-r)g''(x+ry)dr$. This representation on $|y|\le1$ proves uniform convergence as $y\to0$ to $g''(x)/2$, boundedness there, and continuity in $x$ uniformly in these $y$. For $|y|\ge1$ use the original formula $h_g(x,y)=(1+y^{-2})(g(x+y)-g(x))-g'(x)/y$, which proves boundedness and uniform continuity in $x$ uniformly over the remaining $y$. On any fixed bounded range of $y$, the Taylor representation and vanishing of $g',g''$ at infinity give $\sup_{|y|\le A}|h_g(x,y)|\to0$ as $|x|\to\infty$. These are properties (i)–(iii).

Let $\Psi_\lambda\Rightarrow\Psi$ be the finite positive measures in the preceding convergence statement. They have uniformly bounded masses and are uniformly tight for all sufficiently large $\lambda$. Put $H_\lambda(x)=\int h_g(x,y)d\Psi_\lambda(y)$ and define $H$ analogously. Bounded continuity in $y$ gives pointwise convergence. The uniform-in-$y$ continuity in $x$ gives equicontinuity of $H_\lambda$ and $H$, hence uniform convergence on any compact $x$-interval by a finite net. For the complement, first choose $A$ making the common $|y|>A$ contribution arbitrarily small by tightness and boundedness of $h_g$. Property (iii) then makes the remaining contribution uniformly small for large $|x|$. Thus $\|H_\lambda-H\|_\infty\to0$ and $H\in C_0$.

The identity $D_\lambda g=\alpha_\lambda g'+H_\lambda$ follows directly by adding and subtracting the compensated linear term in its integrand. Since $\alpha_\lambda\to\alpha$, it follows in the supremum norm that $D_\lambda g\to\alpha g'+H$. To identify the generator, let $g_\lambda=\lambda R_\lambda g$. Strong continuity gives $g_\lambda\to g$ and the resolvent identity gives $Dg_\lambda=D_\lambda g$. Closedness of the generator proves $g\in\operatorname{Dom}D$ and the stated formula.
