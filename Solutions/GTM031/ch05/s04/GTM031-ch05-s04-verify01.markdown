# Chapter V, §4, verification of (16)

**Label:** Chapter V, §4, verification of (16)

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch04-transpose-of-a-linear-transformation-relative-to-a-pair-of-bilinear-forms.tex#L41)

**Status:** Solved

Let $L_i:V_i\to W_i^*$ be the fundamental isomorphisms defined by $(xL_i)(y)=g_i(x,y)$. For $A':W_2\to W_1$ its ordinary transpose satisfies $(fA'^*)(y)=f(yA')$. With $A''=L_1A'^*L_2^{-1}$, evaluation gives

```math
 g_2(xA'',y)=((xA'')L_2)(y)=((xL_1)A'^*)(y)
 =(xL_1)(yA')=g_1(x,yA').
```

If $z$ also satisfies this equation in place of $xA''$, then $g_2(z-xA'',y)=0$ for all $y$. Nondegeneracy implies $z=xA''$. Existence follows from the displayed composition of linear maps, and this argument proves uniqueness.
