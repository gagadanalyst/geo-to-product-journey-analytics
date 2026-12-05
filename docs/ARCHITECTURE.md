# Architecture

ProductBench is a static website and a lightweight measurement pipeline. It has no application backend, user accounts or server-side database.

## System view

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#EAF8FD","primaryTextColor":"#28343E","primaryBorderColor":"#21B6E8","lineColor":"#21B6E8","secondaryColor":"#E9EEF3","tertiaryColor":"#FFFFFF","fontFamily":"Arial, sans-serif"}}}%%
flowchart TB
    subgraph Web["Static product experience"]
        Astro["Astro + JavaScript"]
        Vendors["Vendor and capability research data"]
        Events["GA4 event instrumentation"]
        Astro --> Vendors
        Astro --> Events
        Events --> GA4["ProductBench GA4 property"]
    end
    subgraph GEO["GEO collection and processing"]
        Prompt["Versioned prompts (11)"]
        Tavily["Tavily Search<br/>search-assisted condition"]
        Providers["Groq · Cloudflare Workers AI · Cohere"]
        JSONL["Raw JSONL<br/>append-only observations"]
        Processor["Python extraction and validation"]
        DuckDB["DuckDB<br/>responses · mentions · URLs · candidate claims"]
        Exporter["Python dashboard exporter"]
        Prompt --> Providers
        Tavily --> Providers
        Providers --> JSONL --> Processor --> DuckDB --> Exporter
    end
    subgraph Reporting["Static reporting snapshots"]
        GEOJSON["GEO dashboard JSON"]
        GA4CSV["GA4 Exploration CSV exports"]
        Importer["Validated GA4 CSV importer"]
        GA4JSON["GA4 dashboard JSON"]
        AstroPages["Astro GEO and website analytics pages"]
        Exporter --> GEOJSON
        GA4 --> GA4CSV --> Importer --> GA4JSON
        GEOJSON --> AstroPages
        GA4JSON --> AstroPages
    end
```

GEO and GA4 meet only in the website presentation layer. GEO prompt results are not joined to visitor events; a prompt mention or model-provided URL is not treated as a visit, impression or conversion.

## Repository map

| Path | Responsibility |
|---|---|
| `product/` | Astro website, comparison UI, static data and analytics pages |
| `collector/prompts/` | Versioned prompt library and shared system prompt |
| `collector/src/` | Provider runner and optional Tavily search context |
| `data_pipeline/src/` | JSONL processing, DuckDB persistence and GEO snapshot export |
| `analytics_engineering/import_ga4_csv.py` | Validates GA4 Exploration exports and creates the website analytics snapshot |
| `analytics_engineering/tests/` | GA4 importer tests |
| `docs/research/` | Vendor research and approved assessment evidence |
| `collected_geo_data/raw/` | Local raw GEO JSONL files; excluded from Git |
| `collected_geo_data/processed/` | Local DuckDB databases and summaries; excluded from Git |
| `docs/` | Methodology, findings, architecture and operational instructions |

## GEO data flow

1. The versioned prompt library supplies the same 11 prompts to each provider.
2. Baseline sends prompts without external search. Search-assisted retrieves up to five Tavily results per prompt and shares that prompt-level result set across all three providers.
3. The collector records provider/model, prompt, run, condition, response, timestamps, status and available request metadata in JSONL.
4. Python processing creates DuckDB response, brand mention, URL, candidate capability claim and search-source records.
5. The exporter publishes aggregate values to `product/src/data/geo-dashboard.json`; raw responses and search snippets are not published.

## Website analytics flow

1. Astro sends defined interaction events to the dedicated ProductBench GA4 property when a measurement ID is configured.
2. A saved GA4 Free-form Exploration is exported as five CSV files: daily performance, acquisition channels, landing pages, devices and countries.
3. The Python importer validates the property, date range, required columns and totals before writing `product/src/data/ga4-dashboard.json`.
4. The static website displays the generated snapshot; it does not connect to GA4 at runtime.

## Deliberate boundaries

- No custom backend, authentication, user accounts or server-side database.
- No dbt project is part of the current execution path; transformations use Python and DuckDB SQL.
- GEO and GA4 are not joined at user or session level.
- Raw GEO data, DuckDB files, GA4 source CSVs and credentials are not committed or exposed to site visitors.
