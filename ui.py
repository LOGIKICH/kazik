import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import random

from game import (
    DiceGame,
    RouletteGame,
    CardGame,
    SlotsGame,
    CasinoData
)

from sounds import (
    play_sound,
    start_music,
    stop_music,
    sound_manager
)


GAMES = {
    "dice": "🎲 КІСТКИ",
    "roulette": "🎡 РУЛЕТКА",
    "cards": "🃏 КАРТИ",
    "slots": "🎰 СЛОТИ"
}


class Bubble:

    def __init__(self, canvas, width, height):

        self.canvas = canvas
        self.width = width
        self.height = height

        self.size = random.randint(10, 35)
        self.speed = random.uniform(0.4, 1.8)

        self.x = random.randint(0, width)
        self.y = random.randint(0, height)

        self.id = canvas.create_oval(
            self.x,
            self.y,
            self.x + self.size,
            self.y + self.size,
            fill="#18203d",
            outline=""
        )

    def move(self):

        self.y -= self.speed

        if self.y < -50:

            self.y = (
                self.height
                + random.randint(50, 200)
            )

            self.x = random.randint(
                0,
                self.width
            )

            self.canvas.coords(
                self.id,
                self.x,
                self.y,
                self.x + self.size,
                self.y + self.size
            )

        else:

            self.canvas.move(
                self.id,
                0,
                -self.speed
            )


