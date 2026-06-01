from ._anvil_designer import ChatTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users
import datetime


class Chat(ChatTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.repeating_panel_1.items = anvil.server.call('get_chat')
    # Any code you write here will run before the form opens.


  @handle("Send", "click")
  def Send_click(self, **event_args):
    message = self.Chat_box.text
    user = anvil.users.get_user()
    anvil.server.call('add_chat', user, message)
    