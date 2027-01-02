# Laboratoire hl-swarm — rapport

Généré le 2027-01-02 07:55 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2027-01-01

Simulation uniquement : aucun ordre réel.

## Champion

**carry(carry=7,hold=7,k=3)** depuis le 2026-12-11

- positions simulées pour 1000 $ : ADA +184 $, DOT +184 $, RUNE +184 $, LINK -184 $, NEAR -184 $, UNI -184 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | yahoo, 2158 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3322 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 502 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 457 semaines |
| Risque géopolitique calme | vert | indice GPR, 15337 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | indisponible | indisponible (RuntimeError) |
| Presse mondiale : tensions géopolitiques calmes | vert | GDELT, 467 jours |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | vert | alternative.me, 3254 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2027-01-02 — réponses de Claude du 2027-01-01T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2027-01-01 : **none** — Aucun événement grave daté des dernières 24 heures trouvé (les piratages de fin décembre sont antérieurs à 24 h). Sans source fiable et datée, niveau neutre. 
- Paper trading Keel au 2027-01-01 : -6.36 % en 50 jours, pire baisse 8.59 %. Paper Keel simulé : -6,36 % (936 $ sur 1 000 $), baisse courante 7,6 %, 50 évaluations, 49 jours ; écart au backtest Keel -33 bps ; 54 % des ordres sous le minimum de 10 $.
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-12-05 · DOT : Aucune cause propre à DOT trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-06 · HBAR : Aucune cause propre à HBAR trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-06 · XLM : Aucune cause propre à XLM trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-07 · BCH : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement de BCH. 
- 2026-12-07 · APT : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement d'APT. 

## Machine learning

Dernier entraînement le 2027-01-02 sur l'historique 2020-01 → 2026-12 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

