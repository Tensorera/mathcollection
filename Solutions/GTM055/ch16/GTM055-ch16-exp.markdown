# Chapter 16 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L140-L148)

**Status:** Solved

(i) Adding a member of $L^a$ does not change evaluation on $L$. Each nonzero $x\in L$ is detected by some $y\in F$, and each nonzero coset has a representative nonvanishing on $L$. Thus the pairing separates both sides. Its coordinates are exactly the restrictions to $L$ of the weak coordinates on $E$, proving equality of topologies.

(ii) Evaluation by $L^a$ descends to $E/L$ and separates nonzero members of $L^a$. Its common kernel on the quotient is ${}^a(L^a)/L=\overline L^{\sigma(E,F)}/L$ by separation. Thus the pairing is dual exactly for weakly closed $L$. In this case the quotient topology makes every descended coordinate continuous.

For the reverse inclusion let $U$ be defined by $|\langle x,y_i\rangle|<\varepsilon$ for finitely many $y_i$. Choose a finite-dimensional complement $D$ of $L^a$ in $L^a+\operatorname{span}\{y_i\}$ and write $y_i=w_i+z_i$ with $w_i\in L^a$, $z_i\in D$. Evaluations by $L$ fill $D^*$, since a proper image would be annihilated by a nonzero member of $D\cap L^a$. For each $x$ choose $v_x\in L$ agreeing with $x$ on $D$. Then $\langle x-v_x,y_i\rangle=\langle x,w_i\rangle$. Hence the quotient weak neighborhood given by the $w_i$ and $\varepsilon$ lies in $\pi(U)$. These images form a quotient neighborhood base, proving equality.

(iii) Put $N={}^aM$. The descended pairing separates $E/N$ by definition of $N$, and separates $M$ by the original duality. Since $N$ is weakly closed, (ii) gives the quotient topology $\sigma(E/N,N^a)$. Here $N^a=\overline M^{\sigma(F,E)}$. The topology $\sigma(E/N,M)$ has continuous dual exactly $M$, by finite-coordinate factorization. The two topologies therefore coincide precisely when $M=N^a$, equivalently when $M$ is weakly closed.
