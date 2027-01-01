# Theorem 7.4

**Label:** Theorem 7.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L97-L122)

Fix $\varepsilon>0$. Uniform continuity of the identity from $(X,d')$ to $(X,d)$ gives $\eta>0$ such that $d'(u,v)\le\eta$ implies $d(u,v)\le\varepsilon$, after reducing the input tolerance if needed. Applying this at every observation time gives $d'_n(x,y)\le\eta\Rightarrow d_n(x,y)\le\varepsilon$ for every $n$ with the same $\eta$.

Consequently each $(n,\eta)$-spanning set for $K$ in $d'$ is $(n,\varepsilon)$-spanning in $d$. Taking the normalized logarithmic upper limits yields $r(\varepsilon,K,T,d)\le r(\eta,K,T,d')\le h_{d'}(T;K)$. Supremizing over $\varepsilon>0$ gives $h_d(T;K)\le h_{d'}(T;K)$. Uniform continuity of the inverse identity gives the opposite inequality. Since the compact subsets are the same for both metrics, taking their supremum proves $h_d(T)=h_{d'}(T)$.
