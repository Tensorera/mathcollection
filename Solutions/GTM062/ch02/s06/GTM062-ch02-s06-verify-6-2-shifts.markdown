# 6.2. Shift automorphisms (5)–(8)

**Label:** 6.2. Shift automorphisms (5)–(8)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s06-ss02-wreath-products.tex#L10) · [Extension multiplication](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s06-ss01-the-holomorph.tex#L7)

**Status:** Solved

For $f^b(x)=f(bx)$ one has $(fg)^b(x)=f(bx)g(bx)$ and $(f^b)^c(x)=f(bcx)=f^{bc}(x)$. Hence the shift by $b$ is an automorphism with inverse the shift by $b^{-1}$, and the shifts give a homomorphism from $B$ under the right-action convention. The support transforms as $\operatorname{supp}(f^b)=b^{-1}\operatorname{supp}(f)$, so these automorphisms restrict to the finite-support subgroup.

If $A\ne1$, choose a function taking a nonidentity value at $e$ and identity elsewhere. Its shift by $b$ has support $\{b^{-1}\}$, so only $b=e$ acts trivially. This proves faithfulness for both base groups.

**Source defects.** The monomorphism assertion on line 22 needs $A\ne1$ or $B=1$. For trivial $A$, the action has kernel all of $B$. Also (8) on line 25 ends with $f$ where the second function $f'$ is required. The extension multiplication in §6.1 gives $(b,f)(b',f')=(bb',f^{b'}f')$. The printed rule would send $(e,1)(b',f')$ to $(b',1)$ for every $f'$, violating the identity law for a nontrivial base. The corrected rule is used throughout the wreath-product exercises.
