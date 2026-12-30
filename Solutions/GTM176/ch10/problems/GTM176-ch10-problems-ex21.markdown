# GTM176 · Problem 10-21

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

$\mathbb T^n$ is the product of $n$ unit circles with the metric $\sum(d\theta^i)^2$, i.e. $\mathbb R^n/(2\pi\mathbb Z)^n$. The distance on the unit circle is $d(\theta,\theta')=\min_k|\theta-\theta'+2\pi k|\in[0,\pi]$, and on the product $d^2=\sum d(\theta^i,\theta'^i)^2$.

Let $p=(\theta^i_0)$ and $\gamma(t)=(\theta^i_0+tv^i)$, $|v|=1$. $d(p,\gamma(t))^2=\sum d(0,tv^i)^2$ is equal to $t^2=\sum(tv^i)^2$ if and only if $t|v^i|\le\pi$ for all $i$. So the cut time is $\pi/\max_i|v^i|$, and at the cut point some coordinate differs from that of $p$ by $\pi$. Conversely let $q=(\theta_0^i+w^i)$ with $|w^i|\le\pi$ and $|w^{i}|=\pi$ for some $i$. Then $q$ is the cut point in the direction $w/|w|$. So

```math
\mathop{\mathrm{Cut}}(p)=\{q\in\mathbb T^n:\ \theta^i(q)=\theta^i(p)+\pi\ (\mathrm{mod}\ 2\pi)\text{ for at least one }i\},
```

a union of $n$ totally geodesic flat $(n-1)$-tori (in complex coordinates, the points with $z^i(q)=-z^i(p)$ for some $i$). $\blacksquare$
