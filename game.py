import json
import os
import random
from datetime import date


SAVE_FILE = "casino_save.json"


class DiceGame:

    def play(self, bet):
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)

        total = d1 + d2

        if total >= 8:
            return {
                "result": "win",
                "win": bet,
                "dice1": d1,
                "dice2": d2
            }

        return {
            "result": "loss",
            "win": -bet,
            "dice1": d1,
            "dice2": d2
        }


class RouletteGame:

    def play(self, bet, choice="even"):

        number = random.randint(0, 36)

        if number == 0:

            return {
                "result": "loss",
                "win": -bet,
                "number": 0,
                "color": "green"
            }

        red_numbers = {
            1, 3, 5, 7, 9,
            12, 14, 16, 18,
            19, 21, 23, 25,
            27, 30, 32, 34, 36
        }

        if number in red_numbers:
            color = "red"
        else:
            color = "black"

        if choice == "even":
            won = number % 2 == 0

        elif choice == "odd":
            won = number % 2 == 1

        elif choice == "red":
            won = color == "red"

        elif choice == "black":
            won = color == "black"

        else:

            try:
                won = number == int(choice)
            except:
                won = False

        if won:

            if choice in [
                "even",
                "odd",
                "red",
                "black"
            ]:
                win = bet * 2

            else:
                win = bet * 35

            return {
                "result": "win",
                "win": win,
                "number": number,
                "color": color
            }

        return {
            "result": "loss",
            "win": -bet,
            "number": number,
            "color": color
        }


class CardGame:

    def play(self, bet):

        player = random.randint(
            1,
            13
        )

        dealer = random.randint(
            1,
            13
        )

        if player > dealer:

            return {
                "result": "win",
                "win": bet,
                "player": player,
                "dealer": dealer
            }

        if player == dealer:

            return {
                "result": "draw",
                "win": 0,
                "player": player,
                "dealer": dealer
            }

        return {
            "result": "loss",
            "win": -bet,
            "player": player,
            "dealer": dealer
        }


class SlotsGame:

    def __init__(self):

        self.symbols = [
            "🍒",
            "🍋",
            "🍊",
            "⭐",
            "💎",
            "7️⃣"
        ]

    def spin(self, bet):

        a = random.choice(
            self.symbols
        )

        b = random.choice(
            self.symbols
        )

        c = random.choice(
            self.symbols
        )

        if a == b == c == "7️⃣":

            return {
                "result": "mega",
                "win": bet * 10,
                "symbols": [
                    a,
                    b,
                    c
                ]
            }

        if a == b == c:

            return {
                "result": "jackpot",
                "win": bet * 5,
                "symbols": [
                    a,
                    b,
                    c
                ]
            }

        if a == b or b == c or a == c:

            return {
                "result": "win",
                "win": bet * 2,
                "symbols": [
                    a,
                    b,
                    c
                ]
            }

        return {
            "result": "loss",
            "win": -bet,
            "symbols": [
                a,
                b,
                c
            ]
        }


