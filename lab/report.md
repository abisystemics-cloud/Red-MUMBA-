# Laboratoire hl-swarm — rapport

Généré le 2026-12-31 07:57 UTC · 30 marchés Hyperliquid, dernier jour clôturé 2026-12-30

Simulation uniquement : aucun ordre réel.

## Champion

**carry(carry=7,hold=7,k=3)** depuis le 2026-12-11

- positions simulées pour 1000 $ : OP +188 $, BCH +188 $, RUNE +188 $, LINK -188 $, NEAR -188 $, TIA -188 $
- positions simulées pour 50 $ : aucune (ordres sous le minimum de 10 $)

## Contexte du jour (macro, institutions, géopolitique)

| indicateur | feu | source |
|---|---|---|
| Nasdaq au-dessus de sa moyenne 100 j | rouge | yahoo, 2157 jours |
| Stablecoins en hausse sur 30 j | rouge | DefiLlama, 3320 jours |
| Prime Coinbase positive (7 j) | rouge | Coinbase vs Binance spot, 502 jours |
| Gérants d'actifs CME en hausse (4 sem.) | vert | CFTC, 457 semaines |
| Risque géopolitique calme | vert | indice GPR, 15337 jours |
| Hors fenêtre de décision de la Fed | vert | calendrier de la Fed (liste jusqu'à fin 2026) |
| Ton de la presse mondiale sur les cryptos en amélioration | rouge | GDELT, 467 jours |
| Presse mondiale : tensions géopolitiques calmes | vert | GDELT, 467 jours |
| Indice Fear & Greed au-dessus de sa moyenne 30 j | vert | alternative.me, 3252 jours |

## Échanges avec Claude (connecteurs)

Dernière lecture : 2026-12-31 — réponses de Claude du 2026-12-30T23:41Z lues : risque none, Keel.

- Risque signalé pour le 2026-12-30 : **none** — Aucun événement grave daté des dernières 24 h trouvé (pas de piratage d'exchange, panne d'Hyperliquid, décrochage de stablecoin, choc réglementaire ni escalade majeure). Vague de piratages de Noël (24-27/12), plus ancienne et sans lien avec Hyperliquid. [source](https://en.cryptonomist.ch/2026/12/28/christmas-crypto-hacks/)
- Paper trading Keel au 2026-12-30 : -5.63 % en 48 jours, pire baisse 8.59 %. Paper simulé 1000 $ depuis le 13/11 ; 48 évaluations, 47 jours ; écart au backtest Keel -21,6 bps (suivi correct) ; 56 % des ordres sous le minimum de 10 $.
- Gros traders au 2026-11-25 : les plus acheteurs ADA +25, DOT +19, ARB +17 ; les plus vendeurs TIA -62, HBAR -70, LTC -75
- 2026-12-05 · DOT : Aucune cause propre à DOT trouvée dans des sources datées. Le 4 décembre était une journée de liquidations massives sur tout le marché (environ 2,47 Md$ selon liqwall), ce qui est l'explication la plus plausible mais non confirmée. [source](https://liqwall.com/liquidations/2026-12-04) [source](https://www.cryptotimes.io/2026/12/05/crypto-liquidations-hit-1-02b-as-bitcoin-slides-below-49k/)
- 2026-12-06 · HBAR : Aucune cause propre à HBAR trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-06 · XLM : Aucune cause propre à XLM trouvée dans des sources datées du 5 décembre 2026 ; les résultats retournés sont anciens ou non datés. 
- 2026-12-07 · BCH : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement de BCH. 
- 2026-12-07 · APT : Aucune cause fiable et datee du 6 decembre 2026 n'a ete trouvee pour le mouvement d'APT. 

## Machine learning

Dernier entraînement le 2026-12-31 sur l'historique 2020-01 → 2026-11 (62102 exemples). Modèles en service aujourd'hui : gbm, ridge.

Ce que la régression a appris (poids les plus forts) : carry7 +0.051, brk21 +0.046, vol30 -0.046, mom7 -0.040, spring14 +0.031.

## Évolution (règles inventées par le laboratoire)

99792537 règles explorées depuis le début en 315 passages (jugées sur l'apprentissage seul), 304 présentées à la validation, 2 en service.

Balayage exhaustif : 92490684 combinaisons sur 92490684 essayées (100.0 %) — TERMINÉ le 2026-11-28.

Présentées à la validation au dernier passage (2026-12-31) :

- mix(a=z,b=illiq,gate=news_tone,hold=7,k=5,la=28,lb=21,sa=1,sb=1,w=0.4) → porte non, déflaté 0.0
- mix(a=illiq,b=brk,gate=news_tone,hold=1,k=0,la=10,lb=7,sa=1,sb=1,w=0.7) → porte non, déflaté 0.0
- mix(a=illiq,b=vwapd,gate=geo_news,hold=14,k=5,la=7,lb=42,sa=1,sb=1,w=0.6) → porte non, déflaté 0.0
- mix(a=illiq,b=riskmom,gate=news_tone,hold=3,k=4,la=7,lb=42,sa=1,sb=1,w=0.5) → porte non, déflaté 0.001
- mix(a=brk,b=illiq,gate=fomc,hold=5,k=4,la=42,lb=14,sa=1,sb=1,w=0.4) → porte non, déflaté 0.0
- mix(a=illiq,b=z,gate=risk_on,hold=7,k=5,la=2,lb=21,sa=1,sb=1,w=0.6) → porte non, déflaté 0.004

Règles nées ici, en paper trading :

- blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) — née le 2026-11-14, Sharpe déflaté 0.397
- blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) — née le 2026-11-14, Sharpe déflaté 0.345

## Livres de paper trading

| règle | capital $ | jours | rendement % | pire baisse % | Sharpe | ordres | ordres ignorés (< 10 $) | état | test séquentiel | porte backtest |
|---|---|---|---|---|---|---|---|---|---|---|
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 47 | -3.28 | 5.2 | -3.06 | 258 | 426 | paper | continue | oui |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 1000 | 47 | -7.63 | 10.52 | -3.58 | 301 | 376 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 1000 | 47 | -4.27 | 6.72 | -2.7 | 166 | 437 | paper | continue | oui |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -2.66 | 5.83 | -1.88 | 256 | 435 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -2.69 | 4.49 | -2.72 | 108 | 507 | paper | continue | oui |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -3.22 | 6.37 | -2.24 | 264 | 427 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -3.19 | 4.99 | -3.13 | 118 | 497 | paper | continue | oui |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -5.25 | 9.8 | -2.36 | 283 | 408 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -3.61 | 6.35 | -2.22 | 134 | 481 | paper | continue | oui |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -5.99 | 10.51 | -2.63 | 264 | 427 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -4.2 | 6.92 | -2.49 | 118 | 497 | paper | continue | oui |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -5.99 | 10.51 | -2.63 | 264 | 427 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -4.2 | 6.92 | -2.49 | 118 | 497 | paper | continue | oui |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -2.88 | 5.27 | -2.55 | 248 | 443 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -2.02 | 3.43 | -2.4 | 98 | 517 | paper | continue | oui |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -6.48 | 9.35 | -3.49 | 379 | 312 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -2.83 | 4.36 | -2.37 | 248 | 367 | paper | continue | oui |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -2.88 | 5.27 | -2.55 | 248 | 443 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 1000 | 47 | -3.83 | 5.13 | -4.32 | 145 | 482 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -2.02 | 3.43 | -2.4 | 98 | 517 | paper | continue | oui |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -2.88 | 5.27 | -2.55 | 248 | 443 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -2.02 | 3.43 | -2.4 | 98 | 517 | paper | continue | oui |
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -2.88 | 5.27 | -2.55 | 248 | 443 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -2.02 | 3.43 | -2.4 | 98 | 517 | paper | continue | oui |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 1000 | 48 | -3.08 | 7.42 | -1.65 | 278 | 433 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 1000 | 48 | -5.65 | 10.51 | -2.47 | 274 | 434 | paper | continue | oui |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 1000 | 48 | -3.59 | 10.54 | -1.36 | 184 | 199 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 294 | paper | continue | oui |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 1000 | 48 | -5.96 | 15.66 | -1.87 | 178 | 202 | paper | continue | non |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 294 | paper | continue | non |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 1000 | 48 | -3.48 | 6.92 | -2.01 | 118 | 509 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 1000 | 48 | -6.74 | 7.95 | -3.3 | 119 | 507 | paper | continue | oui |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 1000 | 48 | -5.0 | 7.36 | -2.28 | 62 | 260 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | 50 | 48 | 0.0 | 0.0 | – | 0 | 294 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 1000 | 48 | -1.35 | 6.26 | -0.51 | 61 | 260 | paper | continue | non |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 294 | paper | continue | non |
| carry(carry=14,hold=7,k=0) | 1000 | 48 | 6.43 | 1.98 | 3.63 | 84 | 527 | paper | continue | oui |
| carry(carry=14,hold=7,k=0) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| carry(carry=14,hold=7,k=3) | 1000 | 48 | 13.96 | 2.27 | 6.24 | 39 | 271 | paper | continue | non |
| carry(carry=14,hold=7,k=3) | 50 | 48 | 0.0 | 0.0 | – | 0 | 294 | paper | continue | non |
| carry(carry=3,hold=7,k=0) | 1000 | 48 | 6.32 | 2.85 | 4.34 | 120 | 505 | paper | continue | oui |
| carry(carry=3,hold=7,k=0) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| carry(carry=3,hold=7,k=3) | 1000 | 48 | 0.56 | 6.84 | 0.32 | 59 | 261 | paper | continue | non |
| carry(carry=3,hold=7,k=3) | 50 | 48 | 0.0 | 0.0 | – | 0 | 294 | paper | continue | non |
| carry(carry=7,hold=7,k=0) | 1000 | 48 | 4.0 | 1.66 | 3.0 | 108 | 513 | paper | continue | oui |
| carry(carry=7,hold=7,k=0) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 1000 | 48 | 12.85 | 2.48 | 6.09 | 55 | 263 | paper | continue | oui |
| carry(carry=7,hold=7,k=3) | 50 | 48 | 0.0 | 0.0 | – | 0 | 294 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 1000 | 47 | -2.85 | 4.96 | -1.39 | 117 | 485 | paper | continue | oui |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 47 | 2.77 | 3.14 | 2.01 | 114 | 487 | paper | continue | oui |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | oui |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 1000 | 47 | -0.66 | 4.37 | -0.28 | 295 | 400 | paper | continue | non |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 1000 | 47 | -2.05 | 5.24 | -0.92 | 101 | 495 | paper | continue | non |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 1000 | 47 | -6.6 | 7.69 | -4.34 | 547 | 267 | paper | continue | non |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 1000 | 47 | 4.82 | 2.57 | 2.57 | 423 | 335 | paper | continue | non |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | 50 | 47 | 0.0 | 0.0 | – | 0 | 562 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 1000 | 48 | 4.35 | 2.08 | 2.75 | 159 | 476 | paper | continue | non |
| ml(hold=7,k=0,model=gbm) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 1000 | 48 | 4.58 | 4.7 | 2.34 | 125 | 494 | paper | continue | non |
| ml(hold=7,k=0,model=ridge) | 50 | 48 | 0.0 | 0.0 | – | 0 | 574 | paper | continue | non |
| premium(hold=1) | 1000 | 48 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| premium(hold=1) | 50 | 48 | 0.0 | 0.0 | – | 0 | 0 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 1000 | 48 | -3.42 | 4.61 | -3.53 | 135 | 221 | paper | continue | non |
| trend(gate=nasdaq,hold=1,mom=14) | 50 | 48 | 0.0 | 0.0 | – | 0 | 301 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 1000 | 48 | -3.42 | 4.61 | -3.53 | 135 | 221 | paper | continue | non |
| trend(gate=premium,hold=1,mom=14) | 50 | 48 | 0.0 | 0.0 | – | 0 | 301 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 1000 | 48 | -3.42 | 4.61 | -3.53 | 135 | 221 | paper | continue | non |
| trend(gate=risk_on,hold=1,mom=14) | 50 | 48 | 0.0 | 0.0 | – | 0 | 301 | paper | continue | non |
| trend(hold=1,mom=14) | 1000 | 48 | -6.68 | 9.05 | -3.46 | 139 | 222 | paper | continue | non |
| trend(hold=1,mom=14) | 50 | 48 | 0.0 | 0.0 | – | 0 | 304 | paper | continue | non |
| trend(hold=1,mom=28) | 1000 | 48 | -0.28 | 0.44 | -1.94 | 10 | 8 | paper | continue | non |
| trend(hold=1,mom=28) | 50 | 48 | 0.0 | 0.0 | – | 0 | 14 | paper | continue | non |
| trend(hold=1,mom=7) | 1000 | 48 | -6.58 | 8.98 | -2.85 | 237 | 328 | paper | continue | non |
| trend(hold=1,mom=7) | 50 | 48 | 0.0 | 0.0 | – | 0 | 455 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 1000 | 47 | -5.27 | 18.57 | -0.58 | 240 | 1168 | paper | continue | non |
| ts(hold=1,l=10,s=-1,sig=z) | 50 | 47 | 0.0 | 0.0 | – | 0 | 1407 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 1000 | 47 | -1.47 | 16.84 | -0.02 | 202 | 1206 | paper | continue | non |
| ts(hold=1,l=14,s=-1,sig=vwapd) | 50 | 47 | 0.0 | 0.0 | – | 0 | 1408 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 1000 | 47 | 0.17 | 8.16 | 0.18 | 223 | 256 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=spring) | 50 | 47 | 0.0 | 0.0 | – | 0 | 371 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 1000 | 47 | -2.79 | 12.7 | -0.25 | 202 | 1206 | paper | continue | non |
| ts(hold=1,l=14,s=1,sig=vwapd) | 50 | 47 | 0.0 | 0.0 | – | 0 | 1408 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 1000 | 47 | 3.14 | 14.48 | 0.69 | 135 | 1273 | paper | continue | non |
| ts(hold=1,l=21,s=1,sig=brk) | 50 | 47 | 0.0 | 0.0 | – | 0 | 1408 | paper | continue | non |
| whales(hold=1,k=0) | 1000 | 47 | -3.53 | 3.53 | -4.53 | 82 | 19 | paper | continue | non |
| whales(hold=1,k=0) | 50 | 47 | 0.0 | 0.0 | – | 0 | 60 | paper | continue | non |
| whales(hold=1,k=3) | 1000 | 47 | -2.35 | 2.38 | -3.28 | 42 | 9 | paper | continue | non |
| whales(hold=1,k=3) | 50 | 47 | 0.0 | 0.0 | – | 0 | 30 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 1000 | 48 | -12.26 | 12.7 | -5.11 | 118 | 506 | paper | continue | non |
| xsmom(hold=7,k=0,mom=14) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 1000 | 48 | -3.11 | 7.81 | -1.54 | 91 | 524 | paper | continue | non |
| xsmom(hold=7,k=0,mom=28) | 50 | 48 | 0.0 | 0.0 | – | 0 | 586 | paper | continue | non |

