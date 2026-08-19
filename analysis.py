import duckdb

# Connect to DuckDB
con = duckdb.connect("wildlife.duckdb")


# ==================================================
# 1. TOTAL WILDLIFE RECORDS
# ==================================================

result = con.execute("""
    SELECT COUNT(*) AS total_records
    FROM 'wildlife_clean.parquet'
""").fetchone()

print("Total wildlife records:", result[0])


# ==================================================
# 2. UNIQUE SPECIES
# ==================================================

result = con.execute("""
    SELECT COUNT(DISTINCT species) AS unique_species
    FROM 'wildlife_clean.parquet'
""").fetchone()

print("Unique species:", result[0])


# ==================================================
# 3. TOP 10 MOST RECORDED SPECIES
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
""").fetchall()

print("\nTop 10 most frequently recorded species:")

for species, records in result:
    print(species, "-", records)


# ==================================================
# 4. SPECIES RICHNESS BY PHYLUM
# ECOLOGICAL BIODIVERSITY INDICATOR
# ==================================================

result = con.execute("""
    SELECT
        phylum,
        COUNT(DISTINCT species) AS species_richness,
        COUNT(*) AS total_records
    FROM 'wildlife_clean.parquet'
    WHERE phylum IS NOT NULL
      AND species IS NOT NULL
    GROUP BY phylum
    ORDER BY species_richness DESC
""").fetchall()

print("\nSpecies richness by phylum:")
print("(Ecological biodiversity indicator)")

for phylum, richness, records in result:
    print(
        phylum,
        "- Species:", richness,
        "| Records:", records
    )

# ==================================================
# 5. SPECIES OCCURRENCE CONTRIBUTION
# BIODIVERSITY MONITORING INDICATOR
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
""").fetchall()

print("\nTop 15 species by contribution to observations:")
print("(Biodiversity monitoring indicator)")

for species, records, percentage in result:
    print(
        species,
        "- Records:", records,
        "| Dataset share:", percentage, "%"
    )


# ==================================================
# CLOSE DATABASE CONNECTION
# ==================================================

con.close()