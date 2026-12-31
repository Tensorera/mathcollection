# 14.3.5. Theorem (Nielsen–Schreier). (ii)

**Label:** 14.3.5. Theorem (Nielsen–Schreier). (ii)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss03-subgroups.tex#L107)

**Status:** Solved

Use $\bar g=g\phi$. A signed Schreier expression is $U=t a r^{-1}$ with $a\in X\cup X^{-1}$ and $r=\overline{ta}$. It represents a generator or the inverse of one. If $t$ ends in $a^{-1}$, deleting this letter gives a prefix in $T$ equal to $r$, so $U=1$. If $r$ ends in $a$, its preceding prefix is the representative of $Ht$, namely $t$, again giving $U=1$. Thus every nonidentity expression is reduced as written.

Consider two consecutive nonidentity expressions $U=t a r^{-1}$ and $V=s b q^{-1}$ in a reduced product of formal Schreier generators and their inverses. Cancellation at their interface removes the common initial segment of $r$ and $s$. For the core $a$ to cancel before $b$, the word $s$ would have to start with $ra^{-1}$. This prefix would be in $T$ and represent $Ht$, forcing $t\equiv ra^{-1}$ and $U=1$. For $b$ to cancel first, $r$ would have to start with $sb$, forcing $q\equiv sb$ and $V=1$.

For the two cores to cancel together one needs $r=s$ and $b=a^{-1}$. Then $q=t$ by uniqueness of representatives, making the formal expressions inverse to each other, which is forbidden.

In a product of any length, consider the first cancellation involving a core. Until that point the intervening segments between successive cores can only cancel at their own interfaces. The preceding two-factor argument therefore excludes this first core cancellation. Every core survives, so the reduced product is nonempty. Together with generation from Theorem 14.3.1 this proves freeness.
