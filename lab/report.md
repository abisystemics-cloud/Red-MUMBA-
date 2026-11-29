# Laboratoire hl-swarm — rapport

Généré le 2026-11-29 02:35 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-11-28

Simulation uniquement : aucun ordre réel.

## Champion

**blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5)** depuis le 2026-11-14 (provisoire)

- positions simulées pour 1000 $ : ADA +42 $, SEI +42 $, BCH +42 $, XLM +42 $, TRX +42 $, RUNE +42 $, DOGE -42 $, APT -42 $, TIA -42 $, UNI -42 $, FIL -42 $, ICP -42 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | fred, 2136 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3288 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 515 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 450 semaines |
| Risque géopolitique calme | vert | indice GPR, 15302 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | rouge | GDELT, 469 jours |
| Presse mondiale : tensions géopolitiques calmes | vert | GDELT, 469 jours |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | rouge | alternative.me, 3220 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-11-29 — réponses de Claude du 2026-11-28T23:41Z lues : risque elevated, Keel.

- Risque signalé pour le 2026-11-28 : **elevated** — Le stablecoin USD1 de World Liberty est brièvement descendu à 94 cents (28/11 vers 07:00 UTC) avant de repasser au-dessus de 0,99, après un effondrement de moitié du jeton WLFI en 90 minutes. Le bitcoin (~59 200 $) reste à moins de 1 000 $ de son plus bas de juin, huitième jour de sorties des ETF, Fear & Greed à 10 ; aucune panne d'Hyperliquid ni piratage d'exchange majeur relevés. [source](https://thecryptodesk.substack.com/p/the-crypto-desk-saturday-28-november)
- Paper trading Keel au 2026-11-28 : +0.31 % en 16 jours, pire baisse 1.68 %. Paper run actif depuis le 13/11 (16 évaluations, Sharpe 0,69, 175 trades, frais 3,7 $, perte réalisée -47 $ compensée par les positions ouvertes). 52 % des ordres des 7 derniers jours refusés sous le 
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-11-14 · TIA : Aucune nouvelle propre à Celestia : la baisse du 13/11 accompagne le repli général du marché crypto (bitcoin en forte baisse, sentiment de peur extrême). Le jeton restait en tendance baissière sous toutes ses moyennes mobiles. [source](https://coinmarketcap.com/top-stories/6af75f3f0ada0c77afaf1484/) [source](https://tradersunion.com/news/cryptocurrency-news/show/4240045-celestia-drops-11-63percent-today/)
- 2026-11-15 · APT : Aucun catalyseur propre à Aptos n'a été trouvé (ni annonce, ni incident réseau, ni décision réglementaire). La baisse s'inscrit dans le repli général du marché du 14 novembre, le bitcoin touchant un plus bas de trois mois vers 62 000 $ sur fond de liquidations. [source](https://www.diariobitcoin.com/analisis/aptos-apt-cae-1546-el-14-de-noviembre-de-2026-y-queda-bajo-presion-tecnica/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-15 · INJ : Aucune cause propre à Injective n'a été trouvée : la baisse d'environ 15 % a eu lieu pendant le vote sur la mise à jour Veyra, pourtant bien soutenue par la communauté. Elle suit le repli général du marché crypto du 14 novembre et une pression vendeuse déjà installée depuis plusieurs jours. [source](https://tradersunion.com/news/cryptocurrency-news/show/4250138-injective-slides-15-18percent-today-to/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-15 · UNI : Pas de cause propre à Uniswap : selon CoinMarketCap, la baisse d'environ 15 % vient du repli général du marché (bitcoin sous 68 000 $, inflation américaine plus forte que prévu, dollar et taux en hausse). Elle a été amplifiée par la perte de la zone technique des 6 $ et un positionnement baissier des traders. [source](https://coinmarketcap.com/top-stories/6af7ddf10ada0c77afaf9379/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-27 · SEI : Hausse d'environ 16-20 % sur la journée du 26/11, attribuée par la presse crypto à la mise en service de la version v6.8 du réseau Sei (24/11) et à l'arrivée annoncée du stablecoin PYUSD0 de PayPal sur Sei le 27/11. Les articles sont de l'agrégation de presse, cause non confirmée officiellement. [source](https://coinmarketcap.com/cmc-ai/sei/latest-updates/) [source](https://www.coingabbar.com/en/sei-network-v6-8-goes-live-giga-upgrade-moves-closer) [source](https://www.tradingview.com/news/coinmarketcal:e996cdca7094b:0-sei-paypal-s-pyusd0-stablecoin-goes-live-27-nov-2026/)

## Machine learning

Dernier entraînement le 2026-11-29 sur l'historique 2020-01 → 2026-10 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

94154969 règles explorées depuis le début en 283 passages (jugées sur l'apprentissage seul), 112 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-11-29) :

- mix(a=brk,b=illiq,gate=news_tone,hold=1,k=4,la=42,lb=42,sa=1,sb=1,w=0.3) → porte non, déflaté 0.001
- mix(a=illiq,b=mom,hold=5,k=5,la=2,lb=28,sa=1,sb=1,w=0.7) → porte non, déflaté 0.0
- mix(a=illiq,b=brk,gate=geo_news,hold=7,k=5,la=14,lb=42,sa=1,sb=1,w=0.5) → porte non, déflaté 0.002
- mix(a=riskmom,b=illiq,hold=3,k=5,la=42,lb=7,sa=1,sb=1,w=0.4) → porte non, déflaté 0.001
- mix(a=illiq,b=z,gate=news_tone,hold=5,k=5,la=3,lb=14,sa=1,sb=1,w=0.6) → porte non, déflaté 0.007
- mix(a=vwapd,b=illiq,gate=news_tone,hold=14,k=5,la=5,lb=7,sa=1,sb=1,w=0.4) → porte non, déflaté 0.0

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.489
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.428

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 15 | 0.92 | 0.96 | 2.78 | 71 | 138 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 15 | 0.97 | 2.0 | 1.58 | 98 | 109 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 15 | 1.77 | 1.34 | 3.07 | 75 | 118 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 1.39 | 1.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 1.04 | 0.67 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 1.39 | 1.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 1.04 | 0.67 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 2.76 | 2.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 2.06 | 1.34 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 2.76 | 2.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 2.06 | 1.34 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 2.76 | 2.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 2.06 | 1.34 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 1.39 | 1.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 1.04 | 0.67 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 0.36 | 2.27 | 0.73 | 110 | 111 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 0.56 | 1.34 | 1.26 | 73 | 132 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 1.39 | 1.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 15 | 0.95 | 0.65 | 4.29 | 56 | 146 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 1.04 | 0.67 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 1.39 | 1.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 1.04 | 0.67 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 1.39 | 1.0 | 3.82 | 71 | 150 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 1.04 | 0.67 | 3.11 | 39 | 166 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 16 | 3.79 | 0.81 | 6.61 | 92 | 152 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 16 | 3.14 | 2.0 | 4.33 | 81 | 157 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 16 | 7.49 | 1.39 | 10.38 | 68 | 65 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 102 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 16 | 10.05 | 1.56 | 10.08 | 56 | 71 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 102 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 16 | 2.83 | 1.34 | 4.18 | 39 | 178 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 16 | -0.26 | 2.34 | -0.26 | 35 | 179 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 16 | 1.48 | 2.96 | 1.98 | 28 | 85 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 16 | 0.0 | 0.0 | – | 0 | 102 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 16 | 3.6 | 2.96 | 4.11 | 26 | 86 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 102 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 1000 | 16 | 2.67 | 0.98 | 5.29 | 29 | 183 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 16 | 6.89 | 1.57 | 8.93 | 18 | 90 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 16 | 0.0 | 0.0 | – | 0 | 102 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 16 | 4.42 | 0.84 | 7.59 | 39 | 175 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 16 | -0.91 | 3.06 | -0.97 | 27 | 85 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 16 | 0.0 | 0.0 | – | 0 | 102 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 16 | 3.11 | 0.8 | 6.56 | 40 | 176 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 16 | 6.62 | 0.79 | 9.11 | 22 | 88 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 16 | 0.0 | 0.0 | – | 0 | 102 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 15 | 1.51 | 1.06 | 3.04 | 43 | 152 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 15 | 2.32 | 1.3 | 5.93 | 39 | 154 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 15 | 1.23 | 1.01 | 2.38 | 101 | 123 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 15 | 2.09 | 1.74 | 3.33 | 38 | 155 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 15 | -2.68 | 3.22 | -5.47 | 177 | 82 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 15 | 3.62 | 0.83 | 6.64 | 143 | 102 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 15 | 0.0 | 0.0 | – | 0 | 180 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 16 | 1.02 | 1.85 | 1.85 | 65 | 152 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 16 | 3.49 | 4.23 | 4.1 | 54 | 157 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 16 | 0.0 | 0.0 | – | 0 | 192 | paper | continue | non |
| premium(hold=1) | 1000 | 16 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 16 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 16 | -0.5 | 0.5 | -8.09 | 13 | 1 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 16 | 0.0 | 0.0 | – | 0 | 10 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 16 | -0.5 | 0.5 | -8.09 | 13 | 1 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 16 | 0.0 | 0.0 | – | 0 | 10 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 16 | -0.5 | 0.5 | -8.09 | 13 | 1 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 16 | 0.0 | 0.0 | – | 0 | 10 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 16 | -0.86 | 1.0 | -6.76 | 17 | 2 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 16 | 0.0 | 0.0 | – | 0 | 13 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 16 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 16 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 16 | -3.2 | 3.2 | -8.25 | 55 | 26 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 16 | 0.0 | 0.0 | – | 0 | 62 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 15 | -1.64 | 10.55 | -0.6 | 72 | 378 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 15 | 0.0 | 0.0 | – | 0 | 450 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 15 | -3.47 | 10.88 | -1.48 | 51 | 399 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 15 | 0.0 | 0.0 | – | 0 | 450 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 15 | 0.55 | 2.82 | 0.63 | 117 | 131 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 15 | 0.0 | 0.0 | – | 0 | 190 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 15 | 2.28 | 5.62 | 1.32 | 51 | 399 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 15 | 0.0 | 0.0 | – | 0 | 450 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 15 | 3.41 | 5.62 | 1.83 | 35 | 415 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 15 | 0.0 | 0.0 | – | 0 | 450 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 15 | -3.53 | 3.53 | -8.36 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 15 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 15 | -2.35 | 2.38 | -5.85 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 15 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 16 | -3.65 | 5.38 | -4.42 | 35 | 178 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 16 | 4.94 | 1.06 | 7.38 | 26 | 185 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 16 | 0.0 | 0.0 | – | 0 | 204 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.58 | [0.53, 2.55] | 116.6 | 12.5 | -8.9 | 0.481 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.59 | [0.46, 2.62] | 95.8 | 18.2 | -8.6 | 0.489 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.58 | [0.45, 2.63] | 87.4 | 14.8 | -12.7 | 0.481 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.53 | [0.44, 2.57] | 58.4 | 12.0 | -10.4 | 0.446 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.42 | [0.43, 2.35] | 80.5 | 10.7 | -6.9 | 0.375 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.53 | [0.43, 2.6] | 84.2 | 14.9 | -12.0 | 0.442 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.36 | [0.43, 2.33] | 93.0 | 13.6 | -11.2 | 0.338 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.47 | [0.42, 2.42] | 107.4 | 12.4 | -9.8 | 0.406 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.52 | [0.4, 2.47] | 83.2 | 10.2 | -7.0 | 0.439 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.52 | [0.35, 2.57] | 81.4 | 14.7 | -9.4 | 0.437 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.5 | [0.35, 2.57] | 77.4 | 11.3 | -2.7 | 0.428 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.37 | [0.34, 2.39] | 97.4 | 15.7 | -13.8 | 0.342 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.46 | [0.33, 2.54] | 76.4 | 15.1 | -12.0 | 0.398 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.41 | [0.33, 2.5] | 70.5 | 14.5 | -9.8 | 0.367 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.46 | [0.33, 2.54] | 76.4 | 15.1 | -12.0 | 0.398 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.46 | [0.33, 2.54] | 76.4 | 15.1 | -12.0 | 0.398 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.45 | [0.32, 2.53] | 75.2 | 15.1 | -12.0 | 0.392 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.41 | [0.31, 2.44] | 95.1 | 17.0 | -15.2 | 0.365 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.37 | [0.31, 2.35] | 64.6 | 12.6 | -9.7 | 0.343 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.4 | [0.3, 2.43] | 56.9 | 16.1 | -6.0 | 0.359 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.35 | [0.28, 2.36] | 97.7 | 15.7 | -13.8 | 0.334 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.35 | [0.28, 2.36] | 97.7 | 15.7 | -13.8 | 0.334 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.35 | [0.28, 2.36] | 96.7 | 15.7 | -13.8 | 0.331 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.35 | [0.28, 2.36] | 97.7 | 15.7 | -13.8 | 0.334 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.26 | [0.26, 2.33] | 96.4 | 15.9 | -9.8 | 0.279 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.28 | [0.26, 2.26] | 50.1 | 14.3 | -9.1 | 0.286 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.25 | [0.25, 2.18] | 70.6 | 12.6 | 0.7 | 0.268 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.22 | [0.24, 2.22] | 47.1 | 11.2 | -0.9 | 0.258 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.34 | [0.22, 2.42] | 60.5 | 17.1 | -14.9 | 0.32 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.23 | [0.2, 2.31] | 61.8 | 14.9 | -12.9 | 0.259 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.25 | [0.15, 2.26] | 82.8 | 17.1 | -14.5 | 0.274 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.21 | [0.12, 2.24] | 70.2 | 20.9 | -1.4 | 0.248 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.99 | [0.07, 2.0] | 54.6 | 13.1 | -0.8 | 0.149 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | oui | 1.1 | 1.14 | [0.04, 2.31] | 119.6 | 29.3 | -8.0 | 0.209 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.07 | [0.04, 2.06] | 71.8 | 19.6 | -6.1 | 0.181 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.09 | [0.04, 2.09] | 58.4 | 13.6 | -1.8 | 0.189 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.06 | [-0.06, 2.23] | 81.8 | 27.3 | -12.2 | 0.178 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.04 | [-0.08, 2.1] | 97.5 | 22.3 | -15.0 | 0.167 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.91 | [-0.08, 1.83] | 70.6 | 21.0 | 0.6 | 0.119 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.88 | [-0.13, 1.92] | 58.4 | 25.5 | -16.8 | 0.101 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.8 | [-0.23, 1.88] | 46.1 | 24.9 | -13.5 | 0.088 |
| premium(hold=1) | non | 1.4 | 0.67 | [-0.31, 1.72] | 63.3 | 26.6 | 0.0 | 0.056 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.67 | [-0.34, 1.7] | 28.0 | 23.5 | -18.2 | 0.055 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.73 | [-0.42, 1.82] | 12.8 | 30.9 | -23.0 | 0.066 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.63 | [-0.44, 1.65] | -5.4 | 13.1 | 3.2 | 0.048 |
| ml(hold=7,k=0,model=gbm) | non | -0.36 | 0.52 | [-0.62, 1.59] | 14.3 | 21.0 | -17.3 | 0.033 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.15 | [-0.84, 1.24] | -8.9 | 20.9 | 3.4 | 0.007 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.31 | [-0.95, 1.61] | 7.1 | 49.2 | 6.4 | 0.015 |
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
- 2026-11-28 — ÉVOLUTION : 253392 règles explorées en 15837 générations, 0 présentées à la validation (40 en attente du prochain examen), 2 règles nées en service (90313296 explorées et 106 présentées depuis le début)
- 2026-11-28 — fiche de score recalculée sur 2020-01 → 2026-10 : 36 règles sur 62 passent la porte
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
