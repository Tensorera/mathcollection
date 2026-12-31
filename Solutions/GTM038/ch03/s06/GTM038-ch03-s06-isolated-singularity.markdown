# Isolated singularity at the origin

**Label:** Isolated singularity at the origin

[Source](../../../../ConvertedLatex%28EN%29/GTM038/chapters/ch03-s06-examples.tex#L557)

**Status:** Solved

For $n\ge2$, let $f=\sum_i z_i^{s_i}$ with $s_i\ge2$. Its gradient vanishes precisely at zero. The implicit function theorem settles smoothness at every other zero.

To see that zero is actually singular for the reduced set, first observe that $f$ has no repeated irreducible factor in $\mathcal O_0$. Such a factor would divide each partial derivative, hence both $z_1^{s_1-1}$ and $z_2^{s_2-1}$, which are relatively prime in the factorial convergent power series ring. Thus $(f)$ is radical. By the local analytic Nullstellensatz it is the vanishing ideal of the hypersurface germ. If that germ were smooth, a local coordinate $w_1$ would generate the same ideal, giving $f=u w_1$ for a unit $u$. Then $df(0)=u(0)dw_1(0)\ne0$, a contradiction.

The assertion needs the qualification $n\ge2$. For $n=1$ the reduced set is the single smooth zero-dimensional point $\{0\}$, although its displayed defining function has zero derivative.
