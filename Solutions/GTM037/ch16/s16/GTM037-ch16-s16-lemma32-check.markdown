# Lemma 16.32. — The initial addition graph

**Label:** Lemma 16.32.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L448)

**Status:** Solved

Assume $\Omega x$. We have $\Omega0$ and $U0=\{0\}$. Let $f=\{(0,x)\}$. This set exists by singleton formation and the ordered-pair construction. It is a relation and a function by 16.29, its domain is precisely $\{0\}=U0$, and its initial and terminal pairs are both $(0,x)$. The recursion condition has no instances because there is no $u\in0$.

The empty set satisfies $B$ by 16.17 and satisfies $D$ because its only subset is empty, with empty domain. Applying 16.30 to $f=\operatorname{Op}(0,(0,x))$ gives $Bf\wedge Df$. Thus all witness conditions of 16.31 are satisfied and $\sigma(x,0,x)$ holds.
