# Laboratoire hl-swarm — rapport

Généré le 2026-12-14 15:37 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-13

Simulation uniquement : aucun ordre réel.

## Champion

**carry(carry=7,hold=7,k=3)** depuis le 2026-12-11

- positions simulées pour 1000 $ : DOT +187 $, ATOM +187 $, RUNE +187 $, BTC -187 $, ETH -187 $, LINK -187 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | yahoo, 2146 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3303 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 499 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 453 semaines |
| Risque géopolitique calme | vert | indice GPR, 15323 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | vert | GDELT, 467 jours |
| Presse mondiale : tensions géopolitiques calmes | vert | GDELT, 467 jours |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | rouge | alternative.me, 3235 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-14 — réponses de Claude du 2026-12-13T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2026-12-13 : **none** — Aucun événement grave confirmé par une source fiable et datée des dernières 24 heures (la recherche ne remonte que des articles non datés ou plus anciens). 
- Paper trading Keel au 2026-12-13 : -7.42 % en 31 jours, pire baisse 8.56 %. Paper run Keel simulé (1000 $), sharpe -5.67, profit factor 0.61, 62 % des ordres des 7 derniers jours refusés car < 10 $ ; critères de passage Keel remplis mais performance négative.
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-12-05 · DOT : Aucune cause propre à DOT trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-06 · HBAR : Aucune cause propre à HBAR trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-06 · XLM : Aucune cause propre à XLM trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-07 · BCH : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement de BCH. 
- 2026-12-07 · APT : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement d'APT. 

## Machine learning

Dernier entraînement le 2026-12-14 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

