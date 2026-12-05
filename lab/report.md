# Laboratoire hl-swarm — rapport

Généré le 2026-12-05 02:51 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-04

Simulation uniquement : aucun ordre réel.

## Champion

**blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5)** depuis le 2026-11-14 (provisoire)

- positions simulées pour 1000 $ : ADA +42 $, ARB +42 $, OP +42 $, BCH +42 $, TRX +42 $, RUNE +42 $, BTC -42 $, XRP -42 $, INJ -42 $, AAVE -42 $, ETC -42 $, ICP -42 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | fred, 2140 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3294 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 521 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 452 semaines |
| Risque géopolitique calme | vert | indice GPR, 15310 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | indisponible | indisponible (RuntimeError) |
| Presse mondiale : tensions géopolitiques calmes | indisponible | indisponible (RuntimeError) |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | rouge | alternative.me, 3226 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-05 — réponses de Claude du 2026-12-04T23:50Z lues : risque none, Keel.

- Risque signalé pour le 2026-12-04 : **none** — Aucun événement grave daté des dernières 24 heures n'a pu être confirmé par une source fiable (les résultats de recherche portent sur des incidents plus anciens). Niveau laissé à none faute de source datée. 
- Paper trading Keel au 2026-12-04 : -5.55 % en 22 jours, pire baisse 7.11 %. Paper run simulé de 1000 $, lancé le 13/11 ; 22 évaluations, Sharpe -5.43, taux de gain 21.6 %, frais 5.7 $. Avertissement Keel : 48 % des ordres des 7 derniers jours refusés car sous le minimum de 10
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-11-14 · TIA : Aucune nouvelle propre à Celestia : la baisse du 13/11 accompagne le repli général du marché crypto (bitcoin en forte baisse, sentiment de peur extrême). Le jeton restait en tendance baissière sous toutes ses moyennes mobiles. [source](https://coinmarketcap.com/top-stories/6af75f3f0ada0c77afaf1484/) [source](https://tradersunion.com/news/cryptocurrency-news/show/4240045-celestia-drops-11-63percent-today/)
- 2026-11-15 · APT : Aucun catalyseur propre à Aptos n'a été trouvé (ni annonce, ni incident réseau, ni décision réglementaire). La baisse s'inscrit dans le repli général du marché du 14 novembre, le bitcoin touchant un plus bas de trois mois vers 62 000 $ sur fond de liquidations. [source](https://www.diariobitcoin.com/analisis/aptos-apt-cae-1546-el-14-de-noviembre-de-2026-y-queda-bajo-presion-tecnica/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-15 · INJ : Aucune cause propre à Injective n'a été trouvée : la baisse d'environ 15 % a eu lieu pendant le vote sur la mise à jour Veyra, pourtant bien soutenue par la communauté. Elle suit le repli général du marché crypto du 14 novembre et une pression vendeuse déjà installée depuis plusieurs jours. [source](https://tradersunion.com/news/cryptocurrency-news/show/4250138-injective-slides-15-18percent-today-to/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-15 · UNI : Pas de cause propre à Uniswap : selon CoinMarketCap, la baisse d'environ 15 % vient du repli général du marché (bitcoin sous 68 000 $, inflation américaine plus forte que prévu, dollar et taux en hausse). Elle a été amplifiée par la perte de la zone technique des 6 $ et un positionnement baissier des traders. [source](https://coinmarketcap.com/top-stories/6af7ddf10ada0c77afaf9379/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-27 · SEI : Hausse d'environ 16-20 % sur la journée du 26/11, attribuée par la presse crypto à la mise en service de la version v6.8 du réseau Sei (24/11) et à l'arrivée annoncée du stablecoin PYUSD0 de PayPal sur Sei le 27/11. Les articles sont de l'agrégation de presse, cause non confirmée officiellement. [source](https://coinmarketcap.com/cmc-ai/sei/latest-updates/) [source](https://www.coingabbar.com/en/sei-network-v6-8-goes-live-giga-upgrade-moves-closer) [source](https://www.tradingview.com/news/coinmarketcal:e996cdca7094b:0-sei-paypal-s-pyusd0-stablecoin-goes-live-27-nov-2026/)

## Machine learning

Dernier entraînement le 2026-12-05 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

95236777 règles explorées depuis le début en 289 passages (jugées sur l'apprentissage seul), 148 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-05) :

- mix(a=illiq,b=brk,gate=gpr,hold=1,k=4,la=42,lb=28,sa=1,sb=1,w=0.7) → porte non, déflaté 0.002
- mix(a=brk,b=illiq,gate=fomc,hold=7,k=5,la=42,lb=21,sa=1,sb=1,w=0.3) → porte non, déflaté 0.0
- mix(a=illiq,b=z,gate=news_tone,hold=7,k=5,la=21,lb=28,sa=1,sb=1,w=0.6) → porte non, déflaté 0.0
- mix(a=z,b=illiq,gate=news_tone,hold=2,k=0,la=28,lb=3,sa=1,sb=1,w=0.3) → porte non, déflaté 0.001
- mix(a=riskmom,b=illiq,hold=7,k=4,la=28,lb=10,sa=1,sb=1,w=0.5) → porte non, déflaté 0.002
- mix(a=mom,b=illiq,gate=news_tone,hold=2,k=5,la=28,lb=10,sa=1,sb=1,w=0.3) → porte non, déflaté 0.001

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.471
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.411

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 21 | -0.4 | 1.58 | -0.84 | 107 | 192 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 21 | -1.74 | 3.55 | -1.82 | 142 | 154 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 21 | 1.3 | 1.55 | 1.71 | 101 | 171 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | 0.02 | 1.78 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 0.7 | 0.88 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | 0.02 | 1.78 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 0.7 | 0.88 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | -0.0 | 3.54 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 1.37 | 1.76 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | -0.0 | 3.54 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 1.37 | 1.76 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | -0.0 | 3.54 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 1.37 | 1.76 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | 0.02 | 1.78 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 0.7 | 0.88 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | -1.76 | 3.94 | -2.21 | 154 | 156 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 0.54 | 1.71 | 0.92 | 99 | 185 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | 0.02 | 1.78 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 21 | -0.61 | 1.95 | -1.76 | 68 | 212 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 0.7 | 0.88 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | 0.02 | 1.78 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 0.7 | 0.88 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | 0.02 | 1.78 | 0.08 | 105 | 205 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 0.7 | 0.88 | 1.61 | 53 | 231 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 22 | 0.95 | 4.0 | 1.07 | 128 | 206 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 22 | 0.36 | 3.54 | 0.43 | 115 | 212 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 22 | 1.3 | 5.75 | 1.11 | 94 | 88 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 138 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 22 | 4.26 | 5.26 | 2.86 | 80 | 95 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 138 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 22 | 2.13 | 1.76 | 2.43 | 53 | 243 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 22 | -2.8 | 3.51 | -2.8 | 49 | 243 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 22 | -1.7 | 3.21 | -1.58 | 36 | 117 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 22 | 0.0 | 0.0 | – | 0 | 138 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 22 | 1.97 | 2.96 | 1.82 | 34 | 118 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 138 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 22 | 2.34 | 0.98 | 3.82 | 39 | 250 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 22 | 6.19 | 1.57 | 6.06 | 20 | 125 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 22 | 0.0 | 0.0 | – | 0 | 138 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 22 | 6.47 | 0.84 | 9.16 | 55 | 239 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 22 | 1.12 | 3.06 | 1.06 | 35 | 117 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 22 | 0.0 | 0.0 | – | 0 | 138 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 22 | 1.72 | 1.66 | 2.65 | 53 | 241 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 22 | 8.01 | 0.79 | 8.79 | 30 | 120 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 22 | 0.0 | 0.0 | – | 0 | 138 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 21 | -0.93 | 2.4 | -1.33 | 62 | 214 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 21 | 3.45 | 1.3 | 6.1 | 51 | 220 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 21 | -2.61 | 4.37 | -2.62 | 137 | 177 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 21 | 2.22 | 3.07 | 1.98 | 50 | 221 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 21 | -2.18 | 3.27 | -3.26 | 244 | 120 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 21 | 3.46 | 1.9 | 4.11 | 201 | 145 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 21 | 0.0 | 0.0 | – | 0 | 252 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 22 | 1.88 | 1.85 | 2.52 | 83 | 215 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 22 | 2.62 | 4.7 | 2.37 | 64 | 224 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 22 | 0.0 | 0.0 | – | 0 | 264 | paper | continue | non |
| premium(hold=1) | 1000 | 22 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 22 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 22 | -1.61 | 1.61 | -7.13 | 27 | 10 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 22 | 0.0 | 0.0 | – | 0 | 24 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 22 | -1.61 | 1.61 | -7.13 | 27 | 10 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 22 | 0.0 | 0.0 | – | 0 | 24 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 22 | -1.61 | 1.61 | -7.13 | 27 | 10 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 22 | 0.0 | 0.0 | – | 0 | 24 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 22 | -3.08 | 3.2 | -6.8 | 31 | 11 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 22 | 0.0 | 0.0 | – | 0 | 27 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 22 | -0.01 | 0.07 | -0.51 | 2 | 1 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 22 | 0.0 | 0.0 | – | 0 | 2 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 22 | -6.46 | 6.46 | -9.46 | 98 | 73 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 22 | 0.0 | 0.0 | – | 0 | 122 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 21 | -14.0 | 18.51 | -3.81 | 104 | 526 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 21 | 0.0 | 0.0 | – | 0 | 630 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 21 | -12.16 | 16.78 | -3.85 | 82 | 548 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 21 | 0.0 | 0.0 | – | 0 | 630 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 21 | -5.37 | 8.16 | -2.65 | 139 | 152 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 21 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 21 | 11.28 | 5.62 | 3.66 | 82 | 548 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 21 | 0.0 | 0.0 | – | 0 | 630 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 21 | 20.52 | 5.62 | 4.89 | 40 | 590 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 21 | 0.0 | 0.0 | – | 0 | 630 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 21 | -3.53 | 3.53 | -6.93 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 21 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 21 | -2.35 | 2.38 | -4.93 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 21 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 22 | -7.47 | 7.75 | -7.15 | 50 | 241 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 22 | 3.64 | 2.7 | 3.84 | 38 | 251 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 22 | 0.0 | 0.0 | – | 0 | 276 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.56 | [0.59, 2.62] | 116.4 | 12.5 | -9.0 | 0.464 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.57 | [0.52, 2.56] | 95.6 | 18.2 | -8.6 | 0.471 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.463 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.411 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.45, 2.52] | 106.9 | 12.4 | -9.8 | 0.388 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.359 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.322 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.422 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.54] | 83.9 | 14.9 | -12.1 | 0.425 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.429 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.4, 2.52] | 81.2 | 14.8 | -9.4 | 0.419 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.253 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.381 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.349 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.35 | [0.33, 2.44] | 97.2 | 15.8 | -13.9 | 0.326 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.328 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.381 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.381 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.39 | [0.31, 2.44] | 70.0 | 14.6 | -9.8 | 0.35 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.244 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.318 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.318 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.318 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.342 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.26 | [0.26, 2.3] | 57.2 | 15.7 | -13.8 | 0.276 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.272 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.234 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.245 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.304 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.26 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.265 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.177 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.12 | [0.07, 2.15] | 29.2 | 16.4 | -14.2 | 0.198 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.98 | [0.05, 2.0] | 54.4 | 13.1 | -0.8 | 0.139 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.05 | [0.02, 2.01] | 71.6 | 19.6 | -6.2 | 0.17 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.03 | [-0.01, 2.09] | 97.3 | 22.4 | -15.1 | 0.157 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.12 | [-0.01, 2.24] | 119.3 | 29.3 | -8.1 | 0.196 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.9 | [-0.08, 1.84] | 70.3 | 21.0 | 0.5 | 0.11 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.86 | [-0.15, 1.89] | 58.2 | 25.5 | -16.8 | 0.094 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.04 | [-0.18, 2.3] | 81.6 | 27.3 | -12.3 | 0.167 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.79 | [-0.32, 2.01] | 45.9 | 25.0 | -13.6 | 0.081 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.72 | [-0.34, 1.8] | 12.5 | 30.9 | -23.1 | 0.061 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.36, 1.72] | 28.4 | 23.6 | -18.2 | 0.052 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.044 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.051 |
| ml(hold=7,k=0,model=gbm) | non | -0.16 | 0.58 | [-0.46, 1.68] | 18.8 | 22.0 | -17.9 | 0.04 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.84, 1.09] | -9.0 | 20.9 | 3.3 | 0.006 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.92, 1.33] | -20.4 | 62.9 | 2.6 | 0.008 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.95, 1.57] | 7.1 | 49.2 | 6.4 | 0.014 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.23 | [-1.05, 1.5] | -3.4 | 53.9 | 6.3 | 0.01 |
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
- 2026-11-28 — ÉVOLUTION : 464064 règles explorées en 29004 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (92313296 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 251408 règles explorées en 15713 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (92564704 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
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
