from kivy.app import App
from kivy.lang import Builder

KV = """
BoxLayout:
    orientation: "vertical"
    padding: 24
    spacing: 16

    Label:
        text: "BB Relay UI"
        font_size: "24sp"
        bold: True

    Label:
        text: "Scaffold ready. See docs/plan.md for next steps."
        font_size: "16sp"

    Button:
        text: "Quit"
        size_hint_y: None
        height: 48
        on_release: app.stop()
"""


class BbRelUiApp(App):
    def build(self):
        self.title = "BB Relay UI"
        return Builder.load_string(KV)


if __name__ == "__main__":
    BbRelUiApp().run()
