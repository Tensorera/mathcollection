# Chapter 1, Section 5, 5.46 (binary operations)

**Label:** 5.46 (binary operations)

[Source, line 480](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L480)

**Status:** Solved

Let $L$ be the six-element lattice with bottom $0$, top $1$, and $0<p<a,b<q<1$, where $a,b$ are incomparable, $p=a\wedge b$ and $q=a\vee b$. It is complete since it is finite. Given a complete lattice $X$ and $x,y\in X$, there is exactly one complete lattice homomorphism $h:L\to X$ taking $a,b$ to $x,y$. It must take $0,1,p,q$ to $0_X,1_X,x\wedge y,x\vee y$. These assignments preserve order, and the only incomparable pair is $a,b$, whose meet and join are preserved by construction. Thus they preserve all binary meets and joins, and also the bounds, hence all suprema and infima of subsets of finite $L$.

For a natural binary operation $\tau$ on the underlying sets, naturality gives $\tau_X(x,y)=h(\tau_L(a,b))$. Its value on $(a,b)$ is one of the six elements of $L$, giving respectively the two constants, the two projections, meet and join. Each operation is natural because morphisms preserve it, and their values at $(a,b)$ are distinct. There are exactly six.
