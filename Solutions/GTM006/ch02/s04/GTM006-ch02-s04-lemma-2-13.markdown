# Lemma 2.13, unnumbered verification, line 128

[Source](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch02-s04-isomorphisms-the-fundamental-theorem-and-related-topics.tex#L118-L128)

**Status:** Solved

Use homogeneous coordinates $[u:v]$, with $k=[k:1]$ and $\infty=[1:0]$. The image is $[a u^\alpha+b v^\alpha:c u^\alpha+d v^\alpha]$. Since $ad-bc\ne0$, its entries cannot both vanish.

For finite $k$ a zero denominator gives $\infty$, and a zero numerator gives $0$. If $c\ne0$ the unique finite pole is $(-d/c)^{\alpha^{-1}}$, and $\infty$ goes to $[a:c]$, hence $a/c$ including $0$ when $a=0$. If $c=0$, then $a,d\ne0$, there is no finite pole and $\infty$ stays fixed. Likewise if $a\ne0$ the unique finite zero is $(-b/a)^{\alpha^{-1}}$, and if $a=0$ there is no finite zero. In particular $0$ maps to $[b:d]$, giving $b/d$ for $d\ne0$ and $\infty$ otherwise. These cases exhaust the exceptional inputs without undefined arithmetic on infinity. The two-coordinate calculation uses the projective line described in the text despite the subscript $2$ in the lemma.
