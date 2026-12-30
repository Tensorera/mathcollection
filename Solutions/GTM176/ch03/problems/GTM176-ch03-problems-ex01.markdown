# GTM176 · Problem 3-1

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

$E(n)=\mathbb R^n\rtimes O(n)$ with $(b,A)(b',A')=(b+Ab',AA')$. *Action:* $(b,A)\cdot((b',A')\cdot x)=b+A(b'+A'x)=(b+Ab')+AA'x$, and $(0,I)\cdot x=x$. *Smooth:* $(b,A,x)\mapsto b+Ax$ is polynomial. *Isometric:* the differential of $x\mapsto b+Ax$ at every point is $A\in O(n)$, which preserves the Euclidean inner product.

*Transitive on $O(\mathbb R^n)$:* an element of $O(\mathbb R^n)$ is a point $p$ with an orthonormal basis $(b_1,\dots,b_n)$ of $T_p\mathbb R^n\cong\mathbb R^n$. Let $B$ be the orthogonal matrix with columns $b_i$. The element $(p,B)$ takes the origin to $p$ and the standard basis at the origin to $(b_i)$. So every orthonormal frame is in the orbit of the standard frame at $0$. $\blacksquare$
