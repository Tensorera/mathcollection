# Chapter 17 · Lemma 17.12.

**Label:** Lemma 17.12.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L720-L756)

**Status:** Solved

Choose increasing finite-measure sets $F_n$ covering the support of $\Phi$ and a countable dense family $v_k$ in $E$. Let $A_n=F_n\cap\{\|\Phi\|\ge1/n\}$. These sets increase and cover every point with $\Phi(x)\ne0$. For each $n$ the measurable sets $G_{k,n}=\{\|\Phi-v_k\|\le1/n\}$ cover $X$. Since $A_n$ has finite measure, choose $m_n$ so that $B_n=A_n\setminus\bigcup_{k\le m_n}G_{k,n}$ has measure at most $2^{-n}$.

On $A_n\setminus B_n$ assign $\Sigma_n(x)=v_k$ using the least $k\le m_n$ with $x\in G_{k,n}$, and set $\Sigma_n=0$ elsewhere. The assignment sets are measurable finite differences. This gives an integrable simple mapping. Where assigned, $\|\Phi-\Sigma_n\|\le1/n\le\|\Phi\|$, hence $\|\Sigma_n\|\le2\|\Phi\|$ everywhere. The limsup of $B_n$ has measure bounded by $\sum_{n\ge N}2^{-n}$ for every $N$, hence zero. Outside it, every nonzero point of $\Phi$ eventually lies in $A_n\setminus B_n$, giving convergence. At zero points the approximations vanish identically.

The disjointification at line 741 must restrict the union to the finitely chosen indices if later indices are removed. Choosing the least index as above avoids that ambiguity.
