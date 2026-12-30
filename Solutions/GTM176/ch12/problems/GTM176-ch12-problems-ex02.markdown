# GTM176 · Problem 12-2

- **Statement:** [ch12-s07-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s07-ex01-problems.tex)
- **Status:** Solved

**Fixed points.** Let $n$ be even and $A\in SO(n+1)$. $\det(A-I)=\det(A-AA^T)=\det A\det(I-A^T)=\det(I-A)=(-1)^{n+1}\det(A-I)=-\det(A-I)$. So $\det(A-I)=0$, and $A$ has an eigenvector with eigenvalue $1$, which can be normalized to lie on the sphere.

**Space forms.** By Corollary 12.5 an $n$-dimensional spherical space form is isometric to $\mathbb S^n(R)/\Gamma$ with a discrete subgroup $\Gamma\subseteq O(n+1)$ acting freely. By the first part $\Gamma\cap SO(n+1)=\lbrace I\rbrace$. So $\det:\Gamma\to\lbrace \pm1\rbrace$ is injective, and $\Gamma$ has at most two elements. If $\Gamma=\lbrace I\rbrace$, we get the round sphere. Otherwise $\Gamma=\lbrace I,A\rbrace$, $A^2=I$, so $A$ is diagonalizable with eigenvalues $\pm1$; $1$ is not an eigenvalue since $A$ has no fixed point on the sphere. So $A=-I$, and $\mathbb S^n(R)/\lbrace \pm I\rbrace$ is $\mathbb{RP}^n$ with the metric of Example 2.34 multiplied by $R^2$. $\blacksquare$
