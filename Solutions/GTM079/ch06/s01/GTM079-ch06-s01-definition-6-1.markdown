# Definition 6.1 — The weak* topology on M(X)

**Label:** Definition 6.1 — The weak* topology on M(X)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s01-measures-on-metric-spaces.tex#L72-L74)

For $f\in C(X)$ put $I_f(\mu)=\int_X f\,d\mu$. The smallest topology making all these maps continuous has a subbasis of inverse images of open sets in the scalar field. At a fixed $\mu$, any finite intersection of such inverse images containing $\mu$ contains an intersection of inverse images of open discs centered at $I_{f_i}(\mu)$. Taking the minimum of their finitely many positive radii gives a neighborhood

$V_\mu(f_1,\ldots,f_k;\epsilon)=\{m:|I_{f_i}(m)-I_{f_i}(\mu)|<\epsilon\text{ for }1\le i\le k\}$.

Conversely every displayed neighborhood is a finite intersection of subbasic open sets. This proves the basis assertion. The doubled integral sign in line 72 should be an opening absolute-value sign followed by a single integral.

Compatible metrics give the same open sets, Borel sigma-algebra and continuous functions on $X$, hence the same probability measures and evaluation maps. The topology just constructed is therefore independent of the chosen compatible metric. It is Hausdorff because Theorem 6.2 separates distinct probabilities by some continuous function and the corresponding distinct scalar values have disjoint neighborhoods.
