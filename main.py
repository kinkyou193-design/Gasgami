import random
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

Window.clearcolor = (0.1, 0.2, 0.4, 1)

class GameApp(App):
    def build(self):
        self.secret = random.randint(1, 10)
        box = BoxLayout(orientation="vertical", padding=20, spacing=20)
        self.label = Label(text="Guess 1 to 10", font_size=50, size_hint=(1, 0.25))
        grid = GridLayout(cols=5, spacing=10)
        for n in range(1, 11):
            b = Button(text=str(n), font_size=80,
                       background_color=(0.2, 0.8, 0.4, 1))
            b.bind(on_press=self.check)
            grid.add_widget(b)
        box.add_widget(self.label)
        box.add_widget(grid)
        return box

    def check(self, button):
        guess = int(button.text)
        if guess > self.secret:
            self.label.text = "Smaller"
        elif guess < self.secret:
            self.label.text = "Bigger"
        else:
            self.label.text = "Correct! New number"
            self.secret = random.randint(1, 10)

GameApp().run()
