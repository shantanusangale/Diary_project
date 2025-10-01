from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
import datetime

class DiaryApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.title_label = Label(text="My Diary", font_size=24)
        self.layout.add_widget(self.title_label)

        self.entry_input = TextInput(hint_text="Write your thoughts here...", size_hint_y=0.6)
        self.layout.add_widget(self.entry_input)

        self.save_button = Button(text="Save Entry", size_hint_y=0.1)
        self.save_button.bind(on_press=self.save_entry)
        self.layout.add_widget(self.save_button)

        self.view_button = Button(text="View Previous Entries", size_hint_y=0.1)
        self.view_button.bind(on_press=self.view_entries)
        self.layout.add_widget(self.view_button)

        self.output_label = Label(text="", size_hint_y=0.2)
        self.layout.add_widget(self.output_label)

        return self.layout

    def save_entry(self, instance):
        entry = self.entry_input.text
        if entry.strip():
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open("diary_entries.txt", "a", encoding="utf-8") as f:
                f.write(f"{timestamp}\n{entry}\n\n")
            self.output_label.text = "Entry saved!"
            self.entry_input.text = ""
        else:
            self.output_label.text = "Please write something before saving."

    def view_entries(self, instance):
        try:
            with open("diary_entries.txt", "r", encoding="utf-8") as f:
                content = f.read()
            self.output_label.text = content[-500:]  # Show last 500 characters
        except FileNotFoundError:
            self.output_label.text = "No entries found."

if __name__ == "__main__":
    DiaryApp().run()