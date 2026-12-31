# GTM036 · 14B

- **Statement:** [ch04-ex02-problems.tex · 14B](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch04-ex02-problems.tex)
- **Status:** Solved

(a) Use the real separator $h$ itself over the reals and $f(x)=h(x)-ih(ix)$ otherwise. Its real part gives the same positive gap, a lower bound for scalar distance.

(b) This gives (i) to (ii). A positive distance bounds $\vert f\vert$ away from zero on $B-A$, excluding zero from its closure by continuity. Conversely $D=\overline{B-A}$ is convex by 13A and has interior. Fix interior $u$. Since zero lies in the open complement of $D$, choose $0<s<1$ with $su$ outside $D$. Apply real Hahn–Banach separation to $su$ and the nonempty open convex interior, orienting the separator upwards on the interior. Openness gives $h(u)>sh(u)$, so $sh(u)>0$ bounds $h$ below throughout $D$ by density of the interior (mix with $u$). Thus the gap persists also on replacing $A$ by its closure.

(c) The necessity is unchanged. For sufficiency separate zero strictly from the closed convex difference closure by local convexity and apply (a).
