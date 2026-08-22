import pygame
import os


pygame.mixer.init()


class SoundManager:

    def __init__(self):
        self.enabled = True
        self.music_enabled = True

        self.music_volume = 0.5
        self.sound_volume = 0.7

        self.sounds = {}

        self.load_sounds()

    def load_sounds(self):

        files = {
            "click": "assets/sounds/click.mp3",
            "win": "assets/sounds/win.mp3",
            "loss": "assets/sounds/loss.mp3"
        }

        for name, path in files.items():

            try:

                if os.path.exists(path):

                    sound = pygame.mixer.Sound(path)

                    sound.set_volume(
                        self.sound_volume
                    )

                    self.sounds[name] = sound

            except Exception as e:

                print(
                    f"Помилка завантаження {name}: {e}"
                )

    def play_sound(self, name):

        if not self.enabled:
            return

        if name in self.sounds:

            self.sounds[name].set_volume(
                self.sound_volume
            )

            self.sounds[name].play()

    def start_music(self):

        if not self.music_enabled:
            return

        music_file = "assets/music.mp3"

        try:

            if os.path.exists(music_file):

                pygame.mixer.music.load(
                    music_file
                )

                pygame.mixer.music.set_volume(
                    self.music_volume
                )

                pygame.mixer.music.play(-1)

        except Exception as e:

            print(
                f"Помилка музики: {e}"
            )

    def stop_music(self):

        try:
            pygame.mixer.music.stop()
        except:
            pass

    def toggle_music(self):

        self.music_enabled = not self.music_enabled

        if self.music_enabled:
            self.start_music()
        else:
            self.stop_music()

    def set_music_volume(self, value):

        self.music_volume = float(value)

        try:

            pygame.mixer.music.set_volume(
                self.music_volume
            )

        except:
            pass

    def set_sound_volume(self, value):

        self.sound_volume = float(value)

        for sound in self.sounds.values():

            sound.set_volume(
                self.sound_volume
            )


sound_manager = SoundManager()


def start_music():
    sound_manager.start_music()


def stop_music():
    sound_manager.stop_music()


def play_sound(name):
    sound_manager.play_sound(name)