# GTM176 · Problem 3-7

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

**Action.** For $z\in\mathbb U^2$ and $A\in SL(2,\mathbb R)$, $cz+d\ne0$ (as $(c,d)\neq0$ and $z\notin\mathbb R$), and

```math
\mathop{\mathrm{Im}}(A\cdot z)=\frac{\mathop{\mathrm{Im}}\big((az+b)(c\bar z+d)\big)}{|cz+d|^2}=\frac{(ad-bc)\mathop{\mathrm{Im}}z}{|cz+d|^2}=\frac{\mathop{\mathrm{Im}}z}{|cz+d|^2}>0 .
```

So $A\cdot z\in\mathbb U^2$. If $\binom{z}{1}$ is multiplied by $A$, we get $(cz+d)\binom{A\cdot z}{1}$; so $(AB)\cdot z=A\cdot(B\cdot z)$, and $I\cdot z=z$. The formula is smooth in $(A,z)$.

**Isometric and orientation-preserving.** $w=A\cdot z$ is holomorphic with $\frac{dw}{dz}=\frac{a(cz+d)-c(az+b)}{(cz+d)^2}=\frac1{(cz+d)^2}\ne0$, so it preserves orientation, and

```math
\frac{|dw|^2}{(\mathop{\mathrm{Im}}w)^2}=\frac{|dz|^2}{|cz+d|^4}\cdot\frac{|cz+d|^4}{(\mathop{\mathrm{Im}}z)^2}=\frac{|dz|^2}{(\mathop{\mathrm{Im}}z)^2}.
```

**Transitive.** For $z=x+iy$ take $A=\begin{pmatrix}\sqrt y&x/\sqrt y\cr 0&1/\sqrt y\end{pmatrix}$: $A\cdot i=\dfrac{\sqrt y\thinspace i+x/\sqrt y}{1/\sqrt y}=x+iy$.

**On frames.** The action on $O(\mathbb U^2)$ is not transitive: all elements act by orientation-preserving maps, so they do not take an oriented orthonormal basis to a non-oriented one. (It is transitive on oriented orthonormal frames: the isotropy group of $i$ is $SO(2)$, and $\begin{pmatrix}\cos\theta&\sin\theta\cr -\sin\theta&\cos\theta\end{pmatrix}$ has derivative $\frac1{(-i\sin\theta+\cos\theta)^2}=e^{2i\theta}$ at $i$, so all rotations of $T_i\mathbb U^2$ occur.) $\blacksquare$
