import duckdb
import time

start = time.time()

con = duckdb.connect("wildlife.duckdb")

con.execute("""
    COPY (
        SELECT
            gbifID,
            species,
            kingdom,
            phylum,
            class,
            "order",
            family,
            genus,
            decimalLatitude,
            decimalLongitude,
            eventDate,
            year,
            countryCode
        FROM read_csv_auto(
            'wildlife_data.csv',
            delim='\t',
            header=True
        )
        WHERE species IS NOT NULL
    )
    TO 'wildlife_clean.parquet'
    (FORMAT PARQUET, COMPRESSION ZSTD);
""")

print(f"Done in {time.time() - start:.2f} seconds")

con.close()