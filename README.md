# ESPEI datasets

Datasets to be used with ESPEI.

## Using the data

See [espei.org](https://espei.org) for an example of using these datasets with ESPEI to automatically generate and fit CALPHAD models with pycalphad.

## Steps to contribute new datasets

Anyone is invited to use and contribute to this repository. Unsolicited contributions are welcome!

By contributing your data to this repository, you agree to license that data as [Creative Commons Attribution 4.0 (CC-BY-4.0)](https://creativecommons.org/licenses/by/4.0/).

1. Clone this repository and start working in a new branch
2. Follow the [paper-to-dataset workflow](AGENTS.md) for source verification, provenance, and validation.
3. Organize each dataset in a folder for that system (see the Organization structure section below).
4. For each dataset, put a BibTeX citation key in `"bibtex"` and your name in `"author"`. Reuse or add the corresponding entry in `references.bib` without duplicating keys.
5. Commit your work, push to your fork and open a Pull Request.

## Organization structure

The organization structure is _for humans_.
When ESPEI loads datasets from a directory, all of the datasets are flattened and read at the same level.

`datasets/<number components>/<elements (alphabetically sorted)>/<data type>/<optional data type specific organization>/<JSON files>`

### Examples:

- `datasets/1-unary/Al/non-equilibrium-thermochemical/HM/<JSON files>`
- `datasets/2-binary/Al-Ni/zpf/<JSON files>`
- `datasets/2-binary/Al-Ni/equilibrium-thermochemical/SM/<JSON files>`

## Future sources by system

The [source checklist index](source-data/future-sources/README.md) tracks
primary and secondary sources to audit and links completed ingestions.
These are literature leads, not approved fitting targets.
