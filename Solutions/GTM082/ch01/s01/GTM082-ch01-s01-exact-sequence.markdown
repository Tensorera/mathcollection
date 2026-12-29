# GTM082 · §1, long exact sequence

- **Statement:** [ch01-s01-the-de-rham-complex-on-r-n.tex](../../../../ConvertedLatex%28EN%29/GTM082/chapters/ch01-s01-the-de-rham-complex-on-r-n.tex)
- **Status:** Solved

Let $0\to A\xrightarrow{f}B\xrightarrow{g}C\to0$ be a short exact sequence of differential complexes with chain maps $f$, $g$, and write $d$ for each differential. The maps $f^\ast$, $g^\ast$ on cohomology are well defined because $f$, $g$ commute with $d$.

**Definition of $d^\ast :H^q(C)\to H^{q+1}(A)$.** Let $c\in C^q$ with $dc=0$. Choose $b\in B^q$ with $g(b)=c$. Then $g(db)=dc=0$, so $db=f(a)$ for a unique $a\in A^{q+1}$. Moreover $f(da)=d\thinspace db=0$ and $f$ is injective, so $da=0$. Put $d^\ast [c]=[a]$.

*Well defined.* Let $c'=c+dc_1$, and let $b'$, $a'$ be choices for $c'$. Pick $b_1$ with $g(b_1)=c_1$. Then $g(b'-b-db_1)=0$, so $b'-b-db_1=f(a_1)$, and $f(a'-a)=db'-db=f(da_1)$. So $a'-a=da_1$. The map is linear, since choices for $c$ and $c'$ can be added.

**Exactness of** $H^q(A)\xrightarrow{f^\ast }H^q(B)\xrightarrow{g^\ast }H^q(C)\xrightarrow{d^\ast }H^{q+1}(A)\xrightarrow{f^\ast }H^{q+1}(B)$.

1. *At $H^q(B)$.* $g^\ast f^\ast =0$ because $gf=0$. If $db=0$ and $g(b)=dc_1$, pick $b_1$ with $g(b_1)=c_1$. Then $g(b-db_1)=0$, so $b-db_1=f(a)$, and $f(da)=0$ gives $da=0$. So $[b]=f^\ast [a]$.
2. *At $H^q(C)$.* If $c=g(b)$ with $db=0$, then $a=0$ in the construction, so $d^\ast g^\ast =0$. Conversely let $d^\ast [c]=0$, that is, $g(b)=c$, $db=f(a)$ and $a=da_1$. Then $b-f(a_1)$ is closed and $g(b-f(a_1))=c$, so $[c]\in\mathop{\mathrm{im}}g^\ast$.
3. *At $H^{q+1}(A)$.* $f^\ast d^\ast [c]=[db]=0$. Conversely let $da=0$ and $f(a)=db$. Then $c=g(b)$ satisfies $dc=g(f(a))=0$, and $d^\ast [c]=[a]$ by construction. $\square$
