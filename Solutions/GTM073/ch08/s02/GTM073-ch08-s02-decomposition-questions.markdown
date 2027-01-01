# Primary decomposition questions

**Label:** Primary decomposition questions

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch08-s01-ss02-prime-and-primary-ideals.tex#L133)

In a commutative Noetherian ring with identity, every proper ideal admits a reduced primary decomposition. Indeed ACC gives a finite intersection of irreducible ideals by choosing a maximal counterexample and splitting it into two strictly larger ideals. For an irreducible ideal $Q$, pass to $R/Q$. If $ab=0$ there with $a\ne0$, choose $n$ with $\operatorname{ann}(b^n)=\operatorname{ann}(b^{n+1})$ by ACC. An element $z=ra=sb^n$ in $(a)\cap(b^n)$ satisfies $0=bz=sb^{n+1}$, hence $sb^n=0$. Irreducibility of zero now forces $(b^n)=0$. Thus $Q$ is primary, and Theorem 2.13 reduces the decomposition.

For a reduced decomposition $I=\bigcap_i Q_i$, the distinct primes $P_i=\sqrt{Q_i}$ are intrinsic. For $a\notin I$, $\sqrt{(I:a)}=\bigcap_{a\notin Q_i}P_i$, since a component containing $a$ gives colon ideal $R$ and otherwise its colon has radical $P_i$ by primariness. A finite intersection of primes that is prime equals one of them, by the ideal-product criterion. Each $P_i$ occurs by choosing $a$ in all other components but outside $Q_i$. Hence the prime radicals of such colons recover exactly the $P_i$.

For a minimal $P_i$ among these primes, $Q_i=\{a:sa\in I\text{ for some }s\notin P_i\}$. Indeed for every $j\ne i$ choose an element of $P_j\setminus P_i$ and raise it to a power in $Q_j$. Their product is outside $P_i$ and lies in all other components, giving one inclusion. The other follows from $P_i$-primariness. Thus isolated components are unique, while embedded components can vary as Exercise 18 demonstrates. Existence need not hold without Noetherianity. For example, in an infinite product of fields every ideal is radical because each element $a$ satisfies $a=a^2b$ coordinatewise. Thus primary ideals are prime. A finite intersection of prime ideals cannot be zero there, since each prime omits at most one coordinate idempotent and some coordinate idempotent therefore belongs to all of them.
