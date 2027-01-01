# 17.

**Label:** 17.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex08-exercises.tex#L114-L120)

(a) A block must here be understood as nonempty. The printed condition alone also admits the empty set, whose cardinality does not divide seven.

Let $T$ be a nonempty block, choose $x\in T$ and put $H=\{g\in G:gT=T\}$. This is a subgroup, since setwise preservation is closed under composition and inverses. If $g\in G_x$, then $x\in gT\cap T$, so the block condition forces $gT=T$. Hence $G_x\le H$. Every $y\in T$ equals $gx$ for some $g\in G$ by transitivity. Then $y\in gT\cap T$, so $g\in H$. Thus $Hx=T$ and orbit–stabilizer gives $|T|=[H:G_x]$. Consequently

$$7=[G:G_x]=[G:H][H:G_x]=[G:H]|T|,$$

proving the divisibility.

(b) Suppose $G_x\subsetneq H\subsetneq G$. The orbit $T=Hx$ has size $[H:G_x]$, which is greater than one and strictly smaller than $[G:G_x]=7$. In particular $H$ is not transitive. If $gT\cap T\ne\varnothing$, then $gh_1x=h_2x$ for some $h_1,h_2\in H$. Hence $h_2^{-1}gh_1\in G_x\le H$, implying $g\in H$ and $gT=T$. Thus $T$ is a block of size strictly between one and seven, contradicting (a). The stabilizer is proper by transitivity on seven points, and the contradiction proves maximality.
