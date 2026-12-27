# Laboratoire hl-swarm — rapport

Généré le 2026-12-27 07:04 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-26

Simulation uniquement : aucun ordre réel.

## Champion

**carry(carry=7,hold=7,k=3)** depuis le 2026-12-11

- positions simulées pour 1000 $ : OP +189 $, BCH +189 $, RUNE +189 $, LINK -189 $, NEAR -189 $, TIA -189 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | yahoo, 2154 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3316 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 501 jours |
| Gérants d'actifs CME en hausse (4 sem.) | vert | CFTC, 456 semaines |
| Risque géopolitique calme | vert | indice GPR, 15330 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | vert | GDELT, 467 jours |
| Presse mondiale : tensions géopolitiques calmes | vert | GDELT, 467 jours |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | vert | alternative.me, 3248 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-27 — réponses de Claude du 2026-12-26T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2026-12-26 : **none** — Aucun événement grave daté des dernières 24 heures n'a été trouvé : les résultats de recherche sont des articles anciens (piratage Hyperliquid de 2025, dépeg USX) ou du contexte de marché général. Niveau none par défaut faute de source fiable et datée. [source](https://kucoin.com/news/articles/crypto-daily-market-report-december-23-2026)
- Paper trading Keel au 2026-12-26 : -5.51 % en 44 jours, pire baisse 8.59 %. Paper simulé, rendement incluant positions ouvertes au 26/12 23:37 UTC ; suivi du backtest Keel à -0,28 % près ; 53 % des ordres récents ignorés (< 10 $ minimum).
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-12-05 · DOT : Aucune cause propre à DOT trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-06 · HBAR : Aucune cause propre à HBAR trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-06 · XLM : Aucune cause propre à XLM trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-07 · BCH : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement de BCH. 
- 2026-12-07 · APT : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement d'APT. 

## Machine learning

Dernier entraînement le 2026-12-27 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

