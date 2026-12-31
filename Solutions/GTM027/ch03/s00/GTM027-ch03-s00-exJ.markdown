# GTM027 · Chapter 3 · J

- **Statement:** [ch03-ex01-problems.tex, J](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch03-ex01-problems.tex)
- **Status:** Solved

Translate a chosen interior point to zero and call the open convex set $U$. Put $p(x)=\inf\{t>0:x\in tU\}$. A ball of radius $r>0$ inside $U$ at zero gives $0\le p(x)\le\|x\|/r$. Scaling gives positive homogeneity. Convexity gives $sU+tU\subseteq(s+t)U$ for positive scales, hence subadditivity by taking infima. Applying this in both directions gives Lipschitz constant $1/r$. Now $U=\{p<1\}$ by convex contraction toward zero and openness allowing slight expansion of each point. The map

```math
x\mapsto x/(1-p(x))
```

is a homeomorphism onto the whole space with inverse $y\mapsto y/(1+p(y))$ by homogeneity. Closed convex sets need not be homeomorphic, for instance a singleton and a nontrivial segment in positive dimension.
