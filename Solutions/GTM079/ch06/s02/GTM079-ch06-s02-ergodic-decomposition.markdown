# Remarks after Theorem 6.10 (2)

**Label:** Remarks after Theorem 6.10 (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s03-remarks.tex#L6-L12)

Put $K=M(X,T)$ and $E=\operatorname{ext}K$. By Theorem 6.10 this is a compact metrizable convex set with extreme points precisely the ergodic probabilities. The set $E$ is Borel. For a compatible metric $D$ on $K$, the nonextreme points form the union over $r\ge1$ of the compact sets $\{(u+v)/2:u,v\in K,\ D(u,v)\ge1/r\}$. Indeed a point strictly inside any nontrivial segment is also the midpoint of a shorter nontrivial segment.

The metrizable Choquet representation theorem gives a probability $\tau$ on $K$ carried by $E$ whose barycenter is $\mu$. Applying the continuous affine evaluation $m\mapsto\int f\,dm$ yields the displayed formula. This identity also holds for bounded Borel test functions by a monotone class argument, first approximating closed-set indicators by decreasing continuous functions. The same argument shows that $m\mapsto m(B)$ is Borel for each Borel $B$.

Uniqueness requires more than convexity. Define $P_n(x)=n^{-1}\sum_{j<n}\delta_{T^jx}$. These are continuous maps into $M(X)$. Their convergence set is Borel by the Cauchy criterion in a compatible complete metric. The limit $P$ there is measurable and invariant-valued by Theorem 6.9. Extend it elsewhere by a fixed member of $K$. For each ergodic $m$, Birkhoff's theorem simultaneously on a countable dense family of continuous functions and uniform approximation give $P(x)=m$ for $m$-almost every $x$. Thus for every Borel $H\subset K$,

$\mu(P^{-1}H)=\int_E m(P^{-1}H)\,d\tau(m)=\int_E1_H(m)\,d\tau(m)=\tau(H)$.

Hence any representing probability carried by the ergodic measures must equal $P_*\mu$. This proves the uniqueness and the interpretation as a generalized convex combination.
