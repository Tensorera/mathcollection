# GTM176 · Problem 4-9

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved

$D(X,Y)=\nabla^1_XY-\nabla^0_XY$.

**(a)** $\tau^1(X,Y)-\tau^0(X,Y)=D(X,Y)-D(Y,X)$. So the torsions are equal if and only if $D$ is symmetric.

**(b)** For a curve $\gamma$ in coordinates, $D^1_t\gamma'-D^0_t\gamma'=D(\gamma',\gamma')$.

If $D$ is antisymmetric, then $D(\gamma',\gamma')=0$ for all $\gamma$, so $\gamma$ is a $\nabla^1$-geodesic if and only if it is a $\nabla^0$-geodesic.

Conversely suppose the geodesics are the same. For $p\in M$, $v\in T_pM$ let $\gamma$ be the common geodesic with $\gamma'(0)=v$. Then $D(v,v)=D^1_t\gamma'(0)-D^0_t\gamma'(0)=0$. So $D(v,v)=0$ for all $v$, and by polarization $0=D(v+w,v+w)=D(v,w)+D(w,v)$. $\blacksquare$
