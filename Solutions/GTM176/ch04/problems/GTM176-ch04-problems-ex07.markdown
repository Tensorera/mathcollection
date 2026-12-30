# GTM176 · Problem 4-7

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved

$\gamma(t)=(\sin2t,\sin t)$, $t\in(-\pi,\pi)$.

*Injective:* let $\gamma(t_1)=\gamma(t_2)$. Then $\sin t_1=\sin t_2=:s$ and $2\sin t_1\cos t_1=2\sin t_2\cos t_2$. If $s\ne0$, $\cos t_1=\cos t_2$, so $t_1=t_2$ (as $|t_1-t_2|\lt 2\pi$). If $s=0$, then $t_1=t_2=0$, since $0$ is the only zero of $\sin$ in $(-\pi,\pi)$.

*Immersion:* $\gamma'(t)=(2\cos2t,\cos t)$. If $\cos t=0$, then $\cos2t=2\cos^2t-1=-1\neq0$. So $\gamma'\neq0$.

*Not extendible:* suppose $\widetilde V$ is a smooth vector field on a neighborhood of the image with $\widetilde V_{\gamma(t)}=\gamma'(t)$. $\gamma(0)=(0,0)$ and $\gamma(t)\to(0,0)$ as $t\to\pi$. By continuity $\widetilde V_{(0,0)}=\lim_{t\to\pi}\gamma'(t)=(2,-1)$, while $\widetilde V_{(0,0)}=\gamma'(0)=(2,1)$, a contradiction. $\blacksquare$
