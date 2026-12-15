# ACCESS Software Catalog (index `3cc4aeec-55a5-4cd6-96d1-8531aef88e83`) — Data Quality Report

**Index:** "ACCESS Operations" (IPF GLUE2 software information), consumed by the DGPF portal at `/access-software-v4/`
**Snapshot:** all 5,397 records read on 2026-12-15 via Globus Search (public query, `q=*`)
**Scope:** completeness, consistency and formatting of the record fields. Nothing here was changed in the index.

## Summary

The catalog is structurally consistent: every record has a name/version handle, resource, group and organization. The *descriptive* fields that make software discoverable are mostly empty, and some are filled with text that leaked from module files. Most of the gaps are concentrated in a few providers, so a small number of upstream fixes would improve most of the catalog.

| Field | Empty / unusable | Notes |
|---|---|---|
| `Description` | **3,794 of 5,397 (70.3%)** empty | ACES alone is 3,134 records with ~22 descriptions |
| `Keywords` | **5,279 (97.8%)** empty | Only 118 records have any; 83 are Stampede3 |
| `Category` | **100%** empty | Field exists but is never populated |
| `URL` | **100%** empty | Field exists but is never populated |
| `Version` | 243 `undefined`, 32 `latest`, 26 empty | See "Versions" |
| `Name` | 6 empty | `HandleKey` is `/` |
| `SupportContact`, `Validity`, `SupportStatus` | 100% identical | One generic ticket URL; `604800.0`; `production` — carries no information |

## 1. Descriptions

Share of each system's records that have a description:

| System | Records | With description |
|---|---:|---:|
| ACES | 3,134 | 0.7% |
| Bridges-2 | 28 | 14.3% |
| Delta | 378 | 37.0% |
| Stampede3 | 232 | 38.8% |
| DeltaAI | 271 | 61.6% |
| Jetstream2 | 11 | 72.7% |
| Ookami | 521 | 83.1% |
| Anvil | 421 | 86.2% |
| Expanse | 226 | 89.4% |
| KyRIC | 175 | 99.4% |

**Biggest single improvement:** ACES (58% of the catalog) has almost no descriptions. Populating them would take overall coverage from ~30% to ~87%.

### Descriptions that contain module-file errors or unexpanded template text
- **54 KyRIC records** have the description `ERROR: This modulefile requires tcl $min_tcl_ver or greater. Your system reports that tclsh version $tcl_version is installed. ...` — an error message from the module file, not a description.
- **81 records in total** contain unexpanded variables (`$`, `[file tail ...]`): KyRIC 57, Ookami 18, ACES 4, DeltaAI 2. Examples:
  - ACES: `You are not part of the '$group' group of users that have access to this software; Please consult with user su...` (an access-denied message used as a description)
  - DeltaAI: `The modulefile defines the system paths and variables for Nvidia HPC SDK. Using CC = $::env(CC) Using CXX = $:...`
  - Ookami: ` Adds the Chez Scheme programming language $pkg_ver with SVE support`
- **Whitespace:** 506 descriptions have leading or trailing whitespace (Ookami 385, Expanse 120, KyRIC 1).
- **Boilerplate:** 12 start with "This module adds/loads/sets ..." or "Description of ...", which restates the name.

## 2. Keywords

- Only **118 records (2.2%)** have keywords: Stampede3 83, Bridges-2 20, Anvil 6, KyRIC 6, Expanse 2, ACES 1.
- 63 distinct values with no controlled vocabulary:
  - Case and plural variants: `TOOLS`/`Tools`, `Applications`/`applications`/`Application`, `Library`/`library`, `container`/`containers`.
  - Three spellings of one concept: `I/O`, `IO`, `I/0`.
  - Typos (each on Stampede3):
    - `Peudo potentials` (should be "Pseudo potentials") — Quantum Espresso 7.2 and 7.3
    - `Open Souece` (should be "Open Source") — NWCHEM 7.2.2
    - `I/0` (should be "I/O") — HDF5 1.14.3
  - Vague single terms: `Site`, `Resources`, `data`, `R`.
- 27 of the 63 values are used by only one record, so they never help filtering.

## 3. Names and versions

- **6 records have an empty name** (`HandleKey` is `/`): one each on ACES, Anvil CPU, Anvil GPU, Delta CPU, Delta GPU and DeltaAI.
- **125 names end in `.lua`** (Delta 76, DeltaAI 37, Bridges-2 8, Stampede3 2, Expanse 2), for example `craype-network-ofi.lua`. The module file name is being used as the software name.
- **243 versions are the literal string `undefined`** (Delta 76, KyRIC 76, DeltaAI 37, Expanse 28, Ookami 16, Bridges-2 8, Stampede3 2). Together with the `.lua` names this produces handles such as `craype-network-ofi.lua/undefined`. Also 32 `latest` and 26 empty versions.
- **2 names have a leading space** (` SDSC`).
- **50 duplicated records** (100 records in 50 pairs) share the same name, version and resource: Ookami and Expanse only. Example: `nvidia/nvhpc-byo-compiler 23.1` appears twice on Ookami.
- Names mix plain software names with path-like names (366 contain `/`, e.g. `nvidia/nvhpc-nompi`), so the same software can be listed under different name styles on different systems.
- 1,870 distinct names; 353 appear on more than one system.

## 4. Dates

`CreationTime` is clustered: 4,600 records (85%) are 2026-09, 747 are 2026-01 (Ookami 521 and Expanse 226 — nothing refreshed since January), and 50 are spread over other months. It looks like the time a record was published, not a software release date. If that is intended, consider adding a separate release/installed date; if not, it is misleading for a "last updated" display.

## 5. Unused or uninformative fields

`Category` and `URL` are empty in every record. `SupportContact` is one generic URL, `Validity` is one value, `SupportStatus` is always `production`. Either populate them (a per-package URL and category would be the most useful) or drop them from the schema.

## Recommendations (highest impact first)

1. **ACES descriptions** — the largest single gap. Even an auto-derived one-line description would help.
2. **Never publish template output as data** — strip or skip descriptions containing `ERROR:`, `$var` or `[file tail ...]`, and trim whitespace. This affects KyRIC, Ookami, ACES and DeltaAI.
3. **Fix `undefined` versions and `.lua` names** (Delta, DeltaAI, KyRIC, Expanse, Bridges-2) — derive the version and name from the module path, or skip the entry.
4. **Remove the 6 empty-name records and the 50 duplicated pairs.**
5. **Agree on a keyword vocabulary** (or at least normalise case and plurals), fix the three typos above, and extend keyword coverage beyond Stampede3.
6. **Populate `Category` and `URL`**, or remove them.
7. **Decide what `CreationTime` means** and publish a separate release date if needed.

## Method

All 5,397 records were read with the Globus SDK `SearchClient.post_search` (`q=*`, paged by 100) and analysed with a short Python script: empty-value counts per field and per `Info_GroupName`, regular-expression checks for error/template text, whitespace and name patterns, and duplicate detection on name + version + resource. The script and raw JSON snapshot can be regenerated on request.

## What the portal does in the meantime

The new `access-software-v4` pages hide `ERROR:` descriptions, show "No description provided." for empty ones, and drop empty/`undefined` facet values. These are cosmetic workarounds; the fixes above need to happen in the source data.
