# messenger.gui.Scaleform.channels.xmpp.lobby_controllers runtime API

- Module: messenger.gui.Scaleform.channels.xmpp.lobby_controllers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:34Z
- Symbols: 163
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BigWorld", 
    "CLIENT_ACTION_ID", 
    "ChatSessionController", 
    "ClanUserRoomController", 
    "EVENT_BUS_SCOPE", 
    "IGameSessionController", 
    "LazyUserRoomController", 
    "LobbyLayout", 
    "MESSAGE_LIMIT", 
    "MessengerEvent", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "ServerActionError", 
    "USER_TAG", 
    "UserRoomController", 
    "UsersStorage", 
    "XmppLobbyMessageBuilder", 
    "XmppLobbyUsersChatBuilder", 
    "_BACK_OFF_EXP_RANDOM_FACTOR", 
    "_BACK_OFF_MAX_DELAY", 
    "_BACK_OFF_MIN_DELAY", 
    "_BACK_OFF_MODIFIER", 
    "_ChannelController", 
    "_LAZY_EXIT_DELAY", 
    "absolute_import", 
    "backoff", 
    "dependency", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_settings", 
    "getBroadcastIsInCoolDownMessage", 
    "makeContactJID", 
    "proto_getter"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.CLIENT_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ChatSessionController__gameSession", 
    "_ChatSessionController__onUserStatusUpdated", 
    "_addListeners", 
    "_removeListeners", 
    "_sendMsg", 
    "activate", 
    "exit", 
    "hasUntrustedMembers", 
    "isJoined", 
    "isMinorMessagesRestricted", 
    "notifyMinorChatRestriction", 
    "setHistory", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController._ChatSessionController__onUserStatusUpdated

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController._sendMsg

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.hasUntrustedMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.isMinorMessagesRestricted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.notifyMinorChatRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ClanUserRoomController__cancelRejoinCallback", 
    "_ClanUserRoomController__doNextRejoin", 
    "_ClanUserRoomController__me_onErrorReceived", 
    "_ClanUserRoomController__setRejoinCallback", 
    "_onConnectStateChanged", 
    "clear", 
    "exit", 
    "join"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._ClanUserRoomController__cancelRejoinCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._ClanUserRoomController__doNextRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._ClanUserRoomController__me_onErrorReceived

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._ClanUserRoomController__setRejoinCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._onConnectStateChanged

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LazyUserRoomController__clearExitCallback", 
    "_LazyUserRoomController__exitFromLazyChannel", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_sendMsg", 
    "activate", 
    "addMessage", 
    "deactivate", 
    "exit", 
    "join"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._LazyUserRoomController__clearExitCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._LazyUserRoomController__exitFromLazyChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._sendMsg

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout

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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._onModuleDispose

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._refreshMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.addCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.getMemInputText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.removeMembersDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.setMemInputText

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.setMembersDP

- Kind: method
- Signature: (self, membersDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.setView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MESSAGE_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COOLDOWN", 
    "HISTORY_MAX_LEN", 
    "MESSAGE_MAX_SIZE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MessengerEvent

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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MessengerStorageDescriptor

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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MessengerStorageDescriptor", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.PROTO_TYPE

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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_action", 
    "getActionID", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.xmpp.errors.StanzaConditionError"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError.getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_UserRoomController__me_onUserActionReceived", 
    "_UserRoomController__me_onUsersListReceived", 
    "_addListeners", 
    "_removeListeners", 
    "_sendMsg", 
    "exit"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._UserRoomController__me_onUserActionReceived

- Kind: method
- Signature: (self, _, contact, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "contact", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._UserRoomController__me_onUsersListReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._sendMsg

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage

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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage", 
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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_XmppLobbyMessageBuilder__affiliation", 
    "_XmppLobbyMessageBuilder__role", 
    "_XmppLobbyMessageBuilder__updateTemplateKey", 
    "setAffiliation", 
    "setRole"
  ], 
  "bases": [
    "messenger.formatters.chat_message.LobbyMessageBuilder"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder._XmppLobbyMessageBuilder__updateTemplateKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder.setAffiliation

- Kind: method
- Signature: (self, affiliation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "affiliation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder.setRole

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "setAffiliation", 
    "setRole"
  ], 
  "bases": [
    "messenger.formatters.chat_message.LobbyMessageBuilder"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder.setAffiliation

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder.setRole

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/formatters.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._BACK_OFF_EXP_RANDOM_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._BACK_OFF_MAX_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._BACK_OFF_MIN_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._BACK_OFF_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ChannelController__parseCommandLine", 
    "_addListeners", 
    "_broadcast", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_format", 
    "_onConnectStateChanged", 
    "_onMemberStatusChanged", 
    "_onMembersListChanged", 
    "_removeListeners", 
    "_sendMsg", 
    "addMessage", 
    "canSendMessage", 
    "hasUnreadMessages", 
    "proto", 
    "proto_v2"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.layout.LobbyLayout"
  ]
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._ChannelController__parseCommandLine

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._fireDestroyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._onConnectStateChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._onMemberStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._onMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._sendMsg

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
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
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController.hasUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/channels/xmpp/lobby_controllers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers._LAZY_EXIT_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.getBroadcastIsInCoolDownMessage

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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.makeContactJID

- Kind: function
- Signature: (dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.proto_getter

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

### messenger.gui.Scaleform.channels.xmpp.lobby_controllers.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.lobby_controllers.proto_getter", 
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

- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController._ChatSessionController__onUserStatusUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController._sendMsg (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.hasUntrustedMembers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.isMinorMessagesRestricted (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.notifyMinorChatRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ChatSessionController — INHERITS → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._ClanUserRoomController__cancelRejoinCallback (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._ClanUserRoomController__doNextRejoin (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._ClanUserRoomController__me_onErrorReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._ClanUserRoomController__setRejoinCallback (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController.join (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ClanUserRoomController — INHERITS → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getKickAtTime (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.battlesCount (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isAdult (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isParentControlActive (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.lastBanMsg (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.sessionDuration (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._LazyUserRoomController__clearExitCallback (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._LazyUserRoomController__exitFromLazyChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController._sendMsg (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController.join (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LazyUserRoomController — INHERITS → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._onModuleDispose (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._refreshMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.getMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.setMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.LobbyLayout — INHERITS → messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MESSAGE_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MessengerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError.getActionID (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError.getMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.ServerActionError — INHERITS → messenger.proto.xmpp.errors.StanzaConditionError (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._UserRoomController__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._UserRoomController__me_onUsersListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController._sendMsg (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UserRoomController — INHERITS → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder._XmppLobbyMessageBuilder__updateTemplateKey (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder.setAffiliation (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder.setRole (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyMessageBuilder — INHERITS → messenger.formatters.chat_message.LobbyMessageBuilder (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder.setAffiliation (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder.setRole (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.XmppLobbyUsersChatBuilder — INHERITS → messenger.formatters.chat_message.LobbyMessageBuilder (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._ChannelController__parseCommandLine (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._onMemberStatusChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._onMembersListChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController._sendMsg (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController.hasUnreadMessages (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController — INHERITS → messenger.gui.Scaleform.channels.layout.LobbyLayout (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.proto_getter — DECLARES_METHOD → messenger.gui.Scaleform.channels.xmpp.lobby_controllers.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers — IMPORTS → gui.shared.utils.backoff (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.xmpp.lobby_controllers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:34Z | runtime_introspection | Read-only REPL inventory: 163 symbols and 158 relationships.
