"""
Booking.com Performance Analysis
Property: Top Rated Award Winning 1BR — Sharjah, UAE
Author: Bouziane Samir — Data Analyst & BI Developer
Data: Sep 2024 – May 2026
"""

# ── Sales Statistics ──────────────────────────────────────────────────────────
sales_monthly = {
    "months":    ["Nov-25","Dec-25","Jan-26","Feb-26","Mar-26","Apr-26","May-26"],
    "nights":    [26, 11, 27, 24, 16, 0, 0],
    "nights_ly": [29, 23, 25, 25, 22, 28, 13],
    "revenue":   [5241.60, 2273.10, 5745.10, 4881.00, 3287.00, 0, 0],
    "revenue_ly":[5381.35, 4066.40, 4327.08, 5171.40, 4110.60, 6011.20, 2187.90],
    "adr":       [201.60, 206.65, 212.78, 203.38, 205.44, 0, 0],
    "adr_ly":    [185.56, 176.80, 173.08, 206.86, 186.85, 214.69, 168.30],
}

rate_plans = {
    "plan":    ["Weekly Rate", "Standard Rate", "Non-refundable Rate"],
    "nights":  [201, 18, 14],
    "revenue": [36692.80, 4080.00, 3078.00],
    "adr":     [182.55, 226.67, 219.86],
}

total_nights   = 233
total_revenue  = 43850.80
overall_adr    = 188.20
nights_ly      = 213
revenue_ly     = 41457.63

# ── Cancellation Characteristics ─────────────────────────────────────────────
cancel_by_window = {
    "window":      ["0-1j","2-3j","4-7j","8-14j","15-30j","31-60j","61-90j","90+j"],
    "cancel_pct":  [0, 0, 25, 40, 25, 71.4, 25, 81.6],
    "stayed_pct":  [100, 100, 75, 60, 75, 28.6, 75, 18.4],
    "adr":         [195.74, 176.57, 189.43, 170.85, 181.00, 185.30, 185.75, 211.12],
}

overall_cancel_rate = 52.1
peer_cancel_rate    = 8.0

cancel_monthly = {
    "months": ["Mai-25","Jun-25","Jul-25","Aug-25","Sep-25","Oct-25",
               "Nov-25","Dec-25","Jan-26","Feb-26","Mar-26","Apr-26","May-26"],
    "rate":   [37.5, 33.3, 40, 57.1, 42.9, 71.4, 66.7, 56.3, 44.4, 42.9, 100, 100, 0],
}

# ── Booker Insights ───────────────────────────────────────────────────────────
booker_segments = {
    "segment":     ["Leisure", "Unspecified", "Business"],
    "my_pct":      [70, 25, 5],
    "peer_pct":    [41.42, 45.15, 13.43],
    "my_adr":      [194.70, 193.60, 259.69],
    "peer_adr":    [224.85, 209.42, 186.69],
    "my_window":   [62.07, 84.59, 117.5],
    "peer_window": [9.65, 3.97, 3.55],
    "my_cancel":   [40.82, 50.0, 50.0],
    "peer_cancel": [11.4, 6.37, 7.48],
    "my_los":      [5.31, 3.24, 5.5],
    "peer_los":    [3.31, 3.7, 3.43],
}

my_adr_global    = 197.68
peer_adr_global  = 212.76
my_book_window   = 72.35
peer_book_window = 6.39
my_los           = 4.58
peer_los         = 3.4

# ── Pace Report ───────────────────────────────────────────────────────────────
pace = {
    "months":     ["May-26","Jun-26","Jul-26","Aug-26","Sep-26","Oct-26","Nov-26","Dec-26"],
    "nights":     [0, 0, 3, 0, 0, 0, 4, 20],
    "nights_ly":  [5, 13, 30, 21, 0, 16, 9, 122],
    "revenue":    [0, 0, 720, 0, 0, 0, 1120, 5472],
    "revenue_ly": [841.50, 2585.70, 5967, 4641, 0, 3359.20, 1834.30, 24934.60],
}

total_future_nights   = 20
total_future_nights_ly = 122
total_future_revenue  = 5472
total_future_rev_ly   = 24934.60

# ── KEY INSIGHTS ──────────────────────────────────────────────────────────────
print("=" * 65)
print("BOOKING.COM — RAPPORT D'ANALYSE STRATÉGIQUE")
print("Property: Top Rated Award Winning 1BR — Sharjah, UAE")
print("=" * 65)

