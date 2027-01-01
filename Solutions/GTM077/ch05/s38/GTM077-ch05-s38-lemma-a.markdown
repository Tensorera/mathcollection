# §38 Relative Norms of Numbers and Ideals, Relative Differents and Relative Discriminants

**Label:** §38, Lemma (a)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch05-s38-relative-norms-of-numbers-and-ideals-relative-differents-and-relative.tex#L238-L246) · [Relative different](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch05-s38-relative-norms-of-numbers-and-ideals-relative-differents-and-relative.tex#L173)

Write $O=\mathcal O_k$, $R=O[\theta]$, $m=[K:k]$ and $D=\mathfrak D_k$. The definition of the relative codifferent gives $D^{-1}=\{A\in K:\operatorname{Tr}_{K/k}(A\mathcal O_K)\subseteq O\}$. We prove the assertion for every $A\in D^{-1}$.

Let $\theta_i$ be the distinct conjugates of $\theta$ over $k$ and let $A_i$ be the corresponding conjugates of $A$, with $\theta_1=\theta$. Form $B(X)=\sum_{i=1}^m A_i\Phi(X)/(X-\theta_i)$. The coefficient of each power of $X$ in $\Phi(X)/(X-\theta_i)$ is a polynomial in $\theta_i$ with coefficients in $O$, by synthetic division of the monic integral polynomial $\Phi$. Consequently each coefficient of $B$ is a trace $\operatorname{Tr}_{K/k}(A P(\theta))$ with $P\in O[X]$. These traces are integral by the definition of $D^{-1}$.

At $X=\theta$ every summand except the first vanishes, giving $B(\theta)=A\Phi'(\theta)$. Separability ensures $\Phi'(\theta)\ne0$. Thus $A=B(\theta)/\Phi'(\theta)$ with $B(\theta)\in R$. In particular $(\Phi'(\theta))D^{-1}\subseteq\mathcal O_K$, or $D\mid(\Phi'(\theta))$.

**Source note.** Line 240 calls $A$ an integer. Restricting to $A\in\mathcal O_K$ would not by itself establish the concluding ideal divisibility. The argument proves the stronger statement for all $A$ with $AD$ integral.
