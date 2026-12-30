# GTM176 · Exercise A.23

- **Statement:** [ch12-s12-submanifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s12-submanifolds.tex)
- **Status:** Solved

Let $n=\dim M$, $m=\dim\widetilde M$. Each $p\in M$ has a neighborhood $U_p$ in $\widetilde M$ with slice coordinates $(x^1,\dots,x^m)$ such that $M\cap U_p=\lbrace x^{n+1}=\dots=x^m=0\rbrace$, and we may take the image of $U_p$ to be a cube centered at $0$. Then $f_p(x^1,\dots,x^m)=f(x^1,\dots,x^n,0,\dots,0)$ is a smooth function on $U_p$ with $f_p=f$ on $M\cap U_p$. (The restrictions of $x^1,\dots,x^n$ are smooth coordinates on $M\cap U_p$.)

*Neighborhood.* $U=\bigcup_pU_p$ is an open neighborhood of $M$. Let $(\psi_p)$ be a smooth partition of unity on $U$ subordinate to $(U_p)$. $\widetilde f=\sum_p\psi_pf_p$ (each term extended by $0$ outside $U_p$) is a locally finite sum of smooth functions on $U$, and for $q\in M$, $\widetilde f(q)=\sum_p\psi_p(q)f(q)=f(q)$.

*$M$ closed.* The sets $U_p$, $p\in M$, and $U_0=\widetilde M\setminus M$ form an open cover of $\widetilde M$. With a subordinate partition of unity $\lbrace \psi_p\rbrace \cup\lbrace \psi_0\rbrace$ define $\widetilde f=\sum_{p\in M}\psi_pf_p$ on $\widetilde M$. On $M$, $\psi_0=0$ and $\sum_p\psi_p=1$, so $\widetilde f|_ M=f$. $\blacksquare$
