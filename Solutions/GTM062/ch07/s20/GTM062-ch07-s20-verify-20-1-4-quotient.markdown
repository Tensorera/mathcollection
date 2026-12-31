# 20.1.4. Theorem (Carter). Carter subgroups in the quotient.

**Label:** 20.1.4. Theorem (Carter). Carter subgroups in the quotient.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss01-hall-and-carter-subgroups.tex#L76)

**Status:** Solved

Let $K$ be a Carter subgroup of $G$ and $A$ the minimal normal subgroup used in the induction. Put $L=KA$. The quotient $L/A\cong K/(K\cap A)$ is nilpotent. To prove self-normalization it suffices to prove $N_G(L)=L$, because $A\trianglelefteq G$.

If $L=G$ this is automatic. Otherwise take $g\in N_G(L)$. Both $K$ and $K^g$ lie in $L$, and both are Carter subgroups there. Indeed they are nilpotent and their normalizers in $L$ are their normalizers in $G$ intersected with $L$, giving $K$ and $K^g$ respectively. Since $|L|<|G|$, inductive Carter conjugacy in $L$ gives $a\in L$ with $K^g=K^a$. Thus $ga^{-1}\in N_G(K)=K\le L$, which forces $g\in L$.

Therefore $L/A$ is self-normalizing in $G/A$ and is a Carter subgroup of that quotient. The argument applies separately to both $K_1$ and $K_2$ in the source.
