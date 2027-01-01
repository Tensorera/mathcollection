# Chapter VI, §3, (3.3), verification of w and its faces

**Label:** Chapter VI, §3, (3.3), verification of w and its faces

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch06-s03-computations-and-examples.tex#L126)

**Status:** Solved

In barycentric coordinates the map $p$ takes $(s,t)$ to $(1-t,t(1-s),ts)$. For a point $(a,b,c)$ other than $e_0$, the unique preimage has $t=b+c$ and $s=c/(b+c)$. The entire edge $t=0$ is the fibre over $e_0$. The map is a continuous surjection from a compact space onto a Hausdorff space and hence is quotient. Since the relative homotopy $h$ is constant on the edge $t=0$, it descends to a unique continuous $w$ with $wp=h$. This is the meaning of the source's notation $h\circ p^{-1}$.

The face opposite $e_0$ has $t=1$, on which $h$ is the fixed terminal point. The face opposite $e_1$ has $s=1$ away from $e_0$ and gives $v$. The face opposite $e_2$ has $s=0$ and gives $u$. The endpoint values agree by the relative condition, proving all three face formulas. Applying the cocycle equation yields $f(u)=f(v)$ since evaluation on the constant two-simplex first gives $f(*)=0$.
