# messenger.gui.Scaleform.channels.layout runtime API

- Module: messenger.gui.Scaleform.channels.layout
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:11Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.layout

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleLayout", 
    "BattleReplay", 
    "FILL_COLORS", 
    "IBattleChannelView", 
    "IChannelController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LobbyLayout", 
    "LobbyMessageBuilder", 
    "MembersDataProvider", 
    "SystemMessages", 
    "absolute_import", 
    "g_settings", 
    "isBattleChatEnabled"
  ]
}

### messenger.gui.Scaleform.channels.layout.BattleLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_broadcast", 
    "_formatCommand", 
    "_formatMessage", 
    "addCommand", 
    "addMessage", 
    "clear", 
    "getChannel", 
    "getHistory", 
    "getSettings", 
    "isEnabled", 
    "removeView", 
    "sendMessage", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

### messenger.gui.Scaleform.channels.layout.BattleLayout._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout._formatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout._formatMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.FILL_COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### messenger.gui.Scaleform.channels.layout.IBattleChannelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addController", 
    "addMessage", 
    "removeController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.layout.IBattleChannelView.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IBattleChannelView"
}

### messenger.gui.Scaleform.channels.layout.IBattleChannelView.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IBattleChannelView"
}

### messenger.gui.Scaleform.channels.layout.IBattleChannelView.removeController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IBattleChannelView"
}

### messenger.gui.Scaleform.channels.layout.IChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### messenger.gui.Scaleform.channels.layout.IChannelController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.hasUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.hasUntrustedMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.removeMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.sendCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.IChannelController.setMembersDP

- Kind: method
- Signature: (self, membersDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

### messenger.gui.Scaleform.channels.layout.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.channels.layout.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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

### messenger.gui.Scaleform.channels.layout.LobbyLayout._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout._format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout._onModuleDispose

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout._refreshMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.getMemInputText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.removeMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.setMemInputText

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.setMembersDP

- Kind: method
- Signature: (self, membersDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setGroup

- Kind: method
- Signature: (self, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setGuiType

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setTime

- Kind: method
- Signature: (self, time_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

### messenger.gui.Scaleform.channels.layout.MembersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "buildList", 
    "collection", 
    "emptyItem", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### messenger.gui.Scaleform.channels.layout.MembersDataProvider.buildList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.MembersDataProvider"
}

### messenger.gui.Scaleform.channels.layout.MembersDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.layout.MembersDataProvider"
}

### messenger.gui.Scaleform.channels.layout.MembersDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.layout.MembersDataProvider"
}

### messenger.gui.Scaleform.channels.layout.isBattleChatEnabled

- Kind: function
- Signature: (common=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout._formatMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.BattleLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout — INHERITS → messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.FILL_COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.IBattleChannelView — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IBattleChannelView.addController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IBattleChannelView — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IBattleChannelView.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IBattleChannelView — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IBattleChannelView.removeController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IBattleChannelView — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.hasUnreadMessages (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.hasUntrustedMembers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.join (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.IChannelController.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController — INHERITS → messenger.gui.interfaces.IEntityController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout._onModuleDispose (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout._refreshMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.getMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.setMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout — INHERITS → messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.build (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.getGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.getGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setName (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setTime (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.MembersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.MembersDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.MembersDataProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.layout.MembersDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.MembersDataProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.layout.MembersDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.channels.layout.MembersDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout — IMPORTS → BattleReplay (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.layout — IMPORTS → gui.SystemMessages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:11Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 80 relationships.
