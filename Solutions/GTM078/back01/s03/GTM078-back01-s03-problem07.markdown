# Recent Developments and Open Problems §3 Problem 7

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s03-decidability-questions.tex#L36-L41)

**Label:** Recent Developments and Open Problems §3 Problem 7

**Status:** Partial

The four-variable identity problem is exactly the equality problem for terms representing elements of the free modular lattice on four generators. Indeed the universal mapping property makes equality there equivalent to equality under every assignment into every modular lattice, and renaming handles fewer variables.

There is a semidecision procedure for positive instances. Enumerate equational derivations from the lattice identities and the modular identity $x\vee(y\wedge(x\vee z))=(x\vee y)\wedge(x\vee z)$. Equational completeness guarantees termination for valid identities. For identities refutable in a finite modular lattice, there is also a terminating search through finite operation tables and assignments, checking the defining equations and then the proposed identity.

The three-variable finite free lattice and five-variable undecidability result cited in the source do not decide the four-variable case. A terminating procedure or an undecidability reduction for the specified four-variable problem is not established here.
