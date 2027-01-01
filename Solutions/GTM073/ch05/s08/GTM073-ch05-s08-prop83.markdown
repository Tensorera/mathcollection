# Proposition 8.3.

**Label:** Proposition 8.3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s04-ss08-cyclotomic-extensions.tex#L73-L109)

(i) Write $g_n=hf$ with $h$ a monic irreducible factor over $\mathbf Q$. Proposition 8.2 and Gauss's lemma give $h,f\in\mathbf Z[T]$. Choose a root $\zeta$ of $h$. It is primitive of order $n$. For a prime $p\nmid n$, $\zeta^p$ is also primitive. Suppose $h(\zeta^p)\ne0$. Then $f(\zeta^p)=0$, so $h(T)$ divides $f(T^p)$ over $\mathbf Q$. Since $h$ is monic, polynomial division gives an integral quotient.

Reducing modulo $p$ yields $\bar h\mid\bar f(T^p)=\bar f(T)^p$. Any irreducible factor of the positive-degree monic $\bar h$ therefore divides $\bar f$. But $hf$ divides $T^n-1$ integrally, so the reduction of $T^n-1$ would have a repeated irreducible factor. This contradicts coprimality with $nT^{n-1}$ modulo $p$. Thus $h(\zeta^p)=0$. The argument applies to any root of $h$, so iterating over prime factors shows that every $\zeta^r$ with $\gcd(r,n)=1$ is a root of $h$. These are all primitive roots, forcing $h=g_n$. For $n=1$ the polynomial is already linear.

(ii) Since $F=\mathbf Q(\zeta)$ and $g_n$ is the minimal polynomial of $\zeta$, its degree is $[F:\mathbf Q]=\varphi(n)$.

(iii) The injection of Theorem 8.1 into $(\mathbf Z/n\mathbf Z)^\times$ is between finite groups of the same order $\varphi(n)$, hence is an isomorphism.
