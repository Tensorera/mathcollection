# Chapter 18 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L128)

**Status:** Solved

For $k=0$ this is Example C. Let $k\ge1$ and $f\in C^{(k)}([a,b])$. Choose polynomials $q_n$ with $\|q_n-f^{(k)}\|_\infty\to0$ by Weierstrass. Write $Vg(x)=\int_a^xg(t)\,dt$ and define

$$p_n(x)=\sum_{j=0}^{k-1}\frac{f^{(j)}(a)}{j!}(x-a)^j+V^kq_n(x).$$

Repeated integration preserves polynomials. The fundamental theorem of calculus gives the identical expression for $f$ with $f^{(k)}$ replacing $q_n$. Consequently $(p_n-f)^{(j)}=V^{k-j}(q_n-f^{(k)})$ for $0\le j\le k$, with $V^0=I$. Repeated integration or induction gives $\|V^mg\|_\infty\le(b-a)^m\|g\|_\infty/m!$. Hence

$$\|p_n-f\|_{(k)}\le\left(\sum_{m=0}^k\frac{(b-a)^m}{m!}\right)\|q_n-f^{(k)}\|_\infty\to0.$$

This proves simultaneous uniform approximation of every derivative through order $k$ in the norm of Problem 11F.
