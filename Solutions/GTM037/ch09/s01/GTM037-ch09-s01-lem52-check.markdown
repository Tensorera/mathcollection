# Lemma 9.52.

**Label:** Lemma 9.52.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L835) · [Transported operations](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L823)

**Status:** Solved

Include the displayed unary operation $-'$ in the tuple defining $\mathfrak B$. It is omitted from the tuple on line 835 although it was defined immediately above.

Since $f$ is bijective, each transported operation is a well-defined operation on $B$. Substituting $b=f(x)$ and $c=f(y)$ in their definitions gives $f(x)+'f(y)=f(x+y)$, $f(x)\cdot'f(y)=f(xy)$ and $-'f(x)=f(-x)$. The two new bounds are the images of the original ones.

By induction on a Boolean term $t$, its value on $f(x_1),\ldots,f(x_n)$ in the transported structure equals $f(t(x_1,\ldots,x_n))$. Applying this identity to both sides of each Boolean axiom and using surjectivity proves every axiom in $B$. The displayed preservation equations now show that $f$ is an isomorphism.
