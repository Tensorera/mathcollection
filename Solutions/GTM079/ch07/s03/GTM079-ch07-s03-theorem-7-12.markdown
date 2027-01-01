# Theorem 7.12

**Label:** Theorem 7.12

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L34-L52)

Let $A_j=\{x:x_0=j\}$ for $0\le j<k$. These clopen sets form a generator $\alpha$, since prescribing membership in $A_{i_n}$ after every integer iterate fixes every coordinate $x_n=i_n$. Thus Theorem 7.11(i) applies.

The members of $\bigvee_{i=0}^{n-1}T^{-i}\alpha$ are exactly the cylinders prescribing a word at coordinates $0,\ldots,n-1$. Every word occurs in the full shift, so there are $k^n$ nonempty disjoint members. No member can be omitted from a subcover. Their cover entropy is $\log(k^n)=n\log k$. Hence $h(T)=h(T,\alpha)=\log k$, including the singleton case $k=1$.
