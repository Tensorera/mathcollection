# GTM027 · Chapter 2 · G

- **Statement:** [ch02-ex01-problems.tex, G](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch02-ex01-problems.tex)
- **Status:** Solved

Finite unions give common upper indices.

(a) For nonnegative terms use 2.F on increasing sums. A convergent tail is bounded and dominates every sum by adjoining the tail's starting set. Negation handles nonpositive terms.

(b) If sums converge choose finite $E$ beyond which they differ from the limit by less than $1/2$. Then every finite sum off $E$ has magnitude below one by comparing with $E$ after adjoining it. Thus each sign separately has finite sums bounded in magnitude by $1+\sum_E|f|$, giving convergence by (a). Conversely as $F$ grows, its traces on each sign set eventually contain any prescribed finite part. Adding their limiting sums proves convergence and the formula.

(c) Apply (b) and negate the negative restriction. Conversely bounded absolute sums bound each sign separately.

(d) Each $\{|f|\ge1/n\}$ is finite by bounded absolute sums. Their countable union covers the support. The printed hint requires absolute values for negative terms.

(e) On the common directed set finite sums satisfy linearity, which passes to limits by continuity of real linear combinations.

(f) Absolute bounds persist under restriction. Split finite sums on the union by traces as in (b).

(g) Initial segments eventually contain each finite set, hence preserve unordered limits including for absolute values. Conversely bounded ordered absolute sums dominate all finite absolute sums, so apply (a,c).

(h)(i) Rows are summable by (f). For any finite collection of rows the sum of their totals equals the sum on their union by repeated (f). Given $\epsilon>0$, take a finite product subset beyond which sums approximate the total within $\epsilon/2$. Whenever the row collection contains its projection, passing to the limit within that union gives error at most $\epsilon/2$.

(ii) Every finite absolute sum is bounded by $\sum_A |F|$ since each row has constant weak sign. Apply (a,c).

(iii) Index both sets from zero. Start $u_{-1}=0$ and put

```math
f(n,n)=G(n)-u_{n-1},\qquad f(n,n+1)=u_n=F(n)-f(n,n),
```

zero elsewhere. The two entries per row and at most two per column give the prescribed totals. Choose $F=0$ and $G$ supported at zero with value one. Both iterations exist and disagree, excluding summability by (i) in both orders.
