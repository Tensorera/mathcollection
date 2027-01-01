# 8.11

**Label:** 8.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch08-s05-ex01-exercises.tex#L110)

## Solution

Since $p\nmid B_i$, Theorem 5.12 and interpolation give $v_p(L_p(1,\omega^i))=0$. Proposition 8.12 therefore applies already at $N=1$ and yields $v_p(\log_p E_i)=i/(p-1)<1$.

Put $e=(p-1)/2$. The expansion in the question gives $v_p(E_i/a_i-1)=c_i/e$. Since $c_i\ge1$, this is greater than $1/(p-1)$, so the logarithm series preserves this valuation. Also $v_p(\log_p a_i)\ge1$ by Exercise 5.15. Thus

$$c_i/e=v_p(\log_p E_i-\log_p a_i)=i/(p-1).$$

It follows that $c_i=i/2$. This proof does not require an additional restriction on the residue of $c_i$.
