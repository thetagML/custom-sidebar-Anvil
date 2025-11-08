from ._anvil_designer import Form1Template
from anvil import *
import anvil.js

class Form1(Form1Template):
    def __init__(self, **properties):
        # Set Form properties and Data Bindings.
        self.init_components(**properties)

        # Any code you write here will run before the form opens.
        self.dark_theme = False

    def button_1_click(self, **event_args):
        if self.dark_theme:
            anvil.js.window.document.body.classList.remove("dark-mode")
            self.dark_theme = False
        else:
            anvil.js.window.document.body.classList.add("dark-mode")
            self.dark_theme = True
