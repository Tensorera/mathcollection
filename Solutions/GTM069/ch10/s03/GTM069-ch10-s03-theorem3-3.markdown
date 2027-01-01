# GTM069 — Chapter 10, §3, Theorem 3.3

**Label:** Theorem 3.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM069/chapters/ch10-s03-class-numbers-as-products-of-bernoulli-numbers.tex#L127) · [Definition of the slope](../../../../ConvertedLatex%28EN%29/GTM069/chapters/ch10-s03-class-numbers-as-products-of-bernoulli-numbers.tex#L97)

**The statement is false with the unrestricted sum at line 99.**
The finite-factor assertion at line 131 needs qualification. For example, take $K=\mathbf Q$ and $d=1$. Every layer is real, so its odd character set is empty, whereas the displayed full product has $(p-1)p^n/2$ odd characters. The number of omitted factors is unbounded.

Here is the restricted-product argument. Write the character group of $K$ inside $A\times\Psi_\infty$, where $A$ is the character group modulo $dp$ and $\Psi_m$ consists of characters of the cyclotomic direction of order dividing $p^m$. Let $Y$ be its projection to $A$ and let $K\cap\mathbf Q_\infty=\mathbf Q_e$. Then $K_n=K\mathbf Q_{n+e}$, and for large $n$ its character group is $Y\times\Psi_{n+e}$, since all wild components of the finitely many initial characters then lie in $\Psi_{n+e}$. Thus only $\theta$ with $\theta\omega^{-1}\in Y$ occur. For imaginary $K$, the relative class number formula contributes a unit index dividing two and a roots-of-unity factor. Its $p$-valuation is $n+e+1$ if $\omega^{-1}\in Y$ and zero otherwise, exactly accounting for the exceptional branch in the former case. Applying the branch estimates of Theorem 3.1 gives slope $\sum_{\theta\ne1,\ \theta\omega^{-1}\in Y}\lambda(\theta,1)$. For real $K$ the minus quotient is one. Here each branch is taken at its own prime-to-$p$ conductor as in §2. Indeed, for nontrivial $\psi$ the Euler factor at $p$ is one, and the auxiliary factor $1-\theta(c)$ of §2 cancels in (3). By Theorem 2.3 and §1, for large $t$ each character of exact order $p^t$ contributes valuation $\lambda(\theta,1)/\varphi(p^t)$, since $\operatorname{ord}_p(\zeta_{p^t}-1)=1/\varphi(p^t)$. There are $\varphi(p^t)$ such characters. The finitely many lower levels contribute a constant (all odd Bernoulli factors are nonzero by the class number formula), and the shift by $e$ also changes only the constant.

To see that the slopes really differ, take $d=1$, $p=37$ and $\theta=\omega^{32}$. This is even and nontrivial. At $\psi=1$ the character $\omega^{31}$ has conductor $37$, so the constant term of the normalized series in §2 is
$$
B_{1,\omega^{31}}=\frac1{37}\sum_{a=1}^{36}a\omega(a)^{31}.
$$
The normalization does not affect the invariant since $1-\theta(c)$ is a unit for $\theta(c)\ne1$ here. As $a/\omega(a)\in1+37\mathbf Z_{37}$, we have $\omega(a)\equiv a^{37}\pmod{37^2}$. Thus the numerator is zero modulo $1369$ by the following reproducible modular calculation.

```python
assert sum(pow(a, 1148, 1369) for a in range(1, 37)) % 1369 == 0
```

Hence the constant term is divisible by $37$, while Theorem 2.3 gives a unit coefficient. By §1, $\lambda(\omega^{32},1)\ge1$. All summands are nonnegative, so $\lambda(1)>0$, contradicting the identically zero valuation for $K=\mathbf Q$.

Even restricting to imaginary fields, take $K$ to be the degree-four subfield of $\mathbf Q(\mu_{37})$. Its fixing subgroup has order nine and excludes complex conjugation. Here $e=0$ by coprimality and $Y=\langle\omega^9\rangle$ has order four. It omits $\omega^{31}$, of order $36$, so the restricted slope is strictly smaller than $\lambda(1)$. No constant $c'$ can absorb this difference for all sufficiently large $n$.
