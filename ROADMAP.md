# Roadmap

Rythme : sprints d'une semaine, ~4 h par sprint. Le suivi détaillé se fait
dans les [issues](../../issues), les [milestones](../../milestones) et le
tableau GitHub Project.

## Définition de « terminé » (pour chaque issue)

- une branche `feat/<n°>-<description>` et une PR qui ferme l'issue
- CI verte : tests, ruff, mypy
- une fiche « à savoir expliquer en entretien » dans la PR
- la PR est relue puis fusionnée

---

## V1.0 — MVP (macOS + Linux)

**Terminé quand :** `netclair` s'installe avec `uv tool install` ou `pipx`,
exécute les 6 tests en ≤ 15 s dans le pire cas sans jamais rester bloqué,
affiche un diagnostic clair en français, propose `--json` et `--verbose`,
a une couverture ≥ 80 % sur `core/`, a été vérifié sur des scénarios réels
(Wi-Fi coupé, mauvais DNS, portail captif) et est publié sur PyPI en v1.0.0.

| Sprint | Objectif | Contenu |
|--------|----------|---------|
| S1 | Fondations | projet uv + `pyproject.toml`, ruff/mypy/pytest/pre-commit, CI macOS + Linux, `netclair --version` |
| S2 | Le moteur | `CheckResult`, `Status`, interface `Check`, runner (blocage, timeouts), faux adaptateur, tests |
| S3 | Adaptateur macOS | `platform/base.py`, `macos.py`, tests de parsing sur sorties enregistrées |
| S4 | Tests 1–3 | interface active, IP / APIPA, passerelle |
| S5 | Tests 4–6 | portail captif, DNS système vs 1.1.1.1, internet (ping + repli TCP 443) |
| S6 | Linux + messages | `linux.py`, `messages/fr.py` |
| S7 | Une belle CLI | affichage `rich`, `--json`, `--verbose`, `--no-color`, codes de sortie |
| S8 | Release v1.0.0 | README, protocole de test manuel, CHANGELOG, PyPI |

Estimation : 8 sprints (~32 h) + 1–2 semaines de marge → **~2,5 mois**.

### Règles de diagnostic

- Tests 1 à 4 : **bloquants** — un FAIL arrête le diagnostic.
- Test 5 (DNS) : **non bloquant** — le test 6 s'exécute quand même (par IP)
  pour distinguer « DNS cassé » de « internet coupé ».
- Chaque test a un timeout court ; l'outil ne reste jamais bloqué.
- IPv4 uniquement en V1.

## V1.1 — Windows & distribution

**Terminé quand :** les 6 tests fonctionnent sous Windows, la CI couvre les
3 OS, chaque release GitHub contient des exécutables PyInstaller (macOS arm64,
Linux, Windows) testés automatiquement, et `brew install` fonctionne.

| Sprint | Contenu |
|--------|---------|
| S9 | adaptateur Windows (ipconfig / PowerShell, `ping -n`), tests, CI Windows |
| S10 | exécutables PyInstaller sur tag, formule Homebrew |
| S11 | marge : retours utilisateurs Windows |

Estimation : ~3 sprints (~12 h).

## V1.2 — Finitions

- support IPv6
- messages en anglais (`messages/en.py`) + détection de la langue du système
- README en anglais

Estimation : ~2–3 sprints.

## V2 — Interface graphique & au-delà

Non estimé pour l'instant ; à affiner après la V1.1.

- interface graphique PySide6 (le moteur `core/` est déjà indépendant de l'UI)
- application macOS `.app` distribuée en `.dmg`
- signature et notarisation Apple (optionnel, compte développeur 99 $/an)
- installeur Windows
- qualité du signal Wi-Fi
- diagnostic intermittent sur la durée (mode surveillance)
- export d'un rapport pour le support du FAI
