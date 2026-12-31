# Chapter VI, §2 — Characterization of real closed fields

**Label:** Chapter VI, §2, verification of the ordered-field characterization of real closed fields

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch06-ex02-exercises.tex#L186)

**Status:** Solved

Necessity is Theorem 5. Conversely suppose $F$ is ordered, every positive element is a square, and every odd-degree polynomial has a root. There is no proper finite odd-degree extension, since a primitive element in such an extension would have an irreducible odd-degree polynomial with a root in $F$. Put $K=F(i)$, $i^2=-1$. Every $a+bi\in K$ is a square. For $b\ne0$ choose $r=\sqrt{a^2+b^2}>|a|$, $u=\sqrt{(r+a)/2}$ and $v=b/(2u)$. Then $v^2=(r-a)/2$ and $(u+iv)^2=a+bi$. For $b=0$ use the square root of $a$ or $i\sqrt{-a}$ according to sign.

For any polynomial over $K$, multiply it by its coefficientwise conjugate and by $X^2+1$ to obtain a polynomial over $F$. Its splitting field $E$ over $F$ is Galois, since the characteristic is zero, and contains $K$. The fixed field of a Sylow $2$-subgroup has odd degree over $F$, hence equals $F$. Thus the Galois group is a $2$-group. If $E\ne K$, the nontrivial $2$-group $\operatorname{Gal}(E/K)$ has an index-two subgroup, giving a quadratic extension of $K$, impossible because all elements of $K$ are squares. Therefore $E=K$ and $K$ is algebraically closed. Since $i\notin F$, the characterization in Theorem 6 gives real closedness.
