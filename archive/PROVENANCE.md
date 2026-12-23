# Provenance

Retrieved 23 December 2026 with User-Agent `DataHub (datahub.io)`. ec.europa.eu's robots.txt does not bar the paths used, and the site shows no terms to accept. The raw files are on disk only, not in git, because they hold figures for countries that Eurostat's reuse permission does not cover for commercial use.

| File | URL | Last updated by Eurostat | sha256 |
|---|---|---|---|
| crim_pris_age.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/crim_pris_age?format=SDMX-CSV | 29/04/26 11:00:00 | c29de23b75c7843927f7f1e3fc948b8af702e57db535da2c4b4e26b65c47d3fe |
| crim_pris_cap.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/crim_pris_cap?format=SDMX-CSV | 29/04/26 11:00:00 | 4d099c9d31f450ceeac795e9ac49cf1dffd1f091964813d06384ba9126b9d0e2 |
| crim_pris_tri.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/crim_pris_tri?format=SDMX-CSV | 29/04/26 11:00:00 | 68c92abdaa1607d4cb4cd4dcdeb2034356af0f2947ecab3bc4b2170b48d593cc |
| crim_pris_pop.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/crim_pris_pop?format=SDMX-CSV | 17/09/15 23:00:00 | 5efc16509e6c249a1ce15c783348b8f87f857d40487f9ec3526e0957bbb7ce2d |
| demo_pjan.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/demo_pjan/A.NR.TOTAL.T.EU27_2020?format=SDMX-CSV | 10/12/26 23:00:00 | c7c3d46fc09b01e36ded42deda41bf968137fe94808bc5960398e2a3b6c7b420 |

## Terms

https://ec.europa.eu/eurostat/help/copyright-notice: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." Editorial content is licensed under CC BY 4.0. Modifications "must be stated clearly to the end user of the information. A disclaimer regarding the non-responsibility of Eurostat shall be included."

Exception, not for commercial reuse: data for countries other than members of the EU, members of EFTA and "official EU acceding and candidate countries".

Kept: the 27 members; Iceland, Liechtenstein, Norway and Switzerland; and the candidates Albania, Bosnia and Herzegovina, Georgia, Moldova, Montenegro, North Macedonia, Serbia, Türkiye and Ukraine (https://enlargement.ec.europa.eu/enlargement-policy/candidate-countries-and-potential-candidates_en, read 23 December 2026). Georgia, Moldova and Ukraine are not in these tables.

Left out: England and Wales, Scotland, Northern Ireland and Kosovo (potential candidate).

## Definitions

Eurostat metadata, https://ec.europa.eu/eurostat/cache/metadata/en/crim_sims.htm, read 23 December 2026:

- Persons held: people held in prisons, penal institutions or correctional institutions on a specified day, which should exclude non-criminal prisoners held for administrative purposes such as immigration status.
- Official prison capacity: "The intended number of places available as of 31 December without overcrowding", without places for immigration detention.
- Reference date 31 December, except Denmark 1 September, Germany "30th November and 31st March", Slovenia 31 January, Sweden 1 October, Norway 1 January, Switzerland 31 January of the following year.
- Rate: per 100,000 residents on 1 January.
- Comparable series starts in 2008. Earlier data "are based on different definitions and cannot be directly compared".
- The page has national notes on offences, police, courts and prison staff, but none on who is counted as a prisoner. No figure in the five tables carries a flag, except in demo_pjan.

Who is counted by country is therefore taken from the Council of Europe's Annual Penal Statistics, SPACE I (University of Lausanne), whose totals match Eurostat's closely for most countries:

- SPACE I 2025, tables 1, 2.1, 3 and 16 (31 January 2025): people under electronic monitoring in the total for Austria 358, Hungary 264, Spain 2,942, Türkiye 1,706. Netherlands 9,930, without 520 people in youth facilities, 1,688 in custodial clinics (TBS) and 432 held under immigration law. Cyprus 116.6 inmates per 100 places (927 places), including 204 people held in police stations. Türkiye 392,456 and 458.1 per 100,000; Sweden 106.1; Estonia 119.5.
- SPACE I 2022, table 1, Türkiye: "As of February 3, 2022, a total of 95,213 convicts are on leave, and are included in the statistics of the prison population, despite being on pandemic leave."
- SPACE I 2024, Türkiye: the July 2023 measure on Covid leave "is the reason for the observed decrease in the total inmate population compared to the previous year".

Liechtenstein: Eurostat notes that longer-term imprisonments are usually carried out in Austrian institutions (note in the data file of https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Prison_occupancy_statistics).

## Changes made

- Codes replaced by country names; tables joined on country and year; rows kept only where there is a total number of prisoners (North Macedonia has none for 2008-2015 and 2018-2021).
- Women: Eurostat's total for women and girls, or adults plus juveniles where the total is smaller than their sum (about 100 country-years, mostly 2009-2012, when the total equals adult women only). For Portugal in 2016-2018 that total holds juveniles only (20, 23 and 25), so adults and juveniles are added instead.
- Occupancy: persons held in crim_pris_cap divided by official capacity. Persons held differ from the total in crim_pris_age in two cases: Estonia 2013 (3,023 against 3,123) and Croatia 2011 (5,084 against 5,064). The total in `prisoners` is from crim_pris_age.
- Share held before trial: held before trial divided by held before trial plus sentenced, Eurostat's method. It equals Eurostat's published share for EU countries except Spain in 2021-2023 (17.5, 17.6 and 18.9), where Eurostat's share does not fit its own current counts. Blank where the number sentenced is missing (Cyprus from 2020).
- EU total: sum of today's 27 members, with a missing country (Belgium 2014 and 2016, Slovenia 2017) at its last available figure. It matches the EU series in Eurostat's article https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Prison_statistics (about 509,000 and 113 per 100,000 in 2024) in every year but 2011 and 2013, where the two cases above make a difference of 20 and 100 people.
