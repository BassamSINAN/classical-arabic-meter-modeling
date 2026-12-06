# Algorithmic Modeling of Classical Arabic Meter

Automatic recognition of the *buḥūr* (meters) of classical Arabic poetry.

## Goal

Given a *bayt* (verse), determine whether it follows one of the *buḥūr* of
the *ʿarūḍ* tradition, and if so, which one. The approach follows the
processing chain of classical *ʿarūḍ*:

1. *kitāba ʿarūḍiyya*: prosodic transcription of the verse;
2. *taqṭīʿ*: segmentation into *maqāṭiʿ* (short and long segments);
3. identification of the *tafāʿīl*, accounting for *zihāfāt* and *ʿilal*;
4. recognition of the *baḥr* by matching against the *mafātīḥ*.

Automation is limited to the four most frequent *buḥūr* in the classical
corpus (Golston & Riad, 1997): *ṭawīl*, *kāmil*, *wāfir* and *basīṭ*, which
together cover about 93% of attested verses.

## Project stages

| Stage | Content | Folders | Status |
|---|---|---|---|
| 1 | Corpus building: download, cleaning, statistics | `data/` | to do |
| 2 | Rule-based algorithm `f(bayt)` grounded in *ʿarūḍ* rules | `arud/` | to do |
| 3 | Learning model trained on the errors of `f` | `model/` | to do, depending on data |
| 4 | Web interface | `web/` | to do |

## Directory structure

```
classical-arabic-meter-modeling/
├── README.md
├── data/
│   ├── 1_raw/                     corpora as downloaded, one folder per corpus, with exploration notebooks
│   ├── 2_clean/                   cleaning script and cleaned corpus, ready to use
│   ├── 3_split/                   split into training, validation and test parts, step tracking
│   └── 4_hand_annotated_verses/   verses scanned by hand, reference for evaluating f
├── arud/           stage 2: the f(bayt) algorithm (planned modules)
│   ├── kitaba.py       kitāba ʿarūḍiyya
│   ├── taqti.py        segmentation into maqāṭiʿ
│   ├── tafail.py       tafāʿīl recognition
│   ├── zihafat.py      permitted variations
│   ├── buhur.py        mafātīḥ of the buḥūr
│   └── f.py            full pipeline
├── model/          stage 3: learning
├── web/            stage 4: interface
├── tests/          automated code checks
└── reports/        statistics and figures
```

The modules in `arud/` follow the steps of this chain, one file per concept.

## Candidate corpora

- **MetRec** (Al-shaibani, Alyafeai & Ahmad, 2020): 55,440 verses labelled by
  *baḥr* (14 *buḥūr*). Initial findings: artificially balanced, no poet or era
  metadata, highly uneven vocalisation.
- **Ashaar** (`arbml/ashaar`, Hugging Face): about 254,000 poems with poet,
  era and *baḥr*. Priority source, as it allows filtering for classical poetry.

## Notation

Notation: `ن` for a *maqṭaʿ qaṣīr* (short segment) and `-` for a
*maqṭaʿ ṭawīl* (long segment), read right to left.

## License

Copyright (C) 2026 Bassam Sinan.

The code in this repository is released under the GNU General Public License
v3.0 (see `LICENSE`). The third-party corpora in `data/1_raw/` (MetRec,
Ashaar) remain under their own licenses.
