# GTM176 · Problem 2-17

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** In the convention of the book (determinant convention) for covectors

```math
\omega^1\wedge\dots\wedge\omega^k=\sum_{\sigma\in S_k}(\mathop{\mathrm{sgn}}\sigma)\,\omega^{\sigma(1)}\otimes\dots\otimes\omega^{\sigma(k)} .
```

Hence by (2.15)

```math
\langle\langle\omega^1\wedge\dots\wedge\omega^k,\eta^1\wedge\dots\wedge\eta^k\rangle\rangle=\sum_{\sigma,\tau}\mathop{\mathrm{sgn}}(\sigma)\mathop{\mathrm{sgn}}(\tau)\prod_a\langle\omega^{\sigma(a)},\eta^{\tau(a)}\rangle .
```

For fixed $\sigma$ put $\rho=\tau\sigma^{-1}$; the product is $\prod_b\langle\omega^b,\eta^{\rho(b)}\rangle$ and the sign is $\mathop{\mathrm{sgn}}\rho$. So the sum over $\tau$ is $\det(\langle\omega^a,\eta^b\rangle)$ for each of the $k!$ permutations $\sigma$. So $\langle\langle\cdot,\cdot\rangle\rangle=k!\langle\cdot,\cdot\rangle$ on products of covectors, and by bilinearity everywhere.

**(b)** In the Alt convention $\omega^1\thinspace \overline\wedge\thinspace \dots\thinspace \overline\wedge\thinspace \omega^k=\frac1{k!}\thinspace \omega^1\wedge\dots\wedge\omega^k$. The inner product of Problem 2-16 is now characterized by (2.26) with $\overline\wedge$ in place of $\wedge$. By (a)

```math
\langle\langle\omega^1\overline\wedge\dots\overline\wedge\,\omega^k,\eta^1\overline\wedge\dots\overline\wedge\,\eta^k\rangle\rangle=\frac1{(k!)^2}\,k!\det(\langle\omega^i,\eta^j\rangle)=\frac1{k!}\langle\omega^1\overline\wedge\dots,\eta^1\overline\wedge\dots\rangle .
```

So $\langle\cdot,\cdot\rangle=k!\thinspace \langle\langle\cdot,\cdot\rangle\rangle$. $\blacksquare$
