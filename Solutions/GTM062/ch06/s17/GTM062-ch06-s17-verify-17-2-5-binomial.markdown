# 17.2.5. Theorem. (i) Formula (3).

**Label:** 17.2.5. Theorem. (i) Formula (3).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L72)

**Status:** Solved

Let $a=I+N$ with $N^n=0$. Define $P(m)=\sum_{j=0}^{n-1}\binom mjN^j$ using the polynomial binomial coefficients for every integer $m$. Pascal's identity gives $P(m+1)=P(m)(I+N)$, since the term of degree $n$ in $N$ vanishes. Also $P(0)=I$.

The matrix $I+N$ is invertible, with inverse $I-N+\cdots+(-N)^{n-1}$. Therefore the recurrence determines $P(m)$ both forward and backward from zero, proving $P(m)=a^m$ for negative as well as nonnegative integers. Every entry is a rational polynomial in $m$ and the entries of $a$, of degree at most $n-1$ in $m$.
