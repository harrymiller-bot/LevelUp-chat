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
    self.load_users()
    self.Send.set_event_handler('click', self.Send_click)
    self.User_selector.set_event_handler('change', self.User_selector_change)

  def load_users(self):
    users = anvil.server.call('get_users')
    current_user = anvil.users.get_user()
    self.User_selector.items = [
      (u['first_name'], u) for u in users if u != current_user
    ]
    if self.User_selector.items:
      self.User_selector.selected_value = self.User_selector.items[0][1]
      self.load_chat()

  def load_chat(self):
    receiver = self.User_selector.selected_value
    if receiver:
      self.repeating_panel_1.items = anvil.server.call('get_chat', receiver)

  @handle("User_selector", "change")
  def User_selector_change(self, **event_args):
    self.load_chat()

  def Send_click(self, **event_args):
    message = self.Chat_box.text
    receiver = self.User_selector.selected_value
    if message and receiver:
      anvil.server.call('add_chat', message, receiver)
      self.load_chat()
      self.Chat_box.text = ''

  @handle("search_button", "click")
  def search_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass  # Write Code Here