## Fiche de score du catalogue (62 règles, historique long)

| règle | porte | Sharpe < 2024 | Sharpe ≥ 2024 | IC 95 % | rendement ≥ 2024 coûts ×2 % | baisse ≥ 2024 % | données propres (≥ 2026-07) % | Sharpe déflaté |
|---|---|---|---|---|---|---|---|---|
| blend(carry=7,gate=risk_on,hold=7,k=0,mom=14,w=0.5) | oui | 1.04 | 1.55 | [0.58, 2.6] | 115.3 | 12.5 | -9.0 | 0.39 |
| blend(carry=10,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.1 | 1.56 | [0.51, 2.56] | 94.8 | 18.2 | -8.6 | 0.397 |
| blend(carry=7,gate=nasdaq,hold=1,k=0,mom=14,w=0.7) | oui | 1.21 | 1.56 | [0.49, 2.59] | 87.2 | 14.8 | -12.7 | 0.394 |
| blend(carry=7,gate=premium,hold=5,k=0,mom=10,w=0.5) | oui | 0.82 | 1.48 | [0.46, 2.61] | 77.3 | 11.3 | -2.8 | 0.345 |
| blend(carry=7,gate=cot,hold=7,k=0,mom=14,w=0.5) | oui | 1.03 | 1.4 | [0.45, 2.38] | 80.3 | 10.7 | -6.9 | 0.297 |
| blend(carry=7,gate=stable,hold=7,k=0,mom=14,w=0.5) | oui | 1.0 | 1.44 | [0.44, 2.51] | 105.8 | 12.9 | -9.8 | 0.32 |
| mix(a=brk,b=carry,hold=7,k=0,la=21,lb=7,sa=1,sb=1,w=0.5) | oui | 1.51 | 1.34 | [0.43, 2.36] | 92.7 | 13.6 | -11.3 | 0.264 |
| blend(carry=7,gate=premium,hold=7,k=0,mom=14,w=0.5) | oui | 0.95 | 1.5 | [0.41, 2.57] | 83.0 | 10.2 | -7.1 | 0.354 |
| blend(carry=7,gate=gpr,hold=1,k=0,mom=14,w=0.7) | oui | 1.32 | 1.5 | [0.41, 2.53] | 83.4 | 14.9 | -12.1 | 0.354 |
| blend(carry=7,gate=fng,hold=1,k=0,mom=14,w=0.7) | oui | 1.41 | 1.51 | [0.41, 2.52] | 58.2 | 12.1 | -10.4 | 0.361 |
| carry(carry=7,hold=7,k=0) | oui | 0.7 | 1.23 | [0.39, 2.07] | 70.4 | 12.6 | 0.6 | 0.199 |
| blend(carry=7,gate=risk_on,hold=1,k=0,mom=14,w=0.7) | oui | 1.14 | 1.49 | [0.39, 2.52] | 80.4 | 14.8 | -9.4 | 0.348 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.316 |
| blend(carry=7,gate=nasdaq,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.39 | [0.33, 2.47] | 95.0 | 17.1 | -15.2 | 0.287 |
| blend(carry=7,gate=gpr,hold=7,k=0,mom=14,w=0.5) | oui | 1.16 | 1.36 | [0.33, 2.45] | 98.6 | 15.8 | -13.9 | 0.272 |
| blend(carry=7,gate=fng,hold=7,k=0,mom=14,w=0.5) | oui | 0.96 | 1.35 | [0.33, 2.42] | 64.5 | 12.6 | -9.7 | 0.268 |
| blend(carry=7,gate=geo_news,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.43 | [0.33, 2.46] | 74.9 | 15.1 | -12.1 | 0.31 |
| blend(carry=7,gate=claude_risk,hold=1,k=0,mom=14,w=0.7) | oui | 1.28 | 1.44 | [0.33, 2.48] | 76.1 | 15.1 | -12.1 | 0.316 |
| blend(carry=7,hold=1,k=0,mom=14,w=0.5) | oui | 1.66 | 1.21 | [0.3, 2.18] | 46.9 | 11.2 | -1.0 | 0.193 |
| blend(carry=7,gate=stable,hold=1,k=0,mom=14,w=0.7) | oui | 1.16 | 1.38 | [0.3, 2.43] | 69.3 | 14.6 | -9.8 | 0.284 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.26 |
| blend(carry=7,gate=claude_risk,hold=7,k=0,mom=14,w=0.5) | oui | 1.15 | 1.33 | [0.29, 2.46] | 97.5 | 15.8 | -13.9 | 0.26 |
| blend(carry=7,gate=geo_news,hold=7,k=0,mom=14,w=0.5) | oui | 1.14 | 1.33 | [0.28, 2.45] | 96.4 | 15.8 | -13.9 | 0.257 |
| blend(carry=7,gate=premium,hold=1,k=0,mom=14,w=0.7) | oui | 1.08 | 1.38 | [0.28, 2.43] | 56.8 | 16.1 | -6.1 | 0.28 |
| blend(carry=7,gate=news_tone,hold=7,k=0,mom=14,w=0.5) | oui | 1.1 | 1.26 | [0.26, 2.3] | 57.2 | 15.7 | -13.8 | 0.221 |
| blend(carry=7,gate=cot,hold=1,k=0,mom=14,w=0.7) | oui | 1.18 | 1.26 | [0.26, 2.25] | 50.0 | 14.4 | -9.1 | 0.217 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.5) | oui | 1.35 | 1.2 | [0.25, 2.26] | 69.8 | 20.9 | -1.5 | 0.183 |
| carry(carry=3,hold=7,k=0) | oui | 0.63 | 1.21 | [0.24, 2.31] | 61.6 | 14.9 | -13.0 | 0.194 |
| blend(carry=7,gate=fomc,hold=1,k=0,mom=14,w=0.7) | oui | 1.29 | 1.32 | [0.22, 2.35] | 60.2 | 17.1 | -14.9 | 0.246 |
| blend(carry=7,gate=fomc,hold=7,k=0,mom=14,w=0.5) | oui | 1.18 | 1.23 | [0.21, 2.34] | 82.6 | 17.1 | -14.6 | 0.207 |
| blend(carry=7,hold=7,k=0,mom=14,w=0.7) | oui | 0.88 | 1.24 | [0.18, 2.32] | 96.1 | 15.9 | -9.8 | 0.212 |
| carry(carry=14,hold=7,k=0) | oui | 0.42 | 1.07 | [0.09, 2.09] | 58.2 | 13.6 | -1.9 | 0.136 |
| blend(carry=7,gate=news_tone,hold=1,k=0,mom=14,w=0.7) | oui | 1.34 | 1.12 | [0.07, 2.15] | 29.2 | 16.4 | -14.2 | 0.153 |
| mix(a=maxret,b=carry,hold=7,k=0,la=14,lb=7,sa=-1,sb=1,w=0.5) | oui | 0.21 | 0.98 | [0.05, 2.0] | 54.4 | 13.1 | -0.8 | 0.104 |
| carry(carry=7,hold=7,k=3) | oui | 0.51 | 1.05 | [0.02, 2.01] | 71.6 | 19.6 | -6.2 | 0.13 |
| whales(hold=1,k=0) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| whales(hold=1,k=3) | non | 0.0 | 0.0 | [0.0, 0.0] | 0.0 | 0.0 | 0.0 | 0.002 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.5) | non | 1.42 | 1.03 | [-0.01, 2.09] | 97.3 | 22.4 | -15.1 | 0.118 |
| blend(carry=7,hold=7,k=3,mom=14,w=0.7) | non | 1.1 | 1.12 | [-0.01, 2.24] | 119.3 | 29.3 | -8.1 | 0.151 |
| carry(carry=14,hold=7,k=3) | non | 0.43 | 0.9 | [-0.08, 1.84] | 70.3 | 21.0 | 0.5 | 0.081 |
| carry(carry=3,hold=7,k=3) | non | 0.92 | 0.86 | [-0.15, 1.89] | 58.2 | 25.5 | -16.8 | 0.067 |
| mix(a=vol,b=mom,hold=7,k=0,la=28,lb=14,sa=-1,sb=1,w=0.5) | non | -0.35 | 1.04 | [-0.18, 2.3] | 81.6 | 27.3 | -12.3 | 0.128 |
| xsmom(hold=7,k=0,mom=14) | non | 1.12 | 0.79 | [-0.32, 2.01] | 45.9 | 25.0 | -13.6 | 0.058 |
| blend(carry=7,hold=1,k=3,mom=14,w=0.7) | non | 1.31 | 0.72 | [-0.34, 1.8] | 12.5 | 30.9 | -23.1 | 0.042 |
| ml(hold=7,k=0,model=ridge) | non | 0.8 | 0.66 | [-0.36, 1.72] | 28.4 | 23.6 | -18.2 | 0.036 |
| mix(a=spring,b=carry,hold=1,k=0,la=14,lb=7,sa=1,sb=1,w=0.5) | non | 0.42 | 0.62 | [-0.36, 1.62] | -5.6 | 13.1 | 3.1 | 0.03 |
| premium(hold=1) | non | 1.4 | 0.66 | [-0.42, 1.7] | 63.3 | 26.6 | 0.0 | 0.035 |
| ml(hold=7,k=0,model=gbm) | non | -0.09 | 0.65 | [-0.42, 1.79] | 23.1 | 21.4 | -16.9 | 0.035 |
| ts(hold=1,l=14,s=1,sig=spring) | non | -1.07 | 0.14 | [-0.84, 1.09] | -9.0 | 20.9 | 3.3 | 0.004 |
| ts(hold=1,l=21,s=1,sig=brk) | non | 0.67 | 0.2 | [-0.92, 1.33] | -20.4 | 62.9 | 2.6 | 0.005 |
| trend(gate=premium,hold=1,mom=14) | non | 1.27 | 0.3 | [-0.95, 1.57] | 7.1 | 49.2 | 6.4 | 0.009 |
| trend(gate=risk_on,hold=1,mom=14) | non | 1.31 | 0.23 | [-1.05, 1.5] | -3.5 | 54.0 | 6.3 | 0.006 |
| mix(a=vsurge,b=mom,hold=1,k=0,la=7,lb=14,sa=1,sb=1,w=0.5) | non | 0.46 | -0.09 | [-1.07, 0.93] | -53.6 | 39.4 | -1.7 | 0.001 |
| ts(hold=1,l=14,s=1,sig=vwapd) | non | 0.46 | -0.05 | [-1.09, 1.06] | -49.4 | 61.2 | -10.5 | 0.001 |
| trend(gate=nasdaq,hold=1,mom=14) | non | 1.5 | 0.17 | [-1.11, 1.46] | -9.3 | 55.8 | 8.5 | 0.004 |
| trend(hold=1,mom=14) | non | 1.4 | 0.17 | [-1.12, 1.39] | -11.2 | 58.0 | 11.9 | 0.004 |
| xsmom(hold=7,k=0,mom=28) | non | 1.47 | -0.07 | [-1.13, 1.02] | -19.9 | 36.1 | -14.7 | 0.001 |
| trend(hold=1,mom=28) | non | 1.59 | 0.12 | [-1.16, 1.29] | -13.0 | 59.3 | 16.6 | 0.003 |
| trend(hold=1,mom=7) | non | 1.57 | 0.07 | [-1.19, 1.32] | -22.2 | 63.7 | 16.5 | 0.002 |
| ts(hold=1,l=10,s=-1,sig=z) | non | -0.87 | -0.13 | [-1.22, 0.84] | -58.2 | 61.9 | 1.1 | 0.001 |
| ts(hold=1,l=14,s=-1,sig=vwapd) | non | -0.66 | -0.21 | [-1.28, 0.82] | -61.1 | 65.7 | 0.8 | 0.001 |
| mix(a=z,b=carry,hold=1,k=0,la=10,lb=7,sa=-1,sb=1,w=0.5) | non | -0.62 | -0.52 | [-1.56, 0.49] | -54.2 | 31.9 | -11.6 | 0.0 |

## Journal des décisions (les 40 dernières)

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
