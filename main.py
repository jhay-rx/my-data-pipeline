import polars as pl
import numpy as np

# 1. Generate 1 million rows of random data
# This is better than downloading a file for your first test
print("Generating data...")
df = pl.DataFrame({
    "id": np.arange(1_000_000),
    "category": np.random.choice(["A", "B", "C"], 1_000_000),
    "value": np.random.randint(1, 1000, 1_000_000)
})

# 2. Perform a "Data Engineering" transformation
# We cast to UInt64 to optimize memory (as we discussed!)
# We filter and group to simulate real work
print("Transforming data...")
result = (
    df.lazy()
    .with_columns(pl.col("id").cast(pl.UInt64))
    .filter(pl.col("value") > 500)
    .group_by("category")
    .agg(pl.col("value").mean().alias("avg_value"))
    .collect()
)

print("\nResult:")
print(result)