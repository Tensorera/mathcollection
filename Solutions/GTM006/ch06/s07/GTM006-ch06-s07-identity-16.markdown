# Identity (16), unnumbered exercise, line 300

[Source and identity (14)](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch06-s07-the-skornyakov-san-soucie-theorem.tex#L274-L300)

**Status:** Solved

For fixed $x,y,w$ put $A(t)=[x,y,t]$ and $B(t)=[x,w,t]$. Both maps are additive by distributivity in the defining associator. Identity (14) states

```math
A(t)(wt)+B(t)(yt)=(A(t)t)w+(B(t)t)y.
```

Substitute $t=z+u$, expand both sides by distributivity, then subtract the identity at $t=z$ and at $t=u$. The pure terms cancel and the remaining terms give

```math
\begin{aligned}
&A(z)(wu)+A(u)(wz)+B(z)(yu)+B(u)(yz)\\
&=(A(z)u)w+(A(u)z)w+(B(z)u)y+(B(u)z)y.
\end{aligned}
```

Restoring the two associators gives exactly (16). Every product retains its indicated bracketing, so no associative law is assumed.
