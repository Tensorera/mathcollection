# GTM039 · 1.2.E

- **Statement:** [ch01-s02-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s02-ex01-exercises.tex)
- **Status:** Solved

**a.** Since $f$ is strongly continuous at $0$, there are $\zeta_1,\dots,\zeta_n\in\mathcal H$ and $\delta\gt 0$ such that $\Vert T\zeta_i\Vert \le\delta$ for all $i$ implies $|f(T)|\le1$. Put $\xi_i=\zeta_i/\delta$ and $q(T)=(\sum\Vert T\xi_i\Vert ^2)^{1/2}$. If $q(T)\le1$, then $\Vert T\zeta_i\Vert \le\delta$ for all $i$, so $|f(T)|\le1$. For arbitrary $T$ and $s\gt q(T)$ we get $q(T/s)\le1$, so $|f(T)|\le s$. So $|f(T)|\le q(T)$.

**b.** Let $\mathcal K=\mathcal H\oplus\dots\oplus\mathcal H$ ($n$ copies) and $\mathcal K_0=\lbrace (T\xi_1,\dots,T\xi_n):T\in\mathcal L(\mathcal H)\rbrace$, a linear subspace. By a., $F(T\xi_1,\dots,T\xi_n)=f(T)$ is well defined on $\mathcal K_0$ and is a linear functional with $|F(\zeta)|\le\Vert \zeta\Vert$. Extend $F$ to the closure of $\mathcal K_0$ and apply the Riesz lemma: there is $(\eta_1,\dots,\eta_n)\in[\mathcal K_0]$ with $F(\zeta)=\sum(\zeta_i,\eta_i)$. So $f(T)=\sum_i(T\xi_i,\eta_i)$.

**c.** By b. every strongly continuous linear functional is weakly continuous, and the converse is clear, because the weak topology is weaker than the strong one. Both topologies are locally convex. By the Hahn–Banach theorem a closed convex set in a locally convex space is the intersection of the closed half spaces $\lbrace T:\mathop{\mathrm{Re}}f(T)\le c\rbrace$ that contain it, with $f$ continuous. The two topologies have the same continuous linear functionals, so they have the same closed half spaces, and a convex set is strongly closed iff it is weakly closed. $\blacksquare$
