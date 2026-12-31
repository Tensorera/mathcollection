# Theorem 31.15 — Coherent Boolean decisions

**Label:** Theorem 31.15. — (vi) ⇒ (ii)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L404)

**Status:** Solved

By the product argument giving (3) and Theorem 31.14, $m$ is regular and strong limit. For each $C\subseteq A$ of size $<m$, let $D_C$ be the sign choices $h(x)\in\{x,\neg x\}$ for $x\in C$ whose meet is nonzero. Distributivity gives

$$1=\bigwedge_{x\in C}(x\vee\neg x)=\bigvee_h\bigwedge_{x\in C}h(x),$$

so $D_C$ is nonempty in a nontrivial algebra. Its size is at most $2^{|C|}<m$. Give it the discrete topology and take the ordinary product over all such $C$. The condition that two choices agree on $C\cap E$ is closed, since disagreement is the union of open cylinders specifying incompatible values at one argument. When the larger sign-choice spaces are used, the membership conditions $h_C\in D_C$ and $h_E\in D_E$ are likewise clopen.

Fewer than $m$ coherence conditions involve fewer than $m$ coordinates. Their union has size $<m$ by regularity. A nonzero-meet choice on that union restricts to compatible choices on all relevant coordinates. Product compactness therefore gives a fully coherent family. It determines a global sign decision $h$. Put $U=\{x:h(x)=x\}$. Every collection of fewer than $m$ selected signs has nonzero meet. Thus zero is rejected, exactly one of $x,\neg x$ is accepted, and $x\le y$ with $x$ accepted forces $y$ accepted. For $Z\subseteq U$ of size $<m$, rejecting $\bigwedge Z$ would select its complement together with all of $Z$, having zero meet. Hence $U$ is an $m$-complete ultrafilter.