100185065 règles explorées depuis le début en 317 passages (jugées sur l'apprentissage seul), 316 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2027-01-02) :

- mix(a=z,b=illiq,gate=geo_news,hold=3,k=5,la=28,lb=5,sa=1,sb=1,w=0.6) → porte non, déflaté 0.007
- mix(a=vwapd,b=illiq,gate=gpr,hold=7,k=5,la=28,lb=3,sa=1,sb=1,w=0.6) → porte non, déflaté 0.001
- mix(a=illiq,b=riskmom,gate=fomc,hold=3,k=5,la=3,lb=21,sa=1,sb=1,w=0.7) → porte non, déflaté 0.0
- mix(a=illiq,b=z,gate=gpr,hold=3,k=4,la=3,lb=28,sa=1,sb=1,w=0.5) → porte non, déflaté 0.001
- mix(a=illiq,b=brk,gate=news_tone,hold=2,k=5,la=21,lb=42,sa=1,sb=1,w=0.7) → porte non, déflaté 0.0
- mix(a=illiq,b=mom,gate=news_tone,hold=2,k=4,la=3,lb=28,sa=1,sb=1,w=0.6) → porte non, déflaté 0.0

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.394
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.341

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 49 | -3.62 | 5.2 | -3.3 | 272 | 443 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 49 | -8.24 | 10.52 | -3.79 | 315 | 393 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 49 | -5.65 | 7.3 | -3.47 | 183 | 452 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -2.97 | 5.83 | -2.06 | 279 | 443 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -3.74 | 4.73 | -3.62 | 128 | 519 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -3.86 | 6.37 | -2.61 | 278 | 444 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -4.6 | 5.57 | -4.24 | 135 | 512 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -5.87 | 9.8 | -2.6 | 297 | 425 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -5.01 | 6.93 | -2.99 | 151 | 496 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -6.61 | 10.51 | -2.85 | 278 | 444 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -5.59 | 7.49 | -3.22 | 135 | 512 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -6.61 | 10.51 | -2.85 | 278 | 444 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -5.59 | 7.49 | -3.22 | 135 | 512 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -3.24 | 5.27 | -2.8 | 262 | 460 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -2.73 | 3.73 | -3.15 | 115 | 532 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -6.81 | 9.35 | -3.6 | 401 | 321 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -3.56 | 4.68 | -2.93 | 277 | 370 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -3.24 | 5.27 | -2.8 | 262 | 460 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 49 | -4.06 | 5.36 | -4.43 | 145 | 506 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -2.73 | 3.73 | -3.15 | 115 | 532 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -3.24 | 5.27 | -2.8 | 262 | 460 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -2.73 | 3.73 | -3.15 | 115 | 532 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -3.24 | 5.27 | -2.8 | 262 | 460 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -2.73 | 3.73 | -3.15 | 115 | 532 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 50 | -3.68 | 7.42 | -1.93 | 294 | 449 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 50 | -6.27 | 10.51 | -2.69 | 288 | 451 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 50 | -4.43 | 11.09 | -1.66 | 192 | 207 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 306 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 50 | -6.57 | 15.66 | -2.03 | 184 | 211 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 306 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 50 | -4.88 | 7.49 | -2.75 | 135 | 524 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 50 | -8.24 | 8.56 | -3.94 | 129 | 524 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 50 | -6.13 | 7.57 | -2.75 | 70 | 268 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 50 | 0.0 | 0.0 | – | 0 | 306 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 50 | -2.27 | 6.26 | -0.91 | 69 | 268 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 306 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 50 | 5.34 | 2.99 | 2.92 | 88 | 549 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 50 | 12.42 | 3.59 | 5.29 | 45 | 280 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 50 | 0.0 | 0.0 | – | 0 | 306 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 50 | 5.48 | 2.96 | 3.65 | 135 | 521 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 50 | -0.48 | 6.84 | -0.11 | 70 | 267 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 50 | 0.0 | 0.0 | – | 0 | 306 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 50 | 2.46 | 2.0 | 1.75 | 116 | 533 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 50 | 10.35 | 3.68 | 4.61 | 61 | 272 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 50 | 0.0 | 0.0 | – | 0 | 306 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 49 | -3.33 | 4.96 | -1.6 | 130 | 502 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 49 | 2.67 | 3.41 | 1.89 | 122 | 507 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 49 | -0.55 | 4.37 | -0.22 | 309 | 417 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 49 | -2.02 | 5.24 | -0.88 | 115 | 512 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 49 | -6.63 | 7.69 | -4.27 | 570 | 279 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 49 | 4.98 | 2.57 | 2.58 | 437 | 352 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 49 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 50 | 3.61 | 2.64 | 2.23 | 173 | 493 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 50 | 3.95 | 4.7 | 1.98 | 139 | 511 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 50 | 0.0 | 0.0 | – | 0 | 598 | paper | continue | non |
| premium(hold=1) | 1000 | 50 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 50 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 50 | -4.96 | 4.96 | -4.73 | 153 | 243 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 50 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 50 | -4.96 | 4.96 | -4.73 | 153 | 243 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 50 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 50 | -4.96 | 4.96 | -4.73 | 153 | 243 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 50 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 50 | -9.64 | 9.75 | -4.67 | 157 | 244 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 50 | 0.0 | 0.0 | – | 0 | 327 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 50 | -0.67 | 0.82 | -3.75 | 25 | 13 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 50 | 0.0 | 0.0 | – | 0 | 34 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 50 | -8.01 | 8.98 | -3.4 | 250 | 337 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 50 | 0.0 | 0.0 | – | 0 | 464 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 49 | -6.06 | 18.57 | -0.69 | 254 | 1214 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 49 | 0.0 | 0.0 | – | 0 | 1467 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 49 | -2.23 | 16.84 | -0.15 | 215 | 1253 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 49 | 0.0 | 0.0 | – | 0 | 1468 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 49 | 0.48 | 8.16 | 0.27 | 238 | 276 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 49 | 0.0 | 0.0 | – | 0 | 405 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 49 | -2.15 | 12.7 | -0.14 | 215 | 1253 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 49 | 0.0 | 0.0 | – | 0 | 1468 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 49 | 3.35 | 14.66 | 0.71 | 143 | 1325 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 49 | 0.0 | 0.0 | – | 0 | 1468 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 49 | -3.53 | 3.53 | -4.43 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 49 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 49 | -2.35 | 2.38 | -3.21 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 49 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 50 | -12.83 | 13.37 | -5.22 | 138 | 519 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 50 | -3.99 | 8.64 | -1.96 | 99 | 543 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 50 | 0.0 | 0.0 | – | 0 | 610 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.54 | [0.52, 2.55] | 95.1 | 18.2 | -8.6 | 0.394 |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.53 | [0.49, 2.5] | 115.5 | 12.5 | -9.0 | 0.386 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.54 | [0.45, 2.56] | 87.2 | 14.8 | -12.7 | 0.389 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.49 | [0.45, 2.5] | 58.2 | 12.1 | -10.4 | 0.357 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.48 | [0.43, 2.49] | 83.0 | 10.2 | -7.1 | 0.35 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.38 | [0.41, 2.3] | 80.3 | 10.7 | -6.9 | 0.293 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.48 | [0.41, 2.47] | 83.4 | 14.9 | -12.1 | 0.35 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.42 | [0.39, 2.4] | 105.9 | 12.8 | -9.8 | 0.317 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.47 | [0.39, 2.49] | 80.6 | 14.8 | -9.4 | 0.345 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.46 | [0.36, 2.55] | 77.3 | 11.3 | -2.8 | 0.341 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.22 | [0.34, 2.09] | 70.4 | 12.6 | 0.6 | 0.196 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.42 | [0.32, 2.42] | 76.1 | 15.1 | -12.1 | 0.312 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.42 | [0.32, 2.42] | 76.1 | 15.1 | -12.1 | 0.312 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.37 | [0.3, 2.37] | 95.0 | 17.1 | -15.2 | 0.284 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.33 | [0.3, 2.3] | 64.5 | 12.6 | -9.7 | 0.264 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.41 | [0.29, 2.42] | 74.9 | 15.1 | -12.1 | 0.306 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.32 | [0.28, 2.24] | 92.7 | 13.6 | -11.3 | 0.26 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.34 | [0.27, 2.31] | 98.6 | 15.8 | -13.9 | 0.269 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.36 | [0.27, 2.35] | 69.5 | 14.6 | -9.8 | 0.281 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.31 | [0.25, 2.31] | 97.5 | 15.8 | -13.9 | 0.256 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.31 | [0.25, 2.31] | 97.5 | 15.8 | -13.9 | 0.256 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.31 | [0.24, 2.31] | 96.4 | 15.8 | -13.9 | 0.253 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.36 | [0.24, 2.38] | 56.8 | 16.1 | -6.1 | 0.276 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.24 | [0.23, 2.19] | 50.0 | 14.4 | -9.1 | 0.214 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.19 | [0.21, 2.1] | 46.9 | 11.2 | -1.0 | 0.19 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.25 | [0.21, 2.23] | 57.2 | 15.7 | -13.8 | 0.218 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.3 | [0.2, 2.3] | 60.2 | 17.1 | -14.9 | 0.242 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.19 | [0.19, 2.2] | 61.6 | 14.9 | -13.0 | 0.191 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.18 | [0.14, 2.13] | 69.8 | 20.9 | -1.5 | 0.18 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.21 | [0.14, 2.2] | 82.6 | 17.1 | -14.6 | 0.204 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.22 | [0.11, 2.26] | 96.1 | 15.9 | -9.8 | 0.209 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.05 | [0.07, 2.04] | 58.2 | 13.6 | -1.9 | 0.134 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.96 | [0.07, 1.97] | 54.4 | 13.1 | -0.8 | 0.102 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.11 | [0.05, 2.11] | 29.2 | 16.4 | -14.2 | 0.15 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.04 | [0.03, 2.0] | 71.6 | 19.6 | -6.2 | 0.128 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.89 | [-0.0, 1.86] | 70.3 | 21.0 | 0.5 | 0.079 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.11 | [-0.03, 2.18] | 119.3 | 29.3 | -8.1 | 0.148 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.01 | [-0.05, 2.01] | 97.3 | 22.4 | -15.1 | 0.116 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.02 | [-0.07, 2.2] | 81.6 | 27.3 | -12.3 | 0.126 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.85 | [-0.1, 1.79] | 58.2 | 25.5 | -16.8 | 0.066 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.78 | [-0.35, 1.9] | 45.9 | 25.0 | -13.6 | 0.057 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.61 | [-0.36, 1.61] | -5.6 | 13.1 | 3.1 | 0.029 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.37, 1.65] | 63.3 | 26.6 | 0.0 | 0.034 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.65 | [-0.38, 1.67] | 28.4 | 23.6 | -18.2 | 0.035 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.71 | [-0.42, 1.8] | 12.5 | 30.9 | -23.1 | 0.042 |
| ml(hold=7,k=0,model=gbm) | non | -0.09 | 0.64 | [-0.58, 1.8] | 23.1 | 21.4 | -16.9 | 0.034 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.86, 1.24] | -9.0 | 20.9 | 3.3 | 0.004 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.95, 1.24] | -20.4 | 62.9 | 2.6 | 0.005 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.97, 1.56] | 7.1 | 49.2 | 6.4 | 0.009 |
| ts(hold=1,l=10,s=-1,sig=z) | non | -0.87 | -0.13 | [-1.01, 0.82] | -58.2 | 61.9 | 1.1 | 0.001 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.22 | [-1.02, 1.43] | -3.6 | 54.0 | 6.3 | 0.006 |
| trend(gate=nasdaq,hold=1,mom=14) | non | 1.5 | 0.17 | [-1.04, 1.39] | -9.3 | 55.8 | 8.5 | 0.004 |
| trend(hold=1,mom=14) | non | 1.4 | 0.16 | [-1.05, 1.4] | -11.2 | 58.0 | 11.9 | 0.004 |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | non | 0.46 | -0.09 | [-1.07, 0.92] | -53.6 | 39.4 | -1.7 | 0.001 |
| ts(hold=1,l=14,s=1,sig=vwapd) | non | 0.46 | -0.05 | [-1.08, 0.89] | -49.4 | 61.2 | -10.5 | 0.001 |
| ts(hold=1,l=14,s=-1,sig=vwapd) | non | -0.66 | -0.21 | [-1.12, 0.77] | -61.1 | 65.7 | 0.8 | 0.0 |
| xsmom(hold=7,k=0,mom=28) | non | 1.47 | -0.07 | [-1.13, 0.98] | -19.9 | 36.1 | -14.7 | 0.001 |
| trend(hold=1,mom=28) | non | 1.59 | 0.11 | [-1.22, 1.35] | -13.0 | 59.3 | 16.6 | 0.003 |
| trend(hold=1,mom=7) | non | 1.57 | 0.07 | [-1.24, 1.29] | -22.2 | 63.7 | 16.5 | 0.002 |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | non | -0.62 | -0.52 | [-1.61, 0.53] | -54.2 | 31.9 | -11.6 | 0.0 |

