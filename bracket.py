import random


class Team:
    def __init__(self, *, ovr: int = 80, _name: str = "undef"):
        self.rating = ovr
        self.name = _name
        self.wins = 0
        self.losses = 0

    def add_win(self):
        self.wins += 1

    def add_loss(self):
        self.losses += 1


class Entry:
    def __init__(self, *, team: Team, seed: int):
        self.team = team
        self.seed = seed


class Matchup:
    def __init__(self, *, team1: Entry, team2: Entry, home: Entry | None):
        self.entryA = team1
        self.entryB = team2
        self.home_team = home
        self.winner = None

    def simulate_game(self):
        t1 = self.entryA
        t2 = self.entryB
        if self.home_team is not None:
            if self.home_team.team == self.entryA.team:
                t1_rating = self.entryA.team.rating + 2
                t2_rating = self.entryB.team.rating
            elif self.home_team.team == self.entryB.team:
                t1_rating = self.entryA.team.rating
                t2_rating = self.entryB.team.rating + 2
            else:
                print(f"Error: Home Team [{self.home_team.team.name}] is not one of self teams [{self.entryA.team.name}/{self.entryB.team.name}]")
                raise ValueError
        else:
            t1_rating = self.entryA.team.rating
            t2_rating = self.entryB.team.rating
        S = 40
        t1_diff = -(t1_rating - t2_rating)
        scaled_t1 = (t1_diff/S)
        p_entryA = 1/(1 + 10**scaled_t1)
        random_float = random.random()
        if random_float <= p_entryA:
            self.winner = t1
            t1.team.add_win()
            t2.team.add_loss()
            return t1
        else:
            self.winner = t2
            t2.team.add_win()
            t1.team.add_loss()
            return t2


def team_sort(team1: Team, team2: Team):
    if team1.rating >= team2.rating:
        return team1
    return team2


# no tie breakers, just light helper
def get_sorted_team_list(teams: list[Team]):
    func_teams = teams.copy()
    in_pos = False
    first_team = func_teams.pop()
    output = [first_team]
    for team in func_teams:
        in_pos = False
        index = 0
        while not in_pos and index < len(output):
            if output[index].wins < team.wins:
                in_pos = True
            else:

                index += 1
        output.insert(index, team)
    return output


def get_sample_teams():
    names = [
        "Hawks", "Wolves", "Titans", "Rangers", "Cobras",
        "Bears", "Falcons", "Sharks", "Vipers", "Knights"
    ]

    teams = [Team(ovr=random.randint(70, 95), _name=name) for name in names]

    # shuffled/out-of-order win counts, still all different
    win_counts = [7, 2, 10, 4, 0, 9, 3, 6, 1, 7]

    for team, wins in zip(teams, win_counts):
        for _ in range(wins):
            team.add_win()

    return teams


# team1 is the higher indexed team, rightnow default to team1
def tiebreaker(team1: Team, team2: Team):
    return True
    # TODO : implement some tiebreaker for seeding?
    # TRUE if team1 > team2


def generate_seeding(teams: list[Team]):
    sorted_teams = get_sorted_team_list(teams)
    seeding = {}
    re_sort = True
    print(f"Teams: {len(teams)}  Sorted: {len(sorted_teams)}")
    while re_sort:
        re_sort = False
        seed_num = 1
        index1 = 0
        index2 = 1
        while index2 < len(sorted_teams):
            print(f"Index1: {index1} Index2: {index2}")
            if sorted_teams[index1].wins == sorted_teams[index2]:
                if tiebreaker(sorted_teams[index1], sorted_teams[index2]):
                    team1 = sorted_teams[index1]
                    print("TIE")
                else:
                    re_sort = True
                    team1 = sorted_teams[index2]
                    sorted_teams[index2] = sorted_teams[index1]
                    sorted_teams[index1] = team1
                    print("TIE")
            else:
                team1 = sorted_teams[index1]
            index1 += 1
            index2 = index1 + 1
            seeding[seed_num] = Entry(team=team1, seed=seed_num)
            seed_num += 1
    seeding[seed_num] = Entry(team=sorted_teams[index1], seed=seed_num)
    return seeding


def simulate_bracket(seeding: dict[int, Team]):
    num_of_teams = len(seeding)
    return
    # TODO : add.. something to figure out how to handle brackets of all sizes
    # idea: if uneven, 1 seed gets bye round. otherwise, Matchup up highest to
    # lowest, second highest to second lowest..etc..etc..


