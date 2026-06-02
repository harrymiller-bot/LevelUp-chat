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
    self.load_contacts()

  def load_contacts(self):
    contacts = anvil.server.call('get_contacts')
    self.added_users = list(contacts)
    self.User_selector.items = [(u['first_name'], u) for u in self.added_users]
    if self.User_selector.items:
      self.User_selector.selected_value = self.User_selector.items[0][1]
      self.load_chat()

  def search_button_click(self, **event_args):
    name = self.First_Name_search.text.strip()
    if not name:
      return
    result = anvil.server.call('find_user', name)
    if not result:
      alert('No user found with that name.')
      return
    current_user = anvil.users.get_user()
    if result == current_user:
      alert('You cannot add yourself.')
      return
    if any(u == result for u in self.added_users):
      alert('This user is already in your list.')
      self.User_selector.selected_value = result
      self.load_chat()
      return
    self.added_users.append(result)
    self.User_selector.items = [(u['first_name'], u) for u in self.added_users]
    self.User_selector.selected_value = result
    self.First_Name_search.text = ""
    anvil.server.call('save_contact', result)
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