from ._anvil_designer import HomeTemplate
from anvil import *
from ..Chat import Chat
from ..Incoming_requests import Incoming_requests
from ..Home import Home
from ..Find_people import Find_people
from ..Sign_up import Sign_up
from ..Account import Account
from ..Login import Login
from ..Logout import Logout


class Home(HomeTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.breadcrumb_stem = self.label_title.text

    # Any code you write here will run before the form opens.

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
    self.content_panel.clear()
    self.content_panel.add_component(Logout())

  @handle("Login", "click")
  def Login_click(self, **event_args):
    self.content_panel.clear()
    self.content_panel.add_component(Login())

  @handle("Sign_up", "click")
  def Sign_up_click(self, **event_args):
    self.content_panel.clear()
    self.content_panel.add_component(Sign_up())

  @handle("Home", "click")
  def Home_click(self, **event_args):
    self.content_panel.clear()
    self.content_panel.add_component(Home())
