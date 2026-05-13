from ._anvil_designer import Incoming_requestsTemplate
from anvil import *


class Incoming_requests(Incoming_requestsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
