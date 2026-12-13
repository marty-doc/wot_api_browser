# messenger.proto.migration.contacts runtime API

- Module: messenger.proto.migration.contacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:26Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### messenger.proto.migration.contacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BWContactsManagerProxy", 
    "CLIENT_ACTION_ID", 
    "CLIENT_ERROR_ID", 
    "ClientActionError", 
    "ContactsManagerProxy", 
    "CoolDownEvent", 
    "MESSENGER_ACTION_IDS", 
    "MigrationProxy", 
    "REQUEST_SCOPE", 
    "XMPPContactsManagerProxy", 
    "_showClientActionError", 
    "absolute_import", 
    "coolDownEventParams", 
    "g_messengerEvents"
  ]
}

### messenger.proto.migration.contacts.BWContactsManagerProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "cancelFriendship", 
    "createPrivateChannel", 
    "getUserSearchCooldownInfo", 
    "getUserSearchProcessor", 
    "moveFriendToGroup", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "unsetMuted"
  ], 
  "bases": [
    "messenger.proto.migration.contacts.ContactsManagerProxy"
  ]
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.addFriend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.addGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.addIgnored

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.approveFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.cancelFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.createPrivateChannel

- Kind: method
- Signature: (self, dbID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.getUserSearchCooldownInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.getUserSearchProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.moveFriendToGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.removeFriend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.removeGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.removeIgnored

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.removeNote

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.renameGroup

- Kind: method
- Signature: (self, oldName, newName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.requestFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.setMuted

- Kind: method
- Signature: (self, dbID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.setNote

- Kind: method
- Signature: (self, dbID, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.unsetMuted

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.CLIENT_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### messenger.proto.migration.contacts.CLIENT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.migration.contacts.ClientActionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_action", 
    "createAction", 
    "getActionID", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.migration.contacts.ClientActionError.createAction

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ClientActionError"
}

### messenger.proto.migration.contacts.ClientActionError.getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ClientActionError"
}

### messenger.proto.migration.contacts.ClientActionError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ClientActionError"
}

### messenger.proto.migration.contacts.ContactsManagerProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "cancelFriendship", 
    "createPrivateChannel", 
    "getUserSearchCooldownInfo", 
    "getUserSearchProcessor", 
    "isBidiFriendshipSupported", 
    "isGroupSupported", 
    "isNoteSupported", 
    "moveFriendToGroup", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "unsetMuted"
  ], 
  "bases": [
    "messenger.proto.migration.proxy.MigrationProxy"
  ]
}

### messenger.proto.migration.contacts.ContactsManagerProxy.addFriend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.addGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.addIgnored

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.approveFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.cancelFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.createPrivateChannel

