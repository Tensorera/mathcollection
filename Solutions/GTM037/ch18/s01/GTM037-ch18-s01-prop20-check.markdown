# Proposition 18.20. — Compatibility with the ultrafilter quotient

**Label:** Proposition 18.20.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch18-construction-of-models.tex#L318)

**Status:** Solved

Write $E(x,y)=\{i:x(i)=y(i)\}$. Then $E(x,x)=I$ and $E(x,y)=E(y,x)$. Also $E(x,y)\cap E(y,z)\subseteq E(x,z)$, proving transitivity by filter closure. Thus agreement on a member of $F$ defines an equivalence relation.

For (i) put $D=\bigcap_{t<m}E(x_t,y_t)$. This lies in $F$, and at every index in $D$ the two argument tuples agree. Hence the operation values agree throughout $D$ and are equivalent. For (ii) let $U,V$ be the two coordinate truth sets for the relation. Then $U\cap D=V\cap D$. If $U\in F$, this common intersection belongs to $F$ and is contained in $V$, giving $V\in F$. The converse follows by interchanging the tuples. The argument also covers arity zero with $D=I$.
