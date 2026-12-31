# Appendix B, Exercise 4

**Label:** Appendix B, Exercise 4

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s02-ex01-exercises.tex#L19)

**Status:** Solved

Write $aFb$ for $(a,b)\in F$, and let $D,K,R,J$ denote its domain, kernel, image and indeterminacy.

**(1)** A witness in $A_1\cap A_2$ witnesses membership in both images. Conversely, if $a_1Fb$ and $a_2Fb$ with $a_i\in A_i$, then $a_1-a_2\in K$. When $K=0$ the two witnesses agree and lie in the intersection.

**(2)** Adding witnesses $a_iFb_i$ proves $F(A_1)+F(A_2)\subseteq F(A_1+A_2)$. If $D=A$ and $(a_1+a_2)Fb$, choose $a_1Fb_1$. Subtraction gives $a_2F(b-b_1)$, proving the reverse inclusion.

**(3)** Apply (1) to $F^{-1}$. Its kernel is $J$, giving the asserted inclusion and equality when $J=0$.

**(4)** Apply (2) to $F^{-1}$. Its domain is $R$, giving the asserted inclusion and equality when $R=B$.

**(5)** For $b\in F(A_1)\cap B_1$, choose $a\in A_1$ with $aFb$. This $a$ belongs to $F^{-1}(B_1)$, proving the inclusion. Conversely, if $a\in A_1$ has $aFb$ and $aFb_1$ for $b_1\in B_1$, then $b-b_1\in J$. If $J\subseteq B_1$, this yields $b\in B_1$.

**(6)** Suppose $aF(b'+b_1)$, where $a_1Fb'$ for some $a_1\in A_1$ and $b_1\in B_1$. Subtraction gives $(a-a_1)Fb_1$, so $a\in A_1+F^{-1}(B_1)$. Conversely, write $a=a_1+a'$ with $a'Fb_1$, $b_1\in B_1$. If $A_1\subseteq D$, choose $a_1Fb'$. Addition gives $aF(b'+b_1)$, proving equality under the stated hypothesis.
