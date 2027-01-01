# Proposition 7.14. (ii)

**Label:** Proposition 7.14. (ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss07-nilpotent-and-solvable-groups.tex#L141-L177)

For the requested verification in Case 2(ii), suppose $U=xVx^{-1}$ for subgroups of $G$. Then for every $g\in G$,

$$gUg^{-1}=U\iff (x^{-1}gx)V(x^{-1}gx)^{-1}=V\iff x^{-1}gx\in N_G(V).$$

Consequently $N_G(U)=xN_G(V)x^{-1}$. In particular conjugate subgroups have conjugate normalizers.

Apply this to the notation of Case 2. We have $|G|=mp^r$, $|K|=p^rq^s$, $M=N_G(S)$ of order $m$, and $B$ of order $m$. Since $K\triangleleft G$, the subgroup $BK$ has order divisible by both $m$ and $p^r$. These integers are coprime and their product is $|G|$, hence $BK=G$. The subgroup product formula gives

$$|B\cap K|=\frac{|B||K|}{|G|}=q^s.$$

Thus $B\cap K$ is a Sylow $q$-subgroup of $K$ and equals $xSx^{-1}$ for some $x\in K$. It is normal in $B$ because $K$ is normal in $G$. Therefore

$$B\le N_G(B\cap K)=xN_G(S)x^{-1}=xMx^{-1}.$$

Both sides have order $m$, so equality holds. Every subgroup of order $m$ is consequently conjugate to $M$, establishing the claimed conclusion of this case.

The preceding construction of $M$ also uses two implicit facts. First, the center $C(K)$ is characteristic in $K$ because an automorphism carries elements commuting with every member of $K$ to elements with the same property. Second, if $H\le C(K)$ and $K=HS$, then conjugation by $hs$ on $S$ agrees with conjugation by $s$, making $S$ normal in $K$. These justify the characteristic-subgroup step at line 171.

Source corrections in the surrounding proof are necessary. In the two-case induction, the proper normal subgroup under consideration must be nontrivial to ensure a smaller quotient and avoid the identity subgroup invalidating Case 2 when $n>1$. The cases $m=1$ or $n=1$ are immediate. At line 165 the product formula should read $|HS|=|H||S|/|H\cap S|$, giving $p^rq^s$ as required.
