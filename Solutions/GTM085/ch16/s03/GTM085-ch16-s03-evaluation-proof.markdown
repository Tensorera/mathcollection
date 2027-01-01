# 16.3.2 Remark (1)

**Label:** 16.3.2 Remark (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L95)

For a bounded translation-commuting linear map $U:C\to C$, define $L(f)=(Uf)(0)$. The Riesz representation theorem gives $L(f)=\int f(y)\,d\nu(y)$ with $\|\nu\|=\|L\|$. Reflect $\nu$ to obtain $\mu(E)=\nu(-E)$. Then

$$Uf(x)=(UT_{-x}f)(0)=\int f(x+y)\,d\nu(y)=\int f(x-y)\,d\mu(y).$$

This is the evaluation method of 16.3.5. It also gives $\|\mu\|=\|L\|\leq\|U\|\leq\|\mu\|$, so the representation is isometric. Testing on characters establishes uniqueness.
