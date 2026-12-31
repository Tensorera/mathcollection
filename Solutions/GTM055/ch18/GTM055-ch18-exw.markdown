# Chapter 18 · W.

**Label:** W.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L170-L205)

**Status:** Solved

(i) By Theorem 18.4 the real dual is the space of regular signed measures. The annihilator is the intersection of weak-star closed evaluation kernels. Its intersection $K$ with the weak-star compact dual unit ball is compact by Alaoglu and convex by linearity and convexity of the ball. If $L$ is not dense, Hahn–Banach supplies a nonzero bounded functional vanishing on $L$. Normalizing its representing measure gives a member of $K$ of norm one.

(ii) Take $g$ real-valued, as required by the real signed-measure setting and the requested nonnegative affine transformation. Write $\nu=g\mu$. Then $\nu'=(Ag+B)\mu=A\nu+B\mu$ annihilates $L$. These measures are regular since their variations are dominated by a constant multiple of the regular finite measure $|\mu|$. Put $m=\int g\,d|\mu|$ and choose $A>0$ with $A\|g-m\|_\infty<1$, allowing arbitrary positive $A$ when the norm is zero. Set $B=1-Am$. Then $g'=1+A(g-m)\ge0$ everywhere and $\int g'\,d|\mu|=1$ because $\|\mu\|=1$. For any such normalized nonnegative $g'$, $|g'\mu|=g'|\mu|$, so $\|\nu'\|=1$ and $\nu'\in K$.

(iii) If $M\le1$, then $1-g'\ge0$ almost everywhere and its integral against $|\mu|$ is zero. Hence $g'=1$ almost everywhere and $g$ is constant there. If $M>1$, let $t=1/M$. Then $g''=(1-tg')/(1-t)$ is nonnegative almost everywhere and its integral against $|\mu|$ is one. Consequently $\nu''=g''\mu=(\mu-t\nu')/(1-t)$ annihilates $L$, is regular and has norm one. Thus $\nu''\in K$ and $t\nu'+(1-t)\nu''=\mu$.

(iv) Since $L$ is not dense there is a unit measure $\eta$ in its annihilator. An element $\mu$ of $K$ of norm below one is the midpoint of the distinct members $\mu\pm\delta\eta$ for sufficiently small $\delta>0$, so an extreme point has norm one. For continuous real $g$ with $g\mu\in L^a$, apply (ii) and (iii). In the second case extremality forces $\nu'=\mu$, so $(g'-1)\mu=0$, whence $g'=1$ almost everywhere by taking total variations. In either case $g$ is constant $|\mu|$-almost everywhere. Continuity makes it constant on the support, because a support point with a different value would have a positive-measure neighborhood where it differs from that constant.

(v) For $g\in A$ and $h\in A$, $\int h\,d(g\mu)=\int hg\,d\mu=0$ by closure under products. Thus every $g\in A$ is constant on the support of an extreme measure whenever $A$ is not dense. If $A$ is dense, $K=\{0\}$ and the support assertion is vacuous. Suppose a strongly separating real algebra were not dense. Krein–Mil'man gives an extreme point of the nonempty compact convex $K$. Its variation has mass one, so regularity gives nonempty support. Separation forces this support to be a single point $x$. A regular measure supported there has the form $c\delta_x$ with $|c|=1$. Nonvanishing provides $g\in A$ with $g(x)\ne0$, contradicting annihilation. Therefore $A$ is dense, proving the real Stone–Weierstrass theorem.
