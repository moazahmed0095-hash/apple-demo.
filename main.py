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
            bold=True,
            size_hint=(1, 0.22)
        )
        root.add_widget(title)

        self.result = Label(
            text="اضغط على الزر للتجربة",
            font_size="22sp",
            halign="center",
            valign="middle",
            size_hint=(1, 0.38)
        )
        self.result.bind(size=lambda *_: setattr(
            self.result, "text_size", self.result.size
        ))
        root.add_widget(self.result)

        button = Button(
            text="اختيار عشوائي",
            font_size="22sp",
            size_hint=(1, 0.18)
        )
        button.bind(on_release=self.choose_position)
        root.add_widget(button)

        note = Label(
            text="نسخة تعليمية: اختيار عشوائي فقط، لا تقرأ أي لعبة ولا تتنبأ بنتائجها.",
            font_size="14sp",
            halign="center",
            valign="middle",
            size_hint=(1, 0.22)
        )
        note.bind(size=lambda *_: setattr(note, "text_size", note.size))
        root.add_widget(note)

        return root

    def choose_position(self, *_):
        position = random.choice(POSITIONS)
        self.result.text = "الاختيار العشوائي:\n" + position

if __name__ == "__main__":
    AppleDemo().run()
