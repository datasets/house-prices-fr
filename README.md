<a className="gh-badge" href="https://datahub.io/core/house-prices-fr"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

Paris home prices nearly quadrupled between 2000 and 2020, then slipped by about a tenth by 2025; after inflation they nearly tripled, then fell by more than a fifth. A yearly price index for homes in Paris from 1201 to 2025, before and after inflation, from Jacques Friggit's long-run series at the French environment ministry (IGEDD).

## Data

`data/paris.csv` has one row per year from 1201 to 2025 and two indices, both set to 1 in 2000.

- `real price index` is adjusted for inflation throughout. **Use it to compare across centuries.** From 1840 it is the price index divided by the source's consumer price index, and it agrees with the source's own adjusted series for 1840 to 2012 to within 0.2%.
- `price index` is in the money of the time from 1840. Before 1840 the source gives only inflation-adjusted figures, so this column jumps between 1839 and 1840 and must not be read across that point.

The series is pieced together from three sources, with jumps where they meet, in 1790 and 1840. Figures before 1840 are rough and often repeat for years at a time. The source marks its latest figures as provisional.

## Where the figures come from

Both files are on the [IGEDD page on long-run home prices](https://www.igedd.developpement-durable.gouv.fr/prix-immobilier-evolution-a-long-terme-a1048.html) (in French): the indices for Paris since 1200 (used for 1201 to 1839) and the long series of yearly values from 1800 to 2025 (used from 1840).

The index was last updated on 26 December 2026. It is not on a timer: `python scripts/update.py` finds the newest edition on that page.

The main sources of these indices of home prices in Paris are:
* Georges d’Avenel, “Histoire économique de la propriété, des salaries, des denrées et de tous les prix en général depuis l’an 1200 jusqu’en l’an 1800”, Imprimerie Nationale and Ernest Leroux, Paris, 1894-1912,
* Gaston Duon, "Documents sur le problème du logement", Ministère de l'Economie, Études Économiques, 1946, n°1, pages 1-165,
* Jacques Friggit, "Comparing Four Secular Home Price Indices", June 2008, CGPC, Ministère de l'écologie, du développement durable et de l'aménagement du territoire
* Notaries' databases
* Indices Notaires-INSEE

The indices in nominal currency have been deflated by a consumer price index computed by splicing the following sources:
* Years 1200-1790: D'Avenel's index of the purchasing power of silver
* Years 1790-1798: Villa (CEPII) index of the average price of cereals
* Years 1798-1820: "Essai sur les mouvements des revenus et l’activité économique en France de 1789 à 1820", A. Chabert, Librairie de Médicis, 1949.
* Years 1820-1913: Lévy-Leboyer M. et Bourguignon F., «L’Économie Française au XIXème siècle, analyse macroéconomique», M. Lévy-Leboyer et F. Bourguignon, Économica, 1985.
* 1913-2005: INSEE

The series were compiled by Jacques Friggit, who explains the method in the notes listed on the IGEDD page.

## Licence

The source allows free use as long as it is named, along with the original source behind each series. This package is offered under the [Public Domain Dedication and License](https://opendatacommons.org/licenses/pddl/1-0/); please still name the source.
