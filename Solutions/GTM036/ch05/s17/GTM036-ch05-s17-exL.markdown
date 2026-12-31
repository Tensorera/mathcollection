# GTM036 · 17L

- **Statement:** [ch05-ex02-problems.tex · 17L](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex02-problems.tex)
- **Status:** Solved

Here is a function-space argument proving also the stated generalization. Let $S=\bigcup K_n$ with increasing compact sets and let $h$ be a continuous pointwise closure member. For each $n$ cover $K_n^n$ by the open sets of tuples where a given family function approximates $h$ within $1/n$ at every coordinate. Finite subcovers give a countable list of functions with $h$ in its pointwise closure (pad shorter tuples). Repeat entries infinitely often.

On each $K_n$ map to the countable product of metric targets using this list and $h$. The compact metric image is separable. Lift countable dense sets and unite them to get $D$. Every continuous pointwise cluster of the list is constant on the fibers there, hence factors continuously through each compact image by the compact-to-Hausdorff quotient property. Thus agreement with $h$ on $D$ forces equality everywhere. Choose successive entries converging to $h$ on $D$ by finite tests and repetition. If they fail to converge pointwise, a subsequence outside a fixed open neighborhood of $h$ has a continuous cluster by hypothesis. It agrees on $D$, contradiction. The same selection for a prescribed cluster of a sequence uses arbitrarily late indices instead of repetitions.

Apply this to evaluations on $S=E^*$ with weak-star topology, covered by increasing compact polars of a decreasing countable zero base by Alaoglu. Evaluations are continuous and pointwise convergence is weak convergence. The assumed cluster property transfers directly, proving the claim.
