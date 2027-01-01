# §8.6 Orbit-ball formula for topological entropy

**Label:** §8.6 Orbit-ball formula for topological entropy

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s06-definition-of-measure-theoretic-entropy-using-the-metrics-d-n.tex#L4-L8)

Let $\alpha$ be a finite open cover and choose $r>0$ such that every radius-$2r$ ball is contained in a cover member. Each orbit ball of radius $r$ lies inside an element of $\alpha^n=\bigvee_{j=0}^{n-1}T^{-j}\alpha$. Hence $N(\alpha^n)\leq r_n(r,X)$ and $h(T,\alpha)\leq\liminf_n n^{-1}\log r_n(r,X)$. Taking smaller scales and the supremum over covers gives the lower bound $h(T)$ for the small-scale liminf. Conversely a cover of mesh less than $r$ has every nonempty $n$-join member contained in one radius-$r$ orbit ball, so $r_n(r,X)\leq N(\alpha^n)$ for this cover. The limsup is at most $h(T)$. These bounds give both equalities, independently of whether one chooses open balls or closed balls after a harmless change of scale.
