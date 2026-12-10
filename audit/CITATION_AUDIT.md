# Live Bibliography Verification & Citation Audit (`audit/CITATION_AUDIT.md`)

**Date:** 2026-12-10  
**Scope:** Full live verification of every entry in `paper/references.bib` (56 entries total; expanded from 13 original entries) against the live arXiv API (`https://export.arxiv.org/api/query`), CrossRef REST API (`https://api.crossref.org/works/`), and primary publication metadata.

---

## 1. Critical Mismatches Caught and Fixed from Original `paper/references.bib`

Auditing the original 13-entry `paper/references.bib` against live arXiv and CrossRef metadata caught **six concrete citation defects**, all of which have been corrected:

| Original Key | Defect Found in Original `references.bib` | Verified Ground Truth (Live arXiv / CrossRef) | Resolution |
| :--- | :--- | :--- | :--- |
| **`KP2015`** | Conflated two distinct papers and gave a wrong PRD volume/page/year: listed Kaloper & Padilla, *"Vacuum Energy Sequestering: The Framework and Its Cosmological Consequences"*, *PRD* **91**, 103516 (2015) with `eprint = 1505.01492`. | (a) `arXiv:1406.0711` is Kaloper & Padilla, *"Vacuum Energy Sequestering: The Framework and Its Cosmological Consequences"*, *Phys. Rev. D* **90**, 084023 (**2014**), DOI `10.1103/PhysRevD.90.084023`.<br>(b) `arXiv:1505.01492` is **Kaloper, Padilla, Stefanyszyn & Zahariade**, *"A Manifestly Local Theory of Vacuum Energy Sequestering"*, *Phys. Rev. Lett.* **116**, 051302 (**2016**), DOI `10.1103/PhysRevLett.116.051302`. | Split cleanly into `KP2014b` (`1406.0711`) and `KPSZ2016` (`1505.01492`), alongside `KP2014a` (`1309.6562`). |
| **`Anselmi2017`** | Paired `eprint = 1703.04584` with the solo-author title/journal of `1704.07728` (*"On the quantum field theory of the gravitational interactions"*, JHEP 06, 086). | (a) `arXiv:1703.04584` is **Anselmi & Piva**, *"A new formulation of Lee-Wick quantum field theory"*, *JHEP* **06** (2017) **066**, DOI `10.1007/JHEP06(2017)066`.<br>(b) `arXiv:1704.07728` is **Anselmi**, *"On the quantum field theory of the gravitational interactions"*, *JHEP* **06** (2017) **086**, DOI `10.1007/JHEP06(2017)086`. | Separated into `AnselmiPiva2017` (`1703.04584`) and `Anselmi2017` (`1704.07728`), and added fakeon papers `Anselmi2018` (`1801.00915`) and `AnselmiPiva2018` (`1806.03605`). |
| **`BramanteGould2019`** | Listed author as **Emily Gould** (wrong given name), omitted journal publication metadata, and merged two distinct 2020 PRD articles into a single 2019 `@article` entry. | Author is **Elizabeth Gould**. Both papers were published in *Phys. Rev. D* **101** (**2020**): `1910.07905` → *PRD* **101**, 084022 (2020), DOI `10.1103/PhysRevD.101.084022`; `1911.04456` → *PRD* **101**, 055007 (2020), DOI `10.1103/PhysRevD.101.055007`. | Fixed author to `Elizabeth Gould` and split into `BramanteGould2020a` (`1910.07905`) and `BramanteGould2020b` (`1911.04456`). |
| **`GWTC4`** | Used colloquial title *"Tests of General Relativity with GWTC-4.0 (O4a)"* and `@article` without a journal field. | Exact arXiv title of `arXiv:2603.19020` (submitted 2026-03-19) is *"GWTC-4.0: Tests of General Relativity. II. Parameterized Tests"* (Abac et al., LVK). | Updated to `@misc` with exact arXiv title and collaboration metadata. |
| **`INPOP21a`** | Listed title as *"Bayesian test of the graviton mass with the planetary ephemeris INPOP21a"*. | Exact published CrossRef/PRD title (`10.1103/PhysRevD.108.024047`) and arXiv title (`2306.07069`) is *"Bayesian test of the mass of the graviton with planetary ephemerides"*. | Corrected title and added verified DOI. |
| **Missing DOIs & arXiv IDs** | Original entries omitted all DOIs and omitted arXiv IDs for `Adelberger2007` (`hep-ph/0611223`) and `MICROSCOPE2022` (`2209.15487`). | Verified via arXiv API and CrossRef REST API. | Added verified DOIs and arXiv eprints across all entries. |

