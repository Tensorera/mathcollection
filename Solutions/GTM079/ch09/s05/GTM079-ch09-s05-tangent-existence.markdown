# Remarks after Definition 9.9 (2)

**Label:** Remarks after Definition 9.9 (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s06-remarks.tex#L42)

Assume finite entropy as in Definition 9.9. Write $P(f)=P(T,f)$ and define $D(g)=\lim_{t\downarrow0}(P(f+tg)-P(f))/t$. Convexity makes the difference quotients nondecreasing in $t>0$, and the Lipschitz estimate bounds their absolute values by $\|g\|_\infty$. Thus $D$ exists and is finite. It is positively homogeneous. Convexity at the midpoint of $f+2tg$ and $f+2th$ gives $D(g+h)\leq D(g)+D(h)$. Also $D(c\mathbf1)=c$ by the constant-shift rule.

Hahn–Banach extends $c\mathbf1\mapsto c$ to a linear functional $L$ dominated by $D$. The bounds for $D(g)$ and $D(-g)$ give $|L(g)|\leq\|g\|_\infty$, and convexity gives $D(g)\leq P(f+g)-P(f)$. The representing signed measure of $L$ is therefore a tangent functional. The symbol $C(\lambda,R)$ in the source denotes $C(X,\mathbb R)$.
