import polars as pl

data = {
    "cloneId": [1, 2, 3, 4, 5],
    "cloneCount": [1500, 320, 890, 45, 2100],
    "cloneFraction": [0.31, 0.07, 0.18, 0.01, 0.43],
    "bestVGene": ["IGHV1-2", "IGHV3-23", "IGHV1-2", "IGHV4-34", "IGHV3-23"],
    "bestJGene": ["IGHJ4", "IGHJ6", "IGHJ5", "IGHJ4", "IGHJ4"],
}

df = pl.DataFrame(data)

top_clones = df.sort("cloneCount", descending=True).head(3)
print("Top 3 clonotypes by count:")
print(top_clones)

vgene_summary = df.group_by("bestVGene").agg([
    pl.col("cloneCount").sum().alias("totalCount"),
    pl.col("cloneFraction").sum().alias("totalFraction"),
    pl.len().alias("numClones")
]).sort("totalCount", descending=True)

print("\nSummary by V gene:")
print(vgene_summary)

top_clones.write_csv("top_clones.csv")
print("\nExported top_clones.csv")


