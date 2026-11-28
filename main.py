
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.core.window import Window
import random

POSITIONS = ["أقصى اليسار", "الوسط", "أقصى اليمين"]

class AppleDemo(App):
    def build(self):
        Window.clearcolor = (0.07, 0.09, 0.14, 1)

        root = BoxLayout(
            orientation="vertical",
            padding=dp(22),
            spacing=dp(16)
        )

        title = Label(
            text="تجربة التفاحة",
            font_size="28sp",
            bold=True
        )
        root.add_widget(title)

        self.result = Label(
            text="اضغط على الزر للتجربة",
            font_size="22sp"
        )
        root.add_widget(self.result)

        button = Button(
            text="اختيار عشوائي",
            font_size="22sp"
        )
        button.bind(on_release=self.choose_position)
        root.add_widget(button)

        note = Label(
            text="تجربة تعليمية: اختيار عشوائي فقط، لا تتنبأ بنتائج الألعاب.",
            font_size="14sp"
        )
        root.add_widget(note)

        return root

    def choose_position(self, *_):
        position = random.choice(POSITIONS)
        self.result.text = "الاختيار العشوائي:\n" + position

if __name__ == "__main__":
    AppleDemo().run()
  