99076041 règles explorées depuis le début en 311 passages (jugées sur l'apprentissage seul), 280 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-27) :

- mix(a=brk,b=illiq,gate=gpr,hold=7,k=5,la=42,lb=21,sa=1,sb=1,w=0.4) → porte non, déflaté 0.0
- mix(a=illiq,b=riskmom,hold=3,k=4,la=7,lb=42,sa=1,sb=1,w=0.5) → porte non, déflaté 0.003
- mix(a=illiq,b=brk,hold=14,k=5,la=5,lb=21,sa=1,sb=1,w=0.5) → porte non, déflaté 0.0
- mix(a=z,b=illiq,gate=news_tone,hold=2,k=5,la=42,lb=5,sa=1,sb=1,w=0.4) → porte non, déflaté 0.003
- mix(a=riskmom,b=illiq,gate=nasdaq,hold=3,k=5,la=42,lb=10,sa=1,sb=1,w=0.5) → porte non, déflaté 0.001
- mix(a=mom,b=illiq,gate=cot,hold=1,k=4,la=28,lb=5,sa=1,sb=1,w=0.5) → porte non, déflaté 0.002

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.407
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.35

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 43 | -3.81 | 5.2 | -3.92 | 242 | 386 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 43 | -8.52 | 10.52 | -4.4 | 281 | 338 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 43 | -4.68 | 6.34 | -3.19 | 166 | 389 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -3.6 | 5.83 | -2.98 | 236 | 397 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -3.11 | 4.1 | -3.57 | 108 | 459 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -4.15 | 6.37 | -3.36 | 244 | 389 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -3.61 | 4.6 | -3.99 | 118 | 449 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -6.16 | 9.8 | -3.05 | 263 | 370 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -4.03 | 5.96 | -2.67 | 134 | 433 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -6.9 | 10.51 | -3.32 | 244 | 389 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -4.61 | 6.54 | -2.94 | 118 | 449 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -6.9 | 10.51 | -3.32 | 244 | 389 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -4.61 | 6.54 | -2.94 | 118 | 449 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -3.38 | 5.27 | -3.26 | 228 | 405 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -2.23 | 3.23 | -2.85 | 98 | 469 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -6.96 | 9.35 | -4.11 | 350 | 283 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -2.81 | 3.93 | -2.52 | 236 | 331 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -3.38 | 5.27 | -3.26 | 228 | 405 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 43 | -3.23 | 4.64 | -3.8 | 128 | 443 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -2.23 | 3.23 | -2.85 | 98 | 469 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -3.38 | 5.27 | -3.26 | 228 | 405 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -2.23 | 3.23 | -2.85 | 98 | 469 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -3.38 | 5.27 | -3.26 | 228 | 405 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -2.23 | 3.23 | -2.85 | 98 | 469 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 44 | -3.45 | 7.42 | -1.97 | 254 | 397 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 44 | -6.56 | 10.51 | -3.13 | 254 | 396 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 44 | -3.3 | 10.54 | -1.34 | 178 | 178 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 270 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 44 | -6.59 | 15.66 | -2.23 | 166 | 184 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 270 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 44 | -3.9 | 6.54 | -2.42 | 118 | 461 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 44 | -6.77 | 7.71 | -3.56 | 119 | 459 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 44 | -5.02 | 7.36 | -2.47 | 62 | 236 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 44 | 0.0 | 0.0 | – | 0 | 270 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 44 | -1.37 | 6.26 | -0.57 | 61 | 236 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 270 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 44 | 7.12 | 1.35 | 4.23 | 84 | 479 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 44 | 15.29 | 1.57 | 7.58 | 39 | 247 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 44 | 0.0 | 0.0 | – | 0 | 270 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 44 | 6.2 | 2.85 | 4.55 | 120 | 457 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 44 | -0.94 | 6.84 | -0.32 | 59 | 237 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 44 | 0.0 | 0.0 | – | 0 | 270 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 44 | 3.88 | 1.66 | 3.11 | 108 | 465 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 44 | 13.28 | 2.48 | 6.87 | 55 | 239 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 44 | 0.0 | 0.0 | – | 0 | 270 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 43 | -2.66 | 4.96 | -1.39 | 117 | 437 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 43 | 3.0 | 2.93 | 2.35 | 114 | 439 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 43 | 0.86 | 4.37 | 0.57 | 275 | 362 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 43 | 0.25 | 3.65 | 0.21 | 101 | 447 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 43 | -7.09 | 7.69 | -5.14 | 508 | 239 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 43 | 6.88 | 1.91 | 3.93 | 399 | 299 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 43 | 0.0 | 0.0 | – | 0 | 514 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 44 | 5.73 | 2.08 | 4.02 | 155 | 430 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 44 | 4.96 | 4.7 | 2.65 | 125 | 446 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 44 | 0.0 | 0.0 | – | 0 | 526 | paper | continue | non |
| premium(hold=1) | 1000 | 44 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 44 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 44 | -3.21 | 3.21 | -4.23 | 115 | 142 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 44 | 0.0 | 0.0 | – | 0 | 211 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 44 | -3.21 | 3.21 | -4.23 | 115 | 142 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 44 | 0.0 | 0.0 | – | 0 | 211 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 44 | -3.21 | 3.21 | -4.23 | 115 | 142 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 44 | 0.0 | 0.0 | – | 0 | 211 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 44 | -6.24 | 6.36 | -4.14 | 119 | 143 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 44 | 0.0 | 0.0 | – | 0 | 214 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 44 | -0.13 | 0.32 | -1.19 | 7 | 6 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 44 | 0.0 | 0.0 | – | 0 | 10 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 44 | -6.35 | 8.98 | -2.92 | 207 | 298 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 44 | 0.0 | 0.0 | – | 0 | 407 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 43 | -5.06 | 18.57 | -0.57 | 216 | 1072 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 43 | 0.0 | 0.0 | – | 0 | 1287 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 43 | -3.02 | 16.84 | -0.3 | 180 | 1108 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 43 | 0.0 | 0.0 | – | 0 | 1288 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 43 | 0.2 | 8.16 | 0.19 | 208 | 239 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 43 | 0.0 | 0.0 | – | 0 | 348 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 43 | -1.03 | 11.11 | 0.05 | 180 | 1108 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 43 | 0.0 | 0.0 | – | 0 | 1288 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 43 | 4.9 | 13.02 | 0.97 | 113 | 1175 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 43 | 0.0 | 0.0 | – | 0 | 1288 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 43 | -3.53 | 3.53 | -4.74 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 43 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 43 | -2.35 | 2.38 | -3.43 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 43 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 44 | -11.51 | 12.56 | -5.03 | 118 | 458 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 44 | -1.37 | 7.0 | -0.69 | 91 | 476 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 44 | 0.0 | 0.0 | – | 0 | 538 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.56 | [0.59, 2.62] | 116.4 | 12.5 | -9.0 | 0.401 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.57 | [0.52, 2.56] | 95.6 | 18.2 | -8.6 | 0.407 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.399 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.35 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.45, 2.52] | 106.9 | 12.4 | -9.8 | 0.33 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.302 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.269 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.36 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.53] | 83.4 | 14.9 | -12.1 | 0.36 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.367 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.4, 2.52] | 81.2 | 14.8 | -9.4 | 0.358 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.204 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.321 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.292 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.36 | [0.33, 2.45] | 98.6 | 15.8 | -13.9 | 0.277 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.272 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.43 | [0.33, 2.46] | 74.9 | 15.1 | -12.1 | 0.316 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.321 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.39 | [0.31, 2.44] | 70.0 | 14.6 | -9.8 | 0.293 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.197 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.265 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.265 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.33 | [0.28, 2.45] | 96.4 | 15.8 | -13.9 | 0.262 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.285 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.26 | [0.26, 2.3] | 57.2 | 15.7 | -13.8 | 0.226 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.221 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.187 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.198 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.25 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.211 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.216 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.139 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.12 | [0.07, 2.15] | 29.2 | 16.4 | -14.2 | 0.156 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.98 | [0.05, 2.0] | 54.4 | 13.1 | -0.8 | 0.107 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.05 | [0.02, 2.01] | 71.6 | 19.6 | -6.2 | 0.133 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.03 | [-0.01, 2.09] | 97.3 | 22.4 | -15.1 | 0.121 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.12 | [-0.01, 2.24] | 119.3 | 29.3 | -8.1 | 0.154 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.9 | [-0.08, 1.84] | 70.3 | 21.0 | 0.5 | 0.083 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.86 | [-0.15, 1.89] | 58.2 | 25.5 | -16.8 | 0.069 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.04 | [-0.18, 2.3] | 81.6 | 27.3 | -12.3 | 0.131 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.79 | [-0.32, 2.01] | 45.9 | 25.0 | -13.6 | 0.06 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.72 | [-0.34, 1.8] | 12.5 | 30.9 | -23.1 | 0.044 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.36, 1.72] | 28.4 | 23.6 | -18.2 | 0.037 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.031 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.036 |
| ml(hold=7,k=0,model=gbm) | non | -0.09 | 0.56 | [-0.47, 1.69] | 17.1 | 22.1 | -18.8 | 0.026 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.84, 1.09] | -9.0 | 20.9 | 3.3 | 0.004 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.92, 1.33] | -20.4 | 62.9 | 2.6 | 0.005 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.95, 1.57] | 7.1 | 49.2 | 6.4 | 0.009 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.23 | [-1.05, 1.5] | -3.4 | 53.9 | 6.3 | 0.006 |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | non | 0.46 | -0.09 | [-1.07, 0.93] | -53.6 | 39.4 | -1.7 | 0.001 |
| ts(hold=1,l=14,s=1,sig=vwapd) | non | 0.46 | -0.05 | [-1.09, 1.06] | -49.4 | 61.2 | -10.5 | 0.001 |
| trend(gate=nasdaq,hold=1,mom=14) | non | 1.5 | 0.17 | [-1.11, 1.46] | -9.3 | 55.8 | 8.5 | 0.005 |
| trend(hold=1,mom=14) | non | 1.4 | 0.17 | [-1.12, 1.39] | -11.2 | 58.0 | 11.9 | 0.004 |
| xsmom(hold=7,k=0,mom=28) | non | 1.47 | -0.07 | [-1.13, 1.02] | -19.9 | 36.1 | -14.7 | 0.001 |
| trend(hold=1,mom=28) | non | 1.59 | 0.12 | [-1.16, 1.29] | -13.0 | 59.3 | 16.6 | 0.003 |
| trend(hold=1,mom=7) | non | 1.57 | 0.07 | [-1.19, 1.32] | -22.2 | 63.7 | 16.5 | 0.003 |
| ts(hold=1,l=10,s=-1,sig=z) | non | -0.87 | -0.13 | [-1.22, 0.84] | -58.2 | 61.9 | 1.1 | 0.001 |
| ts(hold=1,l=14,s=-1,sig=vwapd) | non | -0.66 | -0.21 | [-1.28, 0.82] | -61.1 | 65.7 | 0.8 | 0.001 |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | non | -0.62 | -0.52 | [-1.56, 0.49] | -54.2 | 31.9 | -11.6 | 0.0 |

