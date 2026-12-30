# GTM176 · Problem 3-24

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

**$\mathbb H^{r,s}(R)$.** $\varphi(x,y)=(Rx,\sqrt{1+|x|^2}\thinspace Ry)$ for $x\in\mathbb R^r$, $y\in\mathbb S^s\subseteq\mathbb R^{s+1}$. With $(\xi,\tau)=\varphi(x,y)$: $|\xi|^2-|\tau|^2=R^2|x|^2-R^2(1+|x|^2)=-R^2$. So $\varphi$ maps into $\mathbb H^{r,s}(R)$. Conversely for $(\xi,\tau)\in\mathbb H^{r,s}(R)$, $|\tau|^2=R^2+|\xi|^2\gt 0$, and $(\xi,\tau)\mapsto(\xi/R,\tau/|\tau|)$ is a smooth map to $\mathbb R^r\times\mathbb S^s$. It is inverse to $\varphi$: $\sqrt{1+|\xi|^2/R^2}\thinspace R=|\tau|$. Both maps are restrictions of smooth maps to embedded submanifolds, so they are smooth, and $\varphi$ is a diffeomorphism.

**$\mathbb S^{s,r}(R)\subseteq\mathbb R^{s+1,r}$.** $\psi(x,y)=(\sqrt{1+|x|^2}\thinspace Ry,Rx)$, with $\xi=\sqrt{1+|x|^2}Ry\in\mathbb R^{s+1}$, $\tau=Rx\in\mathbb R^r$: $|\xi|^2-|\tau|^2=R^2$. The inverse is $(\xi,\tau)\mapsto(\tau/R,\xi/|\xi|)$, smooth because $|\xi|^2=R^2+|\tau|^2\gt 0$. $\blacksquare$
