import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import datetime

@anvil.server.callable
def add_chat(Message):
  user = anvil.users.get_user()
  app_tables.chat.add_row(
    Sender=user,
    Message=Message,
    Time_Of_Chat=datetime.datetime.now()
  )

@anvil.server.callable
def get_chat():
  return app_tables.chat.search(
    tables.order_by("Time_Of_Chat", ascending=True)
  )