# Lemma 12.3.

**Label:** Lemma 12.3.

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch03-s12-the-semicontinuity-theorem.tex#L98-L116)

**Status:** Solved

For the embedded verification, take the inverse image in the source's generator choice inside $Z^{n+1}(L^\bullet)$. Explicitly the module to generate is

$$K=Z^{n+1}(L^\bullet)\cap g^{-1}(B^{n+1}(C^\bullet)).$$

This qualification ensures $d^2=0$. An unrestricted inverse image in $L^{n+1}$ could contain noncycles. The module $K$ is finite by noetherianity.

For $i\le r$, $dge_i=dx_i=0=gde_i$. For $i>r$, $dge_i=dx_i=g(y_i)=gde_i$. Also $d^2e_i=0$ because each $y_i$ is a cycle. The new boundaries in degree $n+1$ are exactly $K$, the kernel of the previously surjective map $Z^{n+1}(L)\to h^{n+1}(C)$. Quotienting therefore gives the claimed isomorphism. Finally $e_1,\ldots,e_r$ are cycles whose images represent the chosen generators of $h^n(C)$, proving surjectivity in degree $n$. Higher cohomology is unchanged, so the induction continues.
