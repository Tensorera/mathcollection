# Chapter II, §11, direct verification of linearity of A**

**Label:** Chapter II, §11, direct verification of linearity of A**

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch11-transpose-of-a-linear-transformation.tex#L59)

**Status:** Solved

The defining relation is $f(xA^{**})=(fA^*)(x)$ for every $f\in R_2^*$. For $x,y\in R_1$ and $a,b\in\Delta$, the function $fA^*$ belongs to $R_1^*$, so

```math
\begin{aligned}
 f((ax+by)A^{**})&=(fA^*)(ax+by)\\
 &=a(fA^*)(x)+b(fA^*)(y)\\
 &=f(a(xA^{**})+b(yA^{**})).
\end{aligned}
```

The linear functions on $R_2$ separate points, since any nonzero difference can be included in a basis and assigned value $1$ by a coordinate functional. Equality for every $f$ therefore yields $(ax+by)A^{**}=a(xA^{**})+b(yA^{**})$.