# standard 7 team seeding each
def simulate_standard_playoff_bracket(afc_seeding: dict[int, Entry], nfc_seeding: dict[int, Entry]):
    if len(afc_seeding) != 7:
        print(f"Error: afc_seeding has {len(afc_seeding)} teams instead of 7")
        raise ValueError
    if len(nfc_seeding) != 7:
        print(f"Error: nfc_seeding has {len(nfc_seeding)} teams instead of 7")
        raise ValueError
    # round 1: wildcard
    afc_matches_wildcard = []
    nfc_matches_wildcard = []
    afc_winners = []
    nfc_winners = []
    afc_matches_wildcard.append(
        Matchup(team1=afc_seeding[2], team2=afc_seeding[7], home=afc_seeding[2]))
    afc_matches_wildcard.append(
        Matchup(team1=afc_seeding[3], team2=afc_seeding[6], home=afc_seeding[3]))
    afc_matches_wildcard.append(
        Matchup(team1=afc_seeding[4], team2=afc_seeding[5], home=afc_seeding[4]))
    nfc_matches_wildcard.append(
        Matchup(team1=nfc_seeding[2], team2=nfc_seeding[7], home=nfc_seeding[2]))
    nfc_matches_wildcard.append(
        Matchup(team1=nfc_seeding[3], team2=nfc_seeding[6], home=nfc_seeding[3]))
    nfc_matches_wildcard.append(
        Matchup(team1=nfc_seeding[4], team2=nfc_seeding[5], home=nfc_seeding[4]))

    for game in afc_matches_wildcard:
        winner = game.simulate_game()
        afc_winners.append(winner)
    for game in nfc_matches_wildcard:
        winner = game.simulate_game()
        nfc_winners.append(winner)
    # round 2: Divisional Round
    lowest_seed_nfc = min(nfc_winners, key=lambda e: e.seed)
    nfc_winners.remove(lowest_seed_nfc)
    lowest_seed_afc = min(afc_winners, key=lambda e: e.seed)
    afc_winners.remove(lowest_seed_afc)
    afc_matches_div = []
    nfc_matches_div = []
    afc_matches_div.append(
        Matchup(team1=afc_seeding[1], team2=lowest_seed_afc, home=afc_seeding[1]))
    afc_matches_div.append(Matchup(team1=afc_winners[0], team2=afc_winners[1], home=max(
        afc_winners, key=lambda e: e.seed)))
    nfc_matches_div.append(
        Matchup(team1=nfc_seeding[1], team2=lowest_seed_nfc, home=nfc_seeding[1]))
    nfc_matches_div.append(Matchup(team1=nfc_winners[0], team2=nfc_winners[1], home=max(
        nfc_winners, key=lambda e: e.seed)))
    afc_winners.clear()
    nfc_winners.clear()
    for game in afc_matches_div:
        winner = game.simulate_game()
        afc_winners.append(winner)
    for game in nfc_matches_div:
        winner = game.simulate_game()
        nfc_winners.append(winner)
    nfc_conf_match = Matchup(team1=nfc_winners[0], team2=nfc_winners[1], home=max(
        nfc_winners, key=lambda e: e.seed))
    afc_conf_match = Matchup(team1=afc_winners[0], team2=afc_winners[1], home=max(
        afc_winners, key=lambda e: e.seed))
    nfc_champ = nfc_conf_match.simulate_game()
    afc_champ = afc_conf_match.simulate_game()
    superbowl_match = Matchup(team1=nfc_champ, team2=afc_champ, home=None)
    superbowl_match.simulate_game()
    return afc_matches_wildcard, nfc_matches_wildcard, afc_matches_div, nfc_matches_div, afc_conf_match, nfc_conf_match, superbowl_match


def get_nfc_teams():
    teams = [
        Team(ovr=91, _name="Eagles"),
        Team(ovr=89, _name="Lions"),
        Team(ovr=90, _name="49ers"),
        Team(ovr=85, _name="Cowboys"),
        Team(ovr=87, _name="Packers"),
        Team(ovr=83, _name="Buccaneers"),
        Team(ovr=86, _name="Rams"),
    ]
    wins = [11, 14, 6, 9, 12, 4, 8]

    for team, w in zip(teams, wins):
        for _ in range(w):
            team.add_win()
        for _ in range(17 - w):
            team.add_loss()

    return teams


def get_afc_teams():
    teams = [
        Team(ovr=92, _name="Chiefs"),
        Team(ovr=90, _name="Bills"),
        Team(ovr=91, _name="Ravens"),
        Team(ovr=86, _name="Bengals"),
        Team(ovr=84, _name="Texans"),
        Team(ovr=85, _name="Dolphins"),
        Team(ovr=83, _name="Steelers"),
    ]
    wins = [13, 10, 15, 3, 7, 5, 9]

    for team, w in zip(teams, wins):
        for _ in range(w):
            team.add_win()
        for _ in range(17 - w):
            team.add_loss()

    return teams


def format_matchup(m: Matchup) -> str:
    def label(e):
        marker = " *" if e is m.winner else ""
        home = " (home)" if e is m.home_team else ""
        return f"[{e.seed}] {e.team.name}{home}{marker}"
    return f"  {label(m.entryA)}  vs  {label(m.entryB)}"


def print_bracket_results(afc_wildcard, nfc_wildcard,
                          afc_div, nfc_div,
                          afc_conf, nfc_conf,
                          superbowl):
    def print_round(title, afc_games, nfc_games):
        print(f"\n=== {title} ===")
        print("AFC:")
        for g in afc_games:
            print(format_matchup(g))
        print("NFC:")
        for g in nfc_games:
            print(format_matchup(g))

    print_round("Wildcard Round", afc_wildcard, nfc_wildcard)
    print_round("Divisional Round", afc_div, nfc_div)
    print("\n=== Conference Championships ===")
    print(f"AFC: {format_matchup(afc_conf)}")
    print(f"NFC: {format_matchup(nfc_conf)}")

    print("\n=== Super Bowl ===")
    print(format_matchup(superbowl))
    print(f"\nChampion: {superbowl.winner.team.name}")


def main():

    nfc_entries = generate_seeding(get_nfc_teams())
    afc_entries = generate_seeding(get_afc_teams())

    print_bracket_results(
        *simulate_standard_playoff_bracket(afc_entries, nfc_entries))


if __name__ == "__main__":
    main()