- Kind: method
- Signature: (self, dbID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.getUserSearchCooldownInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.getUserSearchProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.isBidiFriendshipSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.isGroupSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.isNoteSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.moveFriendToGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.removeFriend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.removeGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.removeIgnored

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.removeNote

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.renameGroup

- Kind: method
- Signature: (self, oldName, newName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.requestFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.setMuted

- Kind: method
- Signature: (self, dbID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.setNote

- Kind: method
- Signature: (self, dbID, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.unsetMuted

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.CoolDownEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ACTION", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PREBATTLE", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MigrationProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_proto", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.migration.contacts.MigrationProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.MigrationProxy"
}

### messenger.proto.migration.contacts.REQUEST_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_notifyError", 
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "cancelFriendship", 
    "createPrivateChannel", 
    "getUserSearchCooldownInfo", 
    "getUserSearchProcessor", 
    "isBidiFriendshipSupported", 
    "isGroupSupported", 
    "isNoteSupported", 
    "moveFriendToGroup", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "unsetMuted"
  ], 
  "bases": [
    "messenger.proto.migration.contacts.ContactsManagerProxy"
  ]
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy._notifyError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.addFriend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.addGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.addIgnored

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.approveFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.cancelFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.createPrivateChannel

- Kind: method
- Signature: (self, dbID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.getUserSearchCooldownInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.getUserSearchProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.isBidiFriendshipSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.isGroupSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.isNoteSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.moveFriendToGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeFriend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeIgnored

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeNote

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.renameGroup

- Kind: method
- Signature: (self, oldName, newName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.requestFriendship

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.setMuted

- Kind: method
- Signature: (self, dbID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.setNote

- Kind: method
- Signature: (self, dbID, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.unsetMuted

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts._showClientActionError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.migration.contacts.coolDownEventParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

coolDownEventParams(eventType, requestScope, actionId)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "actionId", 
    "eventType", 
    "requestScope"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.migration.contacts.coolDownEventParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

### messenger.proto.migration.contacts.coolDownEventParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new coolDownEventParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

### messenger.proto.migration.contacts.coolDownEventParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new coolDownEventParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

### messenger.proto.migration.contacts.coolDownEventParams.actionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

### messenger.proto.migration.contacts.coolDownEventParams.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

### messenger.proto.migration.contacts.coolDownEventParams.requestScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.addFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.addGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.addIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.approveFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.cancelFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.createPrivateChannel (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.getUserSearchCooldownInfo (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.getUserSearchProcessor (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.removeFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.removeGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.removeIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.removeNote (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.renameGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.requestFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.setMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.setNote (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.BWContactsManagerProxy.unsetMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy — INHERITS → messenger.proto.migration.contacts.ContactsManagerProxy (Runtime class __bases__)
- messenger.proto.migration.contacts.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.contacts.CLIENT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.contacts.ClientActionError — DECLARES_METHOD → messenger.proto.migration.contacts.ClientActionError.createAction (Runtime class dictionary)
- messenger.proto.migration.contacts.ClientActionError — DECLARES_METHOD → messenger.proto.migration.contacts.ClientActionError.getActionID (Runtime class dictionary)
- messenger.proto.migration.contacts.ClientActionError — DECLARES_METHOD → messenger.proto.migration.contacts.ClientActionError.getMessage (Runtime class dictionary)
- messenger.proto.migration.contacts.ClientActionError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.addFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.addGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.addIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.approveFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.cancelFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.createPrivateChannel (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.getUserSearchCooldownInfo (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.getUserSearchProcessor (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.isBidiFriendshipSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.isGroupSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.isNoteSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.removeFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.removeGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.removeIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.removeNote (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.renameGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.requestFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.setMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.setNote (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.ContactsManagerProxy.unsetMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy — INHERITS → messenger.proto.migration.proxy.MigrationProxy (Runtime class __bases__)
- messenger.proto.migration.contacts.CoolDownEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.getActionName (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS — DECLARES_METHOD → messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.migration.contacts.MigrationProxy — DECLARES_METHOD → messenger.proto.migration.contacts.MigrationProxy.clear (Runtime class dictionary)
- messenger.proto.migration.contacts.MigrationProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.contacts.REQUEST_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy._notifyError (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.addFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.addGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.addIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.approveFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.cancelFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.createPrivateChannel (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.getUserSearchCooldownInfo (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.getUserSearchProcessor (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.isBidiFriendshipSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.isGroupSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.isNoteSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeNote (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.renameGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.requestFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.setMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.setNote (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — DECLARES_METHOD → messenger.proto.migration.contacts.XMPPContactsManagerProxy.unsetMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy — INHERITS → messenger.proto.migration.contacts.ContactsManagerProxy (Runtime class __bases__)
- messenger.proto.migration.contacts.coolDownEventParams — DECLARES_METHOD → messenger.proto.migration.contacts.coolDownEventParams._asdict (Runtime class dictionary)
- messenger.proto.migration.contacts.coolDownEventParams — DECLARES_METHOD → messenger.proto.migration.contacts.coolDownEventParams._make (Runtime class dictionary)
- messenger.proto.migration.contacts.coolDownEventParams — DECLARES_METHOD → messenger.proto.migration.contacts.coolDownEventParams._replace (Runtime class dictionary)
- messenger.proto.migration.contacts.coolDownEventParams — DECLARES_PROPERTY → messenger.proto.migration.contacts.coolDownEventParams.actionId (Runtime property descriptor)
- messenger.proto.migration.contacts.coolDownEventParams — DECLARES_PROPERTY → messenger.proto.migration.contacts.coolDownEventParams.eventType (Runtime property descriptor)
- messenger.proto.migration.contacts.coolDownEventParams — DECLARES_PROPERTY → messenger.proto.migration.contacts.coolDownEventParams.requestScope (Runtime property descriptor)
- messenger.proto.migration.contacts.coolDownEventParams — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:26Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 89 relationships.
