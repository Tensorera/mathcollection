# Chapter 11 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L35)

**Status:** Solved

Giving $X$ the discrete topology in D proves completeness of $\mathcal B(X)$. Uniform limits of continuous maps are continuous, so $\mathcal C_b(X)$ is closed there. For a metric on $X$, the estimate $|(af+bg)(x)-(af+bg)(y)|\le|a||f(x)-f(y)|+|b||g(x)-g(y)|$ proves preservation of uniform continuity by linear combinations, and gives Lipschitz constant $|a|L_f+|b|L_g$ for Lipschitz functions.

The uniformly continuous bounded functions are closed. Given a uniform limit $f$ choose a uniformly continuous approximant $g$ within $\varepsilon/3$. A single $\delta$ making $|g(x)-g(y)|<\varepsilon/3$ whenever $d(x,y)<\delta$ then gives $|f(x)-f(y)|<\varepsilon$.

The Lipschitz manifold need not be closed. On $[0,1]$ take $f_n(t)=\sqrt{t+1/n}$. Its derivative is bounded by $\sqrt n/2$, and $|f_n(t)-\sqrt t|\le1/\sqrt n$. The limit is not Lipschitz because its difference quotient at zero is $1/\sqrt t$. Closedness can hold on particular spaces, for instance when distinct points have a fixed positive lower bound on their distances, in which case every bounded function is Lipschitz.