class CasinoData:

    def __init__(self):

        self.defaults = {
            "balance": 10000,

            "xp": 0,
            "level": 1,

            "coins": 0,

            "wins": 0,
            "losses": 0,
            "draws": 0,

            "games_played": 0,
            "total_bet": 0,
            "total_win": 0,

            "biggest_win": 0,
            "biggest_bet": 0,

            "win_streak": 0,
            "best_streak": 0,

            "jackpot": 10000,

            "daily_last": "",
            "daily_streak": 0,

            "free_bets": 0,
            "free_spins": 0,

            "achievements": [],
            "history": [],

            "shop": {
                "theme_gold": False,
                "theme_red": False,
                "theme_neon": False,
                "theme_purple": False,
                "double_xp": False
            },

            "quest": {
                "games": 0,
                "wins": 0,
                "bet": 0,
                "target_games": 5,
                "target_wins": 3,
                "target_bet": 5000
            },

            "battle_pass": {
                "claimed": []
            }
        }

        self.data = self.load()

    def copy_defaults(self):

        return json.loads(
            json.dumps(
                self.defaults
            )
        )

    def merge_defaults(
        self,
        data,
        defaults
    ):

        for key, value in defaults.items():

            if key not in data:

                data[key] = json.loads(
                    json.dumps(value)
                )

            elif isinstance(
                value,
                dict
            ):

                if not isinstance(
                    data[key],
                    dict
                ):
                    data[key] = {}

                self.merge_defaults(
                    data[key],
                    value
                )

    def load(self):

        if not os.path.exists(
            SAVE_FILE
        ):
            return self.copy_defaults()

        try:

            with open(
                SAVE_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            self.merge_defaults(
                data,
                self.copy_defaults()
            )

            return data

        except:

            return self.copy_defaults()

    def save(self):

        try:

            with open(
                SAVE_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

        except:
            pass

    @property
    def balance(self):

        return int(
            self.data["balance"]
        )

    @balance.setter
    def balance(self, value):

        self.data["balance"] = max(
            0,
            int(value)
        )

    @property
    def level(self):

        return int(
            self.data["level"]
        )

    @property
    def xp(self):

        return int(
            self.data["xp"]
        )

    def xp_needed(self):

        return 100 + (
            self.level - 1
        ) * 50

    def add_xp(self, amount):

        if self.data["shop"].get(
            "double_xp",
            False
        ):
            amount *= 2

        self.data["xp"] += int(
            amount
        )

        level_up = False

        while (
            self.data["xp"]
            >= self.xp_needed()
        ):

            self.data["xp"] -= (
                self.xp_needed()
            )

            self.data["level"] += 1

            self.data["balance"] += (
                self.level * 250
            )

            level_up = True

        return level_up

    # ======================================================
    # BATTLE PASS
    # ======================================================

    def battle_pass_level(self):

        return min(
            self.level,
            20
        )

    def battle_pass_reward(
        self,
        level
    ):

        rewards = {
            1: ("💰 500 $", "money", 500),
            2: ("🪙 50 монет", "coins", 50),
            3: ("💰 1000 $", "money", 1000),
            4: ("🎟 FREE BET", "free_bet", 1),
            5: ("🪙 100 монет", "coins", 100),
            6: ("💰 1500 $", "money", 1500),
            7: ("🎰 FREE SPIN", "free_spin", 1),
            8: ("🪙 150 монет", "coins", 150),
            9: ("💰 2500 $", "money", 2500),
            10: ("🎟 2 FREE BET", "free_bet", 2),
            11: ("🪙 200 монет", "coins", 200),
            12: ("💰 3000 $", "money", 3000),
            13: ("🎰 2 FREE SPIN", "free_spin", 2),
            14: ("🪙 250 монет", "coins", 250),
            15: ("💰 5000 $", "money", 5000),
            16: ("🎟 3 FREE BET", "free_bet", 3),
            17: ("🪙 350 монет", "coins", 350),
            18: ("💰 7500 $", "money", 7500),
            19: ("🎰 3 FREE SPIN", "free_spin", 3),
            20: ("💎 MEGA BONUS 15000 $", "money", 15000)
        }

        return rewards.get(
            level,
            ("-", "none", 0)
        )

    def battle_pass_premium_reward(
        self,
        level
    ):

        rewards = {
            1: ("🪙 100 монет", "coins", 100),
            2: ("💰 1000 $", "money", 1000),
            3: ("🪙 200 монет", "coins", 200),
            4: ("🎟 2 FREE BET", "free_bet", 2),
            5: ("💰 2500 $", "money", 2500),
            6: ("🪙 300 монет", "coins", 300),
            7: ("🎰 2 FREE SPIN", "free_spin", 2),
            8: ("💰 4000 $", "money", 4000),
            9: ("🪙 500 монет", "coins", 500),
            10: ("💎 7500 $", "money", 7500),
            11: ("🎟 3 FREE BET", "free_bet", 3),
            12: ("🪙 700 монет", "coins", 700),
            13: ("🎰 3 FREE SPIN", "free_spin", 3),
            14: ("💰 10000 $", "money", 10000),
            15: ("🪙 1000 монет", "coins", 1000),
            16: ("🎟 5 FREE BET", "free_bet", 5),
            17: ("🪙 1200 монет", "coins", 1200),
            18: ("💰 15000 $", "money", 15000),
            19: ("🎰 5 FREE SPIN", "free_spin", 5),
            20: ("👑 ROYAL BONUS 30000 $", "money", 30000)
        }

        return rewards.get(
            level,
            ("-", "none", 0)
        )

    def battle_pass_claimed(
        self,
        level,
        premium=False
    ):

        prefix = (
            "premium"
            if premium
            else "free"
        )

        key = (
            f"{prefix}_{level}"
        )

        return (
            key
            in self.data[
                "battle_pass"
            ][
                "claimed"
            ]
        )

    def claim_battle_pass(
        self,
        level,
        premium=False
    ):

        if level > self.battle_pass_level():

            return (
                False,
                "Цей рівень ще не відкритий."
            )

        if self.battle_pass_claimed(
            level,
            premium
        ):

            return (
                False,
                "Нагорода вже отримана."
            )

        if premium:

            (
                reward_name,
                reward_type,
                amount
            ) = self.battle_pass_premium_reward(
                level
            )

        else:

            (
                reward_name,
                reward_type,
                amount
            ) = self.battle_pass_reward(
                level
            )

        if reward_type == "money":

            self.balance += amount

        elif reward_type == "coins":

            self.data["coins"] += amount

        elif reward_type == "free_bet":

            self.data["free_bets"] += amount

        elif reward_type == "free_spin":

            self.data["free_spins"] += amount

        prefix = (
            "premium"
            if premium
            else "free"
        )

        key = f"{prefix}_{level}"

        self.data[
            "battle_pass"
        ][
            "claimed"
        ].append(key)

        self.save()

        return (
            True,
            reward_name
        )

    # ======================================================
    # HISTORY
    # ======================================================

    def add_history(
        self,
        game,
        result,
        amount
    ):

        self.data[
            "history"
        ].insert(
            0,
            {
                "game": game,
                "result": result,
                "amount": int(amount)
            }
        )

        self.data[
            "history"
        ] = self.data[
            "history"
        ][:30]

    # ======================================================
    # ACHIEVEMENTS
    # ======================================================

    def achievement_check(self):

        current = self.data[
            "achievements"
        ]

        new = []

        def unlock(name):

            if name not in current:

                current.append(name)
                new.append(name)

        if self.data[
            "games_played"
        ] >= 1:

            unlock(
                "🎮 Перша гра"
            )

        if self.data[
            "wins"
        ] >= 10:

            unlock(
                "🏆 10 перемог"
            )

        if self.data[
            "wins"
        ] >= 50:

            unlock(
                "👑 50 перемог"
            )

        if self.data[
            "games_played"
        ] >= 100:

            unlock(
                "🔥 100 ігор"
            )

        if self.data[
            "biggest_win"
        ] >= 10000:

            unlock(
                "💰 Великий виграш"
            )

        if self.data[
            "best_streak"
        ] >= 5:

            unlock(
                "🔥 Серія 5"
            )

        if self.level >= 5:

            unlock(
                "⭐ Рівень 5"
            )

        if self.data[
            "coins"
        ] >= 1000:

            unlock(
                "🪙 1000 монет"
            )

        return new

    # ======================================================
    # DAILY
    # ======================================================

    def daily_bonus(self):

        today = str(
            date.today()
        )

        if (
            self.data[
                "daily_last"
            ] == today
        ):

            return 0

        self.data[
            "daily_last"
        ] = today

        self.data[
            "daily_streak"
        ] += 1

        reward = min(
            500
            + self.data[
                "daily_streak"
            ] * 250,
            10000
        )

        self.balance += reward

        if (
            self.data[
                "daily_streak"
            ] % 7
            == 0
        ):

            self.data[
                "free_bets"
            ] += 1

        self.save()

        return reward

    # ======================================================
    # QUEST
    # ======================================================

    def quest_complete(self):

        q = self.data[
            "quest"
        ]

        return (
            q["games"]
            >= q["target_games"]
            and
            q["wins"]
            >= q["target_wins"]
            and
            q["bet"]
            >= q["target_bet"]
        )

    def collect_quest_reward(self):

        if not self.quest_complete():

            return 0

        reward = (
            1500
            + self.level * 200
        )

        self.balance += reward

        self.data[
            "coins"
        ] += 100

        self.data[
            "quest"
        ] = {
            "games": 0,
            "wins": 0,
            "bet": 0,
            "target_games": random.randint(
                4,
                7
            ),
            "target_wins": random.randint(
                2,
                4
            ),
            "target_bet": random.choice(
                [
                    3000,
                    5000,
                    7500,
                    10000
                ]
            )
        }

        return reward