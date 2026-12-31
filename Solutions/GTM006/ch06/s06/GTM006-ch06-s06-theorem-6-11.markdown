# Theorem 6.11, unnumbered exercise, line 96

[Source and displayed mapping](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch06-s06-division-rings-with-inverse-properties.tex#L16-L96)

**Status:** Solved

Fix $b\ne0$ and assume the right inverse property. The final line image in the display is $[h]$ with $h$ undefined. The preceding point images force $[\infty]\mapsto[b]$, since all images of ordinary directions have first coordinate $b$ and $(\infty)$ remains fixed. We verify that forced reading. Write $f(x)=(b^{-1}+x^{-1})^{-1}$ for $x\ne0,-b$.

The mapping $f$ is a bijection from $R\setminus\{0,-b\}$ onto $R\setminus\{0,b\}$, by inversion, addition of $b^{-1}$ and inversion again. Its inverse on the indicated range uses $-b$ instead of $b$. For each such $x$, the second-coordinate map $y\mapsto(yx^{-1})f(x)$ is bijective. The exceptional fibres $x=0,-b$ go respectively to the entire zero fibre and the ordinary ideal points. The ordinary ideal points go bijectively to the fibre $x=b$, and $(\infty)$ is fixed. This proves point bijectivity. The ordinary line parameters transform by $(m,k)\mapsto(m+kb^{-1},k)$, a bijection, and the vertical lines and the ideal line follow the same permutation of fibre labels just described.

For ordinary lines $[m,k]$ the source handles $x\ne0,-b$. The remaining point types give the following tests.

- For $(0,y)$ the original and image tests both read $y=k$.
- For $(-b,y)$ the original test is $-mb+y=k$. By right multiplication by $b^{-1}$ and RIP this is equivalent to $yb^{-1}=m+kb^{-1}$, exactly incidence of the image ideal point with the image line.
- For $(s)$ the original test is $s=m$. Its image $(b,-sb)$ is on the image line exactly when $(m+kb^{-1})b-sb=k$, equivalent by RIP and cancellation to $m=s$.
- The fixed point $(\infty)$ is on neither an ordinary line nor its image.

For vertical lines and the ideal line, all contain $(\infty)$. Removing it partitions the remaining points into the fibres indexed by $R\cup\{\infty\}$. Each fibre and its supporting line undergo the same permutation $0\mapsto0$, $-b\mapsto\infty$, $\infty\mapsto b$, $x\mapsto f(x)$ otherwise. This proves every remaining incidence equivalence.

The verified collineation fixes $[0]$ pointwise and each line through $(0,0)$ setwise, since $[m,0]$ and $[0]$ are unchanged. It sends $(0)$ to $(b,0)$ for every $b\ne0$. These maps and the identity make the orbit of $(0)$ on $[0,0]\setminus\{(0,0)\}$ the entire set. Projection from a fixed point on the axis other than the centre transfers transitivity to any other nonaxis line through the centre, completing the proof.
