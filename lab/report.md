# Laboratoire hl-swarm — rapport

Généré le 2026-12-10 03:04 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-09

Simulation uniquement : aucun ordre réel.

## Champion

**blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5)** depuis le 2026-11-14 (provisoire)

- positions simulées pour 1000 $ : ADA +42 $, ARB +42 $, OP +42 $, BCH +42 $, TRX +42 $, RUNE +42 $, BTC -42 $, XRP -42 $, INJ -42 $, AAVE -42 $, ETC -42 $, ICP -42 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | fred, 2143 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3299 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 495 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 452 semaines |
| Risque géopolitique calme | vert | indice GPR, 15316 jours |
| Hors fenêtre de décision de la Fed | rouge | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | rouge | GDELT, 468 jours |
| Presse mondiale : tensions géopolitiques calmes | indisponible | indisponible (RuntimeError) |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | rouge | alternative.me, 3231 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-10 — réponses de Claude du 2026-12-09T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2026-12-09 : **none** — Aucun événement grave daté des dernières 24 heures n'a été trouvé (pas de source fiable et datée sur un piratage d'exchange, une panne d'Hyperliquid, un décrochage de stablecoin, un choc réglementaire ou une escalade militaire majeure). 
- Paper trading Keel au 2026-12-09 : -5.71 % en 27 jours, pire baisse 7.50 %. Paper run Keel (capital simulé 1000 $), 26 jours, 27 évaluations ; profit factor 0,58, taux de gain 23,7 %. 47 % des ordres des 7 derniers jours refusés car < 10 $ (compte ~943 $) : positions bloquées
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-12-05 · DOT : Aucune cause propre à DOT trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-06 · HBAR : Aucune cause propre à HBAR trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-06 · XLM : Aucune cause propre à XLM trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-07 · BCH : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement de BCH. 
- 2026-12-07 · APT : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement d'APT. 

## Machine learning

Dernier entraînement le 2026-12-10 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