## Journal des décisions (les 40 dernières)

- 2026-12-14 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-15 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-15 — ÉVOLUTION : 248896 règles explorées en 15556 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (97041929 explorées et 208 présentées depuis le début)
- 2026-12-15 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-16 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-16 — ÉVOLUTION : 123920 règles explorées en 7745 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (97165849 explorées et 214 présentées depuis le début)
- 2026-12-16 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-17 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-17 — ÉVOLUTION : 197168 règles explorées en 12323 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (97363017 explorées et 220 présentées depuis le début)
- 2026-12-17 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-18 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-18 — ÉVOLUTION : 175920 règles explorées en 10995 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (97538937 explorées et 226 présentées depuis le début)
- 2026-12-18 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-19 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-19 — ÉVOLUTION : 213296 règles explorées en 13331 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (97752233 explorées et 232 présentées depuis le début)
- 2026-12-19 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-20 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-20 — ÉVOLUTION : 241328 règles explorées en 15083 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (97993561 explorées et 238 présentées depuis le début)
- 2026-12-20 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-21 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-21 — ÉVOLUTION : 176624 règles explorées en 11039 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (98170185 explorées et 244 présentées depuis le début)
- 2026-12-21 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-22 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-22 — ÉVOLUTION : 119536 règles explorées en 7471 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (98289721 explorées et 250 présentées depuis le début)
- 2026-12-22 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-23 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-23 — ÉVOLUTION : 125328 règles explorées en 7833 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (98415049 explorées et 256 présentées depuis le début)
- 2026-12-23 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-24 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-24 — ÉVOLUTION : 123072 règles explorées en 7692 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (98538121 explorées et 262 présentées depuis le début)
- 2026-12-24 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-25 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-25 — ÉVOLUTION : 240368 règles explorées en 15023 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (98778489 explorées et 268 présentées depuis le début)
- 2026-12-25 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-26 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-26 — ÉVOLUTION : 174944 règles explorées en 10934 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (98953433 explorées et 274 présentées depuis le début)
- 2026-12-26 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-27 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-27 — ÉVOLUTION : 122608 règles explorées en 7663 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (99076041 explorées et 280 présentées depuis le début)
- 2026-12-27 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
