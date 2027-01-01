# 11.3.1. Examples. (III). The block permutation and wreath product

**Label:** 11.3.1. Examples. (III). The block permutation and wreath product

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s11-ss03-examples-of-sylow-p-subgroups.tex#L36) · [Wreath-product action](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s06-ss02-wreath-products.tex#L7)

**Status:** Solved

Label the symbols $(i,j)$ with $i\in\mathbf Z_p$ the block number and $1\le j\le p^m$ the position. The displayed $c$ sends $(i,j)$ to $(i+1,j)$, so $|c|=p$. With the source's right-action convention the support of $c^{-1}xc$ is the image under $c$ of the support of $x$. Thus a permutation supported on block $i$ is carried to one supported on block $i+1$.

Place $H_m$ on block zero. The copies $H_m^{c^r}$ for $0\le r<p$ have disjoint supports, hence commute elementwise, and restricting a product to each block recovers its corresponding factor. They form a direct product $D\simeq H_m^p$. Conjugation by $c$ cycles the copies, and no nonidentity power of $c$ preserves each block separately. Hence $D\cap\langle c\rangle=1$ and $\langle H_m,c\rangle$ is the semidirect product with the regular cyclic action, isomorphic to $H_m\operatorname{wr}C_p$.

Its order is $p|H_m|^p=p^{1+p+\cdots+p^m}$, the full $p$-part of $(p^{m+1})!$ by (3). Starting with $H_1=C_p$ gives $m$ copies of $C_p$ joined by $m-1$ wreath operations for degree $p^m$. For arbitrary $n=\sum_i a_i p^i$, taking $a_i$ such groups on disjoint blocks gives order $p^{\sum_i a_i(1+\cdots+p^{i-1})}=p^{e(n)}$ and therefore a Sylow subgroup.

**Source qualifications.** The ambient symmetric group on line 36 has degree $p^{m+1}$. The equality on line 53 is an equality for $|P_n|$, the order of the constructed subgroup.
