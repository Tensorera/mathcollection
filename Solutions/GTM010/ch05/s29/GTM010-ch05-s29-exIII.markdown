# GTM010 · §29, Application (III)

- **Statement:** [ch05-s29-homotopy-classification-footnotemark-21.tex](../../../../ConvertedLatex%28EN%29/GTM010/chapters/ch05-s29-homotopy-classification-footnotemark-21.tex)
- **Status:** Solved

$L_{p,q}=L(p;q,1)$ and $L_{p,q'}=L(p;q',1)$. Let $rq\equiv1\pmod p$. By (29.5)(B) and (C) there is a homotopy equivalence $L_{p,q}\to L_{p,q'}$ if and only if there is an integer $a$ with $a^2rq'\equiv\pm1$, i.e. $a^2q'\equiv\pm q\pmod p$. Such an $a$ is prime to $p$.

If $a$ is given, let $b\equiv a^{-1}q$. $b^2\equiv a^{-2}q^2\equiv\pm a^{-2}q\thinspace a^2q'=\pm qq'$. Conversely if $qq'\equiv\pm b^2$, $b$ is prime to $p$; let $a\equiv qb^{-1}$. $a^2q'\equiv q\thinspace (qq')\thinspace b^{-2}\equiv\pm q$.

*Examples:* $p=5$, $qq'=2$: $\pm b^2\in\lbrace 0,\pm1\rbrace$ modulo $5$, so $L_{5,1}\not\simeq L_{5,2}$. $p=7$: $2\equiv3^2$, so $L_{7,1}\simeq L_{7,2}$. $\blacksquare$
