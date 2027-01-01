# Proposition 5.8.

**Label:** Proposition 5.8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch09-s01-ss05-algebras.tex#L147-L171)

For a unital $K$-algebra $B$, left multiplication $L_b(x)=bx$ is $K$-linear by bilinearity. The map $b\mapsto L_b$ is $K$-linear, $L_bL_c=L_{bc}$, $L_1$ is the identity, and $L_b(1)=b$ proves injectivity.

In $B=K(G)$ put $n=|G|$. On the group basis, $L_g$ permutes the vectors by $h\mapsto gh$. For $g\ne e$ it fixes none, so its matrix has zero diagonal. For $g=e$ it is the identity. Linearity of the representation and trace therefore gives $\operatorname{Tr}L_{\sum c_g g}=n c_e$. If $n1_K\ne0$ and $0\ne v\in J(B)$, choose $g$ with coefficient $c_g\ne0$ and replace $v$ by $c_g^{-1}g^{-1}v\in J(B)$. Its identity coefficient is now one. Since $B$ is finite dimensional and unital it is left Artinian, hence its radical is nilpotent. Thus $L_v$ is nilpotent and has trace zero, contradicting $\operatorname{Tr}L_v=n1_K\ne0$.

If $n1_K=0$, put $w=\sum_{g\in G}g\ne0$. Left and right multiplication by each group element permute the summands, so $gw=w=wg$. Hence $w$ is central and $w^2=\sum_g gw=nw=0$. The nonzero ideal $Bw$ has square zero and lies in $J(B)$, proving failure of semisimplicity.
