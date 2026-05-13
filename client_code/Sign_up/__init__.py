from ._anvil_designer import Sign_upTemplate
from anvil import *


class Sign_up(Sign_upTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
