# GTM154 · Chapter 7 · L.

- **Statement:** [ch04-s07-ex01-problems.tex · L.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s07-ex01-problems.tex)
- **Status:** Solved

(i) For fixed $h>0$, $(t+h)^c-t^c$ is nonincreasing by differentiation for positive $t$ and continuity at zero. Thus it is at most $h^c$. Testing zero and $t$ requires $t^{c-a}$ bounded on the positive ray, forcing $a=c$.

(ii) On $[0,L]$ use $h^c\le L^{c-a}h^a$ for $a\le c$, with larger exponents excluded near zero. On $[L,\infty)$ apply the mean value theorem to $u^{c/a}$ on inputs $u=t^a\ge L^a$ for $c\le a\le1$. The derivative is at most $(c/a)L^{c-a}$ and (i) controls the input change by $h^a$. Smaller exponents fail comparing $L$ to $t\to\infty$ and those above one fail by K.

(iii) Example P's $g_n$ is increasing concave since the slope drops from $n$ to $n/2$ at $1/n^2$ then decreases. Thus increments over length $h$ are at most $g_n(h)\le\min(nh,\sqrt h)$. This gives constant $n$ for the indicated range by splitting at $h=1$, and common constant one at $1/2$. Testing zero and $1/n^2$ requires constant at least $n^{2a-1}$, excluding larger common exponents. Smaller ones fail at infinity.