## Journal des décisions (les 40 dernières)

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
- 2026-12-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-28 — ÉVOLUTION : 174128 règles explorées en 10883 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (99250169 explorées et 286 présentées depuis le début)
- 2026-12-28 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-29 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-29 — ÉVOLUTION : 233280 règles explorées en 14580 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (99483449 explorées et 292 présentées depuis le début)
- 2026-12-29 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-30 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-30 — ÉVOLUTION : 120848 règles explorées en 7553 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (99604297 explorées et 298 présentées depuis le début)
- 2026-12-30 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-31 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-31 — ÉVOLUTION : 188240 règles explorées en 11765 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (99792537 explorées et 304 présentées depuis le début)
- 2026-12-31 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2027-01-01 — modèles ML ré-entraînés sur 62102 exemples
- 2027-01-01 — ÉVOLUTION : 177472 règles explorées en 11092 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (99970009 explorées et 310 présentées depuis le début)
- 2027-01-01 — fiche de score recalculée sur 2020-01 → 2026-12 : 35 règles sur 62 passent la porte
- 2027-01-02 — modèles ML ré-entraînés sur 62102 exemples
- 2027-01-02 — ÉVOLUTION : 215056 règles explorées en 13441 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (100185065 explorées et 316 présentées depuis le début)
- 2027-01-02 — fiche de score recalculée sur 2020-01 → 2026-12 : 35 règles sur 62 passent la porte