96793033 règles explorées depuis le début en 298 passages (jugées sur l'apprentissage seul), 202 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-14) :

- mix(a=illiq,b=brk,gate=gpr,hold=14,k=5,la=10,lb=28,sa=1,sb=1,w=0.6) → porte non, déflaté 0.0
- mix(a=z,b=illiq,gate=news_tone,hold=5,k=4,la=28,lb=3,sa=1,sb=1,w=0.4) → porte non, déflaté 0.001
- mix(a=brk,b=illiq,gate=news_tone,hold=7,k=5,la=21,lb=28,sa=1,sb=1,w=0.4) → porte non, déflaté 0.001
- mix(a=riskmom,b=illiq,gate=premium,hold=3,k=4,la=42,lb=7,sa=1,sb=1,w=0.5) → porte non, déflaté 0.004
- mix(a=illiq,b=z,gate=cot,hold=5,k=3,la=3,lb=28,sa=1,sb=1,w=0.6) → porte non, déflaté 0.006
- mix(a=illiq,b=mom,gate=fomc,hold=7,k=4,la=3,lb=28,sa=1,sb=1,w=0.5) → porte non, déflaté 0.001

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.429
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.37

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 30 | -3.12 | 4.26 | -4.22 | 169 | 269 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 30 | -6.78 | 8.2 | -4.59 | 200 | 233 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 30 | -2.13 | 3.84 | -1.81 | 116 | 271 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -2.56 | 4.15 | -3.17 | 163 | 284 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.02 | 2.03 | -1.61 | 68 | 331 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -2.56 | 4.15 | -3.17 | 163 | 284 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.02 | 2.03 | -1.61 | 68 | 331 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -4.38 | 7.44 | -2.8 | 182 | 265 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.46 | 3.45 | -1.18 | 84 | 315 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -5.13 | 8.19 | -3.17 | 163 | 284 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -2.07 | 4.04 | -1.61 | 68 | 331 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -5.13 | 8.19 | -3.17 | 163 | 284 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -2.07 | 4.04 | -1.61 | 68 | 331 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -2.56 | 4.15 | -3.17 | 163 | 284 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.02 | 2.03 | -1.61 | 68 | 331 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -5.99 | 7.76 | -4.65 | 230 | 217 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.26 | 2.4 | -1.41 | 138 | 261 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -2.56 | 4.15 | -3.17 | 163 | 284 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 30 | -1.74 | 3.06 | -2.65 | 98 | 305 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.02 | 2.03 | -1.61 | 68 | 331 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -2.56 | 4.15 | -3.17 | 163 | 284 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.02 | 2.03 | -1.61 | 68 | 331 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -2.56 | 4.15 | -3.17 | 163 | 284 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.02 | 2.03 | -1.61 | 68 | 331 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 31 | -2.72 | 6.49 | -2.04 | 176 | 290 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 31 | -4.78 | 8.19 | -2.94 | 173 | 291 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 31 | -1.97 | 8.81 | -1.02 | 128 | 125 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 31 | -2.86 | 11.86 | -1.15 | 116 | 131 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 31 | -1.33 | 4.04 | -0.99 | 68 | 343 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 31 | -4.79 | 5.28 | -3.38 | 62 | 344 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 31 | -4.01 | 5.48 | -2.49 | 44 | 167 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 31 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 31 | -1.21 | 4.64 | -0.66 | 43 | 167 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 31 | 6.17 | 1.16 | 4.75 | 47 | 354 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 31 | 11.33 | 1.57 | 7.61 | 28 | 175 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 31 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 31 | 7.01 | 1.55 | 6.96 | 70 | 339 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 31 | 2.44 | 3.33 | 1.54 | 43 | 167 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 31 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 31 | 2.67 | 1.66 | 2.93 | 63 | 344 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 31 | 12.56 | 0.94 | 8.97 | 40 | 169 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 31 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 30 | -1.52 | 4.96 | -1.0 | 77 | 314 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 30 | 4.19 | 1.97 | 4.51 | 66 | 320 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 30 | -1.97 | 4.37 | -1.42 | 190 | 258 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 30 | 2.67 | 3.07 | 1.9 | 62 | 323 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 30 | -5.9 | 5.9 | -6.13 | 344 | 177 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 30 | 5.11 | 1.9 | 3.82 | 283 | 211 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 30 | 0.0 | 0.0 | – | 0 | 360 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 31 | 2.84 | 1.99 | 2.65 | 99 | 315 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 31 | 6.57 | 4.7 | 4.47 | 78 | 325 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 31 | 0.0 | 0.0 | – | 0 | 372 | paper | continue | non |
| premium(hold=1) | 1000 | 31 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 31 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 31 | -1.86 | 1.86 | -6.9 | 33 | 10 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 31 | 0.0 | 0.0 | – | 0 | 27 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 31 | -1.86 | 1.86 | -6.9 | 33 | 10 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 31 | 0.0 | 0.0 | – | 0 | 27 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 31 | -1.86 | 1.86 | -6.9 | 33 | 10 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 31 | 0.0 | 0.0 | – | 0 | 27 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 31 | -3.58 | 3.7 | -6.62 | 37 | 11 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 31 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 31 | -0.01 | 0.07 | -0.43 | 2 | 1 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 31 | 0.0 | 0.0 | – | 0 | 2 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 31 | -6.09 | 6.81 | -7.05 | 137 | 106 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 31 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 30 | -9.92 | 18.57 | -1.8 | 124 | 776 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 30 | 0.0 | 0.0 | – | 0 | 899 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 30 | -7.5 | 16.84 | -1.49 | 98 | 802 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 30 | 0.0 | 0.0 | – | 0 | 900 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 30 | -1.9 | 8.16 | -0.59 | 168 | 188 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 30 | 0.0 | 0.0 | – | 0 | 273 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 30 | 4.85 | 7.61 | 1.33 | 98 | 802 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 30 | 0.0 | 0.0 | – | 0 | 900 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 30 | 13.46 | 7.79 | 2.62 | 52 | 848 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 30 | 0.0 | 0.0 | – | 0 | 900 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 30 | -3.53 | 3.53 | -5.73 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 30 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 30 | -2.35 | 2.38 | -4.11 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 30 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 31 | -9.69 | 10.65 | -5.55 | 65 | 341 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 31 | 2.14 | 3.18 | 1.77 | 50 | 353 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 31 | 0.0 | 0.0 | – | 0 | 384 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.56 | [0.59, 2.62] | 116.4 | 12.5 | -9.0 | 0.422 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.57 | [0.52, 2.56] | 95.6 | 18.2 | -8.6 | 0.429 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.421 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.37 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.45, 2.52] | 106.9 | 12.4 | -9.8 | 0.349 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.321 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.286 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.38 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.54] | 83.9 | 14.9 | -12.1 | 0.383 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.388 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.4, 2.52] | 81.2 | 14.8 | -9.4 | 0.378 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.22 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.341 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.311 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.35 | [0.33, 2.44] | 97.2 | 15.8 | -13.9 | 0.29 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.29 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.341 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.43 | [0.33, 2.46] | 74.9 | 15.1 | -12.1 | 0.335 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.341 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.39 | [0.31, 2.44] | 70.0 | 14.6 | -9.8 | 0.311 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.212 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.282 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.282 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.282 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.33 | [0.28, 2.45] | 96.4 | 15.8 | -13.9 | 0.279 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.304 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.238 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.202 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.213 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.268 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.227 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.232 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.151 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.98 | [0.05, 2.0] | 54.4 | 13.1 | -0.8 | 0.117 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.05 | [0.02, 2.01] | 71.6 | 19.6 | -6.2 | 0.145 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.03 | [-0.01, 2.09] | 97.3 | 22.4 | -15.1 | 0.133 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.12 | [-0.01, 2.24] | 119.3 | 29.3 | -8.1 | 0.168 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.9 | [-0.08, 1.84] | 70.3 | 21.0 | 0.5 | 0.092 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.86 | [-0.15, 1.89] | 58.2 | 25.5 | -16.8 | 0.077 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.04 | [-0.18, 2.3] | 81.6 | 27.3 | -12.3 | 0.143 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.79 | [-0.32, 2.01] | 45.9 | 25.0 | -13.6 | 0.067 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.72 | [-0.34, 1.8] | 12.5 | 30.9 | -23.1 | 0.049 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.035 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.37, 1.71] | 27.8 | 23.6 | -18.2 | 0.041 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.041 |
| ml(hold=7,k=0,model=gbm) | non | -0.36 | 0.39 | [-0.7, 1.48] | 6.1 | 22.3 | -19.3 | 0.014 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.84, 1.09] | -9.0 | 20.9 | 3.3 | 0.004 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.92, 1.33] | -20.4 | 62.9 | 2.6 | 0.006 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.95, 1.57] | 7.1 | 49.2 | 6.4 | 0.011 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.23 | [-1.05, 1.5] | -3.4 | 53.9 | 6.3 | 0.007 |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | non | 0.46 | -0.09 | [-1.07, 0.93] | -53.6 | 39.4 | -1.7 | 0.001 |
| ts(hold=1,l=14,s=1,sig=vwapd) | non | 0.46 | -0.05 | [-1.09, 1.06] | -49.4 | 61.2 | -10.5 | 0.002 |
| trend(gate=nasdaq,hold=1,mom=14) | non | 1.5 | 0.17 | [-1.11, 1.46] | -9.3 | 55.8 | 8.5 | 0.005 |
| trend(hold=1,mom=14) | non | 1.4 | 0.17 | [-1.12, 1.39] | -11.2 | 58.0 | 11.9 | 0.005 |
| xsmom(hold=7,k=0,mom=28) | non | 1.47 | -0.07 | [-1.13, 1.02] | -19.9 | 36.1 | -14.7 | 0.001 |
| trend(hold=1,mom=28) | non | 1.59 | 0.12 | [-1.16, 1.29] | -13.0 | 59.3 | 16.6 | 0.004 |
| trend(hold=1,mom=7) | non | 1.57 | 0.07 | [-1.19, 1.32] | -22.2 | 63.7 | 16.5 | 0.003 |
| ts(hold=1,l=10,s=-1,sig=z) | non | -0.87 | -0.13 | [-1.22, 0.84] | -58.2 | 61.9 | 1.1 | 0.001 |
| ts(hold=1,l=14,s=-1,sig=vwapd) | non | -0.66 | -0.21 | [-1.28, 0.82] | -61.1 | 65.7 | 0.8 | 0.001 |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | non | -0.62 | -0.52 | [-1.56, 0.49] | -54.2 | 31.9 | -11.6 | 0.0 |

