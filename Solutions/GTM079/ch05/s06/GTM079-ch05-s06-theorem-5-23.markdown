# Theorem 5.23

**Label:** Theorem 5.23

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L132-L140)

Line 138 prints the join with both endpoints equal to $n$. The proof in line 140 and the subsequent application require the symmetric join $\gamma_n=\bigvee_{j=-n}^n T^{-j}\gamma$.

For that join, suppose its diameters fail to approach zero. There are $n_i\to\infty$ and pairs $x_i,y_i$ in common members of $\gamma_{n_i}$ with $d(x_i,y_i)\ge\epsilon>0$. Reduce the chosen positive bound if necessary because a diameter need not be attained. Compactness gives a subsequence converging to $(x,y)$ with $d(x,y)\ge\epsilon$. For each integer $j$, the inequalities $d(T^jx_i,T^jy_i)\le\delta$ hold eventually since $|j|\le n_i$. Passing to the limit gives $d(T^jx,T^jy)\le\delta$ for every $j$. Expansiveness forces equality, contradicting the lower bound. This argument requires no openness or closedness of the cover.

The literal one-term assertion is false. On the bilateral binary shift with metric $d(x,y)=\sum_{j\in\mathbb Z}2^{-|j|}|x_j-y_j|$, $\delta=1/2$ is expansive. Use the finite cylinder cover prescribing coordinates $[-3,3]$, of diameter at most $2\sum_{j=4}^\infty 2^{-j}=1/4$. For $n>3$ the cover $T^{-n}\gamma$ leaves coordinate zero free, so some two points in each member have distance at least one. Its diameter does not tend to zero.
