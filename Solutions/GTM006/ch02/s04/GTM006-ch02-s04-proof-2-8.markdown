# Theorem 2.8, unnumbered exercise, line 25

[Source](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch02-s04-isomorphisms-the-fundamental-theorem-and-related-topics.tex#L17-L25) · [Lemma 2.7](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch02-s03-dual-spaces-and-homogeneous-coordinates.tex#L114-L118)

**Status:** Solved

Use $\phi:K\to F$, the direction required by the coordinate images in line 19, which verbally reverses the fields. The frame sends $(0,0)$ to $(0,0)$ and $(1,1)$ to $(1,1)$ via $G_4\mapsto E_4$, so $\phi(0)=0$ and $\phi(1)=1$. The common point at infinity $D$ of the diagonal and the line at infinity therefore maps to the corresponding $D'$.

The line from $(0,b)$ to $D$ meets the vertical through $(x,0)$ in $(x,x+b)$ by Lemma 2.7. Its image is the intersection of the line from $(0,\phi(b))$ to $D'$ with the vertical through $(\phi(x),0)$. Thus its image has second coordinate $\phi(x)+\phi(b)$. The coordinatewise image formula gives the same coordinate as $\phi(x+b)$, proving additivity for every $x,b$.
