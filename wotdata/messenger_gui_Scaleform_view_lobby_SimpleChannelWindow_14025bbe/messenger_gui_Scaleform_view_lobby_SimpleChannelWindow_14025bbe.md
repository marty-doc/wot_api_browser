# messenger.gui.Scaleform.view.lobby.SimpleChannelWindow runtime API

- Module: messenger.gui.Scaleform.view.lobby.SimpleChannelWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:12Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ChannelWindowEvent", 
    "ChannelWindowMeta", 
    "EVENT_BUS_SCOPE", 
    "FocusEvent", 
    "LobbyEntry", 
    "MESSENGER_SCOPE", 
    "MESSENGER_VIEW_ALIAS", 
    "MessengerEntry", 
    "PROTO_TYPE", 
    "R", 
    "SFViewLoadParams", 
    "SimpleChannelWindow", 
    "TARGET_ID", 
    "absolute_import", 
    "backport", 
    "channelsCtrlProperty", 
    "events", 
    "g_windowsStoredData", 
    "proto_getter"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ON_WINDOW_MINIMIZE", 
    "ON_WINDOW_POPULATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setCloseEnabledS", 
    "as_setTitleS", 
    "showFAQWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.as_setCloseEnabledS

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelWindowMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.FocusEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_LobbyEntry__handleLazyChannelCtlDestroyed", 
    "_LobbyEntry__handleLazyChannelCtlInited", 
    "_LobbyEntry__handleLobbyChannelCtlDestroyed", 
    "_LobbyEntry__handleLobbyChannelCtlInited", 
    "_LobbyEntry__handlePrbChannelControllerInited", 
    "_LobbyEntry__handleRqActivateChannel", 
    "_LobbyEntry__handleRqDeactivateChannel", 
    "_LobbyEntry__handleRqExitFromChannel", 
    "_LobbyEntry__me_onChannelInfoUpdated", 
    "_LobbyEntry__me_onCommandReceived", 
    "_LobbyEntry__me_onConnectingToSecureChannel", 
    "_LobbyEntry__me_onErrorReceived", 
    "_LobbyEntry__me_onHistoryReceived", 
    "_LobbyEntry__me_onMessageReceived", 
    "_LobbyEntry__me_onPlayerEnterChannelByAction", 
    "_LobbyEntry__me_onUserActionReceived", 
    "_LobbyEntry__setView4Ctrl", 
    "addClientMessage", 
    "carouselHandler", 
    "channelsCtrl", 
    "channelsStorage", 
    "clear", 
    "close", 
    "init", 
    "show"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqActivateChannel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqDeactivateChannel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqExitFromChannel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onCommandReceived

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onErrorReceived

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onHistoryReceived

- Kind: method
- Signature: (self, history, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "history", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onMessageReceived

- Kind: method
- Signature: (self, message, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onUserActionReceived

- Kind: method
- Signature: (self, action, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "action", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__setView4Ctrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.addClientMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.carouselHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.close

- Kind: method
- Signature: (self, nextScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nextScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/lobby_entry.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.MESSENGER_VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.PROTO_TYPE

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

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_SimpleChannelWindow__ce_onChannelInfoUpdated", 
    "_SimpleChannelWindow__ce_onConnectStateChanged", 
    "_SimpleChannelWindow__checkConnectStatus", 
    "_SimpleChannelWindow__setInitialGeometry", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "channelsCtrl", 
    "chat", 
    "getChannelID", 
    "getClientID", 
    "getProtoType", 
    "onFocusIn", 
    "onWindowClose", 
    "onWindowMinimize", 
    "proto", 
    "showFAQWindow"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onChannelInfoUpdated

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onConnectStateChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__checkConnectStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__setInitialGeometry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.chat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getChannelID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.showFAQWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.TARGET_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.channelsCtrlProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.g_windowsStoredData

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_WindowsStoredDataManager__targetMask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_WindowsStoredDataManager__isStarted", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_WindowsStoredDataManager__storedData", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__supported", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_WindowsStoredDataManager__trustedCriteria", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__loader", 
      "type": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
    }
  ], 
  "class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter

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

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter", 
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

- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.as_setCloseEnabledS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.as_setTitleS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.showFAQWindow (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.FocusEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqActivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqDeactivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqExitFromChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onCommandReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onErrorReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onHistoryReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onMessageReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__setView4Ctrl (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.carouselHandler (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry — INHERITS → messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.MESSENGER_VIEW_ALIAS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams.uiImpl (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onChannelInfoUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__checkConnectStatus (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__setInitialGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._onRegisterFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getChannelID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getClientID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getProtoType (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onFocusIn (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onWindowClose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onWindowMinimize (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.showFAQWindow (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — DECLARES_PROPERTY → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.chat (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow — INHERITS → messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.TARGET_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.channelsCtrlProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow — IMPORTS → gui.shared.events (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:12Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 62 relationships.
