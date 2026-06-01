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
    self.init_components(**properties)
    self.repeating_panel_1.items = anvil.server.call('get_chat')
    self.Send.set_event_handler('click', self.Send_click)

  def Send_click(self, **event_args):
    message = self.Chat_box.text
    anvil.server.call('add_chat', message)
    self.repeating_panel_1.items = anvil.server.call('get_chat')
    self.Chat_box.text = ''