Türkiye had about 384,000 people in prison at the end of 2024, more than twice as many as Germany and France together. This dataset gives the number of prisoners and the rate per 100,000 people in 37 European countries since 2008, with prison places, women, and people held before trial.

## What stands out

- **Türkiye's rate has almost tripled.** It went from 163 prisoners per 100,000 people in 2009 to 449 in 2024, and has been the highest here since 2016. The EU as a whole has 113, up from a low of 104 in 2020 but below the 121 of 2008.
- **Sweden's has almost doubled since 2016**, from 57 to 106, the fastest rise here in percentage terms.
- **Estonia's has more than halved**, from 273 in 2008 to 119. That is the biggest fall here. By Eurostat's count of places, its prisons are now half empty.
- **France has 129 prisoners for every 100 prison places.** Slovenia has 134 and Türkiye 127.

## Data

- `data/prisoners.csv`: one row per country and year since 2008.
- `data/eu-total.csv`: the 27 EU countries together, added up by DataHub.
- `data/prisoners-1993-2007.csv`: an older Eurostat series. Definitions differ, so do not join the two.

## Caveats

- **Türkiye's count included people on Covid leave.** About 95,000 were on leave but still counted in [February 2022](https://wp.unil.ch/space/files/2024/01/240111_SPACE-I_2022_FinalReport.pdf). From July 2023 that time counted towards their sentences, and those who had finished did not return. That is why the total fell in 2023, says the [Council of Europe](https://wp.unil.ch/space/files/2025/09/250924_rapport-space-i-2024.pdf).
- **Countries do not all count the same people.** All include people held before trial. A [Council of Europe survey](https://wp.unil.ch/space/files/2026/06/260626_rapport-space-i-2025.pdf) for January 2025 found people under electronic monitoring in some totals, including those for Türkiye, Spain, Austria and Hungary. Its Dutch total is 9,900, without youth centres and secure clinics; Eurostat has 11,900.
- **The figures are for one day**, 31 December in most countries, but 1 September in Denmark, 1 October in Sweden, 1 January in Norway, 31 January in Slovenia and Switzerland, and 30 November or 31 March in Germany.
- **Prison places are counted differently too.** Cyprus shows 228 prisoners per 100 places here but 117 in the Council of Europe survey. Liechtenstein has 22 places and sends most long-term prisoners to Austria.
- **"Held before trial" has sudden jumps.** In 2010 Italy's share drops from 46% to 22% and Slovenia's from 21% to 7%; in 2016 Türkiye's rises from 14% to 36%.
- **Bosnia and Herzegovina's figures are doubtful.** Eurostat's total for 2024, about 4,100, is twice the Council of Europe's.
- **The UK and Kosovo are left out.** Eurostat does not allow commercial reuse of data for countries outside the EU, EFTA and the official candidates.

## Source and licence

Eurostat, [Prison and prisoner characteristics](https://ec.europa.eu/eurostat/databrowser/view/crim_pris_age/default/table) (crim_pris_age, crim_pris_cap, crim_pris_tri and crim_pris_pop) and population (demo_pjan), accessed 23 December 2026. Changed by DataHub: countries selected, tables joined, shares and EU total calculated. In some years, mostly 2009 to 2012, Eurostat's total for women leaves out girls (for Portugal in 2016 to 2018, adult women), so we added the two groups. Our shares held before trial for Spain in 2021 to 2023 use its current counts and are about a point below those Eurostat publishes. Eurostat is not responsible for this version.

Eurostat's [copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice) allows reuse of its data if the source is credited, with the exception above. Its editorial content is under CC BY 4.0, the licence named in this package.

Related: [US prison population](https://datahub.io/core/us-prison-population) and [England and Wales prison population](https://datahub.io/core/england-wales-prison-population).

## Upkeep

Updated annually. A job checks Eurostat every month, runs `python3 scripts/build.py` and saves the result if it passes a data check. Figures for 2025 are due in April 2027.
