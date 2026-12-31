# GTM064 · Appendix A · A.2 (1) (closed-ball verification)

- **Label:** A.2 (1) (closed-ball verification)
- **Statement:** [§A.2, line 37](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch11-s02-a-2-baire-s-category-theorem.tex#L37)
- **Status:** Solved

**Source defect.** The claimed relative density in an arbitrary metric closed ball need not hold. Take the complete metric subspace $E=\{0\}\cup[1,2]$ of the real line, $U_n=E\setminus\{1\}$ for every $n$, and the closed ball of center zero and radius one. Each $U_n$ is open dense in $E$, but the ball is $\{0,1\}$ and its intersection with $U_n$ is $\{0\}$, which is not relatively dense.

The density conclusion of Baire's theorem follows with a small change. Given any nonempty open $W\subset E$, start the nested-ball construction with $x_1\in W\cap U_1$ and choose $0<r_1<1$ with $\overline B(x_1,r_1)\subset W\cap U_1$. Inductively choose $x_{n+1}\in B(x_n,r_n)\cap U_{n+1}$ and $0<r_{n+1}<1/(n+1)$ with the next closed ball contained in that open intersection. The centers form a Cauchy sequence, and completeness supplies a limit in every closed ball. It belongs to $W\cap\bigcap_nU_n$. Since $W$ was arbitrary, the intersection is dense.

Alternatively the relative-density verification is valid for the closure of an open ball. Every nonempty relatively open part of that closure meets the open ball and therefore meets each dense open $U_n$ within the ball. The distinction between these two versions of a ball matters in general metric spaces.
