import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import datetime

@anvil.server.callable
def get_users():
  return app_tables.users.search()

@anvil.server.callable
def add_chat(Message, Receiver):
  user = anvil.users.get_user()
  app_tables.chat.add_row(
    Sender=user,
    Receiver=Receiver,
    Message=Message,
    Time_Of_Chat=datetime.datetime.now()
  )

@anvil.server.callable
def get_chat(Receiver):
  user = anvil.users.get_user()
  return app_tables.chat.search(
    tables.order_by("Time_Of_Chat", ascending=True),
    q.any_of(
      q.all_of(Sender=user, Receiver=Receiver),
      q.all_of(Sender=Receiver, Receiver=user)
    )
  )