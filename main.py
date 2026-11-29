import os
from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.clock import Clock
from kivy.utils import platform
from core.brain import JarvisBrain
from core.memory import Memory
from core.commands import handle_command

KV = """
#:import dp kivy.metrics.dp
BoxLayout:
    orientation: "vertical"
    padding: dp(12)
    spacing: dp(8)
    canvas.before:
        Color:
            rgba: (0.025, 0.045, 0.09, 1)
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        size_hint_y: None
        height: dp(58)
        Label:
            text: "[b]J.A.R.V.I.S.[/b]"
            markup: True
            font_size: "25sp"
            color: (0.25, 0.75, 1, 1)
            halign: "left"
        Label:
            text: app.status
            font_size: "12sp"
            color: (0.45, 0.85, 1, 1)
            size_hint_x: .55
    Label:
        text: "JUST A RATHER VERY INTELLIGENT SYSTEM"
        size_hint_y: None
        height: dp(22)
        font_size: "10sp"
        color: (0.5, 0.65, 0.8, 1)
    ScrollView:
        id: scroll
        do_scroll_x: False
        BoxLayout:
            id: chat
            orientation: "vertical"
            size_hint_y: None
            height: self.minimum_height
            spacing: dp(9)
            padding: dp(4)
    BoxLayout:
        size_hint_y: None
        height: dp(54)
        spacing: dp(7)
        TextInput:
            id: prompt
            hint_text: "Ask JARVIS anything..."
            multiline: False
            foreground_color: (1,1,1,1)
            hint_text_color: (.55,.65,.75,1)
            background_color: (.08,.13,.22,1)
            cursor_color: (.2,.75,1,1)
            on_text_validate: app.send_message()
        Button:
            text: "SEND"
            size_hint_x: None
            width: dp(76)
            background_normal: ""
            background_color: (.05,.42,.72,1)
            on_release: app.send_message()
    BoxLayout:
        size_hint_y: None
        height: dp(42)
        spacing: dp(7)
        Button:
            text: "CLEAR CHAT"
            background_normal: ""
            background_color: (.13,.2,.3,1)
            on_release: app.clear_chat()
        Button:
            text: "AI MODE: " + app.ai_mode.upper()
            background_normal: ""
            background_color: (.08,.3,.35,1)
            on_release: app.toggle_mode()
"""

class JarvisApp(App):
    status = StringProperty("SYSTEM ONLINE")
    ai_mode = StringProperty("cloud")

    def build(self):
        self.title = "JARVIS 2.0"
        self.memory = Memory()
        self.brain = JarvisBrain(self.memory)
        self.root_widget = Builder.load_string(KV)
        self.add_line("JARVIS", "JARVIS 2.0 online. Choose an AI mode and ask me something.")
        return self.root_widget

    def add_line(self, who, message):
        from kivy.uix.label import Label
        from kivy.metrics import dp
        color = (0.3, 0.8, 1, 1) if who == "JARVIS" else (0.85, 0.95, 1, 1)
        label = Label(
            text=f"[b]{who}[/b]\\n{message}",
            markup=True,
            color=color,
            size_hint_y=None,
            halign="left",
            valign="middle",
            text_size=(self.root_widget.width - dp(38), None),
            padding=(dp(10), dp(8))
        )
        label.bind(texture_size=lambda instance, size: setattr(instance, "height", size[1] + dp(12)))
        self.root_widget.ids.chat.add_widget(label)
        Clock.schedule_once(lambda dt: setattr(self.root_widget.ids.scroll, "scroll_y", 0), .1)

    def send_message(self):
        prompt = self.root_widget.ids.prompt.text.strip()
        if not prompt:
            return
        self.root_widget.ids.prompt.text = ""
        self.add_line("YOU", prompt)
        self.status = "THINKING..."
        # Keep the UI responsive while network requests run.
        from threading import Thread
        Thread(target=self._process, args=(prompt,), daemon=True).start()

    def _process(self, prompt):
        try:
            local_command = handle_command(prompt)
            if local_command is not None:
                answer = local_command
            else:
                answer = self.brain.reply(prompt, self.ai_mode)
        except Exception as exc:
            answer = f"I encountered an error: {exc}"
        Clock.schedule_once(lambda dt: self._show_answer(answer), 0)

    def _show_answer(self, answer):
        self.add_line("JARVIS", answer)
        self.status = "SYSTEM ONLINE"

    def toggle_mode(self):
        self.ai_mode = "local" if self.ai_mode == "cloud" else "cloud"
        self.status = f"{self.ai_mode.upper()} AI SELECTED"

    def clear_chat(self):
        self.root_widget.ids.chat.clear_widgets()
        self.add_line("JARVIS", "Conversation display cleared. Saved memory remains in the database.")

    def on_stop(self):
        self.memory.close()

if __name__ == "__main__":
    JarvisApp().run()
