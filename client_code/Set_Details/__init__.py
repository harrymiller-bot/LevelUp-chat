#from ._anvil_designer import Set_DetailsTemplate
#from anvil import *
#import anvil.server
#import anvil.tables as tables
#import anvil.tables.query as q
#import anvil.users
#from ..Account import Account
#from anvil.tables import app_tables
from ._anvil_designer import Set_DetailsTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
import anvil.users
from anvil.tables import app_tables



class Set_Details(Set_DetailsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.

  @handle("button_save", "click")
  def button_save_click(self, **event_args):

    if self.text_box_first_name.text == "":
      self.label_error.text = "First name cannot be blank"
      self.label_error.visible = True
      return

    if self.text_box_last_name.text == "":
      self.label_error.text = "Last name cannot be blank"
      self.label_error.visible = True
      return

    self.label_error.visible = False
    anvil.server.call("update_user", 
                      self.text_box_first_name.text, 
                      self.text_box_last_name.text)

    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(Account())