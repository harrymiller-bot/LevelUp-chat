from ._anvil_designer import Home_pageTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users

class Home_page(Home_pageTemplate):
  def __init__(self, **properties):
    super().__init__(**properties)
    self.set_active_link()  # 👈 Call it so it runs when the form opens

  def set_active_link(self):
    logged_in = anvil.users.get_user() is not None
    self.Tutorial_1.visible = not logged_in
    self.Tutorial_2.visible = logged_in