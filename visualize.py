import duckdb
import pandas as pd
import matplotlib.pyplot as plt
import os


# Create a folder for our charts
os.makedirs("charts", exist_ok=True)


# Connect to DuckDB
con = duckdb.connect("wildlife.duckdb")


# ==================================================
# 1. TOP 10 MOST RECORDED SPECIES
# ==================================================

result = con.execute("""
    SELECT
        species,
        COUNT(*) AS records
    FROM 'wildlife_clean.parquet'
    WHERE species IS NOT NULL
    GROUP BY species
    ORDER BY records DESC
    LIMIT 10
""").fetchdf()


# Convert the SQL result into a Pandas DataFrame
df_top_species = pd.DataFrame(result)


# Create the chart
plt.figure(figsize=(10, 6))

plt.barh(
    df_top_species["species"][::-1],
    df_top_species["records"][::-1]
)

plt.xlabel("Number of observations")
plt.ylabel("Species")
plt.title("Top 10 Most Recorded Species - India 2024")

plt.tight_layout()

# Save the chart
plt.savefig(
    "charts/top_10_species.png",
    dpi=300
)

plt.close()


# ==================================================
# 2. SPECIES RICHNESS BY PHYLUM
# ==================================================

result = con.execute("""
    SELECT
        phylum,
        COUNT(DISTINCT species) AS species_richness
    FROM 'wildlife_clean.parquet'
    WHERE phylum IS NOT NULL
      AND species IS NOT NULL
    GROUP BY phylum
    ORDER BY species_richness DESC
""").fetchdf()


# Convert the SQL result into a Pandas DataFrame
df_phylum = pd.DataFrame(result)


# Create the chart
plt.figure(figsize=(10, 6))

plt.bar(
    df_phylum["phylum"],
    df_phylum["species_richness"]
)

plt.xlabel("Phylum")
plt.ylabel("Number of unique species")
plt.title("Species Richness by Phylum - India 2024")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

# Save the chart
plt.savefig(
    "charts/species_richness_by_phylum.png",
    dpi=300
)

plt.close()


# ==================================================
# 3. SPECIES OCCURRENCE CONTRIBUTION
# ==================================================

result = con.execute("""
    SELECT
        species,
        COUNT(*) AS records,
        ROUND(
            100.0 * COUNT(*) /
            (SELECT COUNT(*) FROM 'wildlife_clean.parquet'),
            2
        ) AS percentage_of_records
    FROM 'wildlife_clean.parquet'
    WHERE species IS NOT NULL
    GROUP BY species
    ORDER BY records DESC
    LIMIT 15
""").fetchdf()


# Convert the SQL result into a Pandas DataFrame
df_contribution = pd.DataFrame(result)


# Create the chart
plt.figure(figsize=(10, 7))

plt.barh(
    df_contribution["species"][::-1],
    df_contribution["percentage_of_records"][::-1]
)

plt.xlabel("Share of total observations (%)")
plt.ylabel("Species")
plt.title("Species Occurrence Contribution - India 2024")

plt.tight_layout()

# Save the chart
plt.savefig(
    "charts/species_occurrence_contribution.png",
    dpi=300
)

plt.close()


# ==================================================
# CLOSE DATABASE CONNECTION
# ==================================================

con.close()


print("Visualization complete!")
print("Charts saved in the 'charts' folder.")