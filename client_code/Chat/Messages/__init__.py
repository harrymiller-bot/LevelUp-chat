from ._anvil_designer import MessagesTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class Messages(MessagesTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    super().__init__(**properties)
    user = anvil.users.get_user()
    # Any code you write here will run before the form opens.
    self.Message.text = self.item['Message']
    self.Sender.text = user['first_name']
    self.Date.text = self.item['Time_Of_Chat'].strftime('%d/%m/%Y')