# netclair

> « Internet ne marche pas. » — netclair te dit **pourquoi**, en une phrase claire, et **quoi faire**.

🚧 **En développement** — pas encore utilisable. Voir la [roadmap](ROADMAP.md).

## L'idée

Un seul problème, résolu simplement. netclair lance automatiquement une série
de tests, du plus proche (ta carte réseau) au plus lointain (internet), et
s'arrête dès qu'il trouve la panne :

| # | Test | Question posée |
|---|------|----------------|
| 1 | Interface | Es-tu connecté en Wi-Fi ou en Ethernet ? |
| 2 | Adresse IP | Ta box t'a-t-elle donné une adresse ? |
| 3 | Passerelle | Ta box / ton routeur répond-il ? |
| 4 | Portail captif | Une page de connexion (hôtel, gare…) bloque-t-elle l'accès ? |
| 5 | DNS | Les noms de sites (google.com…) sont-ils traduits correctement ? |
| 6 | Internet | Internet est-il joignable, et avec quelle qualité ? |

Exemple de diagnostic visé :

```
✖ Tu es connecté au Wi-Fi mais tu n'as pas validé la page de connexion.
  → Ouvre ton navigateur et accepte les conditions du réseau.
```

## Plateformes

- V1 : macOS, Linux
- V1.1 : Windows, exécutables prêts à l'emploi, Homebrew

## Vie privée

Aucune télémétrie, aucune donnée envoyée. Pour faire ses tests, netclair
contacte uniquement :

- `connectivitycheck.gstatic.com` (Google) — détection de portail captif
- `1.1.1.1` (Cloudflare) — test DNS et joignabilité d'internet
- ta passerelle locale (ta box)

## Licence

[MIT](LICENSE)
