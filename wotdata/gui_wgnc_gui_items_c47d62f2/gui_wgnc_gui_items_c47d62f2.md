# gui.wgnc.gui_items runtime API

- Module: gui.wgnc.gui_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:43Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.wgnc.gui_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BrowserItem", 
    "ClientLogic", 
    "ClosePollWindowFromPopUp", 
    "EVENT_BUS_SCOPE", 
    "GUIHolder", 
    "IPromoController", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "PollItem", 
    "PopUpItem", 
    "PromoLogSourceType", 
    "ReprInjector", 
    "SequenceIDGenerator", 
    "ValidationError", 
    "WGNCShowItemEvent", 
    "WGNC_GUI_INVALID_SEQS", 
    "WGNC_GUI_TYPE", 
    "WindowItem", 
    "_ButtonData", 
    "_GUIItem", 
    "_idGen", 
    "convertToLocalBG", 
    "convertToLocalIcon", 
    "dependency", 
    "g_eventBus", 
    "g_wgncEvents", 
    "namedtuple", 
    "partial"
  ]
}

### gui.wgnc.gui_items.BrowserItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BrowserItem__closeCallbacks", 
    "_BrowserItem__handleActions", 
    "_CLOSE_CALLBACK_KEY", 
    "_handlers", 
    "getHandlers", 
    "getType", 
    "promoCtrl", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.gui_items._GUIItem"
  ]
}

### gui.wgnc.gui_items.BrowserItem._BrowserItem__handleActions

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.BrowserItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.BrowserItem.getHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.BrowserItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.BrowserItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.BrowserItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.BrowserItem.show

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.BrowserItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.ClientLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_seq", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.gui_items.ClientLogic.process

- Kind: method
- Signature: (self, actor, notID, actions, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.ClientLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "actor", 
      "notID", 
      "actions", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/client.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.ClosePollWindowFromPopUp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_target", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.gui_items.ClosePollWindowFromPopUp.process

- Kind: method
- Signature: (self, actor, notID, actions, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.ClosePollWindowFromPopUp", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "actor", 
      "notID", 
      "actions", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/client.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.gui_items.GUIHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GUIHolder__items", 
    "all", 
    "clear", 
    "closeItem", 
    "getClientLogic", 
    "getItemByName", 
    "getItemByType", 
    "getItemsNames", 
    "hasItemType", 
    "showItem", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.gui_items.GUIHolder.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.closeItem

- Kind: method
- Signature: (self, notID, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.getClientLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.getItemByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.getItemByType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.getItemsNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.hasItemType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.showItem

- Kind: method
- Signature: (self, notID, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.GUIHolder.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.GUIHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionsHolder"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.wgnc.gui_items.IPromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items.IPromoController"
}

### gui.wgnc.gui_items.IPromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "url", 
      "closeCallback", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.gui_items.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.gui_items.PollItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "close", 
    "getClientLogic", 
    "getType", 
    "show", 
    "validate"
  ], 
  "bases": [
    "gui.wgnc.gui_items.WindowItem"
  ]
}

### gui.wgnc.gui_items.PollItem.close

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PollItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PollItem.getClientLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PollItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PollItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PollItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PollItem.show

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PollItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PollItem.validate

- Kind: method
- Signature: (self, actionsHolder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PollItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionsHolder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_bg", 
    "_group", 
    "_icon", 
    "_isNotify", 
    "_priority", 
    "getBG", 
    "getGroup", 
    "getIcon", 
    "getLocalBG", 
    "getLocalIcon", 
    "getPriority", 
    "getType", 
    "hideButtons", 
    "isNotify"
  ], 
  "bases": [
    "gui.wgnc.gui_items._GUIItem"
  ]
}

### gui.wgnc.gui_items.PopUpItem.getBG

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem.getLocalBG

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem.getLocalIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem.hideButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PopUpItem.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.PopUpItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.PromoLogSourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgnc.gui_items.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.gui_items.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.gui_items.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator"
}

### gui.wgnc.gui_items.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items.SequenceIDGenerator"
}

### gui.wgnc.gui_items.ValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.wgnc.gui_items.WGNCShowItemEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CLOSE_POLL_WINDOW", 
    "SHOW_BASIC_WINDOW", 
    "SHOW_POLL_WINDOW", 
    "getNotID", 
    "getTarget"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.wgnc.gui_items.WGNCShowItemEvent.getNotID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.WGNCShowItemEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.WGNCShowItemEvent.getTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.WGNCShowItemEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.WGNC_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BASIC_WINDOW", 
    "BROWSER", 
    "COMPLEX_WINDOW", 
    "POP_UP", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.gui_items.WindowItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_modal", 
    "getType", 
    "isModal", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.gui_items._GUIItem"
  ]
}

