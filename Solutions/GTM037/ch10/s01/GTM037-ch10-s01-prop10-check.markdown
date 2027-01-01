# Proposition 10.10. — Verification of term coding

**Label:** Proposition 10.10.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L235)

**Status:** Solved

Each fixed $\mathrm{Con}_m$ is recursive by finite composition of concatenation. The displayed recursion in 10.8 defines recursive $\mathrm{Con}'$, and evaluating it at the last index gives $\mathrm{Con}''(x)=\mathrm{Con}'(x,\ell x)$. The source mixes $x,y$ in this last definition.

Here is a bounded version of the proposed test. Reject invalid or empty expression codes. For a word of code $x$ and length $N$, use $B=p_N^{xN}$, with primes indexed from zero. Every contiguous subword has code at most $x$, since moving its exponents to the initial primes can only decrease the product. A postorder listing of the term tree has at most $N$ entries, each a subword code. Consequently encoding these entries as successive positive prime exponents gives a number at most $B$. The same bound works for every list of argument codes.

Search for such a list ending in $x$. At each position require either a singleton variable code, a singleton nullary operation code, or a positive-arity operation symbol followed, by coded concatenation, by exactly its arity many earlier entries in the specified argument order. For the last case search for the argument list up to $B$. Restrict lists to at most $N$ positive entries with no gaps. Symbol tests and ranks are recursive on their coded domains by 10.2. Test a variable by membership of its symbol code in $\operatorname{Rng}(g\circ v)$.

A successful list is a construction in 10.9, and postorder traversal supplies such a list for each term. Thus the test decides termhood. The printed bound using the last index in place of length fails for a one-symbol expression, and the printed bound on a variable's index need not hold for an arbitrary effective symbol numbering. The length bound and range test above remove both defects.
