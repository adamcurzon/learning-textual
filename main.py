from datetime import datetime
from textual.app import App, ComposeResult
from textual.widgets import Digits, Header, Label, Footer, Input, Button
from textual.binding import Binding


class App(App):
    CSS = """
    Screen { align: center middle; }
    Digits { width: auto; }
    Name { color: red; }
    """

    BINDINGS = [
        Binding(key="q", action="quit", description="Quit the app"),
        Binding(
            key="question_mark",
            action="help",
            description="Show help screen",
            key_display="?",
        ),
        Binding(key="delete", action="delete", description="Delete the thing"),
        Binding(key="j", action="down", description="Scroll down", show=False),
    ]

    def compose(self) -> ComposeResult:
        yield Header("")
        yield Label("Contact Us")
        yield Footer()
        yield Input(placeholder="Name", id="name")
        yield Input(placeholder="Email", id="email")
        yield Button("Send", variant="primary", id="send")

    def on_ready(self) -> None:
        return

    def on_mount(self) -> None:
        self.title = "Curzon Digital"
        self.sub_title = "Your trusted digital developers"

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "send":
            name_widget = self.query_one("#name", Input)
            email_widget = self.query_one("#email", Input)
            
            file = open("submission.txt", "w")
            file.write(email_widget.value+","+name_widget.value)
            file.close()
            
            self.exit(str(event.button))



if __name__ == "__main__":
    app = App()
    app.run()