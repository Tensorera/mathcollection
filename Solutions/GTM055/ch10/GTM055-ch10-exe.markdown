# Chapter 10 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L25)

**Status:** Solved

Let $E=\bigcap_{n\ge1}E_n$. Given $\varepsilon>0$, choose compact $K_n\subset E_n$ with $\mu(E_n\setminus K_n)<2^{-n}\varepsilon$. Then $K=\bigcap_nK_n$ is compact, being a closed subset of $K_1$ in a Hausdorff space. Since $E\setminus K\subset\bigcup_n(E_n\setminus K_n)$, the error is less than $\varepsilon$. This proves inner regularity.

For $F_n\downarrow F$, finiteness of $\mu(F_1)$ gives $\mu(F_n)\downarrow\mu(F)$. Choose $n$ with $\mu(F_n)<\mu(F)+\varepsilon/2$ and open $U\supset F_n$ with $\mu(U)<\mu(F_n)+\varepsilon/2$. Then $F\subset U$ and $\mu(U)<\mu(F)+\varepsilon$, proving outer regularity.
