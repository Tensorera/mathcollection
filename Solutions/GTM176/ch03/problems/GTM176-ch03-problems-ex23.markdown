# GTM176 · Problem 3-23

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

Orthonormal bases of a scalar product space of signature $(r,s)$ are ordered so that the first $r$ vectors are positive and the last $s$ negative. Frame-homogeneous means that the isometry group is transitive on these.

**$\mathbb R^{r,s}$.** Given a point $p$ and an orthonormal basis $(b_i)$ of $T_p\mathbb R^{r,s}\cong\mathbb R^{r,s}$, the linear map $B$ taking the standard basis $(e_i)$ to $(b_i)$ preserves $\overline q$, because it takes an orthonormal basis to an orthonormal one with the same signs. $x\mapsto p+Bx$ is an isometry taking the standard frame at $0$ to $(b_i)$ at $p$.

**$\mathbb S^{r,s}(R)$.** The group $O(r+1,s)$ of linear maps preserving $\overline q^{(r+1,s)}$ preserves $\mathbb S^{r,s}(R)$ and its induced metric. Let $p\in\mathbb S^{r,s}(R)$ and let $(b_1,\dots,b_{r+s})$ be an orthonormal basis of $T_p\mathbb S^{r,s}(R)$. By the previous problem the normal space is spanned by $p$ itself (as a vector), and $\overline q(p/R,p/R)=1$. So $(p/R,b_1,\dots,b_{r+s})$ is an orthonormal basis of $\mathbb R^{r+1,s}$, with $1+r$ positive vectors followed by $s$ negative ones. For another point $p'$ and basis $(b_i')$ the linear map taking $(p/R,b_i)$ to $(p'/R,b_i')$ is in $O(r+1,s)$. It takes $p$ to $p'$ and, being linear, its differential takes $b_i$ to $b_i'$.

**$\mathbb H^{r,s}(R)$.** The same with $O(r,s+1)$: now $\overline q(p/R,p/R)=-1$ and $(b_1,\dots,b_r,p/R,b_{r+1},\dots,b_{r+s})$ is an orthonormal basis of $\mathbb R^{r,s+1}$. $\blacksquare$
