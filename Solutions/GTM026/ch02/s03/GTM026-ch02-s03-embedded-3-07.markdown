# Chapter 2, Section 3, 3.7 Constructions in Struct(K).

**Label:** 3.7 Constructions in Struct(K).

[Source, lines 94–101](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch02-s03-objects-with-structure.tex#L94)

**Status:** Solved

For a family $\mathcal C_i$ over $\mathcal K$ give $K$ structures $(s_i)$ with $s_i\in\mathcal C_i(K)$ and declare a base map admissible precisely when it is admissible in every coordinate. Identities and composition are coordinatewise. For an isomorphism of base objects, transport each target structure uniquely in its own category. The resulting tuple is the unique transported structure, so this is an object of $\operatorname{Struct}(\mathcal K)$.

The coordinate projections are functors over the base. Given functors $H_i:\mathcal D\to\mathcal C_i$ over the base, define $H$ to send a structure $d$ over $K$ to the tuple $(H_i d)_i$ and each arrow to its underlying base arrow. It is admissible in every coordinate since the $H_i$ are functors. This is the unique functor with all those projections, because both its object tuples and its underlying arrows are forced. The empty product has one structure over each base object and every base map admissible, giving the terminal object.

A full replete subcategory inherits the structure axioms: transporting a structure in it along a base isomorphism produces an isomorphic object in the ambient category, hence an object of the subcategory by repleteness. Fullness supplies the arrows in both directions and the ambient uniqueness remains valid.
