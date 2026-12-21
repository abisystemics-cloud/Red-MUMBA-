# Laboratoire hl-swarm — rapport

Généré le 2026-12-21 06:59 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-20

Simulation uniquement : aucun ordre réel.

## Champion

**carry(carry=7,hold=7,k=3)** depuis le 2026-12-11

- positions simulées pour 1000 $ : ATOM +186 $, INJ +186 $, RUNE +186 $, ETH -186 $, LINK -186 $, UNI -186 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | yahoo, 2150 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3310 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 501 jours |
| Gérants d'actifs CME en hausse (4 sem.) | vert | CFTC, 455 semaines |
| Risque géopolitique calme | vert | indice GPR, 15323 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | rouge | GDELT, 466 jours |
| Presse mondiale : tensions géopolitiques calmes | vert | GDELT, 466 jours |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | vert | alternative.me, 3242 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-21 — réponses de Claude du 2026-12-20T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2026-12-20 : **none** — Aucun événement grave daté des dernières 24 h trouvé (le piratage de Binance de 6,4 Md$ date du 29/10/2026, sans incident Hyperliquid signalé depuis). Pas de source fiable et datée de moins de 24 h pour un autre choc. [source](https://www.fxstreet.com/cryptocurrencies/news/is-your-exchange-collateral-safe-after-the-binance-hack-and-mica-202612180901)
- Paper trading Keel au 2026-12-20 : -5.85 % en 38 jours, pire baisse 8.59 %. Paper simulé 1000 $, démarré le 13/11 ; rendement positions ouvertes incluses ; 48 % des ordres refusés (< 10 $ minimum) ; écart au backtest Keel -36,8 bps.
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-12-05 · DOT : Aucune cause propre à DOT trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-06 · HBAR : Aucune cause propre à HBAR trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-06 · XLM : Aucune cause propre à XLM trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-07 · BCH : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement de BCH. 
- 2026-12-07 · APT : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement d'APT. 

## Machine learning

Dernier entraînement le 2026-12-21 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

98170185 règles explorées depuis le début en 305 passages (jugées sur l'apprentissage seul), 244 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-21) :

- mix(a=illiq,b=brk,gate=geo_news,hold=14,k=5,la=5,lb=21,sa=1,sb=1,w=0.7) → porte non, déflaté 0.0
- mix(a=riskmom,b=illiq,gate=geo_news,hold=3,k=5,la=42,lb=2,sa=1,sb=1,w=0.4) → porte non, déflaté 0.001
- mix(a=illiq,b=z,gate=news_tone,hold=3,k=3,la=5,lb=42,sa=1,sb=1,w=0.3) → porte non, déflaté 0.005
- mix(a=illiq,b=riskmom,gate=nasdaq,hold=2,k=4,la=3,lb=28,sa=1,sb=1,w=0.6) → porte non, déflaté 0.011
- mix(a=brk,b=illiq,gate=gpr,hold=5,k=4,la=42,lb=14,sa=1,sb=1,w=0.3) → porte non, déflaté 0.0
- mix(a=mom,b=illiq,hold=5,k=4,la=28,lb=3,sa=1,sb=1,w=0.4) → porte non, déflaté 0.001

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.422
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.364

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 37 | -3.19 | 4.74 | -3.61 | 206 | 332 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 37 | -7.35 | 9.54 | -4.26 | 247 | 283 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 37 | -3.28 | 4.97 | -2.49 | 152 | 324 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -2.37 | 4.79 | -2.43 | 202 | 342 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -1.69 | 2.7 | -2.38 | 94 | 394 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -2.93 | 5.34 | -2.91 | 210 | 334 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -2.2 | 3.2 | -2.94 | 104 | 384 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -4.97 | 8.81 | -2.74 | 229 | 315 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -2.62 | 4.59 | -1.91 | 120 | 368 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -5.71 | 9.52 | -3.05 | 210 | 334 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -3.22 | 5.17 | -2.26 | 104 | 384 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -5.71 | 9.52 | -3.05 | 210 | 334 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -3.22 | 5.17 | -2.26 | 104 | 384 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -2.78 | 4.76 | -2.99 | 194 | 350 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -1.52 | 2.53 | -2.15 | 84 | 404 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -6.0 | 8.56 | -3.97 | 307 | 237 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -2.04 | 3.18 | -2.04 | 210 | 278 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -2.78 | 4.76 | -2.99 | 194 | 350 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 37 | -2.23 | 3.67 | -2.91 | 114 | 378 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -1.52 | 2.53 | -2.15 | 84 | 404 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -2.78 | 4.76 | -2.99 | 194 | 350 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -1.52 | 2.53 | -2.15 | 84 | 404 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -2.78 | 4.76 | -2.99 | 194 | 350 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -1.52 | 2.53 | -2.15 | 84 | 404 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 38 | -2.72 | 6.74 | -1.71 | 226 | 339 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 38 | -5.36 | 9.52 | -2.85 | 220 | 341 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 38 | -1.85 | 9.25 | -0.79 | 156 | 153 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 234 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 38 | -5.4 | 14.37 | -1.98 | 146 | 158 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 234 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 38 | -2.49 | 5.17 | -1.7 | 104 | 396 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 38 | -5.93 | 6.37 | -3.49 | 101 | 396 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 38 | -4.99 | 6.48 | -2.74 | 52 | 205 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 38 | 0.0 | 0.0 | – | 0 | 234 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 38 | -1.72 | 5.28 | -0.85 | 51 | 205 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 234 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 38 | 7.56 | 1.16 | 4.96 | 76 | 411 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 38 | 14.53 | 1.57 | 7.88 | 35 | 213 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 38 | 0.0 | 0.0 | – | 0 | 234 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 38 | 5.6 | 2.85 | 4.56 | 106 | 392 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 38 | -0.97 | 6.84 | -0.37 | 51 | 205 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 38 | 0.0 | 0.0 | – | 0 | 234 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 38 | 4.0 | 1.66 | 3.49 | 96 | 399 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 38 | 11.59 | 2.48 | 6.68 | 47 | 207 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 38 | 0.0 | 0.0 | – | 0 | 234 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 37 | -2.11 | 4.96 | -1.22 | 107 | 370 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 37 | 4.81 | 1.97 | 4.24 | 98 | 375 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 37 | 0.16 | 4.37 | 0.18 | 243 | 306 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 37 | 0.27 | 3.65 | 0.24 | 91 | 380 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 37 | -5.43 | 6.13 | -4.55 | 436 | 204 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 37 | 5.45 | 1.91 | 3.53 | 357 | 248 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 37 | 0.0 | 0.0 | – | 0 | 442 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 38 | 4.85 | 2.08 | 3.73 | 142 | 365 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 38 | 5.59 | 4.7 | 3.25 | 113 | 380 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 38 | 0.0 | 0.0 | – | 0 | 454 | paper | continue | non |
| premium(hold=1) | 1000 | 38 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 38 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 38 | -1.98 | 1.98 | -3.44 | 76 | 51 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 38 | 0.0 | 0.0 | – | 0 | 97 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 38 | -1.98 | 1.98 | -3.44 | 76 | 51 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 38 | 0.0 | 0.0 | – | 0 | 97 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 38 | -1.98 | 1.98 | -3.44 | 76 | 51 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 38 | 0.0 | 0.0 | – | 0 | 97 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 38 | -3.84 | 3.95 | -3.32 | 80 | 52 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 38 | 0.0 | 0.0 | – | 0 | 100 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 38 | -0.02 | 0.18 | -0.24 | 5 | 3 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 38 | 0.0 | 0.0 | – | 0 | 6 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 38 | -6.54 | 7.31 | -4.76 | 175 | 171 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 38 | 0.0 | 0.0 | – | 0 | 271 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 37 | -8.52 | 18.57 | -1.29 | 171 | 937 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 37 | 0.0 | 0.0 | – | 0 | 1107 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 37 | -6.48 | 16.84 | -1.04 | 142 | 966 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 37 | 0.0 | 0.0 | – | 0 | 1108 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 37 | -0.65 | 8.16 | -0.09 | 183 | 202 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 37 | 0.0 | 0.0 | – | 0 | 298 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 37 | 3.07 | 7.61 | 0.83 | 142 | 966 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 37 | 0.0 | 0.0 | – | 0 | 1108 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 37 | 10.0 | 8.9 | 1.8 | 74 | 1034 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 37 | 0.0 | 0.0 | – | 0 | 1108 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 37 | -3.53 | 3.53 | -5.13 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 37 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 37 | -2.35 | 2.38 | -3.7 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 37 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 38 | -11.57 | 12.41 | -5.59 | 102 | 394 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 38 | -1.33 | 7.0 | -0.75 | 85 | 407 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 38 | 0.0 | 0.0 | – | 0 | 466 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.56 | [0.59, 2.62] | 116.4 | 12.5 | -9.0 | 0.415 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.57 | [0.52, 2.56] | 95.6 | 18.2 | -8.6 | 0.422 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.414 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.364 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.45, 2.52] | 106.9 | 12.4 | -9.8 | 0.343 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.315 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.281 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.374 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.54] | 83.9 | 14.9 | -12.1 | 0.377 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.381 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.4, 2.52] | 81.2 | 14.8 | -9.4 | 0.371 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.214 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.334 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.305 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.35 | [0.33, 2.44] | 97.2 | 15.8 | -13.9 | 0.284 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.285 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.43 | [0.33, 2.46] | 74.9 | 15.1 | -12.1 | 0.329 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.334 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.39 | [0.31, 2.44] | 70.0 | 14.6 | -9.8 | 0.305 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.207 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.276 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.276 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.33 | [0.28, 2.45] | 96.4 | 15.8 | -13.9 | 0.273 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.298 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.26 | [0.26, 2.3] | 57.2 | 15.7 | -13.8 | 0.237 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.232 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.197 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.208 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.262 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.222 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.227 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.148 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.12 | [0.07, 2.15] | 29.2 | 16.4 | -14.2 | 0.165 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.98 | [0.05, 2.0] | 54.4 | 13.1 | -0.8 | 0.113 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.05 | [0.02, 2.01] | 71.6 | 19.6 | -6.2 | 0.141 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.03 | [-0.01, 2.09] | 97.3 | 22.4 | -15.1 | 0.129 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.12 | [-0.01, 2.24] | 119.3 | 29.3 | -8.1 | 0.163 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.9 | [-0.08, 1.84] | 70.3 | 21.0 | 0.5 | 0.089 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.86 | [-0.15, 1.89] | 58.2 | 25.5 | -16.8 | 0.074 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.04 | [-0.18, 2.3] | 81.6 | 27.3 | -12.3 | 0.139 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.79 | [-0.32, 2.01] | 45.9 | 25.0 | -13.6 | 0.064 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.72 | [-0.34, 1.8] | 12.5 | 30.9 | -23.1 | 0.047 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.36, 1.72] | 28.4 | 23.6 | -18.2 | 0.04 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.034 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.04 |
| ml(hold=7,k=0,model=gbm) | non | -0.09 | 0.58 | [-0.47, 1.71] | 18.3 | 22.1 | -18.8 | 0.03 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.84, 1.09] | -9.0 | 20.9 | 3.3 | 0.004 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.92, 1.33] | -20.4 | 62.9 | 2.6 | 0.006 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.95, 1.57] | 7.1 | 49.2 | 6.4 | 0.01 |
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
