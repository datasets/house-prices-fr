<a className="gh-badge" href="https://datahub.io/core/house-prices-fr"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

Paris home prices nearly quadrupled between 2000 and 2020, after falling by almost a third in the 1990s. This is a house price index for Paris going back to 1200, from Jacques Friggit's long-run series for the French environment ministry (CGEDD).

## Data

This is a frozen snapshot and is no longer updated: both IGEDD source files are fixed historical series (1200–2012 and 1840–2020) that are not revised. Years 1200–1839 come from the older deflated series and 1840–2020 from the newer nominal IGEDD series (€, base 2000), so values are not comparable across the 1839/1840 junction.


The data comes from the public cgedd's website : http://www.cgedd.developpement-durable.gouv.fr/prix-immobilier-evolution-a-long-terme-a1048.html.


The main sources of these indices of home prices in Paris are:
* Georges d’Avenel, “Histoire économique de la propriété, des salaries, des denrées et de tous les prix en général depuis l’an 1200 jusqu’en l’an 1800”, Imprimerie Nationale and Ernest Leroux, Paris, 1894-1912,
* Gaston Duon, "Documents sur le problème du logement", Ministère de l'Economie, Études Économiques, 1946, n°1, pages 1-165,
* Jacques Friggit, "Comparing Four Secular Home Price Indices", June 2008, CGPC, Ministère de l'écologie, du développement durable et de l'aménagement du territoire
* Notaries' databases
* Indices Notaires-INSEE

The indices in nominal currency have been deflated by a consumer price index computed by splicing the following sources:
* Years 1200-1790: D'Avenel's index of the purchasing power of silver
* Years 1790-1798: Villa (CEPII) index of the average price of cereals
* Years 1798-18210: "Essai sur les mouvements des revenus et l’activité économique en France de 1789 à 1820", A. Chabert, Librairie de Médicis, 1949.
* Years 1820-1913: Lévy-Leboyer M. et Bourguignon F., «L’Économie Française au XIXème siècle, analyse macroéconomique», M. Lévy-Leboyer et F. Bourguignon, Économica, 1985.
* 1913-2005: INSEE

These data has been gathered by Jacques Friggit according to the [method exposed in this paper](http://www.cgedd.developpement-durable.gouv.fr/IMG/doc/house-price-index-Paris-and-others-secular_cle7fed11.doc). Base index 1.0 in year 2000.

Note that this is the aggregation of 3 series of data and gaps are big at junctions.


## License

TBD
