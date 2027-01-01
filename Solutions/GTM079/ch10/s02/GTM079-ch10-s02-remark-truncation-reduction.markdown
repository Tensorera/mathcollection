# Remarks after Theorem 10.1 (4)

**Label:** Remarks after Theorem 10.1 (4)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L56)

**The special case.** In [D. Ruelle, *Ergodic theory of differentiable dynamical systems*, Appendix A, Theorem (A.1)](https://www.numdam.org/article/PMIHES_1979__50__27_0.pdf), Ruelle attributes the proof to Derriennic's 1975 note (his [3]). We use the result as stated by Ruelle. Let $T$ preserve a probability measure $m$, and let $v_n$ be real integrable functions satisfying
$$
v_{n+k}\le v_n+v_k\circ T^n\quad(n,k\ge1),\qquad
\int v_n\,dm\ge -nN\quad(n\ge1)
$$
for a fixed $N>0$. Then $v_n/n$ converges almost everywhere to an invariant $v\in L^1(m)$ with $\int v\,dm=\inf_n n^{-1}\int v_n\,dm$.

**Reduction.** Assume Theorem 10.1's hypotheses. The measurable $f_n$ may take $-\infty$, and $u=f_1^+\in L^1(m)$. Restrict to the conull set where all the subadditivity inequalities hold at every forward iterate, including time zero. This set is forward invariant and has full measure by countability and measure preservation, so the restricted system still preserves probability. Iteration gives
$$
f_n\le S_nu:=\sum_{i=0}^{n-1}u\circ T^i,\qquad \int S_nu\,dm=n\int u\,dm.
$$
For each integer $R\ge1$ put $f_n^{(R)}=\max(f_n,-nR)$. The inequality $\max(a+b,c+d)\le\max(a,c)+\max(b,d)$ with $c=-nR$ and $d=-kR$ proves subadditivity. Since
$$
-nR\le f_n^{(R)}\le S_nu,
$$
these functions are real and integrable, and their integrals are at least $-nR$. Thus (A.1) applies with $N=R$, giving invariant integrable limits $g_R$ and
$$
\int g_R\,dm=\inf_{n\ge1}\frac1n\int f_n^{(R)}\,dm.
$$

Take a common conull set of convergence and invariance for all $R$. Since $f_n^{(R)}/n=\max(f_n/n,-R)$, the limits decrease with $R$ and $g_R\ge-R$. Put $g=\inf_R g_R$, taking finite measurable representatives of the $g_R$ on exceptional sets. Then $g$ is measurable and invariant almost everywhere, and $g^+\le g_1^+\in L^1(m)$. At a point where some $g_R>-R$, the corresponding normalized truncation eventually exceeds $-R$, so $f_n/n$ itself converges to $g_R$. Every larger cutoff then gives the same limit, hence $g=g_R$ there. Otherwise $g_R=-R$ for every $R$, so $\limsup_n f_n/n\le-R$ for every $R$ and $f_n/n\to-\infty=g$.

Apply monotone convergence to $g_1-g_R\uparrow g_1-g$ almost everywhere and, for fixed $n$, to $f_n^{(1)}-f_n^{(R)}\uparrow f_n^{(1)}-f_n$. Both upper bounds $g_1$ and $f_n^{(1)}$ are integrable. Consequently
$$
\int g\,dm
=\inf_R\int g_R\,dm
=\inf_R\inf_n\frac1n\int f_n^{(R)}\,dm
=\inf_n\inf_R\frac1n\int f_n^{(R)}\,dm
=\inf_n\frac1n\int f_n\,dm,
$$
where both double infima range over the same pairs. This allows $\int g\,dm=-\infty$.

Finally $b_n=\int f_n\,dm$ is well defined in $[-\infty,\infty)$ since $f_n^+\le S_nu$. Subadditivity and measure preservation give $b_{n+k}\le b_n+b_k$. If $b_k=-\infty$ then $b_n=-\infty$ for all $n\ge k$. Otherwise, when every $b_n$ is finite, Fekete's lemma for real subadditive sequences gives $\lim_n b_n/n=\inf_n b_n/n$, even if the infimum is $-\infty$. This proves all conclusions of Theorem 10.1 with $f=g$.

**Independent check for the truncations.** In fact only the almost sure convergence assertion for **nonpositive integrable** subadditive sequences with linearly bounded $L^1$ norms is needed. Write $S_nu=\sum_{i=0}^{n-1}u\circ T^i$ and $u=f_1^+$. On a common conull set (intersect also all forward preimages), $-nR\le f_n^{(R)}\le S_nu$. Subtracting $S_nu$ preserves subadditivity and gives exactly those restrictions, with norm at most $n(R+\int u)$. Birkhoff's ergodic theorem for a probability-preserving map gives almost everywhere convergence of $S_nw/n$ to an integrable function of integral $\int w\,dm$ for every $w\in L^1(m)$. Apply it to $u$ and add back this limit. The normalized truncations are uniformly integrable since for any measurable $E$ and $K>0$ their absolute integrals over $E$ are at most
$$
(R+K)m(E)+\int_{\{u>K\}}u\,dm.
$$
Indeed, split $u$ at $K$ and use measure preservation on the tail. For fixed $R$, first make the tail small, then take $m(E)$ small. By Vitali's convergence theorem, uniform integrability and convergence in measure (here implied by almost everywhere convergence on a probability space) give $L^1$ convergence and Remark (2) gives the integral formula. Subadditivity with first block of length one gives $g_R\le g_R\circ T$, hence equality by preservation of integrals.

Here is a direct check of the needed convergence. Put $h_n=f_n^{(R)}-S_nu$ and $a=\liminf h_n/n$. By Birkhoff, $-R-\lim S_nu/n\le a\le0$ almost everywhere, so $a$ is integrable. Again $a\le a\circ T$ gives invariance. For rational $\epsilon>0$ let $E_k$ consist of points where no $1\le j\le k$ satisfies $h_j\le j(a+\epsilon)$. These sets decrease to a null set. Tile the first $n$ iterates greedily while at least $k$ remain, taking such a block at each good start and one step at each bad start. On bad steps and the final remainder use $h_j\le0$. By subadditivity and invariance,
$$
h_n\le n(a+\epsilon)+|a|(S_n1_{E_k}+k).
$$
The Birkhoff limits of $S_n1_{E_k}/n$ decrease to zero almost everywhere since their integrals are $m(E_k)\to0$. Taking the upper limit in $n$, then letting $k\to\infty$ and $\epsilon\downarrow0$, proves convergence. All these choices are countable.
