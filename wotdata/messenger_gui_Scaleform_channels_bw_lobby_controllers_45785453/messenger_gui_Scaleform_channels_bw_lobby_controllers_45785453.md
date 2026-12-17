# messenger.gui.Scaleform.channels.bw.lobby_controllers runtime API

- Module: messenger.gui.Scaleform.channels.bw.lobby_controllers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:26Z
- Symbols: 108
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.bw.lobby_controllers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AutoInviteEvent", 
    "AutoInviteTextFormatter", 
    "BSLazyChannelController", 
    "BigWorld", 
    "CHAT_MEMBER_GROUP", 
    "EVENT_BUS_SCOPE", 
    "LOG_DEBUG", 
    "LazyChannelController", 
    "LobbyChannelController", 
    "LobbyLayout", 
    "MessengerEvent", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "UsersStorage", 
    "_ChannelController", 
    "absolute_import", 
    "constants", 
    "cooldown", 
    "events_dispatcher", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_prbLoader", 
    "g_settings", 
    "isCurrentPlayer", 
    "proto_getter"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "INVITE_RECEIVED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getNote", 
    "getText", 
    "prbAutoInvites", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.getNote

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.getText

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.prbAutoInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter"
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter"
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "NOTIFICATION_ICON", 
    "NOTIFICATION_ICON_DEFAULT", 
    "_BSLazyChannelController__addNotification", 
    "_BSLazyChannelController__handleAutoInviteReceived", 
    "_addListeners", 
    "_removeListeners", 
    "clear", 
    "getHistory"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._BSLazyChannelController__addNotification

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._BSLazyChannelController__handleAutoInviteReceived

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LOG_DEBUG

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

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LazyChannelController__EXIT_DELAY", 
    "_LazyChannelController__clearExitCallback", 
    "_LazyChannelController__exitFromLazyChannel", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "activate", 
    "addMessage", 
    "deactivate", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._LazyChannelController__clearExitCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._LazyChannelController__exitFromLazyChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LobbyChannelController__me_onUserActionReceived", 
    "_LobbyChannelController__me_onUsersReceived", 
    "_addListeners", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_onConnectStateChanged", 
    "_removeListeners"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._onConnectStateChanged

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_addListeners", 
    "_broadcast", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_format", 
    "_onModuleDispose", 
    "_refreshMembersDP", 
    "_removeListeners", 
    "activate", 
    "addCommand", 
    "addMessage", 
    "clear", 
    "deactivate", 
    "fireDestroyEvent", 
    "fireInitEvent", 
    "getChannel", 
    "getHistory", 
    "getMemInputText", 
    "isJoined", 
    "removeMembersDP", 
    "removeView", 
    "sendMessage", 
    "setHistory", 
    "setMemInputText", 
    "setMembersDP", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._onModuleDispose

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._refreshMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getMemInputText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.removeMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setMemInputText

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setMembersDP

- Kind: method
- Signature: (self, membersDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "membersDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/layout.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerEvent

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

### messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.PROTO_TYPE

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

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_addListeners", 
    "_broadcast", 
    "_format", 
    "_onConnectStateChanged", 
    "_onMembersListChanged", 
    "_removeListeners", 
    "canSendMessage", 
    "exit", 
    "join", 
    "proto", 
    "proto_v2", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.layout.LobbyLayout"
  ]
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._onConnectStateChanged

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._onMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.isCurrentPlayer

- Kind: function
- Signature: (userID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "userID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/player_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter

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

### messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter", 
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

- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.getNote (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.getText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.prbAutoInvites (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.prbDispatcher (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter — INHERITS → gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._BSLazyChannelController__addNotification (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._BSLazyChannelController__handleAutoInviteReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController — INHERITS → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._LazyChannelController__clearExitCallback (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._LazyChannelController__exitFromLazyChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController — INHERITS → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUsersReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController — INHERITS → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._onModuleDispose (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._refreshMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout — INHERITS → messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._onMembersListChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.join (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController — INHERITS → messenger.gui.Scaleform.channels.layout.LobbyLayout (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.lobby_controllers — IMPORTS → constants (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.lobby_controllers — IMPORTS → messenger.gui.events_dispatcher (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.lobby_controllers — IMPORTS → messenger.proto.bw.cooldown (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:26Z | runtime_introspection | Read-only REPL inventory: 108 symbols and 109 relationships.