## Journal des décisions (les 40 dernières)

- 2026-12-02 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-02 — ÉVOLUTION : 167072 règles explorées en 10442 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (94714425 explorées et 130 présentées depuis le début)
- 2026-12-02 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-03 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-03 — ÉVOLUTION : 172544 règles explorées en 10784 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (94886969 explorées et 136 présentées depuis le début)
- 2026-12-03 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-04 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-04 — ÉVOLUTION : 136096 règles explorées en 8506 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (95023065 explorées et 142 présentées depuis le début)
- 2026-12-04 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-05 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-05 — ÉVOLUTION : 213712 règles explorées en 13357 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (95236777 explorées et 148 présentées depuis le début)
- 2026-12-05 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-06 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-06 — ÉVOLUTION : 213648 règles explorées en 13353 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (95450425 explorées et 154 présentées depuis le début)
- 2026-12-06 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-07 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-07 — ÉVOLUTION : 163296 règles explorées en 10206 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (95613721 explorées et 160 présentées depuis le début)
- 2026-12-07 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-08 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-08 — ÉVOLUTION : 177552 règles explorées en 11097 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (95791273 explorées et 166 présentées depuis le début)
- 2026-12-08 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-09 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-09 — ÉVOLUTION : 122672 règles explorées en 7667 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (95913945 explorées et 172 présentées depuis le début)
- 2026-12-09 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-10 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-10 — ÉVOLUTION : 245088 règles explorées en 15318 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (96159033 explorées et 178 présentées depuis le début)
- 2026-12-10 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-11 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-11 — ÉVOLUTION : 125072 règles explorées en 7817 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (96284105 explorées et 184 présentées depuis le début)
- 2026-12-11 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-11 — champion : carry(carry=7,hold=7,k=3) (Sharpe paper 10.02 sur 28 jours)
- 2026-12-12 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-12 — ÉVOLUTION : 124880 règles explorées en 7805 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (96408985 explorées et 190 présentées depuis le début)
- 2026-12-12 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-13 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-13 — ÉVOLUTION : 210768 règles explorées en 13173 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (96619753 explorées et 196 présentées depuis le début)
- 2026-12-13 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-14 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-14 — ÉVOLUTION : 173280 règles explorées en 10830 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (96793033 explorées et 202 présentées depuis le début)
- 2026-12-14 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
