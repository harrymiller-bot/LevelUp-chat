from ._anvil_designer import MainformTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users
from ..Chat import Chat
from ..Incoming_requests import Incoming_requests
from ..Find_people import Find_people
from ..Account import Account
from ..Home_page import Home_page
from ..Set_Details import Set_Details
from ..AddComponent import AddComponent



class Mainform(MainformTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.set_active_link()
    
    # Any code you write here will run before the form opens.
    self.switch_component("home")
  def switch_component(self, state):
    # set state
    if state == "home":
      cmpt = Home_page()
    elif state == "account":
      cmpt = Account()
    elif state == "add":
      cmpt = AddComponent()
    elif state == "details":
      cmpt = Set_Details()
    self.content_panel.clear()
    self.content_panel.add_component(cmpt)
  def set_active_link(self):
    self.Sign_up.visible = not anvil.users.get_user()
    self.Login.visible = not anvil.users.get_user()
    self.Account.visible = anvil.users.get_user()
    self.Logout.visible = anvil.users.get_user()



  @handle("Chat", "click")
  def Chat_click(self, **event_args):
    self.content_panel.clear()
    self.content_panel.add_component(Chat())

  @handle("Find_people", "click")
  def Find_people_click(self, **event_args):
    self.content_panel.clear()
    self.content_panel.add_component(Find_people())    

  @handle("Incoming_requests", "click")
  def Incoming_requests_click(self, **event_args):
    self.content_panel.clear()
    self.content_panel.add_component(Incoming_requests())  

  @handle("Account", "click")
  def Account_click(self, **event_args):
    self.content_panel.clear()
    self.content_panel.add_component(Account())

  @handle("Logout", "click")
  def Logout_click(self, **event_args):
    anvil.users.logout()
    self.content_panel.clear()
    self.content_panel.add_component(Home_page())
    self.set_active_link()

  @handle("Login", "click")
  def Login_click(self, **event_args):
    anvil.users.login_with_form(allow_cancel=True)
    self.content_panel.clear()
    self.content_panel.add_component(Home_page())
    self.set_active_link()

  @handle("Sign_up", "click")
  def Sign_up_click(self, **event_args):
    anvil.users.signup_with_form(allow_cancel=True)
    self.content_panel.clear()
    self.content_panel.add_component(Set_Details())
    self.set_active_link()

  @handle("Home", "click")
  def Home_click(self, **event_args):
    self.content_panel.clear()
    self.content_panel.add_component(Home_page())
