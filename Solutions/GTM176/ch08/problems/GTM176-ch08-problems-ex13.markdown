# GTM176 · Problem 8-13

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

**(a)** $S_z$ corresponds to the vector $iz$ ($x+iy\mapsto-y+ix$). $\langle z,iz\rangle=0$ (real inner product), so $S$ is tangent to $\mathbb S^{2n+1}$, and $|S_z|=|z|=1$. The fibers of $p$ are the orbits $\lbrace e^{it}z\rbrace$, with velocity $iz$ at $t=0$. So $V_z=\mathop{\mathrm{span}}(S_z)$.

**(b)** Let $W,Z$ be horizontal fields on the sphere. $\omega(W)=\langle S,W\rangle=0$, $\omega(Z)=0$. So $d\omega(W,Z)=W\omega(Z)-Z\omega(W)-\omega([W,Z])=-\langle S,[W,Z]\rangle$, and since $S$ is a unit vector spanning $V$, $[W,Z]^V=\langle[W,Z],S\rangle S=-d\omega(W,Z)S$.

$d\omega=2\sum_jdx^j\wedge dy^j$. With $W=\sum a^j\partial_{x^j}+b^j\partial_{y^j}$, $Z=\sum c^j\partial_{x^j}+e^j\partial_{y^j}$: $d\omega(W,Z)=2\sum(a^je^j-b^jc^j)$, and $JZ=\sum c^j\partial_{y^j}-e^j\partial_{x^j}$, $\langle W,JZ\rangle=\sum(-a^je^j+b^jc^j)$. So $-d\omega(W,Z)=2\langle W,JZ\rangle$.

**(c)** $\mathbb S^{2n+1}$ has constant sectional curvature $1$, so $\widetilde{Rm}(\widetilde w,\widetilde x,\widetilde y,\widetilde z)=\langle\widetilde w,\widetilde z\rangle\langle\widetilde x,\widetilde y\rangle-\langle\widetilde w,\widetilde y\rangle\langle\widetilde x,\widetilde z\rangle$. Insert $[\widetilde W,\widetilde X]^V=2\langle\widetilde w,J\widetilde x\rangle S$ etc. in O'Neill's formula: the three correction terms become

```math
-\tfrac12\cdot4\langle\widetilde w,J\widetilde x\rangle\langle\widetilde y,J\widetilde z\rangle-\tfrac14\cdot4\langle\widetilde w,J\widetilde y\rangle\langle\widetilde x,J\widetilde z\rangle+\tfrac14\cdot4\langle\widetilde w,J\widetilde z\rangle\langle\widetilde x,J\widetilde y\rangle,
```

which is the stated formula.

**(d)** $\sec(w,x)=Rm(w,x,x,w)$. $J$ is skew: $\langle\widetilde x,J\widetilde w\rangle=-\langle\widetilde w,J\widetilde x\rangle$, $\langle\widetilde w,J\widetilde w\rangle=0$. So $\sec(w,x)=1+2\langle\widetilde w,J\widetilde x\rangle^2+\langle\widetilde w,J\widetilde x\rangle^2=1+3\langle\widetilde w,J\widetilde x\rangle^2$.

**(e)** Let $n\ge2$. $J$ preserves the horizontal space $H_z=\lbrace \zeta:\zeta\perp z,iz\rbrace$, a complex vector space of complex dimension $n$. Let $\widetilde w\in H_z$ be a unit vector; $\widetilde w^\perp\cap H_z$ contains $J\widetilde w$ and a unit vector $u$ orthogonal to $\widetilde w$ and $J\widetilde w$. For $\widetilde x=\cos\theta\thinspace J\widetilde w+\sin\theta\thinspace u$, $J\widetilde x=-\cos\theta\widetilde w+\sin\theta Ju$ and $\langle\widetilde w,Ju\rangle=-\langle J\widetilde w,u\rangle=0$, so $\langle\widetilde w,J\widetilde x\rangle^2=\cos^2\theta$. So $\sec=1+3\cos^2\theta$ takes all values in $[1,4]$; and by (d) and the Cauchy–Schwarz inequality no others. If $\mathbb{CP}^n$ were frame-homogeneous, for two orthonormal pairs $(w,x),(w',x')$ (completed to bases) there would be an isometry taking one to the other, and all sectional curvatures would be equal. So it is not.

**(f)** For $n=1$, $H_z$ is a complex line, so an orthonormal pair is $\widetilde w,\widetilde x=\pm J\widetilde w$, and $K=1+3=4$. $\blacksquare$
