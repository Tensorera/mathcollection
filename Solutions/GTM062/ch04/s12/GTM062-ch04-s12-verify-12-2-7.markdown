# 12.2.7. Example.

**Label:** 12.2.7. Example.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s12-ss02-the-projective-special-linear-groups.tex#L196)

**Status:** Solved

Use the [block groups](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s12-ss02-the-projective-special-linear-groups.tex#L176) of sizes $1,2,4$. The upper block unitriangular matrices form a subgroup $A$ since their strictly upper block parts form a nilpotent algebra. Its three free blocks contain $2+4+8=14$ entries, so $|A|=q^{14}$. It is nonabelian since $[I+E_{12},I+E_{24}]=I+E_{14}\ne I$.

The block diagonal group $B$ is isomorphic to $\mathrm{GL}_2(q)\times\mathrm{GL}_4(q)$, the first scalar block being determined by the other two blocks. Block diagonal conjugation preserves $A$. Using $|\mathrm{GL}_r(q)|=q^{r(r-1)/2}\prod_{i=1}^r(q^i-1)$ gives

$$[G:B]=q^{14}\frac{q^5-1}{q-1}\frac{q^6-1}{q^2-1}\frac{q^7-1}{q-1}.$$

For odd $q$ the three quotients are sums of respectively five, three and seven odd terms. Hence the index is odd, and so is $[G:N_G(A)]$.

The center $C$ is scalar, so $A\cap C=1$. Thus the image of $A$ in $G/C$ remains nonabelian of odd order. Its normalizer contains the image of $B$, whose index divides $[G:B]$. The image is therefore a nonabelian 2-signalizer.
