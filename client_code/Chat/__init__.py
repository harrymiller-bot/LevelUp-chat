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
    self.added_users = []
    self.User_selector.items = []
    self.Send.set_event_handler('click', self.Send_click)
    self.User_selector.set_event_handler('change', self.User_selector_change)
    self.search_button.set_event_handler('click', self.search_button_click)

  def search_button_click(self, **event_args):
    name = self.First_Name_search.text.strip()
    if not name:
      return
    result = anvil.server.call('find_user', name)
    if not result:
      return
    current_user = anvil.users.get_user()
    if result == current_user:
      return
    if any(u == result for u in self.added_users):
      self.User_selector.selected_value = result
      self.load_chat()
      return
    self.added_users.append(result)
    self.User_selector.items = [(u['first_name'], u) for u in self.added_users]
    self.User_selector.selected_value = result
    self.First_Name_search.text = ""
    self.load_chat()

  def load_chat(self):
    receiver = self.User_selector.selected_value
    if receiver:
      self.repeating_panel_1.items = anvil.server.call('get_chat', receiver)

  def User_selector_change(self, **event_args):
    self.load_chat()

  def Send_click(self, **event_args):
    message = self.Chat_box.text
    receiver = self.User_selector.selected_value
    if message and receiver:
      anvil.server.call('add_chat', message, receiver)
      self.load_chat()
      self.Chat_box.text = ""