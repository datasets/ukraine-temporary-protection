Almost five years after Russia's full-scale invasion, the number of Ukrainians living under temporary protection in the EU is not falling. It reached a new high of 4.4 million in August 2026, up from 3.6 million in August 2022, the first month with an EU total. Germany hosts the most, 1.27 million; Czechia hosts the most for its size, 36 for every 1,000 residents. This dataset gives the number of people under temporary protection in each EU country and in Iceland, Liechtenstein, Norway and Switzerland, at the end of every month since March 2022, from Eurostat.

## What stands out

- **4.3 million Ukrainians were under protection in the EU in September 2026**, the latest month with an EU total, just below August's record of 4.4 million.
- **Germany overtook Poland.** Poland hosted 1.33 million in August 2022 and 850,000 in October 2026; Germany went from 680,000 to 1.27 million over the same span.
- **The highest shares are in Central Europe**: Czechia (36 per 1,000 residents), Slovakia (28), Cyprus (28) and Poland (23). The EU average is about 10 per 1,000.

## Data

- `data/latest.csv`: for each country, the latest month reported (mostly September or October 2026), Ukrainians under temporary protection, the population on 1 January 2025 and Ukrainians per 1,000 residents.
- `data/monthly.csv`: the number at the end of each month by host country, for Ukrainian citizens and for all citizenships (about 98% are Ukrainian; the rest are other people who fled Ukraine), since March 2022.

Temporary protection is the EU status given to people fleeing the war in Ukraine since March 2022, extended to March 2027. The figures count people holding the status at the end of each month, not arrivals; countries report with a delay, so the latest month has fewer countries and no EU total, and some countries started reporting later in 2022. Ukrainians who hold other residence permits, or who live in the UK, Moldova or elsewhere, are not included. Per-1,000 rates use Eurostat's population on 1 January 2025.

## Source and licence

Eurostat, [Beneficiaries of temporary protection at the end of the month by citizenship, age and sex](https://ec.europa.eu/eurostat/databrowser/view/migr_asytpsm/default/table) (migr_asytpsm) and [Population on 1 January](https://ec.europa.eu/eurostat/databrowser/view/demo_pjan/default/table) (demo_pjan). Eurostat data may be reused under [CC BY 4.0](https://ec.europa.eu/eurostat/about-us/policies/copyright). Please credit Eurostat.

## Upkeep

Updated monthly. A scheduled job (`scripts/build.py`) fetches the Eurostat tables each week, rebuilds the files and commits them when the data has changed, after a data check. The API responses are kept in `archive/`.
