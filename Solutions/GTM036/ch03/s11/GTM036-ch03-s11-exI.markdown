# GTM036 · 11I

- **Statement:** [ch03-ex03-problems.tex · 11I](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch03-ex03-problems.tex)
- **Status:** Solved

On a normalized Hamel basis use the weighted sum of absolute coefficients with weights $n$ on a countable subsequence and one elsewhere. This dominates the original norm by triangle inequality and is unbounded on its unit ball.

For a weaker norm construct unit vectors $x_j$ recursively. After each step choose finitely many norm-one functionals norming the current span within factor two by Hahn–Banach and compactness of its unit sphere. Choose the next unit vector in the common kernels of all functionals chosen so far, possible by infinite dimension. Each initial partial sum of a finite combination then has norm at most twice that of the combination, by testing those functionals. Thus the truncation projections extend on the closed span $M$ (finite dimensional ranges are complete), and tend pointwise to identity by uniform boundedness of their norms and density. The coordinate functionals therefore separate $M$ and have norms at most four by differencing projections. Extend them to $f_j$ on the space by Hahn–Banach. Use
```math
q(x)=\mathrm{dist}(x,M)+\sum_j2^{-j}\vert f_j(x)\vert.
```
It is a norm by separation, bounded by five times the old norm and $q(x_j)=2^{-j}$.

Start with any infinite dimensional Banach space. The identities from weaker to original and from original to stronger are discontinuous but have closed graphs since both coordinates map continuously to the respective weaker Hausdorff topology. The changed norms are necessarily incomplete by 11.2. These give both failures.
