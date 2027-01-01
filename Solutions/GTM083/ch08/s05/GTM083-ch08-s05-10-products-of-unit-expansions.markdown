# 8.10

**Label:** 8.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch08-s05-ex01-exercises.tex#L91)

## Solution

Normalize $v_\lambda(\lambda)=1$ and put $e=(p-1)/2$, so $v_\lambda(p)=e$. Write $\eta_i=a_i(1+y_i)$ with $v_\lambda(y_i)=c_i\ge1$. For $y$ of positive valuation $c$, the binomial expansion gives

$$v_\lambda((1+y)^p-1)=e+c.$$

Indeed the linear term has this valuation, the intermediate terms have at least $e+2c$, and the last has $pc>e+c$ because $(p-1)c>e$. Raising to a power prime to $p$ preserves $c$ by the same expansion, and inversion preserves it because $(1+y)^{-1}-1=-y/(1+y)$. Therefore for $g_i\ne0$ we have $(1+y_i)^{g_i}=1+z_i$ with $v_\lambda(z_i)=c_i+e v_p(g_i)$.

These valuations are distinct modulo $e$, so a unique one realizes their minimum $c$. In $\prod_i(1+z_i)-1$, that term is the only one of valuation $c$. Its leading residue is nonzero in $\mathbb F_p$. Multiplying by the rational $p$-adic unit $\prod_i a_i^{g_i}$ and choosing an integer representative modulo $\lambda^{c+1}$ gives the required $a+b\lambda^c$ with $p\nmid ab$.

## Source note

Zero exponents are omitted, equivalently $v_p(0)=+\infty$. At least one exponent must be nonzero for a finite leading exponent $c$ to exist. The expansions are understood with positive $c_i$, as in §8.4.
