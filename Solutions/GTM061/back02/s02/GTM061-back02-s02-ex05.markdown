# Appendix B, Exercise 5

**Label:** Appendix B, Exercise 5

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s02-ex01-exercises.tex#L61)

**Status:** Solved

For $c\in\ker h$ lift $c$ to $b\in B$. Then $p'gb=hpb=0$, so there is a unique $a'\in A'$ with $i'a'=gb$. Define $\sigma(c)=a'+\operatorname{im}f$. A different lift is $b+ia$, which changes $a'$ by $fa$. Thus this is well defined and additive. It is exactly the homomorphism associated with the suspension relation $(i')^{-1}gp^{-1}$.

The first map on kernels is injective because $i$ is. If $b\in\ker g$ and $pb=0$, then $b=ia$ and $i'fa=0$, so $a\in\ker f$. This proves exactness at $\ker g$.

A lift in $\ker g$ gives zero suspension. Conversely, if $\sigma(c)=0$, write $a'=fa$ in the construction and replace $b$ by $b-ia$. This gives a lift in $\ker g$, proving exactness at $\ker h$.

The class of $a'$ maps to zero in $\operatorname{coker}g$ exactly when $i'a'=gb$ for some $b$. Then $pb\in\ker h$ and its suspension is the class of $a'$. This proves exactness at $\operatorname{coker}f$.

If the class of $b'$ maps to zero in $\operatorname{coker}h$, write $p'b'=hc$ and lift $c$ to $b$. Then $p'(b'-gb)=0$, so $b'-gb=i'a'$ for some $a'$. This proves exactness at $\operatorname{coker}g$, the reverse inclusion following from $p'i'=0$. Finally $p'$ is onto and hence so is the map of cokernels. These checks give the entire stated exact sequence.
