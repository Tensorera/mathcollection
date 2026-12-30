# GTM176 · Problem 3-4

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

We show $\kappa^\ast \breve g_R^3=\breve g_R^4=R^2\thinspace \dfrac{|dx|^2+dy^2}{y^2}$, where $\breve g_R^3=\dfrac{4R^4(|du|^2+dv^2)}{(R^2-|u|^2-v^2)^2}$ and by (3.15)

```math
u=\frac{2R^2x}{D},\qquad v=R\,\frac{|x|^2+y^2-R^2}{D},\qquad D=|x|^2+(y+R)^2 .
```

**A geometric form of $\kappa$.** Let $P=(x,y)$, $S=(0,-R)$. Then $P-S=(x,y+R)$, $|P-S|^2=D$, and

```math
S+2R^2\frac{P-S}{|P-S|^2}=\Big(\frac{2R^2x}D,\ -R+\frac{2R^2(y+R)}D\Big),
```

```math
-R+\frac{2R^2(y+R)}D=R\,\frac{2Ry+2R^2-|x|^2-(y+R)^2}D=-R\,\frac{|x|^2+y^2-R^2}{D}=-v .
```

So $\kappa=\rho\circ\iota$, where $\iota(P)=S+2R^2\frac{P-S}{|P-S|^2}$ is the inversion in the sphere with center $S$ and radius $\sqrt2R$, and $\rho(u,v)=(u,-v)$ is a reflection, a Euclidean isometry.

**Conformal factor.** For $Q=P-S$ the differential of $Q\mapsto2R^2Q/|Q|^2$ is $\dfrac{2R^2}{|Q|^2}\Big(I-\dfrac{2QQ^T}{|Q|^2}\Big)$, a multiple of a reflection. So $\kappa^\ast (|du|^2+dv^2)=\dfrac{4R^4}{D^2}(|dx|^2+dy^2)$.

**The denominator.** $R^2-|u|^2-v^2$: with $\widetilde Q=2R^2Q/D$ we have $(u,-v)=S+\widetilde Q$, so $|u|^2+v^2=R^2+2S\cdot\widetilde Q+|\widetilde Q|^2=R^2-\frac{4R^3(y+R)}D+\frac{4R^4}D=R^2-\frac{4R^3y}D$. So $R^2-|u|^2-v^2=\dfrac{4R^3y}D$.

Therefore

```math
\kappa^*\breve g_R^3=4R^4\cdot\frac{4R^4}{D^2}\cdot\frac{D^2}{16R^6y^2}(|dx|^2+dy^2)=R^2\,\frac{|dx|^2+dy^2}{y^2}=\breve g_R^4 .\qquad\blacksquare
```