### gui.wgnc.gui_items.WindowItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.WindowItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.WindowItem.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.WindowItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.WindowItem.show

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items.WindowItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._ButtonData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ButtonData(label, action, visible, focused)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "action", 
    "focused", 
    "label", 
    "visible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.wgnc.gui_items._ButtonData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._ButtonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._ButtonData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ButtonData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._ButtonData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._ButtonData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ButtonData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._ButtonData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.wgnc.gui_items._ButtonData.action

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

### gui.wgnc.gui_items._ButtonData.focused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

### gui.wgnc.gui_items._ButtonData.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

### gui.wgnc.gui_items._ButtonData.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.gui_items._ButtonData"
}

### gui.wgnc.gui_items._GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_body", 
    "_buttons", 
    "_hidden", 
    "_name", 
    "_note", 
    "_topic", 
    "close", 
    "getBody", 
    "getButtons", 
    "getButtonsMap", 
    "getCancelButton", 
    "getClientLogic", 
    "getName", 
    "getNote", 
    "getSubmitButton", 
    "getTopic", 
    "getType", 
    "hideButtons", 
    "isHidden", 
    "setHidden", 
    "setNote", 
    "show", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.gui_items._GUIItem.close

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getButtonsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getCancelButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getClientLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getNote

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getSubmitButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getTopic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.hideButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.setHidden

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.setNote

