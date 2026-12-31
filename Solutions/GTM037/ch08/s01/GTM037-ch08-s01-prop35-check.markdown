# Proposition 8.35.

**Label:** Proposition 8.35.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L664) · [Iterated connectives](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L658)

**Status:** Solved

The last recurrence of Definition 8.34 prints $i\le i+1$ on the left. Its intended upper bound is $j+1$, consistently with the right side and the conjunction recurrence.

Fix a model $f$ and write $C_j=\bigwedge_{i\le j}\varphi_i$ and $D_j=\bigvee_{i\le j}\varphi_i$. At $j=0$ both expressions are $\varphi_0$, giving the two assertions.

Suppose the assertions hold at $j$ and $j+1<m$. The conjunction $C_{j+1}=C_j\wedge\varphi_{j+1}$ is true exactly when $C_j$ and $\varphi_{j+1}$ are both true. By induction this says every $\varphi_i$ with $i\le j+1$ is true. Likewise $D_{j+1}=D_j\vee\varphi_{j+1}$ is true exactly when $D_j$ is true or $\varphi_{j+1}$ is true. By induction that is equivalent to existence of a true operand among indices through $j+1$. This establishes (i) and (ii) simultaneously for all permitted $j$.
