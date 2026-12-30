# GTM039 · 1.5.E

- **Statement:** [ch01-s05-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s05-ex01-exercises.tex)
- **Status:** Solved

$A^\ast e_1=0$ and $A^\ast e_{n+1}=w_ne_n$.

**a.** Let $w_n\gt 0$ for all $n$, and let the projection $P$ commute with $C^\ast (A)$. $\ker A^\ast$ is $\mathbb Ce_1$: if $\sum c_ne_n\in\ker A^\ast$, then $c_{n+1}w_n=0$ for all $n\ge1$. Since $P$ commutes with $A^\ast$, it maps $\ker A^\ast$ to itself, so $Pe_1=\lambda e_1$ with $\lambda\in\lbrace 0,1\rbrace$. Now $A^ne_1=w_1w_2\cdots w_ne_{n+1}$ with a nonzero coefficient, and $PA^ne_1=A^nPe_1=\lambda A^ne_1$. So $Pe_{n+1}=\lambda e_{n+1}$ for all $n$, and $P=\lambda1$ is trivial.

**b.** Let $w_n\ge\delta\gt 0$. Then $\Vert A\sum c_ne_n\Vert ^2=\sum w_n^2|c_n|^2\ge\delta^2\Vert \sum c_ne_n\Vert ^2$, so $A$ is bounded below. By Exercise 1.2.A the polar factors of $A$ are in $C^\ast (A)$. As $A^\ast Ae_n=w_n^2e_n$, $|A|e_n=w_ne_n$, and so $U=A|A|^{-1}$ is $e_n\mapsto e_{n+1}$. So $1-UU^\ast$, the projection on $\mathbb Ce_1$, is a nonzero compact operator in $C^\ast (A)$. $C^\ast (A)$ is irreducible by a., so it is not NGCR by Exercise 1.5.C. $\blacksquare$