---

## 2. Complete Live-Verified Bibliography Ledger (56 Entries)

| # | BibTeX Key | First Author / Collab. | Year | Journal / Venue | Verified ID / DOI | Verification Source |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- |
| 1 | `Weinberg1989` | S. Weinberg | 1989 | *Rev. Mod. Phys.* **61**, 1 | `10.1103/RevModPhys.61.1` | CrossRef |
| 2 | `CKN1999` | A. G. Cohen et al. | 1999 | *Phys. Rev. Lett.* **82**, 4971 | `hep-th/9803132` · `10.1103/PhysRevLett.82.4971` | arXiv API |
| 3 | `Polchinski2006` | J. Polchinski | 2006 | 23rd Solvay Conf. | `hep-th/0603249` | arXiv API |
| 4 | `BanksDraper2020` | T. Banks, P. Draper | 2020 | *Phys. Rev. D* **101**, 126010 | `1911.05778` · `10.1103/PhysRevD.101.126010` | arXiv + CrossRef |
| 5 | `BlinovDraper2021` | N. Blinov, P. Draper | 2021 | *Phys. Rev. D* **104**, 076024 | `2107.03530` · `10.1103/PhysRevD.104.076024` | arXiv + CrossRef |
| 6 | `BramanteGould2020a` | J. Bramante, E. Gould | 2020 | *Phys. Rev. D* **101**, 084022 | `1910.07905` · `10.1103/PhysRevD.101.084022` | arXiv API |
| 7 | `BramanteGould2020b` | J. Bramante, E. Gould | 2020 | *Phys. Rev. D* **101**, 055007 | `1911.04456` · `10.1103/PhysRevD.101.055007` | arXiv API |
| 8 | `Fan2023` | X. Fan et al. | 2023 | *Phys. Rev. Lett.* **130**, 071801 | `2209.13084` · `10.1103/PhysRevLett.130.071801` | arXiv API |
| 9 | `MuonG2_2023` | Muon $g-2$ Collab. | 2023 | *Phys. Rev. Lett.* **131**, 161802 | `2308.06230` · `10.1103/PhysRevLett.131.161802` | arXiv API |
| 10 | `MuonG2_2025` | Muon $g-2$ Collab. | 2025 | *Phys. Rev. Lett.* **135**, 101802 | `2506.03069` · `10.1103/7clf-sm2v` | arXiv + CrossRef |
| 11 | `Planck2018` | Planck Collab. | 2020 | *Astron. Astrophys.* **641**, A6 | `1807.06209` · `10.1051/0004-6361/201833910` | arXiv API |
| 12 | `CODATA2022` | P. J. Mohr et al. | 2025 | *Rev. Mod. Phys.* **97**, 025002 | `10.1103/RevModPhys.97.025002` | CrossRef |
| 13 | `Schwinger1951` | J. Schwinger | 1951 | *Phys. Rev.* **82**, 664 | `10.1103/PhysRev.82.664` | CrossRef |
| 14 | `NeymanPearson1933` | J. Neyman, E. S. Pearson | 1933 | *Phil. Trans. R. Soc. A* **231**, 289 | `10.1098/rsta.1933.0009` | CrossRef |
| 15 | `Kallen1952` | G. Källén | 1952 | *Helv. Phys. Acta* **25**, 417 | *Helv. Phys. Acta* 25, 417–434 | Primary / Web |
| 16 | `Lehmann1954` | H. Lehmann | 1954 | *Nuovo Cimento* **11**, 342 | `10.1007/BF02783624` | CrossRef |
| 17 | `Lee2020` | J. G. Lee et al. | 2020 | *Phys. Rev. Lett.* **124**, 101101 | `2002.11761` · `10.1103/PhysRevLett.124.101101` | arXiv API |
| 18 | `Tan2020` | W.-H. Tan et al. | 2020 | *Phys. Rev. Lett.* **124**, 051301 | `10.1103/PhysRevLett.124.051301` | CrossRef + Web |
| 19 | `Kapner2007` | D. J. Kapner et al. | 2007 | *Phys. Rev. Lett.* **98**, 021101 | `hep-ph/0611184` · `10.1103/PhysRevLett.98.021101` | arXiv + CrossRef |
| 20 | `Adelberger2007` | E. G. Adelberger et al. | 2007 | *Phys. Rev. Lett.* **98**, 131104 | `hep-ph/0611223` · `10.1103/PhysRevLett.98.131104` | arXiv + CrossRef |
| 21 | `Chen2016` | Y.-J. Chen et al. | 2016 | *Phys. Rev. Lett.* **116**, 221102 | `10.1103/PhysRevLett.116.221102` | CrossRef + Web |
| 22 | `DGP2000` | G. Dvali et al. | 2000 | *Phys. Lett. B* **485**, 208 | `hep-th/0005016` · `10.1016/S0370-2693(00)00669-9` | arXiv API |
| 23 | `ADDG2002` | N. Arkani-Hamed et al. | 2002 | Preprint | `hep-th/0209227` | arXiv API |
| 24 | `DGZ2003` | G. Dvali et al. | 2003 | *Phys. Rev. D* **68**, 024012 | `hep-ph/0212069` · `10.1103/PhysRevD.68.024012` | arXiv API |
| 25 | `DHK2007` | G. Dvali et al. | 2007 | *Phys. Rev. D* **76**, 084006 | `hep-th/0703027` · `10.1103/PhysRevD.76.084006` | arXiv API |
| 26 | `dRGT2011` | C. de Rham et al. | 2011 | *Phys. Rev. Lett.* **106**, 231101 | `1011.1232` · `10.1103/PhysRevLett.106.231101` | arXiv API |
| 27 | `Vainshtein1972` | A. I. Vainshtein | 1972 | *Phys. Lett. B* **39**, 393 | `10.1016/0370-2693(72)90147-5` | CrossRef |
| 28 | `BabichevDeffayet2013` | E. Babichev, C. Deffayet | 2013 | *Class. Quant. Grav.* **30**, 184001 | `1304.7240` · `10.1088/0264-9381/30/18/184001` | arXiv API |
| 29 | `Tomboulis1997` | E. T. Tomboulis | 1997 | Preprint | `hep-th/9702146` | arXiv API |
| 30 | `BGKM2012` | T. Biswas et al. | 2012 | *Phys. Rev. Lett.* **108**, 031101 | `1110.5249` · `10.1103/PhysRevLett.108.031101` | arXiv API |
| 31 | `Bertotti2003` | B. Bertotti et al. | 2003 | *Nature* **425**, 374 | `10.1038/nature01997` | CrossRef |
| 32 | `Battat2008` | J. B. R. Battat et al. | 2008 | *Phys. Rev. D* **78**, 022003 | `0805.4466` · `10.1103/PhysRevD.78.022003` | arXiv API |
| 33 | `MYW2012` | S. Mirshekari et al. | 2012 | *Phys. Rev. D* **85**, 024041 | `1110.2720` · `10.1103/PhysRevD.85.024041` | arXiv + CrossRef |
| 34 | `GW170817` | B. P. Abbott et al. (LVK+Fermi) | 2017 | *Astrophys. J. Lett.* **848**, L13 | `1710.05834` · `10.3847/2041-8213/aa920c` | arXiv API |
| 35 | `Will2018` | C. M. Will | 2018 | *Class. Quant. Grav.* **35**, 17LT01 | `1805.10523` · `10.1088/1361-6382/aad13c` | arXiv + CrossRef |
| 36 | `INPOP19a` | L. Bernus et al. | 2020 | *Phys. Rev. D* **102**, 021501 | `2006.12304` · `10.1103/PhysRevD.102.021501` | arXiv API |
| 37 | `INPOP21a` | V. Mariani et al. | 2023 | *Phys. Rev. D* **108**, 024047 | `2306.07069` · `10.1103/PhysRevD.108.024047` | arXiv + CrossRef |
| 38 | `GWTC3` | R. Abbott et al. (LVK) | 2025 | *Phys. Rev. D* **112**, 084080 | `2112.06861` · `10.1103/PhysRevD.112.084080` | arXiv API |
| 39 | `GWTC4` | A. G. Abac et al. (LVK) | 2026 | Preprint (O4a) | `2603.19020` | arXiv API |
| 40 | `vonLaue1911` | M. von Laue | 1911 | *Ann. Phys.* **340**, 524 | `10.1002/andp.19113400808` | CrossRef |
| 41 | `Uehling1935` | E. A. Uehling | 1935 | *Phys. Rev.* **48**, 55 | `10.1103/PhysRev.48.55` | CrossRef |
| 42 | `GasserLeutwyler1982` | J. Gasser, H. Leutwyler | 1982 | *Phys. Rep.* **87**, 77 | `10.1016/0370-1573(82)90035-7` | CrossRef |
| 43 | `JohnsonSoff1985` | W. R. Johnson, G. Soff | 1985 | *At. Data Nucl. Data Tables* **33**, 405 | `10.1016/0092-640X(85)90010-5` | CrossRef |
| 44 | `AngeliMarinova2013` | I. Angeli, K. P. Marinova | 2013 | *At. Data Nucl. Data Tables* **99**, 69 | `10.1016/j.adt.2011.12.006` | CrossRef |
| 45 | `MICROSCOPE2022` | P. Touboul et al. | 2022 | *Phys. Rev. Lett.* **129**, 121102 | `2209.15487` · `10.1103/PhysRevLett.129.121102` | arXiv + CrossRef |
| 46 | `Unruh1989` | W. G. Unruh | 1989 | *Phys. Rev. D* **40**, 1048 | `10.1103/PhysRevD.40.1048` | CrossRef |
| 47 | `KP2014a` | N. Kaloper, A. Padilla | 2014 | *Phys. Rev. Lett.* **112**, 091304 | `1309.6562` · `10.1103/PhysRevLett.112.091304` | arXiv API |
| 48 | `KP2014b` | N. Kaloper, A. Padilla | 2014 | *Phys. Rev. D* **90**, 084023 | `1406.0711` · `10.1103/PhysRevD.90.084023` | arXiv API |
| 49 | `KPSZ2016` | N. Kaloper et al. | 2016 | *Phys. Rev. Lett.* **116**, 051302 | `1505.01492` · `10.1103/PhysRevLett.116.051302` | arXiv API |
| 50 | `LeeWick1969` | T. D. Lee, G. C. Wick | 1969 | *Nucl. Phys. B* **9**, 209 | `10.1016/0550-3213(69)90098-4` | CrossRef |
| 51 | `AnselmiPiva2017` | D. Anselmi, M. Piva | 2017 | *JHEP* **06**, 066 | `1703.04584` · `10.1007/JHEP06(2017)066` | arXiv API |
| 52 | `Anselmi2017` | D. Anselmi | 2017 | *JHEP* **06**, 086 | `1704.07728` · `10.1007/JHEP06(2017)086` | arXiv API |
| 53 | `Anselmi2018` | D. Anselmi | 2018 | *JHEP* **02**, 141 | `1801.00915` · `10.1007/JHEP02(2018)141` | arXiv API |
| 54 | `AnselmiPiva2018` | D. Anselmi, M. Piva | 2018 | *JHEP* **11**, 021 | `1806.03605` · `10.1007/JHEP11(2018)021` | arXiv API |
| 55 | `FabFour2012` | C. Charmousis et al. | 2012 | *Phys. Rev. Lett.* **108**, 051101 | `1106.2000` · `10.1103/PhysRevLett.108.051101` | arXiv + CrossRef |
| 56 | `BoussoPolchinski2000` | R. Bousso, J. Polchinski | 2000 | *JHEP* **06**, 006 | `hep-th/0004134` · `10.1088/1126-6708/2000/06/006` | arXiv API |
