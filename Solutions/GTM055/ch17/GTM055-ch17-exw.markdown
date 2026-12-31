# Chapter 17 · W.

**Label:** W.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L268-L274)

**Status:** Solved

There is a sign error in the proposed formula with the stated envelope around $\sigma(b)$. Write $D(x)=ax-xb$ and let $J(q)$ denote the integral printed in the question. The identities $aR_a(z)=zR_a(z)-1$ and $R_b(z)b=zR_b(z)-1$ give

$$D(R_a(z)qR_b(z))=R_a(z)q-qR_b(z).$$

The resolvent $R_a$ is analytic on $\mathbb C\setminus\sigma(a)$, where the specified envelope is null-homologous. Its integral is zero. The normalized integral of $R_b$ is one by the unital calculus. Consequently $D(J(q))=-q$. For example, with scalar $a=1,b=0,q=1$ the printed integral on a small positive circle around zero equals $-1$, whereas the equation requires $x=1$.

The correct solution for this envelope is therefore

$$x=-\frac1{2\pi i}\int_\gamma R_a(z)qR_b(z)\,dz.$$

Equivalently the positive sign works with an envelope around $\sigma(a)$ in the complement of $\sigma(b)$. The preceding calculation proves existence. The difference of any two solutions intertwines $a$ and $b$, hence vanishes by Problem V. The solution map is bounded since its norm is at most $\ell(\gamma)\max_{W_\gamma}\|R_a\|\max_{W_\gamma}\|R_b\|/(2\pi)$. Thus $D=L_{(a)}-R_{(b)}$ is an invertible bounded operator. Taking $\mathcal A=\mathcal L(E)$ proves the operator version.
