# GTM164 · Exercise A.13

- **Statement:** [back01-s11-a-10-exercises.tex](../../../ConvertedLatex%28EN%29/GTM164/chapters/back01-s11-a-10-exercises.tex)
- **Status:** Solved

Classify the $a$, $1\leq a\leq q$, by $(a,q)=\frac qd$, $d\mid q$. $a=\frac qdb$ with $1\leq b\leq d$, $(b,d)=1$, and $e(\frac{an}q)=e(\frac{bn}d)$. So $f_q(n)=\sum_{d\mid q}\sum_{(b,d)=1}e(\frac{bn}d)=\sum_{d\mid q}c_d(n)$.

$f_q(n)=q$ if $q\mid n$ and $0$ otherwise (geometric sum). By Möbius inversion in the variable $q$

```math
c_q(n)=\sum_{d\mid q}\mu\Big(\frac qd\Big)f_d(n)=\sum_{d\mid(q,n)}\mu\Big(\frac qd\Big)d.\ \blacksquare
```
