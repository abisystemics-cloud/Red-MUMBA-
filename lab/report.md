# Laboratoire hl-swarm — rapport

Généré le 2026-12-07 02:39 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-06

Simulation uniquement : aucun ordre réel.

## Champion

**blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5)** depuis le 2026-11-14 (provisoire)

- positions simulées pour 1000 $ : ADA +42 $, ARB +42 $, OP +42 $, BCH +42 $, TRX +42 $, RUNE +42 $, BTC -42 $, XRP -42 $, INJ -42 $, AAVE -42 $, ETC -42 $, ICP -42 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | fred, 2141 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3296 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 523 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 452 semaines |
| Risque géopolitique calme | vert | indice GPR, 15310 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | vert | GDELT, 468 jours |
| Presse mondiale : tensions géopolitiques calmes | indisponible | indisponible (RuntimeError) |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | rouge | alternative.me, 3228 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-07 — réponses de Claude du 2026-12-06T23:41Z lues : risque none, Keel, mouvement HBAR, mouvement XLM.

- Risque signalé pour le 2026-12-06 : **none** — Aucun événement grave (piratage ou faillite d'exchange, panne d'Hyperliquid, décrochage de stablecoin, choc réglementaire, escalade militaire) trouvé dans une source fiable datée des dernières 24 h. Les résultats de recherche étaient anciens ou non datés. 
- Paper trading Keel au 2026-12-06 : -5.36 % en 24 jours, pire baisse 7.11 %. Paper Keel (1 000 $ simulés) : -5,36 % net, drawdown courant 6,5 %, 42 % des ordres des 7 derniers jours refusés sous le minimum de 10 $ (compte à 947 $).
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-12-05 · TIA : Aucune cause propre à TIA trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-05 · RUNE : Aucune cause propre à RUNE trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-05 · DOT : Aucune cause propre à DOT trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-06 · HBAR : Aucune cause propre à HBAR trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-06 · XLM : Aucune cause propre à XLM trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 

## Machine learning

Dernier entraînement le 2026-12-07 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

