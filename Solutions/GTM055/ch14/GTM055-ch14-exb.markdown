# Chapter 14 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L10-L12)

**Status:** Solved

(i) For $f\in(\ell_\infty)^*$ let $a_n=f(e_n)$. Finite-dimensional restriction gives $\sum_{n=0}^m|a_n|\leq\|f\|$, so $a\in\ell_1$. Conversely each such $a$ defines a bounded functional $f_a(x)=\sum_na_nx_n$ of norm $\|a\|_1$, as follows by choosing phases on finite sets. The obstruction is that finite sequences have closure $c_0$ in the sup norm. The restriction determines $f$ only on $c_0$. For instance a Hahn–Banach extension of the ordinary limit on $c$ vanishes on every $e_n$ and takes value one on the constant one sequence. Thus the coefficient map has nontrivial kernel.

(ii) Truncations converge uniformly for $x\in c_0$, proving from the preceding argument that $c_0^*$ is isometrically $\ell_1$. For $x\in c$ put $L=\lim x$ and $e=(1,1,\ldots)$. Decomposition as $(x-Le)+Le$ gives every functional uniquely in the form $f(x)=\sum_na_nx_n+bL$ with $a\in\ell_1$ and $b=f(e)-\sum_na_n$. Its norm is at most $\|a\|_1+|b|$. For the reverse bound choose $|x_n|=1$ making $a_nx_n=|a_n|$ through index $m$, and choose all later entries equal to a unit scalar $u$ with $bu=|b|$. Then $|f(x)|\geq\sum_{n\leq m}|a_n|+|b|-\sum_{n>m}|a_n|$. Letting $m\to\infty$ proves equality. Hence $c^*$ is isometrically $\ell_1\oplus_1\mathbb C$.
