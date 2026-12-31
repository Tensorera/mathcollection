# GTM036 · 6J

- **Statement:** [ch02-ex03-problems.tex · 6J](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex03-problems.tex)
- **Status:** Solved

(a) For $y\ne0$ expand the squared norm of $x-(x,y)y/(y,y)$ to get $(x,x)-\vert(x,y)\vert^2/(y,y)\ge0$, with equality exactly when the residual vanishes. For zero $y$ equality and dependence are automatic.

(b) Definiteness and homogeneity follow from positivity and sesquilinearity. The cross term $2\Re(x,y)$ is bounded above by $2\|x\|\|y\|$ by (a), giving the triangle inequality after taking roots. Subtracting the squared expansions with opposite signs gives $4\Re(x,y)$ and replacing $y$ by $iy$ gives $4\Im(x,y)$, proving polarization.

(c) Adding instead cancels cross terms. Conversely write $Q=\|\cdot\|^2$ and $B(x,y)=(Q(x+y)-Q(x-y))/4$. This is symmetric and continuous. Applying the parallelogram law at $x\pm y,z$ and subtracting gives $B(x+z,y)+B(x-z,y)=2B(x,y)$. Setting $z=x$ gives doubling, hence by midpoint substitution additivity, then rational and by continuity real bilinearity. Since $B(ix,iy)=B(x,y)$ we have $B(ix,y)=-B(x,iy)$. Thus $B(x,y)+iB(x,iy)$ is Hermitian and complex linear in the first variable by substitution, with diagonal $Q(x)$ as required.

(d) Polarization expresses the product through continuous sums, scalar multiples and norms.
