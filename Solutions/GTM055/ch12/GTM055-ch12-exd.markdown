# Chapter 12 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L32-L39)

**Status:** Solved

For $A=\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$ the largest absolute column sum is $3$ and the largest absolute row sum is also $3$. The estimates of C give $\|A\|_{1\to1}=3$, attained at $(0,1)$, and $\|A\|_{\infty\to\infty}=3$, attained at $(1,1)$.

For the Euclidean norm, $A$ is real symmetric and has characteristic polynomial $t^2-3t+1$. Its eigenvalues are $\lambda_\pm=(3\pm\sqrt5)/2$, both positive. The vectors $(1,\lambda_\pm-1)$ are eigenvectors and are orthogonal since $1+(\lambda_+-1)(\lambda_--1)=0$. Normalizing them gives an orthonormal basis also over $\mathbb C$. For coordinates $c_+,c_-$ in that basis the squared output norm is $\lambda_+^2|c_+|^2+\lambda_-^2|c_-|^2\le\lambda_+^2\|x\|_2^2$, with equality on the first eigenline. Thus $\|A\|_{2\to2}=(3+\sqrt5)/2$.