- Kind: method
- Signature: (self, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "note"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.show

- Kind: method
- Signature: (self, notID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._GUIItem.validate

- Kind: method
- Signature: (self, actionsHolder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.gui_items._GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionsHolder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/gui_items.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items._idGen

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

### gui.wgnc.gui_items.convertToLocalBG

- Kind: function
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/settings.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.convertToLocalIcon

- Kind: function
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/settings.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.gui_items.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.gui_items.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgnc.gui_items.BrowserItem — DECLARES_METHOD → gui.wgnc.gui_items.BrowserItem._BrowserItem__handleActions (Runtime class dictionary)
- gui.wgnc.gui_items.BrowserItem — DECLARES_METHOD → gui.wgnc.gui_items.BrowserItem.getHandlers (Runtime class dictionary)
- gui.wgnc.gui_items.BrowserItem — DECLARES_METHOD → gui.wgnc.gui_items.BrowserItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items.BrowserItem — DECLARES_METHOD → gui.wgnc.gui_items.BrowserItem.show (Runtime class dictionary)
- gui.wgnc.gui_items.BrowserItem — INHERITS → gui.wgnc.gui_items._GUIItem (Runtime class __bases__)
- gui.wgnc.gui_items.ClientLogic — DECLARES_METHOD → gui.wgnc.gui_items.ClientLogic.process (Runtime class dictionary)
- gui.wgnc.gui_items.ClientLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.ClosePollWindowFromPopUp — DECLARES_METHOD → gui.wgnc.gui_items.ClosePollWindowFromPopUp.process (Runtime class dictionary)
- gui.wgnc.gui_items.ClosePollWindowFromPopUp — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.all (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.clear (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.closeItem (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.getClientLogic (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.getItemByName (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.getItemByType (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.getItemsNames (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.hasItemType (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.showItem (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — DECLARES_METHOD → gui.wgnc.gui_items.GUIHolder.validate (Runtime class dictionary)
- gui.wgnc.gui_items.GUIHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.getPromoCount (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.isActive (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.showFieldPost (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.showPromo (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_METHOD → gui.wgnc.gui_items.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.wgnc.gui_items.IPromoController — DECLARES_PROPERTY → gui.wgnc.gui_items.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.wgnc.gui_items.IPromoController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.gui_items.PollItem — DECLARES_METHOD → gui.wgnc.gui_items.PollItem.close (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem — DECLARES_METHOD → gui.wgnc.gui_items.PollItem.getClientLogic (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem — DECLARES_METHOD → gui.wgnc.gui_items.PollItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem — DECLARES_METHOD → gui.wgnc.gui_items.PollItem.show (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem — DECLARES_METHOD → gui.wgnc.gui_items.PollItem.validate (Runtime class dictionary)
- gui.wgnc.gui_items.PollItem — INHERITS → gui.wgnc.gui_items.WindowItem (Runtime class __bases__)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.getBG (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.getGroup (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.getIcon (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.getLocalBG (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.getLocalIcon (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.getPriority (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.hideButtons (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — DECLARES_METHOD → gui.wgnc.gui_items.PopUpItem.isNotify (Runtime class dictionary)
- gui.wgnc.gui_items.PopUpItem — INHERITS → gui.wgnc.gui_items._GUIItem (Runtime class __bases__)
- gui.wgnc.gui_items.PromoLogSourceType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgnc.gui_items.ReprInjector — DECLARES_METHOD → gui.wgnc.gui_items.ReprInjector.simple (Runtime class dictionary)
- gui.wgnc.gui_items.ReprInjector — DECLARES_METHOD → gui.wgnc.gui_items.ReprInjector.withParent (Runtime class dictionary)
- gui.wgnc.gui_items.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.SequenceIDGenerator — DECLARES_METHOD → gui.wgnc.gui_items.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.wgnc.gui_items.SequenceIDGenerator — DECLARES_METHOD → gui.wgnc.gui_items.SequenceIDGenerator.max (Runtime class dictionary)
- gui.wgnc.gui_items.SequenceIDGenerator — DECLARES_METHOD → gui.wgnc.gui_items.SequenceIDGenerator.next (Runtime class dictionary)
- gui.wgnc.gui_items.SequenceIDGenerator — DECLARES_PROPERTY → gui.wgnc.gui_items.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.wgnc.gui_items.SequenceIDGenerator — DECLARES_PROPERTY → gui.wgnc.gui_items.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.wgnc.gui_items.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.gui_items.WGNCShowItemEvent — DECLARES_METHOD → gui.wgnc.gui_items.WGNCShowItemEvent.getNotID (Runtime class dictionary)
- gui.wgnc.gui_items.WGNCShowItemEvent — DECLARES_METHOD → gui.wgnc.gui_items.WGNCShowItemEvent.getTarget (Runtime class dictionary)
- gui.wgnc.gui_items.WGNCShowItemEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.wgnc.gui_items.WGNC_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.WindowItem — DECLARES_METHOD → gui.wgnc.gui_items.WindowItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items.WindowItem — DECLARES_METHOD → gui.wgnc.gui_items.WindowItem.isModal (Runtime class dictionary)
- gui.wgnc.gui_items.WindowItem — DECLARES_METHOD → gui.wgnc.gui_items.WindowItem.show (Runtime class dictionary)
- gui.wgnc.gui_items.WindowItem — INHERITS → gui.wgnc.gui_items._GUIItem (Runtime class __bases__)
- gui.wgnc.gui_items._ButtonData — DECLARES_METHOD → gui.wgnc.gui_items._ButtonData._asdict (Runtime class dictionary)
- gui.wgnc.gui_items._ButtonData — DECLARES_METHOD → gui.wgnc.gui_items._ButtonData._make (Runtime class dictionary)
- gui.wgnc.gui_items._ButtonData — DECLARES_METHOD → gui.wgnc.gui_items._ButtonData._replace (Runtime class dictionary)
- gui.wgnc.gui_items._ButtonData — DECLARES_PROPERTY → gui.wgnc.gui_items._ButtonData.action (Runtime property descriptor)
- gui.wgnc.gui_items._ButtonData — DECLARES_PROPERTY → gui.wgnc.gui_items._ButtonData.focused (Runtime property descriptor)
- gui.wgnc.gui_items._ButtonData — DECLARES_PROPERTY → gui.wgnc.gui_items._ButtonData.label (Runtime property descriptor)
- gui.wgnc.gui_items._ButtonData — DECLARES_PROPERTY → gui.wgnc.gui_items._ButtonData.visible (Runtime property descriptor)
- gui.wgnc.gui_items._ButtonData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.close (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getBody (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getButtons (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getButtonsMap (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getCancelButton (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getClientLogic (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getName (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getNote (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getSubmitButton (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getTopic (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.getType (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.hideButtons (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.isHidden (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.setHidden (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.setNote (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.show (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — DECLARES_METHOD → gui.wgnc.gui_items._GUIItem.validate (Runtime class dictionary)
- gui.wgnc.gui_items._GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.gui_items — EXPOSES_RUNTIME_INSTANCE → ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- gui.wgnc.gui_items — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:43Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 98 relationships.
