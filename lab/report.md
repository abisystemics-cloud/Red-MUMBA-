# Laboratoire hl-swarm — rapport

Généré le 2026-12-02 03:39 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-01

Simulation uniquement : aucun ordre réel.

## Champion

**blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5)** depuis le 2026-11-14 (provisoire)

- positions simulées pour 1000 $ : ADA +42 $, SEI +42 $, BCH +42 $, XLM +42 $, TRX +42 $, RUNE +42 $, DOGE -42 $, APT -42 $, TIA -42 $, UNI -42 $, FIL -42 $, ICP -42 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | fred, 2137 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3291 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 518 jours |
| Gérants d'actifs CME en hausse (4 sem.) | rouge | CFTC, 451 semaines |
| Risque géopolitique calme | vert | indice GPR, 15310 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | rouge | GDELT, 469 jours |
| Presse mondiale : tensions géopolitiques calmes | indisponible | indisponible (RuntimeError) |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | rouge | alternative.me, 3223 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-02 — réponses de Claude du 2026-12-01T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2026-12-01 : **none** — Aucun événement grave daté des dernières 24 heures trouvé (piratage d'exchange, panne ou exploit d'Hyperliquid, décrochage de stablecoin, choc réglementaire, escalade militaire majeure) ; les résultats de recherche portaient sur des incidents plus anciens. [source](https://decrypt.co/382225/morning-minute-binances-6-4b-hack-overshadows-hyperliquids-biggest-day?amp=1)
- Paper trading Keel au 2026-12-01 : -2.68 % en 19 jours, pire baisse 3.88 %. Paper simulé, 1 000 $, 19 évaluations sur 18 jours ; 51 % des ordres récents refusés (< 10 $ minimum Hyperliquid), dont 19 sorties ; frais 4,46 $.
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-11-14 · TIA : Aucune nouvelle propre à Celestia : la baisse du 13/11 accompagne le repli général du marché crypto (bitcoin en forte baisse, sentiment de peur extrême). Le jeton restait en tendance baissière sous toutes ses moyennes mobiles. [source](https://coinmarketcap.com/top-stories/6af75f3f0ada0c77afaf1484/) [source](https://tradersunion.com/news/cryptocurrency-news/show/4240045-celestia-drops-11-63percent-today/)
- 2026-11-15 · APT : Aucun catalyseur propre à Aptos n'a été trouvé (ni annonce, ni incident réseau, ni décision réglementaire). La baisse s'inscrit dans le repli général du marché du 14 novembre, le bitcoin touchant un plus bas de trois mois vers 62 000 $ sur fond de liquidations. [source](https://www.diariobitcoin.com/analisis/aptos-apt-cae-1546-el-14-de-noviembre-de-2026-y-queda-bajo-presion-tecnica/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-15 · INJ : Aucune cause propre à Injective n'a été trouvée : la baisse d'environ 15 % a eu lieu pendant le vote sur la mise à jour Veyra, pourtant bien soutenue par la communauté. Elle suit le repli général du marché crypto du 14 novembre et une pression vendeuse déjà installée depuis plusieurs jours. [source](https://tradersunion.com/news/cryptocurrency-news/show/4250138-injective-slides-15-18percent-today-to/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-15 · UNI : Pas de cause propre à Uniswap : selon CoinMarketCap, la baisse d'environ 15 % vient du repli général du marché (bitcoin sous 68 000 $, inflation américaine plus forte que prévu, dollar et taux en hausse). Elle a été amplifiée par la perte de la zone technique des 6 $ et un positionnement baissier des traders. [source](https://coinmarketcap.com/top-stories/6af7ddf10ada0c77afaf9379/) [source](https://www.coindesk.com/markets/2026/11/14/bitcoin-drifts-back-to-usd65-000-deep-value-zone-says-analyst)
- 2026-11-27 · SEI : Hausse d'environ 16-20 % sur la journée du 26/11, attribuée par la presse crypto à la mise en service de la version v6.8 du réseau Sei (24/11) et à l'arrivée annoncée du stablecoin PYUSD0 de PayPal sur Sei le 27/11. Les articles sont de l'agrégation de presse, cause non confirmée officiellement. [source](https://coinmarketcap.com/cmc-ai/sei/latest-updates/) [source](https://www.coingabbar.com/en/sei-network-v6-8-goes-live-giga-upgrade-moves-closer) [source](https://www.tradingview.com/news/coinmarketcal:e996cdca7094b:0-sei-paypal-s-pyusd0-stablecoin-goes-live-27-nov-2026/)

## Machine learning

Dernier entraînement le 2026-12-02 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

94714425 règles explorées depuis le début en 286 passages (jugées sur l'apprentissage seul), 130 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-02) :

- mix(a=illiq,b=brk,gate=nasdaq,hold=7,k=5,la=28,lb=42,sa=1,sb=1,w=0.5) → porte non, déflaté 0.003
- mix(a=illiq,b=z,gate=news_tone,hold=1,k=5,la=10,lb=42,sa=1,sb=1,w=0.7) → porte non, déflaté 0.0
- mix(a=riskmom,b=illiq,gate=fng,hold=2,k=5,la=14,lb=5,sa=1,sb=1,w=0.4) → porte non, déflaté 0.019
- mix(a=illiq,b=mom,gate=cot,hold=14,k=5,la=28,lb=28,sa=1,sb=1,w=0.5) → porte non, déflaté 0.003
- mix(a=vwapd,b=illiq,gate=news_tone,hold=5,k=5,la=42,lb=10,sa=1,sb=1,w=0.3) → porte non, déflaté 0.0
- mix(a=brk,b=illiq,gate=fng,hold=1,k=3,la=28,lb=3,sa=1,sb=1,w=0.3) → porte non, déflaté 0.003

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.484
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.423

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 18 | 0.19 | 0.98 | 0.52 | 85 | 167 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 18 | -0.46 | 2.0 | -0.55 | 120 | 129 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 18 | 0.56 | 1.34 | 0.89 | 87 | 142 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 0.66 | 1.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.33 | 0.7 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 0.66 | 1.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.33 | 0.7 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 1.3 | 2.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.63 | 1.4 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 1.3 | 2.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.63 | 1.4 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 1.3 | 2.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.63 | 1.4 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 0.66 | 1.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.33 | 0.7 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | -0.36 | 2.27 | -0.55 | 122 | 141 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | -0.14 | 1.34 | -0.23 | 73 | 168 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 0.66 | 1.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 18 | 0.34 | 1.02 | 1.25 | 56 | 182 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.33 | 0.7 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 0.66 | 1.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.33 | 0.7 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 0.66 | 1.0 | 1.59 | 83 | 180 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 0.33 | 0.7 | 0.88 | 39 | 202 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 19 | 1.52 | 2.42 | 2.15 | 112 | 178 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 19 | 1.67 | 2.0 | 2.02 | 93 | 187 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 19 | 5.26 | 2.08 | 5.94 | 80 | 77 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 120 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 19 | 6.78 | 2.97 | 5.5 | 68 | 83 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 120 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 19 | 1.39 | 1.4 | 1.82 | 39 | 214 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 19 | -1.82 | 2.34 | -2.05 | 35 | 215 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 19 | 0.27 | 2.96 | 0.39 | 28 | 103 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 19 | 0.0 | 0.0 | – | 0 | 120 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 19 | 2.26 | 2.96 | 2.34 | 26 | 104 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 120 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 19 | 2.43 | 0.98 | 4.37 | 29 | 219 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 19 | 6.02 | 1.57 | 6.84 | 18 | 108 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 19 | 0.0 | 0.0 | – | 0 | 120 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 19 | 5.03 | 0.84 | 7.8 | 39 | 211 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 19 | 0.19 | 3.06 | 0.29 | 27 | 103 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 19 | 0.0 | 0.0 | – | 0 | 120 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 19 | 2.6 | 1.04 | 4.78 | 40 | 212 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 19 | 6.83 | 0.79 | 8.36 | 22 | 106 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 19 | 0.0 | 0.0 | – | 0 | 120 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 18 | 0.25 | 1.24 | 0.48 | 43 | 188 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 18 | 1.89 | 1.3 | 4.18 | 39 | 190 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 18 | 1.36 | 1.05 | 2.34 | 117 | 151 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 18 | 1.34 | 1.74 | 1.94 | 38 | 191 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 18 | -3.27 | 3.27 | -5.7 | 208 | 102 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 18 | 4.28 | 0.83 | 6.99 | 169 | 125 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 18 | 0.0 | 0.0 | – | 0 | 216 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 19 | 1.16 | 1.85 | 1.91 | 69 | 186 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 19 | 2.56 | 4.23 | 2.7 | 54 | 193 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 19 | 0.0 | 0.0 | – | 0 | 228 | paper | continue | non |
| premium(hold=1) | 1000 | 19 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 19 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 19 | -0.56 | 0.56 | -7.8 | 24 | 5 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 19 | 0.0 | 0.0 | – | 0 | 18 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 19 | -0.56 | 0.56 | -7.8 | 24 | 5 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 19 | 0.0 | 0.0 | – | 0 | 18 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 19 | -0.56 | 0.56 | -7.8 | 24 | 5 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 19 | 0.0 | 0.0 | – | 0 | 18 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 19 | -0.99 | 1.12 | -6.68 | 28 | 6 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 19 | 0.0 | 0.0 | – | 0 | 21 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 19 | -0.01 | 0.07 | -0.54 | 2 | 1 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 19 | 0.0 | 0.0 | – | 0 | 2 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 19 | -3.16 | 3.2 | -7.16 | 77 | 57 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 19 | 0.0 | 0.0 | – | 0 | 106 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 18 | -0.86 | 10.55 | -0.19 | 86 | 454 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 18 | 0.0 | 0.0 | – | 0 | 540 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 18 | -2.23 | 10.88 | -0.77 | 64 | 476 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 18 | 0.0 | 0.0 | – | 0 | 540 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 18 | 0.92 | 2.82 | 0.89 | 122 | 138 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 18 | 0.0 | 0.0 | – | 0 | 201 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 18 | 0.84 | 5.62 | 0.58 | 64 | 476 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 18 | 0.0 | 0.0 | – | 0 | 540 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 18 | 2.11 | 5.62 | 1.12 | 36 | 504 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 18 | 0.0 | 0.0 | – | 0 | 540 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 18 | -3.53 | 3.53 | -7.55 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 18 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 18 | -2.35 | 2.38 | -5.33 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 18 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 19 | -5.5 | 5.79 | -6.02 | 35 | 214 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 19 | 2.91 | 2.08 | 3.63 | 26 | 221 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 19 | 0.0 | 0.0 | – | 0 | 240 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.56 | [0.59, 2.62] | 116.4 | 12.5 | -9.0 | 0.476 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.57 | [0.52, 2.56] | 95.6 | 18.2 | -8.6 | 0.484 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.475 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.423 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.45, 2.52] | 106.9 | 12.4 | -9.8 | 0.4 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.37 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.333 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.434 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.54] | 83.9 | 14.9 | -12.1 | 0.437 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.441 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.4, 2.52] | 81.2 | 14.8 | -9.4 | 0.431 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.263 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.392 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.361 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.35 | [0.33, 2.44] | 97.2 | 15.8 | -13.9 | 0.337 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.338 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.392 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.392 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.39 | [0.31, 2.44] | 70.0 | 14.6 | -9.8 | 0.361 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.253 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.329 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.329 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.329 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.354 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.26 | [0.26, 2.3] | 57.2 | 15.7 | -13.8 | 0.286 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.282 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.243 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.254 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.315 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.269 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.275 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.185 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.12 | [0.07, 2.15] | 29.2 | 16.4 | -14.2 | 0.207 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.98 | [0.05, 2.0] | 54.4 | 13.1 | -0.8 | 0.145 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.05 | [0.02, 2.01] | 71.6 | 19.6 | -6.2 | 0.178 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.003 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.03 | [-0.01, 2.09] | 97.3 | 22.4 | -15.1 | 0.164 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.12 | [-0.01, 2.24] | 119.3 | 29.3 | -8.1 | 0.205 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.9 | [-0.08, 1.84] | 70.3 | 21.0 | 0.5 | 0.116 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.86 | [-0.15, 1.89] | 58.2 | 25.5 | -16.8 | 0.099 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.04 | [-0.18, 2.3] | 81.6 | 27.3 | -12.3 | 0.175 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.79 | [-0.32, 2.01] | 45.9 | 25.0 | -13.6 | 0.086 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.72 | [-0.34, 1.8] | 12.5 | 30.9 | -23.1 | 0.065 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.36, 1.72] | 28.4 | 23.6 | -18.2 | 0.055 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.047 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.054 |
| ml(hold=7,k=0,model=gbm) | non | -0.16 | 0.58 | [-0.46, 1.68] | 18.8 | 22.0 | -17.9 | 0.043 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.84, 1.09] | -9.0 | 20.9 | 3.3 | 0.007 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.92, 1.33] | -20.4 | 62.9 | 2.6 | 0.009 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.95, 1.57] | 7.1 | 49.2 | 6.4 | 0.015 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.23 | [-1.05, 1.5] | -3.4 | 53.9 | 6.3 | 0.01 |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | non | 0.46 | -0.09 | [-1.07, 0.93] | -53.6 | 39.4 | -1.7 | 0.002 |
| ts(hold=1,l=14,s=1,sig=vwapd) | non | 0.46 | -0.05 | [-1.09, 1.06] | -49.4 | 61.2 | -10.5 | 0.003 |
| trend(gate=nasdaq,hold=1,mom=14) | non | 1.5 | 0.17 | [-1.11, 1.46] | -9.3 | 55.8 | 8.5 | 0.008 |
| trend(hold=1,mom=14) | non | 1.4 | 0.17 | [-1.12, 1.39] | -11.2 | 58.0 | 11.9 | 0.008 |
| xsmom(hold=7,k=0,mom=28) | non | 1.47 | -0.07 | [-1.13, 1.02] | -19.9 | 36.1 | -14.7 | 0.002 |
| trend(hold=1,mom=28) | non | 1.59 | 0.12 | [-1.16, 1.29] | -13.0 | 59.3 | 16.6 | 0.006 |
| trend(hold=1,mom=7) | non | 1.57 | 0.07 | [-1.19, 1.32] | -22.2 | 63.7 | 16.5 | 0.005 |
| ts(hold=1,l=10,s=-1,sig=z) | non | -0.87 | -0.13 | [-1.22, 0.84] | -58.2 | 61.9 | 1.1 | 0.002 |
| ts(hold=1,l=14,s=-1,sig=vwapd) | non | -0.66 | -0.21 | [-1.28, 0.82] | -61.1 | 65.7 | 0.8 | 0.001 |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | non | -0.62 | -0.52 | [-1.56, 0.49] | -54.2 | 31.9 | -11.6 | 0.0 |

## Journal des décisions (les 40 dernières)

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
- 2026-12-01 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-01 — ÉVOLUTION : 178096 règles explorées en 11131 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (94547353 explorées et 124 présentées depuis le début)
- 2026-12-01 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
- 2026-12-02 — modèles ML ré-entraînés sur 62102 exemples
- 2026-12-02 — ÉVOLUTION : 167072 règles explorées en 10442 générations, 6 présentées à la validation (0 en attente du prochain examen), 2 règles nées en service (94714425 explorées et 130 présentées depuis le début)
- 2026-12-02 — fiche de score recalculée sur 2020-01 → 2026-11 : 35 règles sur 62 passent la porte
