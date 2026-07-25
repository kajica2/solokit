# Data attribution

The local corpora shipped (via `solokit download-corpora`) have their own licenses and
attribution requirements. Code in solokit is MIT; the data is not.

## Weimar Jazz Database (WJAZD) {#weimar-jazz-database-wjazzd}

**Source:** <https://jazzomat.hfm-weimar.de/download/downloads/wjazzd.db>

**License:** [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

You are free:

- **To share**: copy, distribute and use the database.
- **To create**: produce works from the database.

Under the following conditions:

- **Attribute**: You must attribute any public use of the database, or works produced from
  the database, in the manner specified in the ODbL. For example: *"Powered by Weimar Jazz
  Database (jazzomat.hfm-weimar.de)"*.
- **Share-Alike**: If you publicly use any adapted version of this database, or works produced
  from an adapted database, you must also offer that adapted database under the ODbL.
- **Keep open**: If you redistribute the database, or an adapted version of it, you must
  remain open. You may not impose technical restrictions (DRM, encryption) that restrict
  others' rights under the ODbL.

**Citation (suggested):** Pfleiderer, M., Frieler, K., & Abeßer, J. (2017). *The Weimar Jazz
Database and the Jazzomat Research Project.* Jazz Perspectives, 10(2-3), 173-190.

## Charlie Parker Omnibook

**Source:** <https://homepages.loria.fr/evincent/omnibook/omnibook_xml.zip>

**License:** [Creative Commons Attribution-NonCommercial-ShareAlike 2.0](https://creativecommons.org/licenses/by-nc-sa/2.0/)

You are free:

- **To share**: copy and redistribute the material in any medium or format.
- **To adapt**: remix, transform, and build upon the material.

Under the following conditions:

- **Attribution**: You must give appropriate credit, provide a link to the license, and
  indicate if changes were made. Suggested: *"Charlie Parker Omnibook, transcribed by C. Parker
  et al., MusicXML edition by E. Vincent"*.
- **NonCommercial**: You may not use the material for commercial purposes. This is the
  **stricter** of the two licenses — you cannot build a paid product on top of Omnibook
  without re-licensing or licensing the solos separately.
- **ShareAlike**: If you remix, transform, or build upon the material, you must distribute
  your contributions under the same license as the original.

## Dig That Lick! (DTL, remote)

**Source:** <https://dig-that-lick.hfm-weimar.de/>

**License:** Mixed. The DTL service itself is offered for academic use; the underlying data
inherits from WJAZD (ODbL) plus a few additional corpora with their own terms. Consult the
DTL website for the current terms before publishing.

## Acknowledgements

This package is built on the shoulders of:

- The **Jazzomat research project** (Pfleiderer, Frieler, Abeßer) at the Hochschule für Musik
  Franz Liszt Weimar.
- The **music21** toolkit for symbolic music analysis (MIT, Cuthbert et al.).
- **Spotify basic-pitch** (Apache 2.0) and **librosa** (ISC) for audio transcription.
- **MeloSpyLib** and **pymus** — the original Java / Python 2 Jazzomat code that solokit
  reimplements in modern Python 3.
