# National Wildlife Biodiversity Data Pipeline

A biodiversity data analysis project using GBIF wildlife occurrence data from India for 2024.

## Project Overview

This project demonstrates a simple data pipeline using Python, DuckDB, SQL, Parquet, Pandas and Matplotlib.

The dataset contains approximately 12 million wildlife occurrence records.

## Workflow

GBIF Wildlife Data
→ Python + DuckDB ETL
→ Clean Parquet Dataset
→ DuckDB + SQL Analysis
→ Pandas DataFrames
→ Matplotlib Visualizations

## ETL Process

The pipeline:

1. Reads the raw wildlife CSV data.
2. Selects relevant taxonomic and geographic fields.
3. Removes records where species information is missing.
4. Stores the cleaned data as a compressed Parquet file using ZSTD.

## Analysis

The project calculates:

- Total wildlife records
- Number of unique species
- Top 10 most recorded species
- Species richness by phylum
- Species occurrence contribution

## Visualizations

### Top 10 Most Recorded Species

![Top 10 Species](charts/top_10_species.png)

### Species Richness by Phylum

![Species Richness](charts/species_richness_by_phylum.png)

### Species Occurrence Contribution

![Occurrence Contribution](charts/species_occurrence_contribution.png)

## Technologies Used

- Python
- DuckDB
- SQL
- Pandas
- Matplotlib
- Parquet
- ZSTD compression

## Project Structure

```text
national-wildlife-pipeline/
├── charts/
├── etl_pipeline.py
├── analysis.py
├── visualize.py
├── requirements.txt
├── README.md
└── .gitignore