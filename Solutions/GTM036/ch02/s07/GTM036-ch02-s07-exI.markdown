# GTM036 · 7I

- **Statement:** [ch02-ex04-problems.tex · 7I](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex04-problems.tex)
- **Status:** Solved

(a) Require nonempty $F$, since otherwise no projection exists. For distance $d$ and $u,v\in F$ the parallelogram identity and midpoint membership give
```math
\|u-v\|^2\le2\|x-u\|^2+2\|x-v\|^2-4d^2.
```
Thus minimizing sequences are Cauchy, converge in the closed set and achieve the distance by continuity. The same inequality gives uniqueness.

(b) Read the dotted $P$ as $P$. Put $u=Px$. Compare squared distances at $u+t(y-u)$ and $u$, divide by $t>0$ and let $t\downarrow0$ to obtain $\Re(x-u,y-u)\le0$. Testing zero and $2u$ for cones gives $\Re(x-u,u)=0$, hence the cone assertion. Testing both signs and imaginary multiples in a subspace gives orthogonality.

(c) Add the inequalities with competitors $Py,Px$ respectively to get $\|Px-Py\|^2\le\Re(x-y,Px-Py)$. Apply Cauchy–Schwarz and cancel unless already zero.

(d) A subspace point with orthogonal residual is nearest by Pythagoras. This characterization respects linear combinations, proving linearity. Continuity follows by (c). Exactly subspace points are fixed, giving idempotence, and both pairings equal $(Px,Py)$ by orthogonality.

(e) Take the closed fixed space $\ker(I-P)$, equal to the range by idempotence. The residual pairs to zero with $Py$ since $(x-Px,Py)=(P(x-Px),y)=0$. Apply the characterization above.
