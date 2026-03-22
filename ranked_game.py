from player import Player

class RankedMatch:
    def __init__(self, players):
        self.players = players

    def simulate_lane_phase(self, target_champion, success=True):
        for player in self.players:
            if player.champion == target_champion:
                if not player.carry_lane():
                    return

                player.state = "jim carry"
                
                if success:
                    player.win_lane()
                else:
                    player.int_lane()