class CasinoUI(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title(
            "🎰 LUCKY SPIN CASINO 🎰"
        )

        self.geometry(
            "1200x800"
        )

        self.minsize(
            950,
            650
        )

        self.is_fullscreen = False
        self.animating = False

        ctk.set_appearance_mode(
            "dark"
        )

        ctk.set_default_color_theme(
            "green"
        )

        self.data = CasinoData()

        self.dice = DiceGame()
        self.roulette = RouletteGame()
        self.cards = CardGame()
        self.slots = SlotsGame()

        self.current_game = "dice"

        self.bubbles = []

        self.create_ui()

        start_music()

        self.show_game(
            "dice"
        )

        self.animate_background()

        self.bind(
            "<Escape>",
            lambda event: self.exit_fullscreen()
        )

        self.protocol(
            "WM_DELETE_WINDOW",
            self.close
        )

    # ======================================================
    # FULLSCREEN
    # ======================================================

    def toggle_fullscreen(self):

        self.is_fullscreen = not self.is_fullscreen

        self.attributes(
            "-fullscreen",
            self.is_fullscreen
        )

        if self.is_fullscreen:

            self.fullscreen_button.configure(
                text="⛶ ВИЙТИ"
            )

        else:

            self.fullscreen_button.configure(
                text="⛶ ПОВНИЙ ЕКРАН"
            )

        play_sound("click")

    def exit_fullscreen(self):

        self.is_fullscreen = False

        self.attributes(
            "-fullscreen",
            False
        )

        if hasattr(
            self,
            "fullscreen_button"
        ):

            self.fullscreen_button.configure(
                text="⛶ ПОВНИЙ ЕКРАН"
            )

    # ======================================================
    # ДОДАТКОВІ ВІКНА
    # ======================================================

    def setup_window(
        self,
        window
    ):

        window.transient(
            self
        )

        window.lift()

        window.focus_force()

        window.after(
            100,
            lambda:
            window.attributes(
                "-topmost",
                True
            )
        )

        window.after(
            300,
            lambda:
            window.attributes(
                "-topmost",
                False
            )
        )

    # ======================================================
    # BACKGROUND
    # ======================================================

    def create_background(self):

        self.canvas = tk.Canvas(
            self,
            highlightthickness=0,
            bg="#050816"
        )

        self.canvas.place(
            relwidth=1,
            relheight=1
        )

        for _ in range(35):

            self.bubbles.append(
                Bubble(
                    self.canvas,
                    1200,
                    800
                )
            )

    def animate_background(self):

        if not self.winfo_exists():
            return

        for bubble in self.bubbles:
            bubble.move()

        self.after(
            30,
            self.animate_background
        )

    # ======================================================
    # UI
    # ======================================================

    def create_ui(self):

        self.create_background()

        self.main_frame = ctk.CTkFrame(
            self,
            corner_radius=30,
            fg_color="#0a0f1f",
            border_width=2,
            border_color="#FFD700"
        )

        self.main_frame.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            relwidth=0.94,
            relheight=0.92
        )

        ctk.CTkLabel(
            self.main_frame,
            text="🎰 LUCKY SPIN CASINO 🎰",
            font=(
                "Segoe UI",
                30,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=(12, 0)
        )

        ctk.CTkLabel(
            self.main_frame,
            text="💎 ВАШЕ КАЗИНО УДАЧІ 💎",
            font=(
                "Segoe UI",
                13,
                "italic"
            ),
            text_color="#FFA500"
        ).pack(
            pady=(0, 8)
        )

        # ==================================================
        # TOP
        # ==================================================

        top = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        top.pack(
            fill="x",
            padx=20,
            pady=3
        )

        ctk.CTkButton(
            top,
            text="⚙️",
            width=45,
            height=35,
            fg_color="#2a2f4a",
            hover_color="#3a3f6a",
            command=self.settings
        ).pack(
            side="left"
        )

        ctk.CTkButton(
            top,
            text="🏆 ДОСЯГНЕННЯ",
            width=130,
            height=35,
            fg_color="#2a2f4a",
            hover_color="#3a3f6a",
            command=self.achievements_window
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            top,
            text="🎟 BATTLE PASS",
            width=125,
            height=35,
            fg_color="#6A1B9A",
            hover_color="#8E24AA",
            command=self.battle_pass_window
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            top,
            text="🛒 МАГАЗИН",
            width=110,
            height=35,
            fg_color="#2a2f4a",
            hover_color="#3a3f6a",
            command=self.shop_window
        ).pack(
            side="left"
        )

        ctk.CTkButton(
            top,
            text="📊 СТАТИСТИКА",
            width=120,
            height=35,
            fg_color="#2a2f4a",
            hover_color="#3a3f6a",
            command=self.stats_window
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            top,
            text="🎁 БОНУС",
            width=95,
            height=35,
            fg_color="#2a2f4a",
            hover_color="#3a3f6a",
            command=self.daily_bonus
        ).pack(
            side="left"
        )

        self.fullscreen_button = ctk.CTkButton(
            top,
            text="⛶ ПОВНИЙ ЕКРАН",
            width=140,
            height=35,
            fg_color="#2a2f4a",
            hover_color="#3a3f6a",
            command=self.toggle_fullscreen
        )

        self.fullscreen_button.pack(
            side="right"
        )

        # ==================================================
        # PLAYER BAR
        # ==================================================

        player_bar = ctk.CTkFrame(
            self.main_frame,
            fg_color="#11172e",
            corner_radius=15
        )

        player_bar.pack(
            fill="x",
            padx=20,
            pady=8
        )

        self.balance_label = ctk.CTkLabel(
            player_bar,
            text="",
            font=(
                "Segoe UI",
                18,
                "bold"
            ),
            text_color="#00FF66"
        )

        self.balance_label.pack(
            side="left",
            padx=15,
            pady=8
        )

        self.level_label = ctk.CTkLabel(
            player_bar,
            text="",
            font=(
                "Segoe UI",
                14,
                "bold"
            ),
            text_color="#FFD700"
        )

        self.level_label.pack(
            side="left"
        )

        self.xp_label = ctk.CTkLabel(
            player_bar,
            text="",
            font=(
                "Segoe UI",
                12
            ),
            text_color="#8888AA"
        )

        self.xp_label.pack(
            side="left",
            padx=15
        )

        self.free_label = ctk.CTkLabel(
            player_bar,
            text="",
            font=(
                "Segoe UI",
                12,
                "bold"
            ),
            text_color="#80FFEA"
        )

        self.free_label.pack(
            side="right",
            padx=15
        )

        self.coins_label = ctk.CTkLabel(
            player_bar,
            text="",
            font=(
                "Segoe UI",
                13,
                "bold"
            ),
            text_color="#FFD700"
        )

        self.coins_label.pack(
            side="right",
            padx=15
        )

        # ==================================================
        # JACKPOT
        # ==================================================

        jackpot_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="#1a1020",
            corner_radius=15,
            border_width=1,
            border_color="#8A2BE2"
        )

        jackpot_frame.pack(
            fill="x",
            padx=20,
            pady=4
        )

        self.jackpot_label = ctk.CTkLabel(
            jackpot_frame,
            text="",
            font=(
                "Segoe UI",
                18,
                "bold"
            ),
            text_color="#DDA0FF"
        )

        self.jackpot_label.pack(
            pady=7
        )

        # ==================================================
        # QUEST
        # ==================================================

        quest_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="#151d35",
            corner_radius=12
        )

        quest_frame.pack(
            fill="x",
            padx=20,
            pady=4
        )

        self.quest_label = ctk.CTkLabel(
            quest_frame,
            text="",
            font=(
                "Segoe UI",
                12,
                "bold"
            ),
            text_color="#FFFFFF"
        )

        self.quest_label.pack(
            pady=6
        )

        # ==================================================
        # GAMES
        # ==================================================

        nav = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        nav.pack(
            fill="x",
            padx=20,
            pady=8
        )

        self.game_buttons = {}

        for game_id, name in GAMES.items():

            button = ctk.CTkButton(
                nav,
                text=name,
                height=40,
                font=(
                    "Segoe UI",
                    13,
                    "bold"
                ),
                corner_radius=10,
                fg_color="#2a2f4a",
                hover_color="#3a3f6a",
                command=lambda g=game_id:
                self.show_game(g)
            )

            button.pack(
                side="left",
                fill="x",
                expand=True,
                padx=4
            )

            self.game_buttons[
                game_id
            ] = button

        # ==================================================
        # GAME FRAME
        # ==================================================

        self.game_frame = ctk.CTkFrame(
            self.main_frame,
            corner_radius=20,
            fg_color="#080b17",
            border_width=1,
            border_color="#252b49"
        )

        self.game_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

        self.update_ui()

    # ======================================================
    # GAME SWITCH
    # ======================================================

    def show_game(
        self,
        game
    ):

        if self.animating:
            return

        self.current_game = game

        for widget in (
            self.game_frame
            .winfo_children()
        ):

            widget.destroy()

        for gid, button in (
            self.game_buttons.items()
        ):

            if gid == game:

                button.configure(
                    fg_color="#D4AF37",
                    text_color="#000000"
                )

            else:

                button.configure(
                    fg_color="#2a2f4a",
                    text_color="#FFFFFF"
                )

        if game == "dice":
            self.show_dice()

        elif game == "roulette":
            self.show_roulette()

        elif game == "cards":
            self.show_cards()

        elif game == "slots":
            self.show_slots()

    # ======================================================
    # DICE
    # ======================================================

    def show_dice(self):

        ctk.CTkLabel(
            self.game_frame,
            text="🎲 КІСТКИ",
            font=(
                "Segoe UI",
                30,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=20
        )

        self.dice_result_label = ctk.CTkLabel(
            self.game_frame,
            text="🎲    🎲",
            font=(
                "Segoe UI Emoji",
                65
            )
        )

        self.dice_result_label.pack(
            pady=15
        )

        ctk.CTkLabel(
            self.game_frame,
            text="8 або більше = перемога",
            font=(
                "Segoe UI",
                14
            ),
            text_color="#8888AA"
        ).pack()

        self.create_bet_controls()

    # ======================================================
    # ROULETTE
    # ======================================================

    def show_roulette(self):

        ctk.CTkLabel(
            self.game_frame,
            text="🎡 РУЛЕТКА",
            font=(
                "Segoe UI",
                30,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=10
        )

        self.roulette_result_label = ctk.CTkLabel(
            self.game_frame,
            text="🎡",
            font=(
                "Segoe UI Emoji",
                70
            )
        )

        self.roulette_result_label.pack(
            pady=8
        )

        ctk.CTkLabel(
            self.game_frame,
            text="Оберіть тип ставки:",
            font=(
                "Segoe UI",
                13
            )
        ).pack(
            pady=(2, 4)
        )

        self.roulette_choice = ctk.StringVar(
            value="even"
        )

        ctk.CTkOptionMenu(
            self.game_frame,
            values=[
                "even",
                "odd",
                "red",
                "black",
                "0",
                "1",
                "2",
                "3",
                "4",
                "5",
                "6",
                "7",
                "8",
                "9",
                "10"
            ],
            variable=self.roulette_choice,
            width=180,
            height=35
        ).pack(
            pady=5
        )

        ctk.CTkLabel(
            self.game_frame,
            text="Парне / непарне / колір = x2 | число = x35",
            font=(
                "Segoe UI",
                12
            ),
            text_color="#8888AA"
        ).pack(
            pady=4
        )

        # ВАЖЛИВО:
        # Цей метод створює поле ставки
        # І кнопку ГРАТИ
        self.create_bet_controls()

    # ======================================================
    # CARDS
    # ======================================================

    def show_cards(self):

        ctk.CTkLabel(
            self.game_frame,
            text="🃏 КАРТИ",
            font=(
                "Segoe UI",
                30,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=20
        )

        self.cards_result_label = ctk.CTkLabel(
            self.game_frame,
            text="🂠        🂠",
            font=(
                "Segoe UI Emoji",
                55
            )
        )

        self.cards_result_label.pack(
            pady=15
        )

        ctk.CTkLabel(
            self.game_frame,
            text="Ваша карта повинна бути більшою",
            font=(
                "Segoe UI",
                14
            ),
            text_color="#8888AA"
        ).pack()

        self.create_bet_controls()

    # ======================================================
    # SLOTS
    # ======================================================

    def show_slots(self):

        ctk.CTkLabel(
            self.game_frame,
            text="🎰 СЛОТИ",
            font=(
                "Segoe UI",
                30,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=20
        )

        self.slots_result_label = ctk.CTkLabel(
            self.game_frame,
            text="🍒    ⭐    💎",
            font=(
                "Segoe UI Emoji",
                48
            )
        )

        self.slots_result_label.pack(
            pady=15
        )

        ctk.CTkLabel(
            self.game_frame,
            text="7️⃣ 7️⃣ 7️⃣ = MEGA WIN",
            font=(
                "Segoe UI",
                14,
                "bold"
            ),
            text_color="#FFD700"
        ).pack()

        ctk.CTkLabel(
            self.game_frame,
            text="3 однакових = x5 | 2 однакових = x2",
            font=(
                "Segoe UI",
                13
            ),
            text_color="#8888AA"
        ).pack()

        self.create_bet_controls()

    # ======================================================
    # BET CONTROLS
    # ======================================================

    def create_bet_controls(self):

        frame = ctk.CTkFrame(
            self.game_frame,
            fg_color="transparent"
        )

        frame.pack(
            pady=15
        )

        self.bet_entry = ctk.CTkEntry(
            frame,
            width=180,
            height=42,
            placeholder_text="Сума ставки",
            font=(
                "Segoe UI",
                14
            )
        )

        self.bet_entry.pack(
            side="left",
            padx=5
        )

        for amount in [
            100,
            500,
            1000
        ]:

            ctk.CTkButton(
                frame,
                text=f"${amount}",
                width=70,
                height=35,
                fg_color="#2a2f4a",
                hover_color="#3a3f6a",
                command=lambda x=amount:
                self.set_bet(x)
            ).pack(
                side="left",
                padx=3
            )

        # ==============================================
        # КНОПКА ГРАТИ
        # ==============================================

        self.play_button = ctk.CTkButton(
            self.game_frame,
            text="🎲 ГРАТИ",
            width=240,
            height=52,
            font=(
                "Segoe UI",
                18,
                "bold"
            ),
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=self.play
        )

        self.play_button.pack(
            pady=8
        )

        # ==============================================
        # DOUBLE OR NOTHING
        # ==============================================

        ctk.CTkButton(
            self.game_frame,
            text="🔥 DOUBLE OR NOTHING",
            width=240,
            height=38,
            font=(
                "Segoe UI",
                12,
                "bold"
            ),
            fg_color="#B71C1C",
            hover_color="#8E1616",
            command=self.double_or_nothing
        ).pack(
            pady=4
        )

    def set_bet(
        self,
        value
    ):

        self.bet_entry.delete(
            0,
            "end"
        )

        self.bet_entry.insert(
            0,
            str(value)
        )

        play_sound(
            "click"
        )

    # ======================================================
    # PLAY
    # ======================================================

    def play(self):

        if self.animating:
            return

        try:

            bet = int(
                self.bet_entry.get()
            )

        except:

            messagebox.showerror(
                "Помилка",
                "Введіть число!"
            )

            return

        if bet <= 0:

            messagebox.showerror(
                "Помилка",
                "Ставка повинна бути більшою за 0!"
            )

            return

        if bet > self.data.balance:

            messagebox.showerror(
                "Помилка",
                "Недостатньо грошей!"
            )

            return

        self.animating = True

        self.play_button.configure(
            state="disabled"
        )

        if self.current_game == "dice":

            self.animate_dice(
                bet
            )

        elif self.current_game == "roulette":

            self.animate_roulette(
                bet
            )

        elif self.current_game == "cards":

            self.animate_cards(
                bet
            )

        elif self.current_game == "slots":

            self.animate_slots(
                bet
            )

    # ======================================================
    # DICE ANIMATION
    # ======================================================

    def animate_dice(
        self,
        bet,
        step=0
    ):

        if step < 18:

            d1 = random.randint(
                1,
                6
            )

            d2 = random.randint(
                1,
                6
            )

            self.dice_result_label.configure(
                text=(
                    f"🎲 {d1}    "
                    f"🎲 {d2}"
                )
            )

            self.after(
                60 + step * 6,
                lambda:
                self.animate_dice(
                    bet,
                    step + 1
                )
            )

            return

        result = self.dice.play(
            bet
        )

        self.dice_result_label.configure(
            text=(
                f"🎲 {result['dice1']}    "
                f"🎲 {result['dice2']}"
            )
        )

        self.after(
            150,
            lambda:
            self.finish_game(
                "Кістки",
                bet,
                result
            )
        )

    # ======================================================
    # ROULETTE ANIMATION
    # ======================================================

    def animate_roulette(
        self,
        bet,
        step=0
    ):

        numbers = [
            "🔴 12",
            "⚫ 7",
            "🔴 28",
            "⚫ 15",
            "🔴 32",
            "⚫ 9",
            "🟢 0"
        ]

        if step < 28:

            self.roulette_result_label.configure(
                text=random.choice(
                    numbers
                )
            )

            delay = max(
                45,
                140 - step * 4
            )

            self.after(
                delay,
                lambda:
                self.animate_roulette(
                    bet,
                    step + 1
                )
            )

            return

        result = self.roulette.play(
            bet,
            self.roulette_choice.get()
        )

        if result["color"] == "red":

            symbol = "🔴"

        elif result["color"] == "black":

            symbol = "⚫"

        else:

            symbol = "🟢"

        self.roulette_result_label.configure(
            text=(
                f"{symbol} "
                f"{result['number']}"
            )
        )

        self.after(
            180,
            lambda:
            self.finish_game(
                "Рулетка",
                bet,
                result
            )
        )

    # ======================================================
    # CARD ANIMATION
    # ======================================================

    def animate_cards(
        self,
        bet,
        step=0
    ):

        if step < 12:

            player = random.randint(
                1,
                13
            )

            dealer = random.randint(
                1,
                13
            )

            self.cards_result_label.configure(
                text=(
                    f"🃏 {player}    "
                    f"🃏 {dealer}"
                )
            )

            self.after(
                90,
                lambda:
                self.animate_cards(
                    bet,
                    step + 1
                )
            )

            return

        result = self.cards.play(
            bet
        )

        self.cards_result_label.configure(
            text=(
                f"🃏 {result['player']}    "
                f"🃏 {result['dealer']}"
            )
        )

        self.after(
            150,
            lambda:
            self.finish_game(
                "Карти",
                bet,
                result
            )
        )

    # ======================================================
    # SLOTS ANIMATION
    # ======================================================

    def animate_slots(
        self,
        bet,
        step=0
    ):

        symbols = self.slots.symbols

        if step < 24:

            self.slots_result_label.configure(
                text=(
                    f"{random.choice(symbols)}   "
                    f"{random.choice(symbols)}   "
                    f"{random.choice(symbols)}"
                )
            )

            self.after(
                45 + step * 7,
                lambda:
                self.animate_slots(
                    bet,
                    step + 1
                )
            )

            return

        result = self.slots.spin(
            bet
        )

        symbols = result["symbols"]

        self.slots_result_label.configure(
            text=(
                f"{symbols[0]}   "
                f"{symbols[1]}   "
                f"{symbols[2]}"
            )
        )

        if result["result"] in [
            "win",
            "jackpot",
            "mega"
        ]:

            self.win_flash(
                "Слоти",
                bet,
                result,
                0
            )

        else:

            self.finish_game(
                "Слоти",
                bet,
                result
            )

    # ======================================================
    # WIN EFFECT
    # ======================================================

    def win_flash(
        self,
        game_name,
        bet,
        result,
        step
    ):

        if step >= 8:

            self.game_frame.configure(
                border_color="#252b49"
            )

            self.finish_game(
                game_name,
                bet,
                result
            )

            return

        self.game_frame.configure(
            border_color=(
                "#FFD700"
                if step % 2 == 0
                else "#FFFFFF"
            )
        )

        self.after(
            80,
            lambda:
            self.win_flash(
                game_name,
                bet,
                result,
                step + 1
            )
        )

    # ======================================================
    # FINISH
    # ======================================================

    def finish_game(
        self,
        game_name,
        bet,
        result
    ):

        self.data.balance += (
            result["win"]
        )

        self.data.data[
            "games_played"
        ] += 1

        self.data.data[
            "total_bet"
        ] += bet

        self.data.data[
            "biggest_bet"
        ] = max(
            self.data.data[
                "biggest_bet"
            ],
            bet
        )

        if result["result"] in [
            "win",
            "jackpot",
            "mega"
        ]:

            self.data.data[
                "wins"
            ] += 1

            self.data.data[
                "win_streak"
            ] += 1

            self.data.data[
                "best_streak"
            ] = max(
                self.data.data[
                    "best_streak"
                ],
                self.data.data[
                    "win_streak"
                ]
            )

            self.data.data[
                "total_win"
            ] += result["win"]

            self.data.data[
                "biggest_win"
            ] = max(
                self.data.data[
                    "biggest_win"
                ],
                result["win"]
            )

            self.data.data[
                "coins"
            ] += 10

            xp = 20

            if result["result"] == "jackpot":

                xp = 75

                self.data.data[
                    "coins"
                ] += 50

            if result["result"] == "mega":

                xp = 150

                self.data.data[
                    "coins"
                ] += 100

            level_up = self.data.add_xp(
                xp
            )

            play_sound(
                "win"
            )

        elif result["result"] == "draw":

            self.data.data[
                "draws"
            ] += 1

            level_up = self.data.add_xp(
                5
            )

        else:

            self.data.data[
                "losses"
            ] += 1

            self.data.data[
                "win_streak"
            ] = 0

            level_up = self.data.add_xp(
                5
            )

            play_sound(
                "loss"
            )

        self.data.data[
            "jackpot"
        ] += max(
            1,
            bet // 20
        )

        self.data.data[
            "quest"
        ]["games"] += 1

        self.data.data[
            "quest"
        ]["bet"] += bet

        if result["result"] in [
            "win",
            "jackpot",
            "mega"
        ]:

            self.data.data[
                "quest"
            ]["wins"] += 1

        self.data.add_history(
            game_name,
            result["result"],
            result["win"]
        )

        achievements = (
            self.data.achievement_check()
        )

        quest_reward = (
            self.data.collect_quest_reward()
        )

        self.data.save()

        self.update_ui()

        self.animating = False

        self.play_button.configure(
            state="normal"
        )

        if result["result"] == "mega":

            text = (
                "💎 MEGA WIN!\n\n"
                f"+{result['win']:,} $"
            )

        elif result["result"] == "jackpot":

            text = (
                "🎰 JACKPOT!\n\n"
                f"+{result['win']:,} $"
            )

        elif result["result"] == "win":

            text = (
                "🏆 ВИ ВИГРАЛИ!\n\n"
                f"+{result['win']:,} $"
            )

        elif result["result"] == "draw":

            text = (
                "🤝 НІЧИЯ!\n\n"
                "Ставка повернена."
            )

        else:

            text = (
                "❌ ВИ ПРОГРАЛИ!\n\n"
                f"-{bet:,} $"
            )

        if level_up:

            text += (
                "\n\n⭐ НОВИЙ РІВЕНЬ!\n"
                f"Рівень {self.data.level}"
            )

        if achievements:

            text += (
                "\n\n🏆 НОВІ ДОСЯГНЕННЯ:\n"
                + "\n".join(
                    achievements
                )
            )

        if quest_reward:

            text += (
                "\n\n🎯 КВЕСТ ВИКОНАНО!\n"
                f"+{quest_reward:,} $"
            )

        messagebox.showinfo(
            "🎰 РЕЗУЛЬТАТ",
            text
        )

    # ======================================================
    # DOUBLE OR NOTHING
    # ======================================================

    def double_or_nothing(self):

        if self.animating:
            return

        amount = max(
            100,
            self.data.balance // 20
        )

        if amount > self.data.balance:

            messagebox.showerror(
                "🔥 DOUBLE OR NOTHING",
                "Недостатньо грошей!"
            )

            return

        answer = messagebox.askyesno(
            "🔥 DOUBLE OR NOTHING",
            (
                f"Ризикнути {amount:,} $?\n\n"
                "Виграш: "
                f"+{amount:,} $\n"
                "Програш: "
                f"-{amount:,} $"
            )
        )

        if not answer:
            return

        self.animating = True

        self.animate_double(
            amount,
            0
        )

    def animate_double(
        self,
        amount,
        step
    ):

        if step < 12:

            self.game_frame.configure(
                border_color=(
                    "#FFD700"
                    if step % 2 == 0
                    else "#FF3B3B"
                )
            )

            self.after(
                100,
                lambda:
                self.animate_double(
                    amount,
                    step + 1
                )
            )

            return

        self.game_frame.configure(
            border_color="#252b49"
        )

        win = random.choice(
            [
                True,
                False
            ]
        )

        if win:

            self.data.balance += amount

            self.data.data[
                "wins"
            ] += 1

            self.data.data[
                "win_streak"
            ] += 1

            self.data.data[
                "best_streak"
            ] = max(
                self.data.data[
                    "best_streak"
                ],
                self.data.data[
                    "win_streak"
                ]
            )

            self.data.data[
                "total_win"
            ] += amount

            self.data.data[
                "biggest_win"
            ] = max(
                self.data.data[
                    "biggest_win"
                ],
                amount
            )

            self.data.data[
                "coins"
            ] += 20

            self.data.add_xp(
                25
            )

            self.data.add_history(
                "Double or Nothing",
                "win",
                amount
            )

            play_sound(
                "win"
            )

            text = (
                "🔥 DOUBLE!\n\n"
                f"Ви виграли +{amount:,} $!"
            )

        else:

            self.data.balance -= amount

            self.data.data[
                "losses"
            ] += 1

            self.data.data[
                "win_streak"
            ] = 0

            self.data.add_xp(
                5
            )

            self.data.add_history(
                "Double or Nothing",
                "loss",
                -amount
            )

            play_sound(
                "loss"
            )

            text = (
                "💥 NOTHING!\n\n"
                f"Ви програли -{amount:,} $."
            )

        self.data.save()

        self.update_ui()

        self.animating = False

        messagebox.showinfo(
            "🔥 DOUBLE OR NOTHING",
            text
        )

    # ======================================================
    # BATTLE PASS
    # ======================================================

    def battle_pass_window(self):

        window = ctk.CTkToplevel(
            self
        )

        self.setup_window(
            window
        )

        window.title(
            "🎟 BATTLE PASS"
        )

        window.geometry(
            "750x720"
        )

        window.resizable(
            False,
            False
        )

        ctk.CTkLabel(
            window,
            text="🎟 LUCKY BATTLE PASS",
            font=(
                "Segoe UI",
                28,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=15
        )

        level = self.data.battle_pass_level()
        xp = self.data.xp
        xp_needed = self.data.xp_needed()

        ctk.CTkLabel(
            window,
            text=f"⭐ РІВЕНЬ {level}/20",
            font=(
                "Segoe UI",
                18,
                "bold"
            )
        ).pack()

        progress = ctk.CTkProgressBar(
            window,
            width=520,
            height=18
        )

        if level >= 20:
            progress.set(1)
        else:
            progress.set(
                xp / xp_needed
            )

        progress.pack(
            pady=8
        )

        ctk.CTkLabel(
            window,
            text=(
                "MAX LEVEL"
                if level >= 20
                else f"XP: {xp}/{xp_needed}"
            ),
            text_color="#8888AA"
        ).pack()

        scroll = ctk.CTkScrollableFrame(
            window,
            width=680,
            height=530,
            fg_color="#0f1426"
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        for pass_level in range(
            1,
            21
        ):

            row = ctk.CTkFrame(
                scroll,
                fg_color="#171d35",
                corner_radius=12
            )

            row.pack(
                fill="x",
                padx=5,
                pady=5
            )

            ctk.CTkLabel(
                row,
                text=f"LVL {pass_level}",
                width=70,
                font=(
                    "Segoe UI",
                    14,
                    "bold"
                ),
                text_color="#FFD700"
            ).pack(
                side="left",
                padx=8,
                pady=8
            )

            free_reward = (
                self.data
                .battle_pass_reward(
                    pass_level
                )[0]
            )

            premium_reward = (
                self.data
                .battle_pass_premium_reward(
                    pass_level
                )[0]
            )

            ctk.CTkLabel(
                row,
                text=(
                    f"FREE\n"
                    f"{free_reward}"
                ),
                width=170,
                font=(
                    "Segoe UI",
                    11
                )
            ).pack(
                side="left",
                padx=5
            )

            ctk.CTkLabel(
                row,
                text=(
                    f"👑 PREMIUM\n"
                    f"{premium_reward}"
                ),
                width=180,
                font=(
                    "Segoe UI",
                    11
                ),
                text_color="#DDA0FF"
            ).pack(
                side="left",
                padx=5
            )

            free_claimed = (
                self.data
                .battle_pass_claimed(
                    pass_level
                )
            )

            ctk.CTkButton(
                row,
                text=(
                    "✅"
                    if free_claimed
                    else "ЗАБРАТИ"
                ),
                width=90,
                height=30,
                state=(
                    "disabled"
                    if free_claimed
                    else "normal"
                ),
                command=lambda lvl=pass_level:
                self.claim_battle_pass(
                    window,
                    lvl
                )
            ).pack(
                side="right",
                padx=8
            )

    def claim_battle_pass(
        self,
        window,
        level
    ):

        success, message = (
            self.data.claim_battle_pass(
                level
            )
        )

        if not success:

            messagebox.showwarning(
                "🎟 BATTLE PASS",
                message,
                parent=window
            )

            return

        self.data.save()

        self.update_ui()

        messagebox.showinfo(
            "🎟 НАГОРОДА",
            (
                "Нагороду отримано!\n\n"
                f"{message}"
            ),
            parent=window
        )

        window.destroy()

        self.battle_pass_window()

    # ======================================================
    # DAILY BONUS
    # ======================================================

    def daily_bonus(self):

        reward = self.data.daily_bonus()

        if reward == 0:

            messagebox.showinfo(
                "🎁 Бонус",
                "Ви вже отримали бонус сьогодні."
            )

            return

        self.update_ui()

        messagebox.showinfo(
            "🎁 ЩОДЕННИЙ БОНУС",
            (
                f"+{reward:,} $\n\n"
                f"Серія: "
                f"{self.data.data['daily_streak']} днів"
            )
        )

    # ======================================================
    # ACHIEVEMENTS
    # ======================================================

    def achievements_window(self):

        window = ctk.CTkToplevel(
            self
        )

        self.setup_window(
            window
        )

        window.title(
            "🏆 ДОСЯГНЕННЯ"
        )

        window.geometry(
            "500x600"
        )

        ctk.CTkLabel(
            window,
            text="🏆 ДОСЯГНЕННЯ",
            font=(
                "Segoe UI",
                25,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=20
        )

        achievements = [
            "🎮 Перша гра",
            "🏆 10 перемог",
            "👑 50 перемог",
            "🔥 100 ігор",
            "💰 Великий виграш",
            "🔥 Серія 5",
            "⭐ Рівень 5",
            "🪙 1000 монет"
        ]

        for name in achievements:

            unlocked = (
                name
                in self.data.data[
                    "achievements"
                ]
            )

            ctk.CTkLabel(
                window,
                text=(
                    "✅ "
                    if unlocked
                    else "🔒 "
                ) + name,
                font=(
                    "Segoe UI",
                    15
                ),
                text_color=(
                    "#FFD700"
                    if unlocked
                    else "#555555"
                )
            ).pack(
                anchor="w",
                padx=45,
                pady=7
            )

    # ======================================================
    # SHOP
    # ======================================================

    def shop_window(self):

        window = ctk.CTkToplevel(
            self
        )

        self.setup_window(
            window
        )

        window.title(
            "🛒 МАГАЗИН"
        )

        window.geometry(
            "550x650"
        )

        ctk.CTkLabel(
            window,
            text="🛒 МАГАЗИН",
            font=(
                "Segoe UI",
                26,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=20
        )

        ctk.CTkLabel(
            window,
            text=(
                f"🪙 Монети: "
                f"{self.data.data['coins']}"
            ),
            font=(
                "Segoe UI",
                16
            )
        ).pack(
            pady=5
        )

        items = [
            (
                "🌟 Золота тема",
                100,
                "theme_gold"
            ),
            (
                "❤️ Червона тема",
                150,
                "theme_red"
            ),
            (
                "💠 Neon тема",
                250,
                "theme_neon"
            ),
            (
                "💜 Purple тема",
                300,
                "theme_purple"
            ),
            (
                "⚡ Подвійний XP",
                500,
                "double_xp"
            )
        ]

        def buy(
            name,
            price,
            key
        ):

            if self.data.data[
                "shop"
            ].get(key):

                messagebox.showinfo(
                    "Магазин",
                    "Ви вже це маєте.",
                    parent=window
                )

                return

            if self.data.data[
                "coins"
            ] < price:

                messagebox.showerror(
                    "Магазин",
                    "Недостатньо монет.",
                    parent=window
                )

                return

            self.data.data[
                "coins"
            ] -= price

            self.data.data[
                "shop"
            ][key] = True

            self.data.save()

            self.update_ui()

            messagebox.showinfo(
                "Магазин",
                f"Куплено: {name}",
                parent=window
            )

        for name, price, key in items:

            frame = ctk.CTkFrame(
                window,
                fg_color="#171d35",
                corner_radius=12
            )

            frame.pack(
                fill="x",
                padx=25,
                pady=7
            )

            ctk.CTkLabel(
                frame,
                text=(
                    f"{name}\n"
                    f"🪙 {price}"
                ),
                font=(
                    "Segoe UI",
                    14,
                    "bold"
                )
            ).pack(
                side="left",
                padx=15,
                pady=10
            )

            ctk.CTkButton(
                frame,
                text="КУПИТИ",
                width=100,
                command=lambda
                n=name,
                p=price,
                k=key:
                buy(
                    n,
                    p,
                    k
                )
            ).pack(
                side="right",
                padx=15
            )

    # ======================================================
    # STATS
    # ======================================================

    def stats_window(self):

        window = ctk.CTkToplevel(
            self
        )

        self.setup_window(
            window
        )

        window.title(
            "📊 СТАТИСТИКА"
        )

        window.geometry(
            "560x680"
        )

        ctk.CTkLabel(
            window,
            text="📊 СТАТИСТИКА",
            font=(
                "Segoe UI",
                26,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=20
        )

        stats = [
            f"🎮 Ігор: {self.data.data['games_played']}",
            f"🏆 Перемог: {self.data.data['wins']}",
            f"❌ Програшів: {self.data.data['losses']}",
            f"🤝 Нічиїх: {self.data.data['draws']}",
            f"🔥 Серія: {self.data.data['win_streak']}",
            f"👑 Найкраща серія: {self.data.data['best_streak']}",
            f"💰 Найбільший виграш: {self.data.data['biggest_win']:,} $",
            f"💵 Найбільша ставка: {self.data.data['biggest_bet']:,} $",
            f"💎 Всього виграно: {self.data.data['total_win']:,} $"
        ]

        for text in stats:

            ctk.CTkLabel(
                window,
                text=text,
                font=(
                    "Segoe UI",
                    15
                )
            ).pack(
                anchor="w",
                padx=40,
                pady=5
            )

    # ======================================================
    # SETTINGS
    # ======================================================

    def settings(self):

        window = ctk.CTkToplevel(
            self
        )

        self.setup_window(
            window
        )

        window.title(
            "⚙️ НАЛАШТУВАННЯ"
        )

        window.geometry(
            "450x520"
        )

        ctk.CTkLabel(
            window,
            text="⚙️ НАЛАШТУВАННЯ",
            font=(
                "Segoe UI",
                25,
                "bold"
            ),
            text_color="#FFD700"
        ).pack(
            pady=20
        )

        music_var = ctk.BooleanVar(
            value=sound_manager.music_enabled
        )

        ctk.CTkSwitch(
            window,
            text="🎵 Музика",
            variable=music_var,
            command=lambda:
            self.change_music(
                music_var.get()
            )
        ).pack(
            pady=10
        )

        sound_var = ctk.BooleanVar(
            value=sound_manager.enabled
        )

        ctk.CTkSwitch(
            window,
            text="🔊 Звуки",
            variable=sound_var,
            command=lambda:
            self.change_sound(
                sound_var.get()
            )
        ).pack(
            pady=10
        )

        ctk.CTkLabel(
            window,
            text="🎵 Гучність музики"
        ).pack(
            pady=(20, 5)
        )

        music_slider = ctk.CTkSlider(
            window,
            from_=0,
            to=1,
            command=sound_manager.set_music_volume
        )

        music_slider.set(
            sound_manager.music_volume
        )

        music_slider.pack(
            padx=30,
            fill="x"
        )

        ctk.CTkLabel(
            window,
            text="🔊 Гучність звуків"
        ).pack(
            pady=(20, 5)
        )

        sound_slider = ctk.CTkSlider(
            window,
            from_=0,
            to=1,
            command=sound_manager.set_sound_volume
        )

        sound_slider.set(
            sound_manager.sound_volume
        )

        sound_slider.pack(
            padx=30,
            fill="x"
        )

        ctk.CTkButton(
            window,
            text="🎁 ЩОДЕННИЙ БОНУС",
            height=45,
            fg_color="#FF9800",
            hover_color="#F57C00",
            command=self.daily_bonus
        ).pack(
            pady=25
        )

    def change_music(
        self,
        value
    ):

        sound_manager.music_enabled = value

        if value:

            start_music()

        else:

            stop_music()

    def change_sound(
        self,
        value
    ):

        sound_manager.enabled = value

    # ======================================================
    # UPDATE
    # ======================================================

    def update_ui(self):

        self.balance_label.configure(
            text=(
                f"💰 "
                f"{self.data.balance:,} $"
            )
        )

        self.level_label.configure(
            text=(
                f"⭐ LVL "
                f"{self.data.level}"
            )
        )

        self.xp_label.configure(
            text=(
                f"XP "
                f"{self.data.xp}/"
                f"{self.data.xp_needed()}"
            )
        )

        self.coins_label.configure(
            text=(
                f"🪙 "
                f"{self.data.data['coins']}"
            )
        )

        self.free_label.configure(
            text=(
                f"🎟 "
                f"{self.data.data.get('free_bets', 0)}   "
                f"🎰 "
                f"{self.data.data.get('free_spins', 0)}"
            )
        )

        self.jackpot_label.configure(
            text=(
                f"💎 JACKPOT: "
                f"{self.data.data['jackpot']:,} $"
            )
        )

        q = self.data.data[
            "quest"
        ]

        self.quest_label.configure(
            text=(
                f"🎯 КВЕСТ: "
                f"{q['games']}/{q['target_games']} "
                f"ігор | "
                f"{q['wins']}/{q['target_wins']} "
                f"перемог | "
                f"{q['bet']:,}/"
                f"{q['target_bet']:,} $"
            )
        )

    # ======================================================
    # CLOSE
    # ======================================================

    def close(self):

        self.data.save()

        stop_music()

        self.destroy()