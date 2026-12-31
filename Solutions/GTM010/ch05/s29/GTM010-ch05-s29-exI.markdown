# GTM010 · §29, Application (I)

- **Statement:** [ch05-s29-homotopy-classification-footnotemark-21.tex](../../../../ConvertedLatex%28EN%29/GTM010/chapters/ch05-s29-homotopy-classification-footnotemark-21.tex)
- **Status:** Solved

$L=L(p;q_1,\dots,q_n)$. For a map $f:L\to L$ let $f_\sharp (g)=g^a$, $a\in\mathbb Z_p$. By (29.5)(B) with $q_j'=q_j$ $\deg f\equiv a^n\pmod p$, and by (29.5)(C) $f$ is a homotopy equivalence if and only if $\deg f=\pm1$. So for $f\in\mathcal E[L,L]$ $a^n\equiv\pm1$, and then $a$ is a unit. $a$ only depends on the homotopy class (29.2). The map $\Phi:f\mapsto a$ is a homomorphism, as $(f_1f_2)_ \sharp (g)=(g^{a_2})^{a_1}$.

*Onto:* let $a^n\equiv\varepsilon$, $\varepsilon=\pm1$. By (29.5)(B) there is a map $f$ with $f_\sharp (g)=g^a$ and $\deg f=\varepsilon$, which is a homotopy equivalence by (C).

*One-to-one:* let $f_1,f_2\in\mathcal E[L,L]$ have the same $a$. $\deg f_1\equiv a^n\equiv\deg f_2\pmod p$ and both are $\pm1$. As $p\gt 2$, $1\not\equiv-1$, so the degrees are equal. By (29.5)(A) $f_1\simeq f_2$. $\blacksquare$
