# messenger.gui.gameface.channels.GFChannelController runtime API

- Module: messenger.gui.gameface.channels.GFChannelController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:19Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### messenger.gui.gameface.channels.GFChannelController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GFChannelController", 
    "IChannelController", 
    "LobbyMessageBuilder", 
    "MESSENGER_LIMITS", 
    "MessengerEvent", 
    "PROTO_TYPE", 
    "SystemMessages", 
    "UnitMessageVO", 
    "_logger", 
    "absolute_import", 
    "basestring", 
    "copy", 
    "g_eventBus", 
    "getBroadcastIsInCoolDownMessage", 
    "logging", 
    "proto_getter", 
    "typing"
  ]
}

### messenger.gui.gameface.channels.GFChannelController.EVENT_BUS_SCOPE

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

### messenger.gui.gameface.channels.GFChannelController.GFChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_GFChannelController__addMessageToView", 
    "_GFChannelController__formatText", 
    "_GFChannelController__notifyViews", 
    "_addListeners", 
    "_broadcast", 
    "_fireInitEvent", 
    "_getChat", 
    "_onConnectStateChanged", 
    "_removeListeners", 
    "addMessage", 
    "addToSubscribedList", 
    "canSendMessage", 
    "clear", 
    "deactivate", 
    "fireInitEvent", 
    "getChannel", 
    "getClientID", 
    "getHistory", 
    "getSubscribedViews", 
    "proto", 
    "removeFromSubscribedList", 
    "removeView", 
    "sendCommand", 
    "sendMessage", 
    "setHistory"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._GFChannelController__addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isHistoryMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._GFChannelController__formatText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._GFChannelController__notifyViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._getChat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._onConnectStateChanged

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "doFormatting", 
      "isHistoryMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.addToSubscribedList

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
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
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.getSubscribedViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.removeFromSubscribedList

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.sendCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.GFChannelController.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.GFChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/channels/GFChannelController.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.IChannelController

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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.hasUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.hasUntrustedMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.removeMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.sendCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.IChannelController.setMembersDP

- Kind: method
- Signature: (self, membersDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.IChannelController", 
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

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "build", 
    "getGroup", 
    "getGuiType", 
    "lobbyContext", 
    "setGroup", 
    "setGuiType", 
    "setName", 
    "setText", 
    "setTime", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setGroup

- Kind: method
- Signature: (self, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setGuiType

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "nickName", 
      "clanAbbrev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setTime

- Kind: method
- Signature: (self, time_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/chat_message.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.MESSENGER_LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

### messenger.gui.gameface.channels.GFChannelController.MessengerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_CHANNEL_CTRL_DESTROY", 
    "BATTLE_CHANNEL_CTRL_INITED", 
    "LAZY_CHANNEL_CTRL_DESTROYED", 
    "LAZY_CHANNEL_CTRL_INITED", 
    "LOBBY_CHANNEL_CTRL_DESTROYED", 
    "LOBBY_CHANNEL_CTRL_INITED", 
    "PRB_CHANNEL_CTRL_DESTROYED", 
    "PRB_CHANNEL_CTRL_INITED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### messenger.gui.gameface.channels.GFChannelController.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.gameface.channels.GFChannelController.UnitMessageVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers._MessageVO"
  ]
}

### messenger.gui.gameface.channels.GFChannelController._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### messenger.gui.gameface.channels.GFChannelController.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.gameface.channels.GFChannelController.getBroadcastIsInCoolDownMessage

- Kind: function
- Signature: (coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/users_messages.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.channels.GFChannelController.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### messenger.gui.gameface.channels.GFChannelController.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.channels.GFChannelController.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- messenger.gui.gameface.channels.GFChannelController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._GFChannelController__addMessageToView (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._GFChannelController__formatText (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._GFChannelController__notifyViews (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._addListeners (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._broadcast (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._getChat (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.addMessage (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.addToSubscribedList (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.clear (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.deactivate (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.fireInitEvent (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.getChannel (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.getClientID (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.getHistory (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.getSubscribedViews (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.removeFromSubscribedList (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.removeView (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.sendMessage (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.GFChannelController.setHistory (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.GFChannelController — INHERITS → messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.activate (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.addCommand (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.addMessage (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.deactivate (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.exit (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.getChannel (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.getHistory (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.hasUnreadMessages (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.hasUntrustedMembers (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.isJoined (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.join (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.removeMembersDP (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.sendMessage (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.setHistory (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.IChannelController.setMembersDP (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.IChannelController — INHERITS → messenger.gui.interfaces.IEntityController (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.build (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.getGroup (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.getGuiType (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setGroup (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setGuiType (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setName (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setText (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder.setTime (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.LobbyMessageBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController.MessengerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController.UnitMessageVO — INHERITS → messenger.proto.bw_chat2.wrappers._MessageVO (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController.proto_getter — DECLARES_METHOD → messenger.gui.gameface.channels.GFChannelController.proto_getter.get (Runtime class dictionary)
- messenger.gui.gameface.channels.GFChannelController.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.gameface.channels.GFChannelController — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.gui.gameface.channels.GFChannelController — IMPORTS → copy (Runtime module namespace reference)
- messenger.gui.gameface.channels.GFChannelController — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- messenger.gui.gameface.channels.GFChannelController — IMPORTS → logging (Runtime module namespace reference)
- messenger.gui.gameface.channels.GFChannelController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:19Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 65 relationships.
