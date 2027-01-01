# XVIII.4, locally finite restrictions and their extensions

**Label:** XVIII.4, locally finite restrictions and their extensions

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch18-from-lie-algebras-to-groups.tex#L188-L198)

Let $B=\mathcal U(L)$ and $A=\mathcal U(K)$. A representative functional $g\in B'$ kills a cofinite two-sided ideal $I$. All two-sided translates $u\mapsto g(aub)$ factor through $B/I$, so they span a finite-dimensional space. Their restrictions to $A$ are stable under both operations $f(u)\mapsto f(uk)$ and $f(u)\mapsto f(uh-hu)$, since each operation is a linear combination of translates before restriction. Thus $g|_A$ generates a finite-dimensional $L$-module.

Conversely let $f$ lie in a finite-dimensional $L$-submodule $T\subseteq A'$. The representation extends to $B\to\operatorname{End}(T)$. Its kernel is a cofinite two-sided ideal annihilated by $f^+(b)=(b\cdot f)(1)$, proving $f^+\in B'$. For $a\in A$, repeated use of the $K$-action gives $(a\cdot f)(u)=f(ua)$, so $f^+(a)=f(a)$. For $h\in H$ and $b\in B$, $f^+(hb)=(h\cdot(b\cdot f))(1)=(b\cdot f)(1h-h1)=0$. This proves right $H$-annihilation. Finally PBW gives $B=A\oplus HB$ as vector spaces by ordering $H$ before $K$. A functional killing $HB$ is uniquely determined by its restriction to $A$, so this is the unique extension with that property.
