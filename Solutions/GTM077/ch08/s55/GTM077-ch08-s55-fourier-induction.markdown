# §55 Theta-Functions and Their Fourier Expansions

**Label:** §55, induction for the Fourier expansion

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch08-s55-theta-functions-and-their-fourier-expansions.tex#L178-L192)

Let $\varphi$ be $1$-periodic in each coordinate and of class $C^{2n}$. Write $e(t)=\exp(2\pi i t)$ and $a(m)=\int_{[0,1]^n}\varphi(u)e(m\cdot u)\,du$.

First establish absolute convergence. For $m\in\mathbb Z^n$, put $J=\{j:m_j\ne0\}$. Integrate twice by parts in each coordinate in $J$. All boundary terms vanish by periodicity of the function and its derivatives. The resulting mixed derivative has order $2|J|\le2n$. Taking the maximum of the sup norms of these finitely many mixed derivatives gives a constant $C$ such that $|a(m)|\le C\prod_{j\in J}(2\pi|m_j|)^{-2}$. Thus $\sum_m|a(m)|\le C(1+2\sum_{r\ge1}(2\pi r)^{-2})^n<\infty$. The Fourier series converges uniformly as well.

For $n=1$, the standard one-dimensional Fourier convergence theorem for continuously differentiable periodic functions gives the stated expansion, and the preceding bound gives absolute convergence. Assume the result in dimension $n-1$. Write $u=(v,t)$ and define $b_k(v)=\int_0^1\varphi(v,t)e(kt)\,dt$. For fixed $v$, the one-dimensional theorem gives $\varphi(v,t)=\sum_k b_k(v)e(-kt)$.

Differentiating under the integral on the compact cube shows that $b_k$ is periodic and at least $C^{2(n-1)}$ in $v$. By induction $b_k(v)=\sum_{\ell\in\mathbb Z^{n-1}}a(\ell,k)e(-\ell\cdot v)$, where Fubini's theorem identifies its coefficients with the stated integrals. Substitution is legitimate by the absolute convergence proved above. It gives $\varphi(u)=\sum_{m\in\mathbb Z^n}a(m)e(-m\cdot u)$, as required.