96159033 règles explorées depuis le début en 294 passages (jugées sur l'apprentissage seul), 178 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-10) :

- mix(a=illiq,b=mom,gate=gpr,hold=3,k=5,la=5,lb=28,sa=1,sb=1,w=0.6) → porte non, déflaté 0.001
- mix(a=z,b=illiq,gate=risk_on,hold=2,k=5,la=14,lb=10,sa=1,sb=1,w=0.4) → porte non, déflaté 0.007
- mix(a=illiq,b=brk,gate=geo_news,hold=7,k=5,la=14,lb=21,sa=1,sb=1,w=0.6) → porte non, déflaté 0.0
- mix(a=brk,b=illiq,gate=nasdaq,hold=7,k=4,la=42,lb=14,sa=1,sb=1,w=0.5) → porte non, déflaté 0.001
- mix(a=illiq,b=vwapd,gate=news_tone,hold=14,k=5,la=28,lb=3,sa=1,sb=1,w=0.6) → porte non, déflaté 0.0
- mix(a=illiq,b=riskmom,gate=cot,hold=2,k=4,la=3,lb=28,sa=1,sb=1,w=0.6) → porte non, déflaté 0.027

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.454
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.394

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 26 | -3.12 | 4.25 | -4.59 | 145 | 233 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 26 | -6.8 | 8.2 | -5.01 | 182 | 194 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 26 | -0.27 | 2.01 | -0.2 | 101 | 231 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -2.57 | 4.15 | -3.45 | 145 | 245 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.08 | 1.11 | -0.11 | 53 | 291 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -2.57 | 4.15 | -3.45 | 145 | 245 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.08 | 1.11 | -0.11 | 53 | 291 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -4.29 | 7.35 | -2.96 | 154 | 236 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | 0.52 | 1.76 | 0.57 | 65 | 279 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -5.15 | 8.19 | -3.45 | 145 | 245 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.2 | 2.22 | -0.11 | 53 | 291 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -5.15 | 8.19 | -3.45 | 145 | 245 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.2 | 2.22 | -0.11 | 53 | 291 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -2.57 | 4.15 | -3.45 | 145 | 245 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.08 | 1.11 | -0.11 | 53 | 291 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -5.97 | 7.74 | -5.0 | 203 | 187 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.29 | 1.71 | -0.32 | 111 | 233 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -2.57 | 4.15 | -3.45 | 145 | 245 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 26 | -0.94 | 2.73 | -1.55 | 82 | 265 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.08 | 1.11 | -0.11 | 53 | 291 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -2.57 | 4.15 | -3.45 | 145 | 245 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.08 | 1.11 | -0.11 | 53 | 291 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -2.57 | 4.15 | -3.45 | 145 | 245 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | -0.08 | 1.11 | -0.11 | 53 | 291 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 27 | -1.74 | 5.55 | -1.37 | 156 | 252 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 27 | -4.8 | 8.19 | -3.19 | 155 | 252 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 27 | -1.7 | 8.55 | -0.96 | 112 | 109 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 168 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 27 | -2.95 | 11.81 | -1.27 | 104 | 113 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 168 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 27 | 0.55 | 2.22 | 0.56 | 53 | 303 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 27 | -4.72 | 5.06 | -3.61 | 49 | 303 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 27 | -3.74 | 5.22 | -2.61 | 36 | 147 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 27 | 0.0 | 0.0 | – | 0 | 168 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 27 | 0.46 | 3.03 | 0.41 | 34 | 148 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 168 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 27 | 4.29 | 1.16 | 3.81 | 39 | 310 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 27 | 9.67 | 1.57 | 7.33 | 20 | 155 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 27 | 0.0 | 0.0 | – | 0 | 168 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 27 | 8.47 | 0.84 | 9.79 | 55 | 299 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 27 | 5.6 | 3.06 | 3.8 | 35 | 147 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 27 | 0.0 | 0.0 | – | 0 | 168 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 27 | 2.9 | 1.66 | 3.52 | 53 | 301 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 27 | 12.31 | 0.79 | 9.81 | 30 | 150 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 27 | 0.0 | 0.0 | – | 0 | 168 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 26 | -2.03 | 4.96 | -1.51 | 62 | 274 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 26 | 3.01 | 1.97 | 3.62 | 51 | 280 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 26 | -1.04 | 4.37 | -0.78 | 182 | 214 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 26 | 1.44 | 3.07 | 1.17 | 50 | 281 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 26 | -4.7 | 4.7 | -5.46 | 299 | 152 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 26 | 5.51 | 1.9 | 4.72 | 251 | 179 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 26 | 0.0 | 0.0 | – | 0 | 312 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 27 | 4.49 | 1.85 | 4.83 | 85 | 274 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 27 | 5.67 | 4.7 | 4.31 | 64 | 284 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 27 | 0.0 | 0.0 | – | 0 | 324 | paper | continue | non |
| premium(hold=1) | 1000 | 27 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 27 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 27 | -1.86 | 1.86 | -7.44 | 32 | 10 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 27 | 0.0 | 0.0 | – | 0 | 26 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 27 | -1.86 | 1.86 | -7.44 | 32 | 10 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 27 | 0.0 | 0.0 | – | 0 | 26 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 27 | -1.86 | 1.86 | -7.44 | 32 | 10 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 27 | 0.0 | 0.0 | – | 0 | 26 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 27 | -3.58 | 3.7 | -7.14 | 36 | 11 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 27 | 0.0 | 0.0 | – | 0 | 29 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 27 | -0.01 | 0.07 | -0.46 | 2 | 1 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 27 | 0.0 | 0.0 | – | 0 | 2 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 27 | -6.67 | 6.67 | -8.69 | 101 | 73 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 27 | 0.0 | 0.0 | – | 0 | 124 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 26 | -7.45 | 18.57 | -1.39 | 108 | 672 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 26 | 0.0 | 0.0 | – | 0 | 780 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 26 | -5.53 | 16.84 | -1.13 | 89 | 691 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 26 | 0.0 | 0.0 | – | 0 | 780 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 26 | -1.82 | 8.16 | -0.6 | 166 | 186 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 26 | 0.0 | 0.0 | – | 0 | 269 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 26 | 2.87 | 7.61 | 0.97 | 89 | 691 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 26 | 0.0 | 0.0 | – | 0 | 780 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 26 | 11.2 | 7.79 | 2.44 | 46 | 734 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 26 | 0.0 | 0.0 | – | 0 | 780 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 26 | -3.53 | 3.53 | -6.18 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 26 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 26 | -2.35 | 2.38 | -4.42 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 26 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 27 | -9.52 | 10.65 | -5.94 | 50 | 301 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 27 | 1.88 | 3.06 | 1.71 | 38 | 311 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 27 | 0.0 | 0.0 | – | 0 | 336 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.56 | [0.59, 2.62] | 116.4 | 12.5 | -9.0 | 0.446 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.57 | [0.52, 2.56] | 95.6 | 18.2 | -8.6 | 0.454 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.445 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.394 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.45, 2.52] | 106.9 | 12.4 | -9.8 | 0.372 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.343 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.307 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.404 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.54] | 83.9 | 14.9 | -12.1 | 0.408 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.412 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.4, 2.52] | 81.2 | 14.8 | -9.4 | 0.402 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.239 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.364 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.333 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.35 | [0.33, 2.44] | 97.2 | 15.8 | -13.9 | 0.311 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.312 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.43 | [0.33, 2.46] | 74.9 | 15.1 | -12.1 | 0.358 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.364 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.39 | [0.31, 2.44] | 70.0 | 14.6 | -9.8 | 0.334 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.23 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.303 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.303 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.33 | [0.28, 2.45] | 96.4 | 15.8 | -13.9 | 0.3 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.326 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.26 | [0.26, 2.3] | 57.2 | 15.7 | -13.8 | 0.262 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.257 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.22 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.231 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.289 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.246 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.251 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.166 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.12 | [0.07, 2.15] | 29.2 | 16.4 | -14.2 | 0.186 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.98 | [0.05, 2.0] | 54.4 | 13.1 | -0.8 | 0.129 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.05 | [0.02, 2.01] | 71.6 | 19.6 | -6.2 | 0.159 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.03 | [-0.01, 2.09] | 97.3 | 22.4 | -15.1 | 0.146 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.12 | [-0.01, 2.24] | 119.3 | 29.3 | -8.1 | 0.184 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.9 | [-0.08, 1.84] | 70.3 | 21.0 | 0.5 | 0.102 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.86 | [-0.15, 1.89] | 58.2 | 25.5 | -16.8 | 0.087 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.04 | [-0.18, 2.3] | 81.6 | 27.3 | -12.3 | 0.157 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.79 | [-0.32, 2.01] | 45.9 | 25.0 | -13.6 | 0.075 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.72 | [-0.34, 1.8] | 12.5 | 30.9 | -23.1 | 0.056 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.36, 1.72] | 28.4 | 23.6 | -18.2 | 0.048 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.04 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.047 |
| ml(hold=7,k=0,model=gbm) | non | -0.09 | 0.58 | [-0.47, 1.71] | 18.3 | 22.1 | -18.8 | 0.036 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.84, 1.09] | -9.0 | 20.9 | 3.3 | 0.005 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.92, 1.33] | -20.4 | 62.9 | 2.6 | 0.007 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.95, 1.57] | 7.1 | 49.2 | 6.4 | 0.012 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.23 | [-1.05, 1.5] | -3.4 | 53.9 | 6.3 | 0.008 |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | non | 0.46 | -0.09 | [-1.07, 0.93] | -53.6 | 39.4 | -1.7 | 0.002 |
| ts(hold=1,l=14,s=1,sig=vwapd) | non | 0.46 | -0.05 | [-1.09, 1.06] | -49.4 | 61.2 | -10.5 | 0.002 |
| trend(gate=nasdaq,hold=1,mom=14) | non | 1.5 | 0.17 | [-1.11, 1.46] | -9.3 | 55.8 | 8.5 | 0.006 |
| trend(hold=1,mom=14) | non | 1.4 | 0.17 | [-1.12, 1.39] | -11.2 | 58.0 | 11.9 | 0.006 |
| xsmom(hold=7,k=0,mom=28) | non | 1.47 | -0.07 | [-1.13, 1.02] | -19.9 | 36.1 | -14.7 | 0.002 |
| trend(hold=1,mom=28) | non | 1.59 | 0.12 | [-1.16, 1.29] | -13.0 | 59.3 | 16.6 | 0.005 |
| trend(hold=1,mom=7) | non | 1.57 | 0.07 | [-1.19, 1.32] | -22.2 | 63.7 | 16.5 | 0.004 |
| ts(hold=1,l=10,s=-1,sig=z) | non | -0.87 | -0.13 | [-1.22, 0.84] | -58.2 | 61.9 | 1.1 | 0.001 |
| ts(hold=1,l=14,s=-1,sig=vwapd) | non | -0.66 | -0.21 | [-1.28, 0.82] | -61.1 | 65.7 | 0.8 | 0.001 |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | non | -0.62 | -0.52 | [-1.56, 0.49] | -54.2 | 31.9 | -11.6 | 0.0 |

## Journal des décisions (les 40 dernières)

- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : BALAYAGE TERMINÉ — les 92490684 combinaisons de la grille ont toutes été essayées
- 2026-11-28 — ÉVOLUTION : 147593 règles explorées en 9226 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (94032601 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-29 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-29 — ÉVOLUTION : 122368 règles explorées en 7648 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (94154969 explorées et 112 présentées depuis le début)
- 2026-11-29 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-30 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-30 — ÉVOLUTION : 214288 règles explorées en 13393 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (94369257 explorées et 118 présentées depuis le début)
- 2026-11-30 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-12-01 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-01 — ÉVOLUTION : 178096 règles explorées en 11131 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (94547353 explorées et 124 présentées depuis le début)
- 2026-12-01 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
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
