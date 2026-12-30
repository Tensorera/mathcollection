# GTM176 · Problem 5-10

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

Let $S=\lbrace q\in M:\varphi(q)=\psi(q),\ d\varphi_q=d\psi_q\rbrace$. $p\in S$, so $S\neq\varnothing$, and $S$ is closed by continuity (it is locally the set where the coordinate expressions and their first derivatives agree). *$S$ is open:* let $q\in S$ and let $U=\exp_q(V)$ be a normal neighborhood of $q$. For $x=\exp_q(v)\in U$, by naturality of the exponential map (Proposition 5.20)

```math
\varphi(x)=\exp_{\varphi(q)}(d\varphi_qv)=\exp_{\psi(q)}(d\psi_qv)=\psi(x).
```

So $\varphi=\psi$ on $U$, hence also $d\varphi=d\psi$ on $U$ and $U\subseteq S$. As $M$ is connected, $S=M$. $\blacksquare$
