# GTM063 · 5.3 · Four-colour problem — plane maps

- **Label:** Four-colour problem — plane maps
- **Statement:** [§3, line 54](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch05-s03-graphs-on-surfaces.tex#L54) and [historical theorem statement](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch05-s03-graphs-on-surfaces.tex#L66)
- **Status:** Solved

Use the four-colour theorem of Appel and Haken in its vertex form, which states that every finite simple planar graph has a proper vertex colouring with at most four colours. The reduction to the map formulation is as follows.

If the drawing is disconnected, add noncrossing bridges between components through common faces until it is connected. These additions leave the countries unchanged. Place a dual vertex in every country and draw one dual edge through each original edge joining its incident countries. This is the usual plane dual, obtained by routing the dual half-edges in each country to a common interior point in boundary order. A bridge gives a loop and repeated adjacencies give parallel edges. Remove loops, which correspond to no pair of distinct countries, and keep just one edge of each parallel family. The remaining simple planar graph has adjacency precisely between distinct countries sharing an edge. Apply the vertex theorem and transfer each dual colour to its country. This proves the requested map assertion using the established four-colour theorem.
