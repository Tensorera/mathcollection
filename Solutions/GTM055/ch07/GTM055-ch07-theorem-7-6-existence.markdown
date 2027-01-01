# Chapter 7 · Theorem 7.6. Construction of the integral

**Label:** Theorem 7.6.

[Embedded construction prompt](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L347-L355) · [Integral axioms](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L155-L171) · [Simple approximation](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L494-L506)

**Status:** Solved

Let $\mu$ be any measure on $(X,\mathbf S)$. For a nonnegative measurable simple function $s=\sum_j a_j\chi_{E_j}$ with disjoint measurable level sets and positive coefficients, set $I(s)=\sum_j a_j\mu(E_j)$, with empty sum zero. Refining two finite measurable partitions to their common intersections and using finite additivity proves independence of the representation, monotonicity, additivity and nonnegative homogeneity for simple functions. Zero coefficients contribute zero, including on sets of infinite measure.

For any nonnegative measurable extended real function $u$ define

```math
I(u)=\sup\{I(s):0\le s\le u,\ s\text{ measurable and simple}\}.
```

This agrees with the simple definition and is monotone. If $u_n\uparrow u$, then $I(u_n)\uparrow I(u)$. To prove the nontrivial inequality, fix a simple $0\le s\le u$ and $0<c<1$. The sets $A_n=\{u_n\ge cs\}$ increase to $X$, since the inequality eventually holds wherever $s>0$ and always holds where $s=0$. Thus $I(u_n)\ge cI(s\chi_{A_n})$, and continuity from below of the measure on each of the finitely many level sets gives $\lim_n I(u_n)\ge cI(s)$. Let $c\uparrow1$ and take the supremum over $s$. This proves monotone convergence, also for infinite integrals.

Every nonnegative measurable $u$ is the increasing limit of finite-valued simple functions $2^{-n}\lfloor2^n\min(u,n)\rfloor$, interpreting the truncation of $+\infty$ as $n$. Apply monotone convergence to such approximations of $u,v$ and their sums. The simple-function laws then give $I(u+v)=I(u)+I(v)$ and $I(au)=aI(u)$ for $a\ge0$. These laws also imply Fatou's inequality for nonnegative $u_n$, since $v_N=\inf_{n\ge N}u_n$ increases to $\liminf_nu_n$ and $I(v_N)\le\inf_{n\ge N}I(u_n)$.

Define $\mathcal L$ to be the everywhere finite measurable complex functions with $I(|f|)<\infty$. The triangle inequality and the preceding laws make it a vector space. For real $f\in\mathcal L$ put $L(f)=I(f^+)-I(f^-)$, and for complex $f=u+iv$ set $L(f)=L(u)+iL(v)$. These values are finite by domination. For real $f,g$ the identity $(f+g)^++f^-+g^-=(f+g)^-+f^++g^+$ proves additivity after applying $I$. Positive homogeneity and interchange of the two parts under negation give real linearity. The complex definition then gives complex linearity, including $L(if)=iL(f)$. Positivity on real nonnegative functions gives monotonicity on real integrable functions.

**Axiom (L1).** If $|g|\le|f|$ with $g$ measurable, then $I(|g|)\le I(|f|)<\infty$, so $g\in\mathcal L$. Choose a scalar $a$ of modulus one such that $aL(g)=|L(g)|$, taking $a=1$ when the value is zero. Then $|L(g)|=L(\operatorname{Re}(ag))\le I(|g|)\le I(|f|)=L(|f|)$.

**Axiom (L2).** Suppose $I(|f_m-f_n|)\to0$ as $m,n\to\infty$ and $f_n\to g$ pointwise with finite values. The pointwise limit is measurable by measurability of limits of complex functions. For $\varepsilon>0$ choose $N$ such that the preceding mean distances are below $\varepsilon$ for $m,n\ge N$. For each $n\ge N$, Fatou's inequality gives

```math
I(|g-f_n|)\le\liminf_{m\to\infty}I(|f_m-f_n|)\le\varepsilon.
```

Taking one such $n$ and using $|g|\le|f_n|+|g-f_n|$ proves integrability of $g$. The bound from (L1) gives $|L(g)-L(f_n)|\le I(|g-f_n|)\to0$. This proves (L2).

Finally $I(\chi_E)=\mu(E)$ by the simple definition. Thus $\chi_E$ belongs to $\mathcal L$ exactly when $\mu(E)<\infty$, and then $L(\chi_E)=\mu(E)$. This is precisely (6). Restricting the construction to real functions gives the real integral with the same measure. The measure and uniqueness directions are separately assigned in [Problems 7A and 7B](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L5-L16).
