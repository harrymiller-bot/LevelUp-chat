import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import datetime

@anvil.server.callable
def find_user(name):
  results = list(app_tables.users.search(first_name=name))
  if results:
    return results[0]
  return None

@anvil.server.callable
def save_contact(contact):
  user = anvil.users.get_user()
  existing = app_tables.contacts.get(User=user, Contact=contact)
  if not existing:
    app_tables.contacts.add_row(User=user, Contact=contact)

@anvil.server.callable
def get_contacts():
  user = anvil.users.get_user()
  rows = app_tables.contacts.search(User=user)
  return [row['Contact'] for row in rows]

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