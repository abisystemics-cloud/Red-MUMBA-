# Laboratoire hl-swarm — rapport

Généré le 2026-11-30 02:52 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-11-29

Simulation uniquement : aucun ordre réel.

## Champion

**blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5)** depuis le 2026-11-14 (provisoire)

- positions simulées pour 1000 $ : ADA +42 $, SEI +42 $, BCH +42 $, XLM +42 $, TRX +42 $, RUNE +42 $, DOGE -42 $, APT -42 $, TIA -42 $, UNI -42 $, FIL -42 $, ICP -42 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | yahoo, 2135 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3289 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 516 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 450 semaines |
| Risque géopolitique calme | vert | indice GPR, 15302 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | rouge | GDELT, 469 jours |
| Presse mondiale : tensions géopolitiques calmes | vert | GDELT, 469 jours |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | rouge | alternative.me, 3221 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-11-30 — réponses de Claude du 2026-11-29T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2026-11-29 : **none** — Aucun événement grave nouveau trouvé avec une source fiable et datée des dernières 24 heures (pas de panne d'Hyperliquid, de piratage d'exchange majeur ni de choc réglementaire relevés). Le léger décrochage du stablecoin USD1 du 28/11 était déjà signalé hier et rétabli selon la source citée. [source](https://thecryptodesk.substack.com/p/the-crypto-desk-saturday-28-november)
- Paper trading Keel au 2026-11-29 : -0.14 % en 17 jours, pire baisse 1.68 %. Paper run actif depuis le 13/11 (17 évaluations, Sharpe -0,22, 182 trades, frais 3,85 $, perte réalisée -51,7 $). 55 % des ordres des 7 derniers jours refusés sous le minimum de 10 $ ; graduation Keel
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-11-14 · TIA : Aucune nouvelle propre à Celestia : la baisse du 13/11 accompagne le repli général du marché crypto (bitcoin en forte baisse, sentiment de peur extrême). Le jeton restait en tendance baissière sous toutes ses moyennes mobiles. [source](https://coinmarketcap.com/top-stories/6af75f3f0ada0c77afaf1484/) [source](https://tradersunion.com/news/cryptocurrency-news/show/4240045-celestia-drops-11-63percent-today/)
- 2026-11-15 · APT : Aucun catalyseur propre à Aptos n'a été trouvé (ni annonce, ni incident réseau, ni décision réglementaire). La baisse s'inscrit dans le repli général du marché du 14 novembre, le bitcoin touchant un plus bas de trois mois vers 62 000 $ sur fond de liquidations. [source](https://www.diariobitcoin.com/analisis/aptos-apt-cae-1546-el-14-de-noviembre-de-2026-y-queda-bajo-presion-tecnica/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-15 · INJ : Aucune cause propre à Injective n'a été trouvée : la baisse d'environ 15 % a eu lieu pendant le vote sur la mise à jour Veyra, pourtant bien soutenue par la communauté. Elle suit le repli général du marché crypto du 14 novembre et une pression vendeuse déjà installée depuis plusieurs jours. [source](https://tradersunion.com/news/cryptocurrency-news/show/4250138-injective-slides-15-18percent-today-to/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-15 · UNI : Pas de cause propre à Uniswap : selon CoinMarketCap, la baisse d'environ 15 % vient du repli général du marché (bitcoin sous 68 000 $, inflation américaine plus forte que prévu, dollar et taux en hausse). Elle a été amplifiée par la perte de la zone technique des 6 $ et un positionnement baissier des traders. [source](https://coinmarketcap.com/top-stories/6af7ddf10ada0c77afaf9379/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-27 · SEI : Hausse d'environ 16-20 % sur la journée du 26/11, attribuée par la presse crypto à la mise en service de la version v6.8 du réseau Sei (24/11) et à l'arrivée annoncée du stablecoin PYUSD0 de PayPal sur Sei le 27/11. Les articles sont de l'agrégation de presse, cause non confirmée officiellement. [source](https://coinmarketcap.com/cmc-ai/sei/latest-updates/) [source](https://www.coingabbar.com/en/sei-network-v6-8-goes-live-giga-upgrade-moves-closer) [source](https://www.tradingview.com/news/coinmarketcal:e996cdca7094b:0-sei-paypal-s-pyusd0-stablecoin-goes-live-27-nov-2026/)

## Machine learning

Dernier entraînement le 2026-11-30 sur l'historique 2020-01 → 2026-10 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

94369257 règles explorées depuis le début en 284 passages (jugées sur l'apprentissage seul), 118 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-11-30) :

- mix(a=illiq,b=brk,gate=gpr,hold=3,k=5,la=2,lb=42,sa=1,sb=1,w=0.5) → porte non, déflaté 0.012
- mix(a=brk,b=illiq,gate=risk_on,hold=7,k=5,la=42,lb=7,sa=1,sb=1,w=0.4) → porte non, déflaté 0.001
- mix(a=illiq,b=z,gate=risk_on,hold=3,k=5,la=3,lb=21,sa=1,sb=1,w=0.6) → porte non, déflaté 0.009
- mix(a=illiq,b=mom,gate=news_tone,hold=5,k=5,la=2,lb=21,sa=1,sb=1,w=0.6) → porte non, déflaté 0.0
- mix(a=illiq,b=vwapd,gate=news_tone,hold=7,k=5,la=14,lb=3,sa=1,sb=1,w=0.6) → porte non, déflaté 0.0
- mix(a=riskmom,b=illiq,gate=fomc,hold=5,k=5,la=42,lb=10,sa=1,sb=1,w=0.3) → porte non, déflaté 0.001

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.493
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.432

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 0.88 | 0.96 | 2.59 | 75 | 148 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 0.9 | 2.0 | 1.43 | 112 | 109 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 1.49 | 1.34 | 2.5 | 87 | 118 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 1.35 | 1.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 0.79 | 0.67 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 1.35 | 1.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 0.79 | 0.67 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 2.69 | 2.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 1.56 | 1.34 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 2.69 | 2.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 1.56 | 1.34 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 2.69 | 2.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 1.56 | 1.34 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 1.35 | 1.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 0.79 | 0.67 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 0.32 | 2.27 | 0.65 | 114 | 121 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 0.32 | 1.34 | 0.7 | 73 | 144 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 1.35 | 1.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 16 | 0.95 | 0.65 | 4.12 | 56 | 158 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 0.79 | 0.67 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 1.35 | 1.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 0.79 | 0.67 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 1.35 | 1.0 | 3.61 | 75 | 160 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 0.79 | 0.67 | 2.27 | 39 | 178 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 17 | 3.07 | 0.93 | 4.95 | 102 | 159 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 17 | 3.06 | 2.0 | 4.1 | 85 | 167 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 17 | 6.86 | 1.39 | 8.86 | 74 | 68 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 108 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 17 | 9.19 | 1.56 | 8.63 | 62 | 74 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 108 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 17 | 2.32 | 1.34 | 3.29 | 39 | 190 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 17 | -0.46 | 2.34 | -0.51 | 35 | 191 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 17 | 1.55 | 2.96 | 2.01 | 28 | 91 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 17 | 0.0 | 0.0 | – | 0 | 108 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 17 | 2.95 | 2.96 | 3.24 | 26 | 92 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 108 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 1000 | 17 | 2.67 | 0.98 | 5.12 | 29 | 195 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 17 | 6.95 | 1.57 | 8.7 | 18 | 96 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 17 | 0.0 | 0.0 | – | 0 | 108 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 17 | 4.2 | 0.84 | 6.92 | 39 | 187 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 17 | -0.84 | 3.06 | -0.87 | 27 | 91 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 17 | 0.0 | 0.0 | – | 0 | 108 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 17 | 2.53 | 0.87 | 4.94 | 40 | 188 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 17 | 6.8 | 0.79 | 9.08 | 22 | 94 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 17 | 0.0 | 0.0 | – | 0 | 108 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 16 | 1.39 | 1.06 | 2.71 | 43 | 164 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 16 | 1.84 | 1.3 | 4.38 | 39 | 166 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 16 | 0.77 | 1.05 | 1.44 | 109 | 131 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 16 | 1.98 | 1.74 | 3.06 | 38 | 167 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 16 | -2.18 | 3.22 | -4.13 | 190 | 87 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 16 | 3.39 | 0.83 | 5.97 | 151 | 110 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 17 | 0.72 | 1.85 | 1.29 | 65 | 164 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 17 | 2.85 | 4.23 | 3.22 | 54 | 169 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 17 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | non |
| premium(hold=1) | 1000 | 17 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 17 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 17 | -0.47 | 0.5 | -7.36 | 17 | 2 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 17 | 0.0 | 0.0 | – | 0 | 11 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 17 | -0.47 | 0.5 | -7.36 | 17 | 2 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 17 | 0.0 | 0.0 | – | 0 | 11 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 17 | -0.47 | 0.5 | -7.36 | 17 | 2 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 17 | 0.0 | 0.0 | – | 0 | 11 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 17 | -0.82 | 1.0 | -6.13 | 21 | 3 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 17 | 0.0 | 0.0 | – | 0 | 14 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 17 | -0.0 | 0.0 | -4.63 | 1 | 0 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 17 | 0.0 | 0.0 | – | 0 | 1 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 17 | -3.12 | 3.2 | -7.72 | 61 | 37 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 17 | 0.0 | 0.0 | – | 0 | 73 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 16 | -1.6 | 10.55 | -0.57 | 76 | 404 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 16 | 0.0 | 0.0 | – | 0 | 480 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 16 | -3.53 | 10.88 | -1.46 | 52 | 428 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 16 | 0.0 | 0.0 | – | 0 | 480 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 16 | 0.55 | 2.82 | 0.62 | 120 | 132 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 16 | 0.0 | 0.0 | – | 0 | 194 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 16 | 2.33 | 5.62 | 1.31 | 52 | 428 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 16 | 0.0 | 0.0 | – | 0 | 480 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 16 | 3.29 | 5.62 | 1.72 | 35 | 445 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 16 | 0.0 | 0.0 | – | 0 | 480 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 16 | -3.53 | 3.53 | -8.06 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 16 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 16 | -2.35 | 2.38 | -5.66 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 16 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 17 | -3.73 | 5.38 | -4.39 | 35 | 190 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 17 | 4.65 | 1.06 | 6.64 | 26 | 197 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 17 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.58 | [0.53, 2.55] | 116.6 | 12.5 | -8.9 | 0.485 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.59 | [0.46, 2.62] | 95.8 | 18.2 | -8.6 | 0.493 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.58 | [0.45, 2.63] | 87.4 | 14.8 | -12.7 | 0.485 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.53 | [0.44, 2.57] | 58.4 | 12.0 | -10.4 | 0.45 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.42 | [0.43, 2.35] | 80.5 | 10.7 | -6.9 | 0.379 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.53 | [0.43, 2.6] | 84.2 | 14.9 | -12.0 | 0.446 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.36 | [0.43, 2.33] | 93.0 | 13.6 | -11.2 | 0.341 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.47 | [0.42, 2.42] | 107.4 | 12.4 | -9.8 | 0.41 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.52 | [0.4, 2.47] | 83.2 | 10.2 | -7.0 | 0.443 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.52 | [0.35, 2.57] | 81.4 | 14.7 | -9.4 | 0.441 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.5 | [0.35, 2.57] | 77.4 | 11.3 | -2.7 | 0.432 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.37 | [0.34, 2.39] | 97.4 | 15.7 | -13.8 | 0.345 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.46 | [0.33, 2.54] | 76.4 | 15.1 | -12.0 | 0.402 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.41 | [0.33, 2.5] | 70.5 | 14.5 | -9.8 | 0.371 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.46 | [0.33, 2.54] | 76.4 | 15.1 | -12.0 | 0.402 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.45 | [0.32, 2.53] | 75.2 | 15.1 | -12.0 | 0.395 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.41 | [0.31, 2.44] | 95.1 | 17.0 | -15.2 | 0.369 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.37 | [0.31, 2.35] | 64.6 | 12.6 | -9.7 | 0.347 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.4 | [0.3, 2.43] | 56.9 | 16.1 | -6.0 | 0.363 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.35 | [0.28, 2.36] | 97.7 | 15.7 | -13.8 | 0.337 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.35 | [0.28, 2.36] | 96.7 | 15.7 | -13.8 | 0.334 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.35 | [0.28, 2.36] | 97.7 | 15.7 | -13.8 | 0.337 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.26 | [0.26, 2.33] | 96.4 | 15.9 | -9.8 | 0.282 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.28 | [0.26, 2.28] | 57.3 | 15.7 | -13.8 | 0.294 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.28 | [0.26, 2.26] | 50.1 | 14.3 | -9.1 | 0.29 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.25 | [0.25, 2.18] | 70.6 | 12.6 | 0.7 | 0.271 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.22 | [0.24, 2.22] | 47.1 | 11.2 | -0.9 | 0.261 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.34 | [0.22, 2.42] | 60.5 | 17.1 | -14.9 | 0.323 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.23 | [0.2, 2.31] | 61.8 | 14.9 | -12.9 | 0.262 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.25 | [0.15, 2.26] | 82.8 | 17.1 | -14.5 | 0.277 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.21 | [0.12, 2.24] | 70.2 | 20.9 | -1.4 | 0.251 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.14 | [0.07, 2.19] | 29.4 | 16.4 | -14.1 | 0.213 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.99 | [0.07, 2.0] | 54.6 | 13.1 | -0.8 | 0.151 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | oui | 1.1 | 1.14 | [0.04, 2.31] | 119.6 | 29.3 | -8.0 | 0.211 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.07 | [0.04, 2.06] | 71.8 | 19.6 | -6.1 | 0.184 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.09 | [0.04, 2.09] | 58.4 | 13.6 | -1.8 | 0.192 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.06 | [-0.06, 2.23] | 81.8 | 27.3 | -12.2 | 0.181 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.04 | [-0.08, 2.1] | 97.5 | 22.3 | -15.0 | 0.17 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.91 | [-0.08, 1.83] | 70.6 | 21.0 | 0.6 | 0.121 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.88 | [-0.13, 1.92] | 58.4 | 25.5 | -16.8 | 0.103 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.8 | [-0.23, 1.88] | 46.1 | 24.9 | -13.5 | 0.089 |
| premium(hold=1) | non | 1.4 | 0.67 | [-0.31, 1.72] | 63.3 | 26.6 | 0.0 | 0.057 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.67 | [-0.34, 1.7] | 28.6 | 23.5 | -18.2 | 0.058 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.73 | [-0.42, 1.82] | 12.8 | 30.9 | -23.0 | 0.068 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.63 | [-0.44, 1.65] | -5.4 | 13.1 | 3.2 | 0.049 |
| ml(hold=7,k=0,model=gbm) | non | -0.09 | 0.58 | [-0.59, 1.67] | 18.2 | 21.0 | -16.1 | 0.043 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.15 | [-0.84, 1.24] | -8.9 | 20.9 | 3.4 | 0.007 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.31 | [-0.95, 1.61] | 7.1 | 49.2 | 6.4 | 0.016 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.21 | [-0.96, 1.27] | -20.3 | 62.9 | 2.7 | 0.009 |
| xsmom(hold=7,k=0,mom=28) | non | 1.47 | -0.07 | [-1.02, 0.9] | -19.8 | 36.0 | -14.7 | 0.002 |
| trend(hold=1,mom=14) | non | 1.4 | 0.17 | [-1.07, 1.44] | -11.2 | 58.0 | 11.9 | 0.008 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.23 | [-1.09, 1.51] | -3.4 | 53.9 | 6.4 | 0.011 |
| trend(gate=nasdaq,hold=1,mom=14) | non | 1.5 | 0.17 | [-1.1, 1.43] | -9.3 | 55.8 | 8.5 | 0.008 |
| ts(hold=1,l=10,s=-1,sig=z) | non | -0.87 | -0.13 | [-1.1, 0.94] | -58.2 | 61.9 | 1.2 | 0.002 |
| ts(hold=1,l=14,s=1,sig=vwapd) | non | 0.46 | -0.05 | [-1.13, 0.9] | -49.4 | 61.2 | -10.4 | 0.003 |
| trend(hold=1,mom=28) | non | 1.59 | 0.12 | [-1.16, 1.32] | -13.0 | 59.3 | 16.6 | 0.006 |
| ts(hold=1,l=14,s=-1,sig=vwapd) | non | -0.66 | -0.22 | [-1.16, 0.84] | -61.0 | 65.7 | 0.9 | 0.001 |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | non | 0.46 | -0.09 | [-1.17, 0.86] | -53.5 | 39.4 | -1.6 | 0.002 |
| trend(hold=1,mom=7) | non | 1.57 | 0.07 | [-1.24, 1.33] | -22.1 | 63.7 | 16.5 | 0.005 |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | non | -0.62 | -0.53 | [-1.6, 0.56] | -54.1 | 31.9 | -11.5 | 0.0 |

## Journal des décisions (les 40 dernières)

- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 258608 règles explorées en 16163 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (90571904 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 351872 règles explorées en 21992 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (90923776 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 320896 règles explorées en 20056 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (91244672 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 355584 règles explorées en 22224 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (91600256 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
- 2026-11-28 — modèles ML ré-entraînés sur 62102 exemples
- 2026-11-28 — ÉVOLUTION : 248976 règles explorées en 15561 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (91849232 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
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
