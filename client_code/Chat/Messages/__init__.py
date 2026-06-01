from ._anvil_designer import MessagesTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Messages(MessagesTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    self.Message.text = self.item['Message']
    self.Sender.text = self.item['Sender']['first_name']
    self.Date.text = self.item['Time_Of_Chat'].strftime('%d/%m/%Y')