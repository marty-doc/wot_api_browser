# messenger.gui.interfaces runtime API

- Module: messenger.gui.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:21Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### messenger.gui.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FILL_COLORS", 
    "IBattleChannelView", 
    "IChannelController", 
    "IControllerFactory", 
    "IControllersCollection", 
    "IEntityController", 
    "IGUIEntry", 
    "IGUIEntryDecorator", 
    "absolute_import"
  ]
}

### messenger.gui.interfaces.FILL_COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BLACK", 
    "BROWN", 
    "GREEN", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.interfaces.IBattleChannelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addController", 
    "addMessage", 
    "removeController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.interfaces.IBattleChannelView.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IBattleChannelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IBattleChannelView.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IBattleChannelView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "text", 
      "fillColor", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "black", 
      "0"
    ], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IBattleChannelView.removeController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IBattleChannelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "activate", 
    "addCommand", 
    "addMessage", 
    "canSendMessage", 
    "deactivate", 
    "exit", 
    "getChannel", 
    "getHistory", 
    "hasUnreadMessages", 
    "hasUntrustedMembers", 
    "isEnabled", 
    "isJoined", 
    "join", 
    "removeMembersDP", 
    "sendCommand", 
    "sendMessage", 
    "setHistory", 
    "setMembersDP"
  ], 
  "bases": [
    "messenger.gui.interfaces.IEntityController"
  ]
}

### messenger.gui.interfaces.IChannelController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "doFormatting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryClosing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.hasUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.hasUntrustedMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.removeMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.sendCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IChannelController.setMembersDP

- Kind: method
- Signature: (self, membersDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "membersDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IControllerFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "factory", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.interfaces.IControllerFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IControllerFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IControllerFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IControllerFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IControllerFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IControllerFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IControllersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getController", 
    "getControllerByCriteria", 
    "getControllersIterator", 
    "hasController", 
    "removeControllers"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

### messenger.gui.interfaces.IControllersCollection.getController

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IControllersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IControllersCollection.getControllerByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IControllersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IControllersCollection.getControllersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IControllersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IControllersCollection.hasController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IControllersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IControllersCollection.removeControllers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IControllersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IEntityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "removeView", 
    "setView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.interfaces.IEntityController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IEntityController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IEntityController.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IEntityController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IEntityController.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IEntityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.interfaces.IGUIEntry.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isCurrentPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntry.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

### messenger.gui.interfaces.IGUIEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntry.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntry.handleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntry.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntry.invoke

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.gui.interfaces.IGUIEntry.isFocused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntry.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntryDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getEntry", 
    "setEntry", 
    "switch"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

### messenger.gui.interfaces.IGUIEntryDecorator.getEntry

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntryDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntryDecorator.setEntry

- Kind: method
- Signature: (self, scope, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntryDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "entry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.interfaces.IGUIEntryDecorator.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.interfaces.IGUIEntryDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/interfaces.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.interfaces.FILL_COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IBattleChannelView — DECLARES_METHOD → messenger.gui.interfaces.IBattleChannelView.addController (Runtime class dictionary)
- messenger.gui.interfaces.IBattleChannelView — DECLARES_METHOD → messenger.gui.interfaces.IBattleChannelView.addMessage (Runtime class dictionary)
- messenger.gui.interfaces.IBattleChannelView — DECLARES_METHOD → messenger.gui.interfaces.IBattleChannelView.removeController (Runtime class dictionary)
- messenger.gui.interfaces.IBattleChannelView — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.activate (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.addCommand (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.addMessage (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.deactivate (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.exit (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.getChannel (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.getHistory (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.hasUnreadMessages (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.hasUntrustedMembers (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.isJoined (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.join (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.removeMembersDP (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.sendMessage (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.setHistory (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — DECLARES_METHOD → messenger.gui.interfaces.IChannelController.setMembersDP (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController — INHERITS → messenger.gui.interfaces.IEntityController (Runtime class __bases__)
- messenger.gui.interfaces.IControllerFactory — DECLARES_METHOD → messenger.gui.interfaces.IControllerFactory.clear (Runtime class dictionary)
- messenger.gui.interfaces.IControllerFactory — DECLARES_METHOD → messenger.gui.interfaces.IControllerFactory.factory (Runtime class dictionary)
- messenger.gui.interfaces.IControllerFactory — DECLARES_METHOD → messenger.gui.interfaces.IControllerFactory.init (Runtime class dictionary)
- messenger.gui.interfaces.IControllerFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IControllersCollection — DECLARES_METHOD → messenger.gui.interfaces.IControllersCollection.getController (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection — DECLARES_METHOD → messenger.gui.interfaces.IControllersCollection.getControllerByCriteria (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection — DECLARES_METHOD → messenger.gui.interfaces.IControllersCollection.getControllersIterator (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection — DECLARES_METHOD → messenger.gui.interfaces.IControllersCollection.hasController (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection — DECLARES_METHOD → messenger.gui.interfaces.IControllersCollection.removeControllers (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.interfaces.IEntityController — DECLARES_METHOD → messenger.gui.interfaces.IEntityController.clear (Runtime class dictionary)
- messenger.gui.interfaces.IEntityController — DECLARES_METHOD → messenger.gui.interfaces.IEntityController.removeView (Runtime class dictionary)
- messenger.gui.interfaces.IEntityController — DECLARES_METHOD → messenger.gui.interfaces.IEntityController.setView (Runtime class dictionary)
- messenger.gui.interfaces.IEntityController — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IGUIEntryDecorator — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntryDecorator.getEntry (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntryDecorator — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntryDecorator.setEntry (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntryDecorator — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntryDecorator.switch (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntryDecorator — INHERITS → messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.interfaces.IGUIEntry — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntry.clear (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntry.close (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntry.handleKey (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntry.init (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntry.invoke (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntry.isFocused (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry — DECLARES_METHOD → messenger.gui.interfaces.IGUIEntry.show (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry — DECLARES_PROPERTY → messenger.gui.interfaces.IGUIEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.interfaces.IGUIEntry — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:21Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 52 relationships.
