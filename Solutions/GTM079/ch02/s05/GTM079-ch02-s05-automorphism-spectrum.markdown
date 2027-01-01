# §2.5 — ergodic automorphisms of compact abelian metric groups

**Label:** §2.5 — ergodic automorphisms of compact abelian metric groups

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s05-spectral-isomorphism.tex#L58-L79)

Let $G$ be nontrivial, compact, metrizable and abelian, and let $A$ be an ergodic automorphism preserving normalized Haar measure. Write the countable dual group $H$ additively and put $B=\widehat A$. Compact metrizability gives a countable topological base generating the Borel sets, hence a countable measure basis also after completion. Since $U_A\gamma=\gamma\circ A=B\gamma$, the Koopman operator permutes the characters. Characters are a complete orthonormal basis by character theory. A nonzero finite $B$-orbit would give an invariant sum of its characters, orthogonal to constants and of positive norm. Thus every nonzero orbit is infinite and has no repetitions.

It remains to prove there are infinitely many such orbits. Suppose first that $H$ contains an element of finite order greater than one. Taking a suitable multiple gives an element $v$ of prime order $p$. In the vector space $H[p]$ over $\mathbb F_p$, the vectors $B^nv$, $n\in\mathbb Z$, are linearly independent. Otherwise a finite relation, shifted to have first and last coefficients nonzero, would make their entire span finite-dimensional by solving for both extreme terms. This would make the orbit finite over the finite field. Independence now shows that $v+B^rv$ for $r=1,2,\ldots$ lie in distinct orbits: equality after translation would identify the two-element index sets $\{n,n+r\}$ and $\{0,s\}$, forcing $n=0$ and $r=s$.

If $H$ is torsion-free, embed it in $H\otimes_{\mathbb Z}\mathbb Q$ and choose $v\ne0$. The integers $n$ for which $B^nv$ is a rational multiple of $v$ form a subgroup $D$ of $\mathbb Z$, and the scalar $c_n$ defined by $B^nv=c_nv$ is a homomorphism $D\to\mathbb Q^\times$. Its image is cyclic, hence every prime occurring in a numerator or denominator of one of its elements belongs to a fixed finite set. Choose infinitely many distinct primes outside this set. If $pv$ and $qv$ for two such primes were in the same orbit, $B^nv=(q/p)v$ for some $n$, which contradicts that restriction on primes. Again there are infinitely many orbits.

Choose one representative from every nonzero orbit. There are countably infinitely many, and their integer iterates together with the trivial character give precisely the basis in Definition 2.9.

For the two-sided shift mentioned on line 79, discard null symbols (almost surely none occurs at any integer time). On the remaining $d$ symbols choose an orthonormal basis $1,e_1,\ldots,e_{d-1}$ for the weighted state space. Use products $\prod_{i\in F}e_{a_i}(x_i)$ for finite $F\subset\mathbb Z$ and $1\le a_i<d$, including the empty product. Independence gives orthonormality, and these products span every finite-coordinate function by the finite tensor product basis theorem. Such functions are dense since cylinders generate the product $\sigma$-algebra. Translation shifts the labelled supports, so every nonempty support has a unique translate with minimum zero. For $d\ge2$ these representatives are countably infinite (use supports $\{0,r\}$ for $r\ge1$), giving Definition 2.9. For $d=1$ only the constant remains.

**Source defect.** The claim on line 79 includes the trivial compact group. Its unique automorphism is ergodic, while its $L^2$ space is one-dimensional and cannot have the infinite family required by Definition 2.9. The assertion holds with the nontriviality qualification proved above.