print(f"""
[INSIGHT 1] 🔴 CRISE D'ANNULATIONS — PRIORITÉ ABSOLUE
  Taux d'annulation : {overall_cancel_rate}% vs {peer_cancel_rate}% (concurrents)
  → Tu annules {overall_cancel_rate/peer_cancel_rate:.1f}x PLUS que tes concurrents
  → Réservations 31-60j : 71.4% annulées
  → Réservations 90+j   : 81.6% annulées
  IMPACT : Sur 97 réservations, ~50 annulées = revenus perdus estimés
  CAUSE  : Politique tarifaire 100% remboursable = réservations spéculatives
  ACTION : Non-remboursable obligatoire > 30 jours (ou acompte 30%)
""")

print(f"""
[INSIGHT 2] 🌍 CHOC GÉOPOLITIQUE EXTERNE — CONFLIT IRAN 2025-2026
  Nuits confirmées futures : {total_future_nights} vs {total_future_nights_ly} l'an dernier ({(total_future_nights-total_future_nights_ly)/total_future_nights_ly*100:.0f}%)
  Revenue futur : AED {total_future_revenue:,} vs AED {total_future_rev_ly:,} ({(total_future_revenue-total_future_rev_ly)/total_future_rev_ly*100:.0f}%)

  CAUSE : Le conflit géopolitique régional (Iran, 2025-2026) a réduit drastiquement
  le tourisme international aux Émirats. Ce facteur est EXTERNE et NON CONTRÔLABLE.
  Il affecte l'ensemble du marché hôtelier de la région, pas uniquement ce bien.

  DISTINCTION CLEF :
  ✗ Ce n'est PAS un problème de listing, de prix ou de visibilité
  ✓ C'est un choc de demande externe qui nécessite un pivot de stratégie

  ADAPTATION STRATÉGIQUE RECOMMANDÉE :
  → Cibler les résidents locaux et expatriés (non affectés par le tourisme international)
  → Proposer des baux mensuels / séjours longue durée (> 30 jours) moins exposés au choc
  → Activer les canaux de location meublée longue durée (Bayut, Dubizzle)
  → Surveiller la reprise du tourisme régional pour réactiver les offres courte durée
""")

print(f"""
[INSIGHT 3] 🟡 ADR INFÉRIEURE AUX CONCURRENTS
  Mon ADR   : AED {my_adr_global} vs pairs AED {peer_adr_global} (-{(peer_adr_global-my_adr_global)/peer_adr_global*100:.1f}%)
  Mais clients Business : AED {booker_segments['my_adr'][2]} vs pairs AED {booker_segments['peer_adr'][2]} (+{(booker_segments['my_adr'][2]-booker_segments['peer_adr'][2])/booker_segments['peer_adr'][2]*100:.0f}%)
  → Business = segment PREMIUM mais seulement 5% de tes réservations (vs 13% pairs)
  ACTION : Cibler les voyageurs business (Expedia Business, Booking for Business)
""")

print(f"""
[INSIGHT 4] 🟡 WEEKLY RATE = PIÈGE À BAS PRIX
  {rate_plans['nights'][0]}/{total_nights} nuits via Weekly Rate à AED {rate_plans['adr'][0]}/nuit (86% des ventes)
  Standard Rate    : AED {rate_plans['adr'][1]}/nuit (+{(rate_plans['adr'][1]-rate_plans['adr'][0])/rate_plans['adr'][0]*100:.0f}% vs Weekly)
  Non-refundable   : AED {rate_plans['adr'][2]}/nuit (+{(rate_plans['adr'][2]-rate_plans['adr'][0])/rate_plans['adr'][0]*100:.0f}% vs Weekly)
  ACTION : Promouvoir Standard Rate + Non-refundable. Limiter Weekly Rate.
""")

print(f"""
[INSIGHT 5] 🟢 DURÉE DE SÉJOUR = TON AVANTAGE
  Ta durée moyenne : {my_los} nuits vs pairs {peer_los} nuits (+{(my_los-peer_los)/peer_los*100:.0f}%)
  → Tes clients restent plus longtemps = plus rentable par réservation
  ACTION : Créer une offre "Long séjour" (7+ nuits) avec -5% pour attirer ce profil
""")

print(f"""
IMPACT FINANCIER ESTIMÉ
  Si taux annulation → 20% (comme pairs) :
  → ~31 réservations supplémentaires honorées / an
  → Revenue additionnel estimé : AED {31*my_los*my_adr_global:,.0f} (~AED {31*my_los*my_adr_global:,.0f}/an)

  Si ADR → niveau pairs (+{(peer_adr_global-my_adr_global):.0f} AED/nuit) :
  → Sur {total_nights} nuits : +AED {(peer_adr_global-my_adr_global)*total_nights:,.0f} de revenus

  POTENTIEL TOTAL : AED {31*my_los*my_adr_global + (peer_adr_global-my_adr_global)*total_nights:,.0f} / an
  (≈ €{(31*my_los*my_adr_global + (peer_adr_global-my_adr_global)*total_nights)*0.25:,.0f} EUR)
""")
