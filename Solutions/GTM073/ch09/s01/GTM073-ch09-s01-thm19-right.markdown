# Theorem 1.9.

**Label:** Theorem 1.9.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch09-s01-simple-and-primitive-rings.tex#L112-L128)

For finite dimension, density realizes arbitrary images of a basis, so $R=\operatorname{End}_D(V)$, Artinian on both sides by the matrix description. In infinite dimension the left ideals annihilating successive initial segments of an independent sequence decrease strictly by density.

For the omitted right-hand implication suppose $V$ infinite dimensional and $R$ right Artinian. Choose a minimal nonzero right ideal $K$. For $0\ne a\in K$ choose $u$ with $au\ne0$ and $r\in R$ with $r(au)=u$. Then $ara\ne0$. Left multiplication by $ar\in K$ on $K$ is a nonzero right-module endomorphism, hence bijective by minimality. Choose $e\in K$ with $(ar)e=ar$. Injectivity gives $e^2=e$, and $eR=K$ since $e=e^2\ne0$. Every nonzero $b\in eRe$ acts bijectively by left multiplication on $K$ since $be=b$. Choosing $c\in K$ with $bc=e$, we get $b(ce)=e$ and injectivity gives $(ce)b=e$. Thus $eRe$ is a division ring. It acts faithfully on $eV$ because $b=be$, and densely by compressing interpolating maps with $e$. If $eV$ had two independent vectors, a nonzero compressed operator could kill one and fix the other, contradicting invertibility. Hence $e$ has rank one.

Write $ev=\lambda(v)w$ with $ew=w$. For every $z\in V$ density gives $t\in R$ with $tw=z$, so $te$ maps $v$ to $\lambda(v)z$. Choose independent $z_1,z_2,\ldots$ and put $W_n=\operatorname{span}\{z_j:j\ge n\}$. The right ideals of maps in $R$ with image in $W_n$ decrease strictly, witnessed by the maps $v\mapsto\lambda(v)z_n$. This contradicts right Artinianity.
