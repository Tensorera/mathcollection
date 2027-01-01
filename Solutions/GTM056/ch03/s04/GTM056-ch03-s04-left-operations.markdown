# Theorem 4.2, verification of the left operations on W

**Label:** Theorem 4.2, verification of the left operations on W

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch04-s04-free-products-of-groups.tex#L72)

**Status:** Solved

Fix $i$ and let $V_i$ consist of the empty word and all reduced words whose first letter belongs to a factor other than $G_i$. Every reduced word $w$ has a unique expression $(a,v)$ with $a\in G_i$ and $v\in V_i$, where the notation omits the initial letter when $a=1$. Indeed, remove the first letter if it is in $G_i$, and otherwise use $a=1$ and $v=w$.

In these coordinates the prescribed operation of $g\in G_i$ is $(a,v)\mapsto(ga,v)$. This includes prepending a letter when $a=1$, combining it with the existing first letter, and cancelling that letter when $ga=1$. It also covers the empty word. Therefore $1(a,v)=(a,v)$ and $g(g'(a,v))=(g(g'a),v)=((gg')a,v)=(gg')(a,v)$. Each operation is invertible with inverse the operation of $g^{-1}$. This verifies all the action identities, including the cancellation cases.
