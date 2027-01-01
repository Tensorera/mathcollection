# 6.

**Label:** 6.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex04-exercises.tex#L35-L43)

(a) Fix $x\in S$. By transitivity every $y\in S$ equals $gx$ for some $g\in G$. Hence the orbit of $x$ is $S$.

(b) Choose $g$ with $gx=y$. For $h\in G$, the condition $hy=y$ is equivalent to $g^{-1}hg x=x$. Thus $G_y=gG_xg^{-1}$, proving conjugacy of all stabilizers.

(c) If $N\triangleleft G$ and $N\le G_x$, then for every $y=gx$ we have $N=gNg^{-1}\le gG_xg^{-1}=G_y$. Therefore every element of $N$ fixes every point of $S$. The assumed faithfulness gives $N=\{e\}$.

(d) The map $gG_x\mapsto gx$ is well defined and injective because $gx=hx$ holds exactly when $h^{-1}g\in G_x$. Part (a) gives surjectivity. Hence $|S|=[G:G_x]$ and $|G|=|G_x||S|$. For finite $G$ this is the asserted integer divisibility. Without finiteness, the cardinal equality remains valid, with divisibility understood in the cardinal sense.
