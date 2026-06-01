import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

@anvil.server.callable
def add_chat(Sender, Message, date):
  user = anvil.users.get_user()

  app_tables.chat.add_row(Sender= user,
                                 Message=Message,
                                 date=date,)

@anvil.server.callable
def get_chat():

  return app_tables.chat.search()
