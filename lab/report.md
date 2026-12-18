# Laboratoire hl-swarm — rapport

Généré le 2026-12-18 06:46 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-17

Simulation uniquement : aucun ordre réel.

## Champion

**carry(carry=7,hold=7,k=3)** depuis le 2026-12-11

- positions simulées pour 1000 $ : ATOM +189 $, INJ +189 $, RUNE +189 $, ETH -189 $, LINK -189 $, UNI -189 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | yahoo, 2149 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3307 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 501 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 454 semaines |
| Risque géopolitique calme | vert | indice GPR, 15323 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | vert | GDELT, 466 jours |
| Presse mondiale : tensions géopolitiques calmes | indisponible | indisponible (RuntimeError) |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | rouge | alternative.me, 3238 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-18 — réponses de Claude du 2026-12-17T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2026-12-17 : **none** — Aucune source fiable et datee des dernieres 24 heures n'a ete trouvee pour un evenement grave (piratage ou faillite d'exchange, panne d'Hyperliquid, decrochage de stablecoin, choc reglementaire, escalade militaire majeure). Les resultats de recherche concernent des episodes plus anciens. 
- Paper trading Keel au 2026-12-17 : -6.88 % en 35 jours, pire baisse 8.59 %. Paper simule, capital 1000 USD, rendement positions ouvertes incluses; 86 ordres sur 141 sur 7 jours refuses sous le minimum de 10 USD; ecart au backtest -38.8 bps.
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-12-05 · DOT : Aucune cause propre à DOT trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-06 · HBAR : Aucune cause propre à HBAR trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-06 · XLM : Aucune cause propre à XLM trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-07 · BCH : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement de BCH. 
- 2026-12-07 · APT : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement d'APT. 

## Machine learning

Dernier entraînement le 2026-12-18 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

