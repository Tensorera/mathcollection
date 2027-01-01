# Proposition 4.8.

**Label:** Proposition 4.8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s04-ss04-the-galois-group-of-a-polynomial.tex#L71-L87)

For every $u$, $g(u+b/3)=f(u)$, so translation by $b/3$ bijects the roots and preserves all pairwise differences. Expanding gives

$$g(T)=T^3+pT+q,\qquad p=c-\frac{b^2}{3},\qquad q=d-\frac{bc}{3}+\frac{2b^3}{27}.$$

Denote its roots consistently by $v_1,v_2,v_3$, correcting the change from $c_i$ to $v_i$ in the sketch. Coefficient comparison gives $\sum v_i=0$, $\sum_{i<j}v_iv_j=p$ and $v_1v_2v_3=-q$. Consequently $\sum v_i^2=-2p$ and $\sum_{i<j}v_i^2v_j^2=p^2-2v_1v_2v_3\sum v_i=p^2$.

At each root $g'(v_i)=\prod_{j\ne i}(v_i-v_j)=3v_i^2+p$. Multiplying the three derivatives pairs each difference with its negative, giving $\prod_i g'(v_i)=-\Delta^2$. Expanding the other expression yields

$$\prod_i(3v_i^2+p)=27q^2+9p(p^2)+3p^2(-2p)+p^3=27q^2+4p^3.$$

Hence the discriminant of both $g$ and $f$ is $-4p^3-27q^2$.
