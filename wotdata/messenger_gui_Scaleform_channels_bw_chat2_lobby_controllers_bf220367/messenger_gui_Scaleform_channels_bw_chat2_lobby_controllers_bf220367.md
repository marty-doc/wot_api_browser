# messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers runtime API

- Module: messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:30Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BWMemberEntity", 
    "EVENT_BUS_SCOPE", 
    "ILegacyListener", 
    "LobbyChannelController", 
    "LobbyLayout", 
    "MESSENGER_LIMITS", 
    "MessengerEvent", 
    "PREBATTLE_ROSTER", 
    "PROTO_TYPE", 
    "TrainingChannelController", 
    "UnitChannelController", 
    "absolute_import", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getBroadcastIsInCoolDownMessage", 
    "proto_getter"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDatabaseID", 
    "getProtoType"
  ], 
  "bases": [
    "messenger.proto.entities.MemberEntity"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "actorInfo", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "propertyName", 
      "propertyValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters", 
      "full"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "team1State", 
      "team2State"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LobbyChannelController__me_onUserActionReceived", 
    "_LobbyChannelController__me_onUsersListReceived", 
    "_addListeners", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_removeListeners"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUsersListReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout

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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._onModuleDispose

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._refreshMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getMemInputText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.removeMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setMemInputText

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setMembersDP

- Kind: method
- Signature: (self, membersDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.MESSENGER_LIMITS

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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.MessengerEvent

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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "pbType", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PROTO_TYPE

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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildMembersList", 
    "_removeListeners", 
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerStateChanged", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController._buildMembersList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_broadcast", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_format", 
    "_getChat", 
    "canSendMessage", 
    "getHistory", 
    "proto", 
    "sendCommand", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.layout.LobbyLayout"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._getChat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.sendCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.getBroadcastIsInCoolDownMessage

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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter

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

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter", 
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

- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity.getProtoType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity — INHERITS → messenger.proto.entities.MemberEntity (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onRostersChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUsersListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController — INHERITS → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._onModuleDispose (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._refreshMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout — INHERITS → messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.MessengerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController._buildMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerAdded (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerRemoved (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController — INHERITS → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._getChat (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController — INHERITS → messenger.gui.Scaleform.channels.layout.LobbyLayout (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:30Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 72 relationships.