97538937 règles explorées depuis le début en 302 passages (jugées sur l'apprentissage seul), 226 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-18) :

- mix(a=riskmom,b=illiq,gate=stable,hold=2,k=5,la=42,lb=7,sa=1,sb=1,w=0.4) → porte non, déflaté 0.002
- mix(a=illiq,b=brk,gate=news_tone,hold=14,k=5,la=42,lb=28,sa=1,sb=1,w=0.7) → porte non, déflaté 0.0
- mix(a=vwapd,b=illiq,hold=7,k=4,la=28,lb=10,sa=1,sb=1,w=0.5) → porte non, déflaté 0.0
- mix(a=illiq,b=vwapd,gate=news_tone,hold=14,k=4,la=21,lb=3,sa=1,sb=1,w=0.5) → porte non, déflaté 0.0
- mix(a=illiq,b=riskmom,hold=7,k=4,la=14,lb=28,sa=1,sb=1,w=0.5) → porte non, déflaté 0.001
- mix(a=brk,b=illiq,gate=premium,hold=5,k=5,la=42,lb=28,sa=1,sb=1,w=0.3) → porte non, déflaté 0.003

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.429
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.371

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 34 | -2.88 | 4.31 | -3.51 | 187 | 308 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 34 | -6.59 | 8.2 | -4.1 | 216 | 273 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 34 | -1.79 | 3.84 | -1.41 | 130 | 312 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -2.46 | 4.15 | -2.82 | 179 | 324 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -0.84 | 2.03 | -1.25 | 82 | 372 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -2.46 | 4.15 | -2.82 | 179 | 324 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -0.84 | 2.03 | -1.25 | 82 | 372 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -4.19 | 7.44 | -2.47 | 198 | 305 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -1.12 | 3.45 | -0.83 | 98 | 356 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -4.94 | 8.19 | -2.82 | 179 | 324 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -1.72 | 4.04 | -1.25 | 82 | 372 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -4.94 | 8.19 | -2.82 | 179 | 324 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -1.72 | 4.04 | -1.25 | 82 | 372 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -2.46 | 4.15 | -2.82 | 179 | 324 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -0.84 | 2.03 | -1.25 | 82 | 372 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -5.64 | 7.76 | -4.02 | 266 | 237 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -0.9 | 2.4 | -0.93 | 176 | 278 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -2.46 | 4.15 | -2.82 | 179 | 324 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 34 | -1.5 | 3.07 | -2.09 | 98 | 353 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -0.84 | 2.03 | -1.25 | 82 | 372 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -2.46 | 4.15 | -2.82 | 179 | 324 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -0.84 | 2.03 | -1.25 | 82 | 372 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -2.46 | 4.15 | -2.82 | 179 | 324 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -0.84 | 2.03 | -1.25 | 82 | 372 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 35 | -1.39 | 6.49 | -0.9 | 194 | 329 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 35 | -4.59 | 8.19 | -2.6 | 189 | 331 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 35 | -0.24 | 9.25 | -0.02 | 142 | 142 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 35 | -3.09 | 12.85 | -1.15 | 128 | 149 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 35 | -0.98 | 4.04 | -0.67 | 82 | 384 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 35 | -4.81 | 5.28 | -2.95 | 78 | 384 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 35 | -3.66 | 5.48 | -2.08 | 52 | 187 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 35 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 35 | 0.07 | 4.64 | 0.13 | 51 | 187 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 35 | 8.58 | 1.16 | 5.96 | 53 | 399 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 35 | 15.13 | 1.57 | 8.81 | 32 | 197 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 35 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 35 | 7.22 | 1.84 | 6.4 | 83 | 380 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 35 | 0.69 | 4.98 | 0.45 | 51 | 187 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 35 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 35 | 4.55 | 1.66 | 4.19 | 73 | 387 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 35 | 13.56 | 0.94 | 8.63 | 44 | 191 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 35 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 34 | -0.52 | 4.96 | -0.26 | 85 | 358 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 34 | 6.1 | 1.97 | 5.81 | 76 | 363 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 34 | 0.14 | 4.37 | 0.17 | 206 | 298 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 34 | 1.77 | 3.07 | 1.18 | 68 | 368 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 34 | -4.79 | 5.9 | -4.4 | 396 | 198 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 34 | 5.59 | 1.91 | 3.87 | 321 | 240 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 34 | 0.0 | 0.0 | – | 0 | 408 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 35 | 3.96 | 2.08 | 3.31 | 114 | 355 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 35 | 6.63 | 4.7 | 4.17 | 88 | 368 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 35 | 0.0 | 0.0 | – | 0 | 420 | paper | continue | non |
| premium(hold=1) | 1000 | 35 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 35 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 35 | -1.93 | 1.93 | -6.68 | 36 | 10 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 35 | 0.0 | 0.0 | – | 0 | 29 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 35 | -1.93 | 1.93 | -6.68 | 36 | 10 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 35 | 0.0 | 0.0 | – | 0 | 29 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 35 | -1.93 | 1.93 | -6.68 | 36 | 10 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 35 | 0.0 | 0.0 | – | 0 | 29 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 35 | -3.7 | 3.82 | -6.43 | 40 | 11 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 35 | 0.0 | 0.0 | – | 0 | 32 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 35 | -0.01 | 0.07 | -0.41 | 2 | 1 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 35 | 0.0 | 0.0 | – | 0 | 2 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 35 | -7.26 | 7.31 | -7.43 | 159 | 118 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 35 | 0.0 | 0.0 | – | 0 | 205 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 34 | -8.32 | 18.57 | -1.34 | 153 | 867 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 34 | 0.0 | 0.0 | – | 0 | 1019 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 34 | -7.43 | 16.84 | -1.31 | 119 | 901 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 34 | 0.0 | 0.0 | – | 0 | 1020 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 34 | -1.6 | 8.16 | -0.44 | 173 | 196 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 34 | 0.0 | 0.0 | – | 0 | 284 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 34 | 4.38 | 7.61 | 1.13 | 119 | 901 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 34 | 0.0 | 0.0 | – | 0 | 1020 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 34 | 13.52 | 7.79 | 2.42 | 57 | 963 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 34 | 0.0 | 0.0 | – | 0 | 1020 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 34 | -3.53 | 3.53 | -5.36 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 34 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 34 | -2.35 | 2.38 | -3.86 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 34 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 35 | -10.15 | 10.65 | -5.19 | 79 | 382 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 35 | -0.42 | 5.24 | -0.21 | 61 | 395 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 35 | 0.0 | 0.0 | – | 0 | 432 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.56 | [0.59, 2.62] | 116.4 | 12.5 | -9.0 | 0.423 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.57 | [0.52, 2.56] | 95.6 | 18.2 | -8.6 | 0.429 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.421 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.371 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.45, 2.52] | 106.9 | 12.4 | -9.8 | 0.35 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.321 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.287 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.381 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.54] | 83.9 | 14.9 | -12.1 | 0.384 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.388 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.4, 2.52] | 81.2 | 14.8 | -9.4 | 0.379 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.22 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.341 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.312 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.35 | [0.33, 2.44] | 97.2 | 15.8 | -13.9 | 0.29 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.291 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.341 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.341 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.39 | [0.31, 2.44] | 70.0 | 14.6 | -9.8 | 0.312 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.213 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.283 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.283 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.283 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.304 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.26 | [0.26, 2.3] | 57.2 | 15.7 | -13.8 | 0.242 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.238 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.203 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.213 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.268 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.228 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.232 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.152 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.12 | [0.07, 2.15] | 29.2 | 16.4 | -14.2 | 0.17 |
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
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.36, 1.72] | 28.4 | 23.6 | -18.2 | 0.042 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.035 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.041 |
| ml(hold=7,k=0,model=gbm) | non | -0.16 | 0.58 | [-0.46, 1.68] | 18.8 | 22.0 | -17.9 | 0.032 |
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
