# GTM176 · Problem 6-15

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

$g=d\varphi^2+\sin^2\varphi\thinspace d\theta^2$ on $(0,\pi)\times\mathbb R$.

**Diameter $\le\pi$.** Let $x_j=(\varphi_j,\theta_j)$, $j=1,2$, and $0\lt \varepsilon\lt \min(\varphi_1,\varphi_2)$. Go from $x_1$ along the line $\theta=\theta_1$ to $\varphi=\varepsilon$, then along $\varphi=\varepsilon$ to $\theta=\theta_2$, then along $\theta=\theta_2$ to $x_2$. The length is $(\varphi_1-\varepsilon)+|\theta_1-\theta_2|\sin\varepsilon+(\varphi_2-\varepsilon)\to\varphi_1+\varphi_2$ as $\varepsilon\to0$. So $d(x_1,x_2)\le\varphi_1+\varphi_2$. In the same way, going near $\varphi=\pi$, $d(x_1,x_2)\le(\pi-\varphi_1)+(\pi-\varphi_2)$. The sum of the two bounds is $2\pi$, so the smaller is $\le\pi$.

**Diameter $\ge\pi$.** The length of a curve is at least the variation of $\varphi$, so $d((\varepsilon,0),(\pi-\varepsilon,0))\ge\pi-2\varepsilon$. So the supremum of the distances is $\pi$.

**A long geodesic.** The curve $\gamma(s)=(\frac\pi2,s)$, $s\in\mathbb R$, is a geodesic: $q\circ\gamma$ is the equator, a geodesic of the sphere, and $q$ is a local isometry (or use Problem 5-4(c)). It has unit speed, so its length is infinite. It is a proper embedding: $\gamma$ is an injective immersion, and the preimage of a compact set, on which $|\theta|\le r$, is a closed subset of $[-r,r]$. $\blacksquare$