95613721 règles explorées depuis le début en 291 passages (jugées sur l'apprentissage seul), 160 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-07) :

- mix(a=riskmom,b=illiq,gate=geo_news,hold=3,k=5,la=28,lb=5,sa=1,sb=1,w=0.4) → porte non, déflaté 0.014
- mix(a=brk,b=illiq,gate=news_tone,hold=7,k=5,la=28,lb=42,sa=1,sb=1,w=0.5) → porte non, déflaté 0.0
- mix(a=z,b=illiq,hold=3,k=3,la=42,lb=5,sa=1,sb=1,w=0.7) → porte non, déflaté 0.025
- mix(a=illiq,b=brk,gate=news_tone,hold=14,k=5,la=28,lb=21,sa=1,sb=1,w=0.7) → porte non, déflaté 0.0
- mix(a=vwapd,b=illiq,gate=nasdaq,hold=5,k=5,la=28,lb=2,sa=1,sb=1,w=0.3) → porte non, déflaté 0.001
- mix(a=illiq,b=z,gate=gpr,hold=7,k=5,la=21,lb=21,sa=1,sb=1,w=0.5) → porte non, déflaté 0.009

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.464
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.404

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 23 | -2.41 | 3.55 | -4.05 | 127 | 206 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 23 | -5.52 | 6.94 | -4.65 | 162 | 168 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 23 | 1.39 | 1.55 | 1.73 | 101 | 195 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -1.91 | 3.5 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 0.74 | 0.88 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -1.91 | 3.5 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 0.74 | 0.88 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -3.85 | 6.93 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 1.46 | 1.76 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -3.85 | 6.93 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 1.46 | 1.76 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -3.85 | 6.93 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 1.46 | 1.76 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -1.91 | 3.5 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 0.74 | 0.88 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -5.54 | 7.32 | -5.15 | 174 | 170 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 0.64 | 1.71 | 0.99 | 99 | 209 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -1.91 | 3.5 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 23 | -0.23 | 2.73 | -0.42 | 68 | 236 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 0.74 | 0.88 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -1.91 | 3.5 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 0.74 | 0.88 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -1.91 | 3.5 | -2.91 | 125 | 219 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 0.74 | 0.88 | 1.63 | 53 | 255 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 24 | -0.77 | 4.62 | -0.65 | 144 | 222 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 24 | -3.5 | 6.93 | -2.62 | 135 | 226 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 24 | -0.56 | 7.49 | -0.3 | 104 | 95 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 150 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 24 | -1.92 | 10.87 | -0.83 | 96 | 99 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 150 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 24 | 2.22 | 1.76 | 2.4 | 53 | 267 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 24 | -2.98 | 4.23 | -2.68 | 49 | 267 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 24 | -0.55 | 3.64 | -0.39 | 36 | 129 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 24 | 0.0 | 0.0 | – | 0 | 150 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 24 | 2.43 | 2.96 | 1.93 | 34 | 130 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 150 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 24 | 5.46 | 0.98 | 5.38 | 39 | 274 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 24 | 9.13 | 1.57 | 7.89 | 20 | 137 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 24 | 0.0 | 0.0 | – | 0 | 150 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 24 | 7.86 | 0.84 | 9.81 | 55 | 263 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 24 | 3.74 | 3.06 | 2.86 | 35 | 129 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 24 | 0.0 | 0.0 | – | 0 | 150 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 24 | 3.72 | 1.66 | 4.9 | 53 | 265 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 24 | 9.95 | 0.79 | 8.64 | 30 | 132 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 24 | 0.0 | 0.0 | – | 0 | 150 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 23 | -1.25 | 4.96 | -1.01 | 62 | 238 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 23 | 3.96 | 1.3 | 5.2 | 51 | 244 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 23 | -0.8 | 4.37 | -0.63 | 154 | 192 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 23 | 0.89 | 3.07 | 0.8 | 50 | 245 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 23 | -3.85 | 3.85 | -5.17 | 271 | 130 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 23 | 5.28 | 1.9 | 4.86 | 228 | 155 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 23 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 24 | 2.27 | 1.85 | 2.79 | 85 | 238 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 24 | 3.07 | 4.7 | 2.61 | 64 | 248 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 24 | 0.0 | 0.0 | – | 0 | 288 | paper | continue | non |
| premium(hold=1) | 1000 | 24 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 24 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 24 | -1.79 | 1.79 | -7.6 | 30 | 10 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 24 | 0.0 | 0.0 | – | 0 | 25 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 24 | -1.79 | 1.79 | -7.6 | 30 | 10 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 24 | 0.0 | 0.0 | – | 0 | 25 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 24 | -1.79 | 1.79 | -7.6 | 30 | 10 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 24 | 0.0 | 0.0 | – | 0 | 25 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 24 | -3.44 | 3.55 | -7.28 | 34 | 11 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 24 | 0.0 | 0.0 | – | 0 | 28 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 24 | -0.01 | 0.07 | -0.49 | 2 | 1 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 24 | 0.0 | 0.0 | – | 0 | 2 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 24 | -6.67 | 6.67 | -9.32 | 100 | 73 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 24 | 0.0 | 0.0 | – | 0 | 123 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 23 | -8.11 | 18.57 | -1.65 | 106 | 584 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 23 | 0.0 | 0.0 | – | 0 | 690 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 23 | -6.15 | 16.84 | -1.39 | 86 | 604 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 23 | 0.0 | 0.0 | – | 0 | 690 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 23 | -1.49 | 8.16 | -0.49 | 153 | 175 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 23 | 0.0 | 0.0 | – | 0 | 257 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 23 | 3.61 | 6.95 | 1.22 | 86 | 604 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 23 | 0.0 | 0.0 | – | 0 | 690 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 23 | 12.23 | 6.94 | 2.79 | 42 | 648 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 23 | 0.0 | 0.0 | – | 0 | 690 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 23 | -3.53 | 3.53 | -6.6 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 23 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 23 | -2.35 | 2.38 | -4.7 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 23 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 24 | -8.5 | 10.65 | -5.89 | 50 | 265 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 24 | 2.59 | 2.7 | 2.56 | 38 | 275 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 24 | 0.0 | 0.0 | – | 0 | 300 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.56 | [0.59, 2.62] | 116.4 | 12.5 | -9.0 | 0.457 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.57 | [0.52, 2.56] | 95.6 | 18.2 | -8.6 | 0.464 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.456 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.404 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.45, 2.52] | 106.9 | 12.4 | -9.8 | 0.382 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.352 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.316 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.415 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.54] | 83.9 | 14.9 | -12.1 | 0.418 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.422 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.4, 2.52] | 81.2 | 14.8 | -9.4 | 0.412 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.247 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.374 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.343 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.35 | [0.33, 2.44] | 97.2 | 15.8 | -13.9 | 0.32 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.321 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.43 | [0.33, 2.46] | 74.9 | 15.1 | -12.1 | 0.368 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.374 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.39 | [0.31, 2.44] | 70.0 | 14.6 | -9.8 | 0.343 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.238 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.312 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.312 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.33 | [0.28, 2.45] | 96.4 | 15.8 | -13.9 | 0.309 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.336 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.26 | [0.26, 2.3] | 57.2 | 15.7 | -13.8 | 0.27 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.266 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.228 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.239 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.298 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.254 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.259 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.173 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.12 | [0.07, 2.15] | 29.2 | 16.4 | -14.2 | 0.193 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.98 | [0.05, 2.0] | 54.4 | 13.1 | -0.8 | 0.135 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.05 | [0.02, 2.01] | 71.6 | 19.6 | -6.2 | 0.165 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.03 | [-0.01, 2.09] | 97.3 | 22.4 | -15.1 | 0.152 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.12 | [-0.01, 2.24] | 119.3 | 29.3 | -8.1 | 0.191 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.9 | [-0.08, 1.84] | 70.3 | 21.0 | 0.5 | 0.107 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.86 | [-0.15, 1.89] | 58.2 | 25.5 | -16.8 | 0.091 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.04 | [-0.18, 2.3] | 81.6 | 27.3 | -12.3 | 0.163 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.79 | [-0.32, 2.01] | 45.9 | 25.0 | -13.6 | 0.079 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.72 | [-0.34, 1.8] | 12.5 | 30.9 | -23.1 | 0.059 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.36, 1.72] | 28.4 | 23.6 | -18.2 | 0.05 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.042 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.049 |
| ml(hold=7,k=0,model=gbm) | non | -0.09 | 0.58 | [-0.47, 1.71] | 18.3 | 22.1 | -18.8 | 0.038 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.84, 1.09] | -9.0 | 20.9 | 3.3 | 0.006 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.92, 1.33] | -20.4 | 62.9 | 2.6 | 0.008 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.95, 1.57] | 7.1 | 49.2 | 6.4 | 0.013 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.23 | [-1.05, 1.5] | -3.4 | 53.9 | 6.3 | 0.009 |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | non | 0.46 | -0.09 | [-1.07, 0.93] | -53.6 | 39.4 | -1.7 | 0.002 |
| ts(hold=1,l=14,s=1,sig=vwapd) | non | 0.46 | -0.05 | [-1.09, 1.06] | -49.4 | 61.2 | -10.5 | 0.002 |
| trend(gate=nasdaq,hold=1,mom=14) | non | 1.5 | 0.17 | [-1.11, 1.46] | -9.3 | 55.8 | 8.5 | 0.007 |
| trend(hold=1,mom=14) | non | 1.4 | 0.17 | [-1.12, 1.39] | -11.2 | 58.0 | 11.9 | 0.007 |
| xsmom(hold=7,k=0,mom=28) | non | 1.47 | -0.07 | [-1.13, 1.02] | -19.9 | 36.1 | -14.7 | 0.002 |
| trend(hold=1,mom=28) | non | 1.59 | 0.12 | [-1.16, 1.29] | -13.0 | 59.3 | 16.6 | 0.005 |
| trend(hold=1,mom=7) | non | 1.57 | 0.07 | [-1.19, 1.32] | -22.2 | 63.7 | 16.5 | 0.004 |
| ts(hold=1,l=10,s=-1,sig=z) | non | -0.87 | -0.13 | [-1.22, 0.84] | -58.2 | 61.9 | 1.1 | 0.001 |
| ts(hold=1,l=14,s=-1,sig=vwapd) | non | -0.66 | -0.21 | [-1.28, 0.82] | -61.1 | 65.7 | 0.8 | 0.001 |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | non | -0.62 | -0.52 | [-1.56, 0.49] | -54.2 | 31.9 | -11.6 | 0.0 |

## Journal des décisions (les 40 dernières)

- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 472528 règles explorées en 29533 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (93037232 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 357408 règles explorées en 22338 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (93394640 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 490368 règles explorées en 30648 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (93885008 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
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
