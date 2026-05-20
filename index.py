"""
FIFA WORLD CUP 2026 PREDICTION APP
====================================
Tkinter-based app with two modes:
  MODE 1 - Full Tournament Simulation
  MODE 2 - Custom Match Predictor

Uses micro-stats: Elo ratings, FIFA rank, attack/defense scores,
form, goals avg, WC history, injury penalty.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import math
import random
import itertools

# ─────────────────────────────────────────────
#  TEAM DATABASE  (Micro-stats + injury data)
# ─────────────────────────────────────────────
# Fields:
#   elo          – Elo rating (higher = stronger)
#   fifa_rank    – FIFA world ranking (lower = better)
#   attack       – attack rating 1-10
#   defense      – defense rating 1-10
#   form         – recent form 0-1 (win ratio last 10)
#   wc_wins      – all-time World Cup titles
#   avg_gf       – average goals FOR per match (recent)
#   avg_ga       – average goals AGAINST per match (recent)
#   injury_pen   – injury penalty 0-1 (higher = more key players injured)
#   continent    – confederation

TEAM_STATS = {
    # ── TIER 1 FAVOURITES ──────────────────────────────────────
    "Argentina":    dict(elo=2141, fifa_rank=1,  attack=9.2, defense=8.8, form=0.92, wc_wins=3, avg_gf=2.4, avg_ga=0.9,  injury_pen=0.05, continent="CONMEBOL"),
    "France":       dict(elo=2085, fifa_rank=2,  attack=9.0, defense=8.6, form=0.88, wc_wins=2, avg_gf=2.3, avg_ga=1.0,  injury_pen=0.10, continent="UEFA"),
    "England":      dict(elo=2010, fifa_rank=3,  attack=8.5, defense=8.4, form=0.85, wc_wins=1, avg_gf=2.1, avg_ga=1.0,  injury_pen=0.08, continent="UEFA"),
    "Brazil":       dict(elo=2075, fifa_rank=4,  attack=9.1, defense=8.5, form=0.86, wc_wins=5, avg_gf=2.5, avg_ga=1.1,  injury_pen=0.07, continent="CONMEBOL"),
    "Portugal":     dict(elo=1985, fifa_rank=5,  attack=8.8, defense=8.0, form=0.87, wc_wins=0, avg_gf=2.2, avg_ga=1.1,  injury_pen=0.09, continent="UEFA"),
    "Spain":        dict(elo=1990, fifa_rank=6,  attack=8.6, defense=8.5, form=0.88, wc_wins=1, avg_gf=2.0, avg_ga=0.8,  injury_pen=0.06, continent="UEFA"),
    "Germany":      dict(elo=1960, fifa_rank=9,  attack=8.3, defense=7.9, form=0.82, wc_wins=4, avg_gf=2.0, avg_ga=1.1,  injury_pen=0.08, continent="UEFA"),
    "Netherlands":  dict(elo=1975, fifa_rank=7,  attack=8.4, defense=8.1, form=0.84, wc_wins=0, avg_gf=2.1, avg_ga=1.0,  injury_pen=0.07, continent="UEFA"),
    # ── TIER 2 CONTENDERS ─────────────────────────────────────
    "Belgium":      dict(elo=1930, fifa_rank=8,  attack=8.2, defense=7.8, form=0.78, wc_wins=0, avg_gf=1.9, avg_ga=1.2,  injury_pen=0.12, continent="UEFA"),
    "Croatia":      dict(elo=1840, fifa_rank=10, attack=7.8, defense=8.0, form=0.81, wc_wins=0, avg_gf=1.8, avg_ga=0.9,  injury_pen=0.07, continent="UEFA"),
    "Uruguay":      dict(elo=1860, fifa_rank=11, attack=8.0, defense=7.9, form=0.80, wc_wins=2, avg_gf=1.9, avg_ga=1.0,  injury_pen=0.08, continent="CONMEBOL"),
    "Colombia":     dict(elo=1800, fifa_rank=12, attack=7.7, defense=7.5, form=0.81, wc_wins=0, avg_gf=1.9, avg_ga=1.2,  injury_pen=0.06, continent="CONMEBOL"),
    "Morocco":      dict(elo=1880, fifa_rank=14, attack=7.8, defense=8.3, form=0.83, wc_wins=0, avg_gf=1.6, avg_ga=0.7,  injury_pen=0.05, continent="CAF"),
    "USA":          dict(elo=1820, fifa_rank=13, attack=7.4, defense=7.5, form=0.79, wc_wins=0, avg_gf=1.7, avg_ga=1.3,  injury_pen=0.06, continent="CONCACAF"),
    "Japan":        dict(elo=1880, fifa_rank=17, attack=7.6, defense=7.8, form=0.82, wc_wins=0, avg_gf=1.8, avg_ga=1.0,  injury_pen=0.04, continent="AFC"),
    "Senegal":      dict(elo=1820, fifa_rank=18, attack=7.5, defense=7.6, form=0.80, wc_wins=0, avg_gf=1.7, avg_ga=1.1,  injury_pen=0.09, continent="CAF"),
    # ── TIER 3 ────────────────────────────────────────────────
    "Mexico":       dict(elo=1800, fifa_rank=15, attack=7.3, defense=7.4, form=0.77, wc_wins=0, avg_gf=1.8, avg_ga=1.4,  injury_pen=0.07, continent="CONCACAF"),
    "Canada":       dict(elo=1760, fifa_rank=16, attack=7.1, defense=7.2, form=0.76, wc_wins=0, avg_gf=1.6, avg_ga=1.3,  injury_pen=0.06, continent="CONCACAF"),
    "Ecuador":      dict(elo=1740, fifa_rank=20, attack=7.2, defense=7.1, form=0.75, wc_wins=0, avg_gf=1.6, avg_ga=1.3,  injury_pen=0.05, continent="CONMEBOL"),
    "Australia":    dict(elo=1740, fifa_rank=22, attack=7.0, defense=7.0, form=0.73, wc_wins=0, avg_gf=1.5, avg_ga=1.3,  injury_pen=0.06, continent="AFC"),
    "South Korea":  dict(elo=1750, fifa_rank=21, attack=7.1, defense=7.1, form=0.74, wc_wins=0, avg_gf=1.6, avg_ga=1.2,  injury_pen=0.05, continent="AFC"),
    "Iran":         dict(elo=1720, fifa_rank=23, attack=6.9, defense=7.0, form=0.72, wc_wins=0, avg_gf=1.4, avg_ga=1.2,  injury_pen=0.05, continent="AFC"),
    "Egypt":        dict(elo=1700, fifa_rank=33, attack=6.8, defense=6.9, form=0.72, wc_wins=0, avg_gf=1.5, avg_ga=1.2,  injury_pen=0.07, continent="CAF"),
    "Algeria":      dict(elo=1700, fifa_rank=30, attack=7.0, defense=7.0, form=0.74, wc_wins=0, avg_gf=1.6, avg_ga=1.2,  injury_pen=0.06, continent="CAF"),
    "Ghana":        dict(elo=1660, fifa_rank=40, attack=6.8, defense=6.7, form=0.70, wc_wins=0, avg_gf=1.5, avg_ga=1.4,  injury_pen=0.07, continent="CAF"),
    "Paraguay":     dict(elo=1660, fifa_rank=42, attack=6.7, defense=6.8, form=0.69, wc_wins=0, avg_gf=1.4, avg_ga=1.3,  injury_pen=0.06, continent="CONMEBOL"),
    "Norway":       dict(elo=1790, fifa_rank=19, attack=7.6, defense=7.3, form=0.80, wc_wins=0, avg_gf=1.9, avg_ga=1.1,  injury_pen=0.05, continent="UEFA"),
    "Austria":      dict(elo=1760, fifa_rank=26, attack=7.4, defense=7.2, form=0.78, wc_wins=0, avg_gf=1.8, avg_ga=1.1,  injury_pen=0.06, continent="UEFA"),
    "Switzerland":  dict(elo=1830, fifa_rank=18, attack=7.5, defense=7.8, form=0.81, wc_wins=0, avg_gf=1.7, avg_ga=0.9,  injury_pen=0.04, continent="UEFA"),
    "Scotland":     dict(elo=1700, fifa_rank=38, attack=6.9, defense=7.0, form=0.72, wc_wins=0, avg_gf=1.5, avg_ga=1.2,  injury_pen=0.07, continent="UEFA"),
    "Tunisia":      dict(elo=1660, fifa_rank=35, attack=6.7, defense=6.9, form=0.70, wc_wins=0, avg_gf=1.3, avg_ga=1.1,  injury_pen=0.05, continent="CAF"),
    "Saudi Arabia": dict(elo=1640, fifa_rank=56, attack=6.5, defense=6.6, form=0.68, wc_wins=0, avg_gf=1.3, avg_ga=1.5,  injury_pen=0.06, continent="AFC"),
    "Qatar":        dict(elo=1620, fifa_rank=60, attack=6.3, defense=6.5, form=0.66, wc_wins=0, avg_gf=1.2, avg_ga=1.6,  injury_pen=0.05, continent="AFC"),
    # ── TIER 4 / UNDERDOGS ────────────────────────────────────
    "Ivory Coast":  dict(elo=1700, fifa_rank=28, attack=7.1, defense=6.9, form=0.73, wc_wins=0, avg_gf=1.6, avg_ga=1.3,  injury_pen=0.08, continent="CAF"),
    "New Zealand":  dict(elo=1560, fifa_rank=88, attack=5.9, defense=6.0, form=0.60, wc_wins=0, avg_gf=1.1, avg_ga=1.7,  injury_pen=0.05, continent="OFC"),
    "Jordan":       dict(elo=1540, fifa_rank=95, attack=5.7, defense=5.9, form=0.58, wc_wins=0, avg_gf=1.0, avg_ga=1.6,  injury_pen=0.05, continent="AFC"),
    "Uzbekistan":   dict(elo=1600, fifa_rank=70, attack=6.2, defense=6.3, form=0.63, wc_wins=0, avg_gf=1.3, avg_ga=1.4,  injury_pen=0.04, continent="AFC"),
    "Cape Verde":   dict(elo=1620, fifa_rank=62, attack=6.3, defense=6.4, form=0.65, wc_wins=0, avg_gf=1.3, avg_ga=1.3,  injury_pen=0.05, continent="CAF"),
    "Curacao":      dict(elo=1540, fifa_rank=92, attack=5.8, defense=5.7, form=0.58, wc_wins=0, avg_gf=1.1, avg_ga=1.7,  injury_pen=0.05, continent="CONCACAF"),
    "Haiti":        dict(elo=1500, fifa_rank=102,attack=5.5, defense=5.4, form=0.54, wc_wins=0, avg_gf=0.9, avg_ga=1.8,  injury_pen=0.06, continent="CONCACAF"),
    "South Africa": dict(elo=1580, fifa_rank=78, attack=6.0, defense=6.1, form=0.62, wc_wins=0, avg_gf=1.2, avg_ga=1.5,  injury_pen=0.06, continent="CAF"),
    "Panama":       dict(elo=1560, fifa_rank=85, attack=5.8, defense=6.0, form=0.60, wc_wins=0, avg_gf=1.0, avg_ga=1.5,  injury_pen=0.05, continent="CONCACAF"),
    # ── PLAYOFF PLACEHOLDERS ──────────────────────────────────
    "UEFA Playoff A": dict(elo=1760, fifa_rank=30, attack=7.2, defense=7.2, form=0.74, wc_wins=0, avg_gf=1.6, avg_ga=1.2, injury_pen=0.07, continent="UEFA"),
    "UEFA Playoff B": dict(elo=1750, fifa_rank=32, attack=7.1, defense=7.1, form=0.73, wc_wins=0, avg_gf=1.5, avg_ga=1.2, injury_pen=0.07, continent="UEFA"),
    "UEFA Playoff C": dict(elo=1740, fifa_rank=34, attack=7.0, defense=7.0, form=0.72, wc_wins=0, avg_gf=1.5, avg_ga=1.3, injury_pen=0.07, continent="UEFA"),
    "UEFA Playoff D": dict(elo=1730, fifa_rank=36, attack=6.9, defense=6.9, form=0.71, wc_wins=0, avg_gf=1.4, avg_ga=1.3, injury_pen=0.07, continent="UEFA"),
    "FIFA Playoff 1": dict(elo=1620, fifa_rank=65, attack=6.3, defense=6.3, form=0.63, wc_wins=0, avg_gf=1.3, avg_ga=1.4, injury_pen=0.06, continent="OTHER"),
    "FIFA Playoff 2": dict(elo=1600, fifa_rank=70, attack=6.1, defense=6.1, form=0.61, wc_wins=0, avg_gf=1.2, avg_ga=1.5, injury_pen=0.06, continent="OTHER"),
}

# ─────────────────────────────────────────────
#  WORLD CUP 2026 GROUPS
# ─────────────────────────────────────────────
GROUPS = {
    "A": ["Mexico",     "South Africa", "South Korea",    "UEFA Playoff D"],
    "B": ["Canada",     "UEFA Playoff A","Qatar",          "Switzerland"],
    "C": ["Brazil",     "Morocco",      "Haiti",           "Scotland"],
    "D": ["USA",        "Paraguay",     "Australia",       "UEFA Playoff C"],
    "E": ["Germany",    "Curacao",      "Ivory Coast",     "Ecuador"],
    "F": ["Netherlands","Japan",        "UEFA Playoff B",  "Tunisia"],
    "G": ["Belgium",    "Egypt",        "Iran",            "New Zealand"],
    "H": ["Spain",      "Cape Verde",   "Saudi Arabia",    "Uruguay"],
    "I": ["France",     "Senegal",      "FIFA Playoff 2",  "Norway"],
    "J": ["Argentina",  "Algeria",      "Austria",         "Jordan"],
    "K": ["Portugal",   "FIFA Playoff 1","Uzbekistan",     "Colombia"],
    "L": ["England",    "Croatia",      "Ghana",           "Panama"],
}

ALL_TEAMS = list(TEAM_STATS.keys())

# ─────────────────────────────────────────────
#  PREDICTION ENGINE
# ─────────────────────────────────────────────
class PredictionEngine:
    """Core match prediction using Elo + micro-stats."""

    def _get_stat(self, team):
        if team in TEAM_STATS:
            return TEAM_STATS[team]
        # Unknown team – give weak defaults
        return dict(elo=1500, fifa_rank=150, attack=5.5, defense=5.5,
                    form=0.55, wc_wins=0, avg_gf=1.0, avg_ga=1.5,
                    injury_pen=0.1, continent="OTHER")

    def _strength_score(self, team):
        s = self._get_stat(team)
        # Composite strength 0-100
        elo_norm   = (s["elo"] - 1400) / 800          # ~0..1
        rank_norm  = 1 - min(s["fifa_rank"], 200) / 200
        atk        = s["attack"] / 10
        def_       = s["defense"] / 10
        form       = s["form"]
        wc_bonus   = min(s["wc_wins"] * 0.03, 0.12)
        injury     = s["injury_pen"]

        score = (elo_norm*0.30 + rank_norm*0.15 + atk*0.20 +
                 def_*0.15 + form*0.15 + wc_bonus) * (1 - injury * 0.5)
        return max(0.01, min(0.99, score))

    def _expected_goals(self, team_a, team_b):
        sa = self._get_stat(team_a)
        sb = self._get_stat(team_b)
        # xG for A = A's avg_gf * modifier vs B's defense
        def_ratio_b = 10 / (sb["defense"] + 1)
        xg_a = sa["avg_gf"] * def_ratio_b * sa["form"] * (1 - sa["injury_pen"] * 0.3)

        def_ratio_a = 10 / (sa["defense"] + 1)
        xg_b = sb["avg_gf"] * def_ratio_a * sb["form"] * (1 - sb["injury_pen"] * 0.3)

        return round(max(0.2, xg_a), 2), round(max(0.2, xg_b), 2)

    def predict_match(self, team_a, team_b):
        """Return dict with full prediction details."""
        str_a = self._strength_score(team_a)
        str_b = self._strength_score(team_b)

        # Win probability via Elo + strength blend
        sa = self._get_stat(team_a)
        sb = self._get_stat(team_b)
        elo_diff = sa["elo"] - sb["elo"]
        elo_prob_a = 1 / (1 + 10 ** (-elo_diff / 400))

        # Blend: 60% Elo, 40% composite strength
        raw_prob_a = 0.60 * elo_prob_a + 0.40 * (str_a / (str_a + str_b))

        # Home/neutral: no home advantage in WC (neutral site)
        prob_a = raw_prob_a
        prob_b = 1 - raw_prob_a

        # Draw probability (reduce both by draw factor)
        draw_factor = 0.22 - abs(prob_a - 0.5) * 0.18
        prob_draw   = max(0.05, draw_factor)
        prob_a      = prob_a * (1 - prob_draw)
        prob_b      = prob_b * (1 - prob_draw)

        xg_a, xg_b = self._expected_goals(team_a, team_b)

        # Predicted score (Poisson-ish rounding)
        score_a = round(xg_a)
        score_b = round(xg_b)

        # Confidence: how decisive the gap is
        gap     = abs(prob_a - prob_b)
        confidence = "Very High" if gap > 0.35 else \
                     "High"      if gap > 0.20 else \
                     "Medium"    if gap > 0.10 else \
                     "Low"

        # Upset check: if lower-ranked wins
        fav_a   = sa["fifa_rank"] < sb["fifa_rank"]
        upset_prob = (prob_b if fav_a else prob_a)

        return {
            "team_a": team_a, "team_b": team_b,
            "prob_a": round(prob_a * 100, 1),
            "prob_b": round(prob_b * 100, 1),
            "prob_draw": round(prob_draw * 100, 1),
            "xg_a": xg_a, "xg_b": xg_b,
            "score_a": score_a, "score_b": score_b,
            "confidence": confidence,
            "upset_prob": round(upset_prob * 100, 1),
            "favourite": team_a if prob_a > prob_b else team_b,
        }

    def simulate_match(self, team_a, team_b):
        """Simulate a single match result (returns winner or DRAW)."""
        pred = self.predict_match(team_a, team_b)
        roll = random.random() * 100
        if roll < pred["prob_a"]:
            return team_a, pred["score_a"], pred["score_b"]
        elif roll < pred["prob_a"] + pred["prob_draw"]:
            return "DRAW", pred["score_a"], pred["score_b"]
        else:
            return team_b, pred["score_b"], pred["score_a"]

    def simulate_ko_match(self, team_a, team_b):
        """KO match: no draws – extra time/pens decides it."""
        winner, ga, gb = self.simulate_match(team_a, team_b)
        if winner == "DRAW":
            # Coin-flip weighted by strength in pens
            str_a = self._strength_score(team_a)
            str_b = self._strength_score(team_b)
            winner = team_a if random.random() < str_a / (str_a + str_b) else team_b
        return winner


engine = PredictionEngine()


# ─────────────────────────────────────────────
#  TOURNAMENT SIMULATOR
# ─────────────────────────────────────────────
class TournamentSimulator:

    def __init__(self, log_fn=None):
        self.log = log_fn or print
        self.goal_tally   = {t: 0 for t in TEAM_STATS}
        self.upset_log    = []
        self.win_counts   = {t: 0 for t in TEAM_STATS}

    def run_group_stage(self):
        """Returns dict group -> top-2 qualifiers."""
        self.log("\n" + "═"*60)
        self.log("         🌍  GROUP STAGE  🌍")
        self.log("═"*60)

        qualifiers = {}  # group -> [1st, 2nd]
        third_place = []  # (pts, gd, team) for best-thirds rule

        for grp, teams in GROUPS.items():
            self.log(f"\n  ── Group {grp} ──")
            standings = {t: {"pts": 0, "gf": 0, "ga": 0} for t in teams}

            for t1, t2 in itertools.combinations(teams, 2):
                winner, g1, g2 = engine.simulate_match(t1, t2)

                # Upset detection
                r1 = TEAM_STATS[t1]["fifa_rank"] if t1 in TEAM_STATS else 150
                r2 = TEAM_STATS[t2]["fifa_rank"] if t2 in TEAM_STATS else 150
                if winner == t2 and r2 > r1 + 20:
                    self.upset_log.append(f"{t2} beat {t1} (upset!)")
                elif winner == t1 and r1 > r2 + 20:
                    self.upset_log.append(f"{t1} beat {t2} (upset!)")

                if winner == "DRAW":
                    standings[t1]["pts"] += 1; standings[t2]["pts"] += 1
                    standings[t1]["gf"] += g1; standings[t1]["ga"] += g2
                    standings[t2]["gf"] += g2; standings[t2]["ga"] += g1
                    self.log(f"    {t1} {g1} - {g2} {t2}  (Draw)")
                elif winner == t1:
                    standings[t1]["pts"] += 3
                    standings[t1]["gf"] += g1; standings[t1]["ga"] += g2
                    standings[t2]["gf"] += g2; standings[t2]["ga"] += g1
                    self.log(f"    {t1} {g1} - {g2} {t2}  ✓ {t1} wins")
                else:
                    standings[t2]["pts"] += 3
                    standings[t1]["gf"] += g1; standings[t1]["ga"] += g2
                    standings[t2]["gf"] += g2; standings[t2]["ga"] += g1
                    self.log(f"    {t1} {g1} - {g2} {t2}  ✓ {t2} wins")

                # Tally goals
                self.goal_tally[t1] = self.goal_tally.get(t1, 0) + g1
                self.goal_tally[t2] = self.goal_tally.get(t2, 0) + g2

            # Sort: pts > gd > gf
            sorted_t = sorted(
                teams,
                key=lambda t: (standings[t]["pts"],
                               standings[t]["gf"] - standings[t]["ga"],
                               standings[t]["gf"]),
                reverse=True
            )
            self.log(f"\n  Final Group {grp} Standings:")
            for rank, t in enumerate(sorted_t, 1):
                gd = standings[t]["gf"] - standings[t]["ga"]
                self.log(f"    {rank}. {t:<25} Pts:{standings[t]['pts']}  GD:{gd:+}  GF:{standings[t]['gf']}")

            qualifiers[grp] = sorted_t[:2]
            if len(sorted_t) > 2:
                third = sorted_t[2]
                gd = standings[third]["gf"] - standings[third]["ga"]
                third_place.append((standings[third]["pts"], gd,
                                    standings[third]["gf"], third))

        # Best 4 thirds qualify (48-team WC: 12 groups, 8 thirds qualify)
        third_place.sort(reverse=True)
        best_thirds = [t for *_, t in third_place[:8]]
        return qualifiers, best_thirds

    def build_r32_bracket(self, qualifiers, best_thirds):
        """32 teams: 24 group winners/runners-up + 8 best thirds."""
        self.log("\n" + "═"*60)
        self.log("  Building Round of 32 Bracket…")
        bracket = []
        groups_list = list(GROUPS.keys())

        # Pair: 1st of A vs 2nd of B pattern (simplified sequential pairing)
        winners  = [qualifiers[g][0] for g in groups_list]
        runners  = [qualifiers[g][1] for g in groups_list]
        all32    = winners + runners + best_thirds

        # Pair them sequentially into 16 KO matches
        random.shuffle(all32)  # slight randomness in seeding draw
        pairs = [(all32[i], all32[i+1]) for i in range(0, 32, 2)]
        return pairs

    def run_knockout_round(self, pairs, round_name):
        self.log("\n" + "═"*60)
        self.log(f"         ⚡  {round_name}  ⚡")
        self.log("═"*60)
        winners = []
        for t1, t2 in pairs:
            winner = engine.simulate_ko_match(t1, t2)
            pred   = engine.predict_match(t1, t2)
            self.log(f"  {t1:<25} vs {t2:<25} → 🏆 {winner}")

            # Upset check in KO
            r1 = TEAM_STATS.get(t1, {}).get("fifa_rank", 150)
            r2 = TEAM_STATS.get(t2, {}).get("fifa_rank", 150)
            if winner == t2 and r2 > r1 + 25:
                self.upset_log.append(f"KO UPSET: {t2} eliminated {t1}!")
            elif winner == t1 and r1 > r2 + 25:
                self.upset_log.append(f"KO UPSET: {t1} eliminated {t2}!")

            winners.append(winner)
        return winners

    def run_full_tournament(self):
        self.log("🏆  FIFA WORLD CUP 2026 — FULL SIMULATION  🏆")
        self.log("=" * 60)

        qualifiers, best_thirds = self.run_group_stage()
        pairs_r32 = self.build_r32_bracket(qualifiers, best_thirds)

        r16_teams   = self.run_knockout_round(pairs_r32, "ROUND OF 32")
        pairs_r16   = list(zip(r16_teams[::2], r16_teams[1::2]))
        qf_teams    = self.run_knockout_round(pairs_r16, "ROUND OF 16")
        pairs_qf    = list(zip(qf_teams[::2], qf_teams[1::2]))
        sf_teams    = self.run_knockout_round(pairs_qf, "QUARTER-FINALS")
        pairs_sf    = list(zip(sf_teams[::2], sf_teams[1::2]))
        f_teams     = self.run_knockout_round(pairs_sf, "SEMI-FINALS")
        finalist_1, finalist_2 = f_teams[0], f_teams[1]

        self.log("\n" + "★"*60)
        self.log(f"  🏆  WORLD CUP FINAL  🏆")
        self.log(f"  {finalist_1}  vs  {finalist_2}")
        self.log("★"*60)
        champion = engine.simulate_ko_match(finalist_1, finalist_2)
        self.log(f"\n  🥇  WORLD CUP 2026 CHAMPION: {champion}  🥇\n")

        # Runner up
        runner_up = finalist_2 if champion == finalist_1 else finalist_1

        # Top scorers
        top_scorers = sorted(
            [(g, t) for t, g in self.goal_tally.items() if g > 0],
            reverse=True
        )[:10]

        self.log("\n📊 TOP SCORING TEAMS:")
        for i, (g, t) in enumerate(top_scorers, 1):
            self.log(f"  {i:>2}. {t:<25} {g} goals")

        if self.upset_log:
            self.log("\n😱 UPSETS:")
            for u in self.upset_log:
                self.log(f"  ⚠️  {u}")

        self.log("\n" + "═"*60)
        self.log(f"  🥇 Champion : {champion}")
        self.log(f"  🥈 Runner-up: {runner_up}")
        self.log(f"  3rd/4th    : {sf_teams[0] if sf_teams[0] not in [finalist_1, finalist_2] else sf_teams[1]} / ?")
        self.log("═"*60)
        return champion, runner_up, top_scorers


# ─────────────────────────────────────────────────────────────────
#  TKINTER GUI
# ─────────────────────────────────────────────────────────────────
COLORS = {
    "bg":       "#0a0a1a",
    "panel":    "#111128",
    "accent":   "#00d4ff",
    "gold":     "#ffd700",
    "green":    "#00ff88",
    "red":      "#ff4444",
    "text":     "#e8e8f0",
    "muted":    "#7777aa",
    "border":   "#223355",
    "btn_bg":   "#1a1a3e",
    "btn_hover":"#00d4ff",
}

FONT_TITLE  = ("Courier New", 20, "bold")
FONT_HEAD   = ("Courier New", 13, "bold")
FONT_BODY   = ("Courier New", 10)
FONT_SMALL  = ("Courier New", 9)
FONT_RESULT = ("Courier New", 11, "bold")


class WC2026App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("⚽ FIFA WORLD CUP 2026 PREDICTOR")
        self.configure(bg=COLORS["bg"])
        self.geometry("1100x780")
        self.resizable(True, True)
        self._build_ui()

    # ── TOP HEADER ────────────────────────────────────────────
    def _build_ui(self):
        # Header
        hdr = tk.Frame(self, bg=COLORS["bg"], pady=10)
        hdr.pack(fill=tk.X)

        tk.Label(hdr, text="⚽  FIFA WORLD CUP 2026 PREDICTOR  ⚽",
                 font=FONT_TITLE, bg=COLORS["bg"], fg=COLORS["gold"]).pack()
        tk.Label(hdr, text="Powered by Elo · FIFA Rankings · Micro-Stats · Injury Data",
                 font=FONT_SMALL, bg=COLORS["bg"], fg=COLORS["muted"]).pack()

        # Separator
        tk.Frame(self, bg=COLORS["accent"], height=2).pack(fill=tk.X, padx=20)

        # Tab bar
        tab_frame = tk.Frame(self, bg=COLORS["bg"], pady=8)
        tab_frame.pack(fill=tk.X, padx=20)

        self.mode = tk.IntVar(value=1)
        for val, label in [(1, "🏆  MODE 1 — FULL TOURNAMENT SIMULATION"),
                           (2, "⚽  MODE 2 — CUSTOM MATCH PREDICTOR")]:
            rb = tk.Radiobutton(
                tab_frame, text=label, variable=self.mode, value=val,
                command=self._switch_mode,
                font=FONT_HEAD, bg=COLORS["btn_bg"], fg=COLORS["accent"],
                selectcolor=COLORS["panel"],
                activebackground=COLORS["btn_bg"],
                activeforeground=COLORS["gold"],
                indicatoron=False, bd=0, padx=20, pady=8,
                relief=tk.FLAT, cursor="hand2"
            )
            rb.pack(side=tk.LEFT, padx=6)

        # Content container
        self.content = tk.Frame(self, bg=COLORS["bg"])
        self.content.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))

        self._build_mode1()
        self._build_mode2()
        self._switch_mode()

    # ── MODE 1 ────────────────────────────────────────────────
    def _build_mode1(self):
        self.frame1 = tk.Frame(self.content, bg=COLORS["bg"])

        # Left: groups overview
        left = tk.Frame(self.frame1, bg=COLORS["panel"], bd=1,
                        relief=tk.FLAT, width=320)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), pady=4)
        left.pack_propagate(False)

        tk.Label(left, text="📋 GROUP DRAW", font=FONT_HEAD,
                 bg=COLORS["panel"], fg=COLORS["gold"], pady=8).pack()

        grp_scroll = tk.Frame(left, bg=COLORS["panel"])
        grp_scroll.pack(fill=tk.BOTH, expand=True, padx=6)

        for grp, teams in GROUPS.items():
            row = tk.Frame(grp_scroll, bg=COLORS["bg"], padx=4, pady=3)
            row.pack(fill=tk.X, pady=2)
            tk.Label(row, text=f"Group {grp}", font=("Courier New", 9, "bold"),
                     bg=COLORS["bg"], fg=COLORS["accent"], width=9, anchor="w").pack(side=tk.LEFT)
            tk.Label(row, text="  ".join(teams), font=FONT_SMALL,
                     bg=COLORS["bg"], fg=COLORS["text"], anchor="w", wraplength=185, justify=tk.LEFT).pack(side=tk.LEFT)

        # Right: simulate panel
        right = tk.Frame(self.frame1, bg=COLORS["bg"])
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=4)

        ctrl = tk.Frame(right, bg=COLORS["bg"])
        ctrl.pack(fill=tk.X, pady=(0, 6))

        self.sim_btn = tk.Button(
            ctrl, text="▶  SIMULATE FULL WORLD CUP",
            command=self._run_simulation,
            font=FONT_HEAD, bg=COLORS["accent"], fg=COLORS["bg"],
            activebackground=COLORS["gold"], activeforeground=COLORS["bg"],
            relief=tk.FLAT, padx=24, pady=8, cursor="hand2"
        )
        self.sim_btn.pack(side=tk.LEFT, padx=(0, 10))

        self.clear_btn1 = tk.Button(
            ctrl, text="🗑  Clear",
            command=lambda: self.sim_log.delete("1.0", tk.END),
            font=FONT_BODY, bg=COLORS["btn_bg"], fg=COLORS["muted"],
            activebackground=COLORS["panel"], relief=tk.FLAT, padx=12, pady=8,
            cursor="hand2"
        )
        self.clear_btn1.pack(side=tk.LEFT)

        # Progress label
        self.progress_var = tk.StringVar(value="")
        tk.Label(ctrl, textvariable=self.progress_var,
                 font=FONT_SMALL, bg=COLORS["bg"], fg=COLORS["green"]).pack(side=tk.RIGHT)

        # Log area
        self.sim_log = scrolledtext.ScrolledText(
            right, font=FONT_BODY, bg=COLORS["panel"], fg=COLORS["text"],
            insertbackground=COLORS["accent"], relief=tk.FLAT,
            selectbackground=COLORS["border"], padx=10, pady=10,
            wrap=tk.WORD
        )
        self.sim_log.pack(fill=tk.BOTH, expand=True)
        self.sim_log.configure(state=tk.DISABLED)

        # Tag colours for log
        self.sim_log.tag_configure("gold",   foreground=COLORS["gold"])
        self.sim_log.tag_configure("accent", foreground=COLORS["accent"])
        self.sim_log.tag_configure("green",  foreground=COLORS["green"])
        self.sim_log.tag_configure("red",    foreground=COLORS["red"])
        self.sim_log.tag_configure("muted",  foreground=COLORS["muted"])

    def _run_simulation(self):
        self.sim_btn.configure(state=tk.DISABLED, text="⏳ Simulating…")
        self.progress_var.set("Running…")
        self.sim_log.configure(state=tk.NORMAL)
        self.sim_log.delete("1.0", tk.END)
        self.update()

        lines = []
        def log(msg=""):
            lines.append(msg)
            self.sim_log.insert(tk.END, msg + "\n")
            self.sim_log.see(tk.END)
            self.update_idletasks()

        sim = TournamentSimulator(log_fn=log)
        champion, runner_up, top_scorers = sim.run_full_tournament()

        # Highlight champion line
        content = self.sim_log.get("1.0", tk.END)
        for tag, pattern in [
            ("gold",   "CHAMPION"),
            ("gold",   "🥇"),
            ("accent", "GROUP"),
            ("green",  "wins"),
            ("red",    "UPSET"),
            ("muted",  "Draw"),
        ]:
            start = "1.0"
            while True:
                pos = self.sim_log.search(pattern, start, tk.END)
                if not pos: break
                end = f"{pos}+{len(pattern)}c"
                self.sim_log.tag_add(tag, pos, end)
                start = end

        self.sim_log.configure(state=tk.DISABLED)
        self.sim_btn.configure(state=tk.NORMAL, text="▶  SIMULATE FULL WORLD CUP")
        self.progress_var.set(f"✓ Done! Champion: {champion}")

    # ── MODE 2 ────────────────────────────────────────────────
    def _build_mode2(self):
        self.frame2 = tk.Frame(self.content, bg=COLORS["bg"])

        # ── Selector row ──
        sel_row = tk.Frame(self.frame2, bg=COLORS["bg"])
        sel_row.pack(fill=tk.X, pady=10)

        # Team A
        fa = tk.Frame(sel_row, bg=COLORS["panel"], padx=14, pady=10)
        fa.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 6))
        tk.Label(fa, text="TEAM A", font=FONT_HEAD,
                 bg=COLORS["panel"], fg=COLORS["accent"]).pack(anchor="w")
        self.team_a_var = tk.StringVar(value="Brazil")
        self.combo_a = ttk.Combobox(fa, textvariable=self.team_a_var,
                                    values=sorted(ALL_TEAMS), state="readonly",
                                    font=FONT_BODY, width=26)
        self.combo_a.pack(pady=4)
        self._mini_stat_frame_a = tk.Frame(fa, bg=COLORS["panel"])
        self._mini_stat_frame_a.pack()
        self.team_a_var.trace_add("write", lambda *a: self._update_mini(self.team_a_var, self._mini_stat_frame_a, COLORS["accent"]))

        # VS label
        tk.Label(sel_row, text="VS", font=("Courier New", 24, "bold"),
                 bg=COLORS["bg"], fg=COLORS["gold"], padx=16).pack(side=tk.LEFT, anchor="center")

        # Team B
        fb = tk.Frame(sel_row, bg=COLORS["panel"], padx=14, pady=10)
        fb.pack(side=tk.LEFT, fill=tk.Y, padx=6)
        tk.Label(fb, text="TEAM B", font=FONT_HEAD,
                 bg=COLORS["panel"], fg=COLORS["red"]).pack(anchor="w")
        self.team_b_var = tk.StringVar(value="France")
        self.combo_b = ttk.Combobox(fb, textvariable=self.team_b_var,
                                    values=sorted(ALL_TEAMS), state="readonly",
                                    font=FONT_BODY, width=26)
        self.combo_b.pack(pady=4)
        self._mini_stat_frame_b = tk.Frame(fb, bg=COLORS["panel"])
        self._mini_stat_frame_b.pack()
        self.team_b_var.trace_add("write", lambda *a: self._update_mini(self.team_b_var, self._mini_stat_frame_b, COLORS["red"]))

        # Predict button
        btn_col = tk.Frame(sel_row, bg=COLORS["bg"])
        btn_col.pack(side=tk.LEFT, padx=16)
        tk.Button(
            btn_col, text="⚡ PREDICT\nMATCH",
            command=self._predict_custom,
            font=FONT_HEAD, bg=COLORS["gold"], fg=COLORS["bg"],
            activebackground=COLORS["accent"], activeforeground=COLORS["bg"],
            relief=tk.FLAT, padx=18, pady=12, cursor="hand2"
        ).pack()

        # ── Result panel ──
        self.result_frame = tk.Frame(self.frame2, bg=COLORS["panel"], padx=20, pady=16)
        self.result_frame.pack(fill=tk.BOTH, expand=True, pady=(4, 0))

        self._result_placeholder()
        self._update_mini(self.team_a_var, self._mini_stat_frame_a, COLORS["accent"])
        self._update_mini(self.team_b_var, self._mini_stat_frame_b, COLORS["red"])

    def _update_mini(self, var, frame, color):
        """Show mini stat card for selected team."""
        for w in frame.winfo_children():
            w.destroy()
        t = var.get()
        s = TEAM_STATS.get(t)
        if not s:
            return
        items = [
            ("FIFA Rank",   f"#{s['fifa_rank']}"),
            ("Elo Rating",  f"{s['elo']}"),
            ("Attack",      f"{s['attack']}/10"),
            ("Defense",     f"{s['defense']}/10"),
            ("Form",        f"{int(s['form']*100)}%"),
            ("WC Titles",   f"{s['wc_wins']}"),
            ("Avg Goals",   f"{s['avg_gf']}"),
            ("Injury Pen",  f"{int(s['injury_pen']*100)}%"),
        ]
        for label, val in items:
            r = tk.Frame(frame, bg=COLORS["panel"])
            r.pack(fill=tk.X)
            tk.Label(r, text=f"{label}:", font=FONT_SMALL,
                     bg=COLORS["panel"], fg=COLORS["muted"], anchor="w", width=12).pack(side=tk.LEFT)
            tk.Label(r, text=val, font=("Courier New", 9, "bold"),
                     bg=COLORS["panel"], fg=color, anchor="w").pack(side=tk.LEFT)

    def _result_placeholder(self):
        for w in self.result_frame.winfo_children():
            w.destroy()
        tk.Label(self.result_frame,
                 text="Select two teams and click ⚡ PREDICT MATCH",
                 font=FONT_HEAD, bg=COLORS["panel"], fg=COLORS["muted"]).pack(expand=True)

    def _predict_custom(self):
        ta = self.team_a_var.get()
        tb = self.team_b_var.get()
        if ta == tb:
            messagebox.showwarning("Invalid", "Please select two different teams!")
            return

        pred = engine.predict_match(ta, tb)

        for w in self.result_frame.winfo_children():
            w.destroy()

        # Title row
        tk.Label(self.result_frame,
                 text=f"⚽  {ta}  vs  {tb}",
                 font=("Courier New", 16, "bold"),
                 bg=COLORS["panel"], fg=COLORS["gold"]).pack(pady=(0, 10))

        # Main metrics row
        metrics_row = tk.Frame(self.result_frame, bg=COLORS["panel"])
        metrics_row.pack(fill=tk.X, pady=4)

        cards = [
            ("🏅 WIN PROBABILITY", f"{ta}\n{pred['prob_a']}%", f"Draw\n{pred['prob_draw']}%", f"{tb}\n{pred['prob_b']}%"),
        ]

        prob_frame = tk.Frame(metrics_row, bg=COLORS["panel"])
        prob_frame.pack(fill=tk.X)

        for label, val_a, val_d, val_b in cards:
            tk.Label(prob_frame, text=label, font=FONT_HEAD,
                     bg=COLORS["panel"], fg=COLORS["muted"]).pack(pady=(0, 4))

            bar_row = tk.Frame(prob_frame, bg=COLORS["panel"])
            bar_row.pack(fill=tk.X, padx=20)

            # Team A box
            box_a = tk.Frame(bar_row, bg=COLORS["accent"], padx=16, pady=10)
            box_a.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=2)
            tk.Label(box_a, text=ta, font=FONT_SMALL, bg=COLORS["accent"], fg=COLORS["bg"]).pack()
            tk.Label(box_a, text=f"{pred['prob_a']}%", font=("Courier New", 20, "bold"),
                     bg=COLORS["accent"], fg=COLORS["bg"]).pack()

            # Draw box
            box_d = tk.Frame(bar_row, bg=COLORS["muted"], padx=16, pady=10)
            box_d.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=2)
            tk.Label(box_d, text="DRAW", font=FONT_SMALL, bg=COLORS["muted"], fg=COLORS["bg"]).pack()
            tk.Label(box_d, text=f"{pred['prob_draw']}%", font=("Courier New", 20, "bold"),
                     bg=COLORS["muted"], fg=COLORS["bg"]).pack()

            # Team B box
            box_b = tk.Frame(bar_row, bg=COLORS["red"], padx=16, pady=10)
            box_b.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=2)
            tk.Label(box_b, text=tb, font=FONT_SMALL, bg=COLORS["red"], fg=COLORS["bg"]).pack()
            tk.Label(box_b, text=f"{pred['prob_b']}%", font=("Courier New", 20, "bold"),
                     bg=COLORS["red"], fg=COLORS["bg"]).pack()

        # Separator
        tk.Frame(self.result_frame, bg=COLORS["border"], height=1).pack(fill=tk.X, pady=10)

        # Stats row 2
        stats2 = tk.Frame(self.result_frame, bg=COLORS["panel"])
        stats2.pack(fill=tk.X)

        details = [
            ("⚽ PREDICTED SCORE", f"{ta} {pred['score_a']} — {pred['score_b']} {tb}"),
            ("📈 EXPECTED GOALS",  f"xG {ta}: {pred['xg_a']}   |   xG {tb}: {pred['xg_b']}"),
            ("🏆 FAVOURITE",       pred["favourite"]),
            ("😱 UPSET PROB",      f"{pred['upset_prob']}%  chance for underdog"),
            ("🎯 CONFIDENCE",      pred["confidence"]),
        ]

        for lbl, val in details:
            row = tk.Frame(stats2, bg=COLORS["bg"], padx=10, pady=5)
            row.pack(fill=tk.X, pady=2)
            tk.Label(row, text=lbl, font=("Courier New", 10, "bold"),
                     bg=COLORS["bg"], fg=COLORS["muted"], width=22, anchor="w").pack(side=tk.LEFT)
            fg = COLORS["gold"] if "FAVOUR" in lbl else \
                 COLORS["red"]   if "UPSET"  in lbl else \
                 COLORS["green"] if "CONF"   in lbl else COLORS["text"]
            tk.Label(row, text=val, font=FONT_RESULT,
                     bg=COLORS["bg"], fg=fg, anchor="w").pack(side=tk.LEFT, padx=10)

        # Injury note
        sa = TEAM_STATS.get(ta, {})
        sb = TEAM_STATS.get(tb, {})
        inj_note = []
        if sa.get("injury_pen", 0) > 0.08:
            inj_note.append(f"⚠️ {ta} has notable injuries ({int(sa['injury_pen']*100)}% penalty)")
        if sb.get("injury_pen", 0) > 0.08:
            inj_note.append(f"⚠️ {tb} has notable injuries ({int(sb['injury_pen']*100)}% penalty)")
        if inj_note:
            tk.Frame(self.result_frame, bg=COLORS["border"], height=1).pack(fill=tk.X, pady=6)
            for n in inj_note:
                tk.Label(self.result_frame, text=n, font=FONT_SMALL,
                         bg=COLORS["panel"], fg=COLORS["gold"]).pack()

    # ── MODE SWITCH ───────────────────────────────────────────
    def _switch_mode(self):
        m = self.mode.get()
        self.frame1.pack_forget()
        self.frame2.pack_forget()
        if m == 1:
            self.frame1.pack(fill=tk.BOTH, expand=True)
        else:
            self.frame2.pack(fill=tk.BOTH, expand=True)


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app = WC2026App()
    app.mainloop()