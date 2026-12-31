# 5.1.1. Examples. (II). Digits and arithmetic of p-adic integers

**Label:** 5.1.1. Examples. (II). Digits and arithmetic of p-adic integers

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s05-ss01-definitions.tex#L115)

**Status:** Solved

For a compatible sequence choose the representative $r_n$ of its $n$th entry in $[0,p^n-1]$, and set $r_0=0$. Compatibility gives $r_{n+1}=r_n+a_np^n$ for a unique digit $0\le a_n<p$. Thus $r_n=\sum_{j=0}^{n-1}a_jp^j$, proving existence and uniqueness of the expansion. Conversely such truncations always form a compatible sequence.

Addition and multiplication are computed modulo $p^n$ on the first $n$ digits. Replacing any coefficient $c$ in position $j$ by its remainder modulo $p$ and adding the quotient to position $j+1$ preserves the value. Applying this successively from the lowest position computes every finite truncation, hence the entire resulting sequence.

For the displayed base-five examples, the last five digits encode $20134_5=1294$ and $12203_5=928$. Their sum is $2222=32342_5$, and their difference is $366=02431_5$. Their product is $1200832$, which reduces modulo $5^5=3125$ to $832=11312_5$. Thus the three displayed terminal digit strings agree with arithmetic in the residue ring.
