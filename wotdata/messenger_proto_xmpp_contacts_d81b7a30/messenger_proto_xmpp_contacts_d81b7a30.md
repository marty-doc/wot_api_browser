# messenger.proto.xmpp.contacts runtime API

- Module: messenger.proto.xmpp.contacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:28Z
- Symbols: 278
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.contacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_GUI_TYPE_LABEL", 
    "CLIENT_ACTION_ID", 
    "CLIENT_ERROR_ID", 
    "CONTACT_ERROR_ID", 
    "CONTACT_LIMIT", 
    "ChatCoolDownError", 
    "ClientActionError", 
    "ClientContactError", 
    "ClientError", 
    "ClientEventsHandler", 
    "ClientHolder", 
    "ClientIntLimitError", 
    "ContactJID", 
    "ContactTaskQueue", 
    "ContactsManager", 
    "DISCONNECT_REASON", 
    "GroupFindCriteria", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "IIGRController", 
    "IS_IGR_ENABLED", 
    "ItemsFindCriteria", 
    "LIMIT_ERROR_ID", 
    "MESSENGER_SCOPE", 
    "MessengerStorageDescriptor", 
    "MutedOnlyFindCriteria", 
    "PRESENCE", 
    "PROTO_TYPE", 
    "PlayerCtxStorage", 
    "PresenceQuery", 
    "ProtoFindCriteria", 
    "QUERY_SIGN", 
    "RqFriendshipCriteria", 
    "SeqTaskQueue", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "UsersStorage", 
    "VoipHandler", 
    "XMPP_ITEM_TYPE", 
    "XmppCooldownManager", 
    "_EVENT", 
    "_LOG", 
    "_MAX_TRIES_FAILED_IN_BATTLE", 
    "_MAX_TRIES_FAILED_IN_LOBBY", 
    "_SUB", 
    "_UserPresence", 
    "absolute_import", 
    "block_tasks", 
    "dependency", 
    "entities", 
    "g_logOutput", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_preDefinedHosts", 
    "g_settings", 
    "local_query", 
    "makeContactJID", 
    "notations", 
    "note_tasks", 
    "roster_tasks", 
    "sub_helper", 
    "sub_tasks", 
    "tasks", 
    "xmpp_query"
  ]
}

### messenger.proto.xmpp.contacts.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### messenger.proto.xmpp.contacts.ARENA_GUI_TYPE_LABEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

### messenger.proto.xmpp.contacts.CLIENT_ACTION_ID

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

### messenger.proto.xmpp.contacts.CLIENT_ERROR_ID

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

### messenger.proto.xmpp.contacts.CONTACT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BLOCK_ITEM_EXISTS", 
    "BLOCK_ITEM_NOT_FOUND", 
    "CONTACT_ITEM_NOT_FOUND", 
    "FRIENDSHIP_APPROVED", 
    "FRIENDSHIP_CANCELED", 
    "FRIENDSHIP_RQ_PROCESS", 
    "GROUP_EMPTY", 
    "GROUP_EXISTS", 
    "GROUP_INVALID_NAME", 
    "GROUP_NOT_FOUND", 
    "MUTED_ITEM_NOT_FOUND", 
    "NOTE_EMPTY", 
    "NOTE_NOT_FOUND", 
    "ROSTER_ITEM_EXISTS", 
    "ROSTER_ITEM_NOT_FOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.CONTACT_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BLOCK_MAX_COUNT", 
    "GROUPS_MAX_COUNT", 
    "GROUP_MAX_LENGTH", 
    "GROUP_MIN_LENGTH", 
    "NOTES_PER_PAGE", 
    "NOTE_MAX_CHARS_COUNT", 
    "NOTE_MIN_CHARS_COUNT", 
    "ROSTER_MAX_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.ChatCoolDownError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientActionError"
  ]
}

### messenger.proto.xmpp.contacts.ChatCoolDownError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ChatCoolDownError"
}

### messenger.proto.xmpp.contacts.ClientActionError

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

### messenger.proto.xmpp.contacts.ClientActionError.createAction

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientActionError"
}

### messenger.proto.xmpp.contacts.ClientActionError.getActionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientActionError"
}

### messenger.proto.xmpp.contacts.ClientActionError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientActionError"
}

### messenger.proto.xmpp.contacts.ClientContactError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.contacts.ClientContactError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientContactError"
}

### messenger.proto.xmpp.contacts.ClientError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_error", 
    "_kwargs", 
    "createError", 
    "getErrorID", 
    "getErrorName", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

### messenger.proto.xmpp.contacts.ClientError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientError"
}

### messenger.proto.xmpp.contacts.ClientError.getErrorID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientError"
}

### messenger.proto.xmpp.contacts.ClientError.getErrorName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientError"
}

### messenger.proto.xmpp.contacts.ClientError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientError"
}

### messenger.proto.xmpp.contacts.ClientEventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_client", 
    "clear", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.contacts.ClientEventsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientEventsHandler"
}

### messenger.proto.xmpp.contacts.ClientEventsHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientEventsHandler"
}

### messenger.proto.xmpp.contacts.ClientEventsHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientEventsHandler"
}

### messenger.proto.xmpp.contacts.ClientHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_clearClient", 
    "_client", 
    "_setClient", 
    "client"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.ClientHolder._clearClient

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientHolder"
}

### messenger.proto.xmpp.contacts.ClientHolder._client

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientHolder"
}

### messenger.proto.xmpp.contacts.ClientHolder._setClient

- Kind: method
- Signature: (cls, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientHolder"
}

### messenger.proto.xmpp.contacts.ClientHolder.client

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientHolder"
}

### messenger.proto.xmpp.contacts.ClientIntLimitError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.contacts.ClientIntLimitError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ClientIntLimitError"
}

### messenger.proto.xmpp.contacts.ContactJID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getBareJID"
  ], 
  "bases": [
    "messenger.proto.xmpp.jid.JID", 
    "messenger.proto.xmpp.jid._DatabaseIDGetter"
  ]
}

### messenger.proto.xmpp.contacts.ContactJID.getBareJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactJID"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_ContactTaskQueue__isSuspend", 
    "_ContactTaskQueue__pending", 
    "_ContactTaskQueue__queue", 
    "_ContactTaskQueue__syncByIQ", 
    "_doRunFirstTask", 
    "_getIQGenerator", 
    "_getSyncGenerator", 
    "_handleTasksResult", 
    "_notifyShadowDone", 
    "_notifyShadowFail", 
    "addTasks", 
    "clear", 
    "handleIQ", 
    "onSeqTaskRequested", 
    "release", 
    "removeTasks", 
    "runFirstTask", 
    "setIQ", 
    "suspend", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.ContactTaskQueue._doRunFirstTask

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue._getIQGenerator

- Kind: method
- Signature: (self, jid, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue._getSyncGenerator

- Kind: method
- Signature: (self, jid, name, groups, sub, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue._handleTasksResult

- Kind: method
- Signature: (self, jid, generator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue._notifyShadowDone

- Kind: method
- Signature: (jid, shadowPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue._notifyShadowFail

- Kind: method
- Signature: (jid, shadowPath, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.addTasks

- Kind: method
- Signature: (self, jid, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.removeTasks

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.runFirstTask

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.setIQ

- Kind: method
- Signature: (self, iqID, jid, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactTaskQueue.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactTaskQueue"
}

### messenger.proto.xmpp.contacts.ContactsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "_ContactsManager__addTasks", 
    "_ContactsManager__cooldown", 
    "_ContactsManager__handleConnected", 
    "_ContactsManager__handleDisconnected", 
    "_ContactsManager__handleIQ", 
    "_ContactsManager__handlePresence", 
    "_ContactsManager__handleRosterItemRemoved", 
    "_ContactsManager__handleRosterItemSet", 
    "_ContactsManager__handleRosterQuery", 
    "_ContactsManager__handleRosterResult", 
    "_ContactsManager__handleSubscriptionRequest", 
    "_ContactsManager__makeChangeGroupsChain", 
    "_ContactsManager__makeRemoveItemsByGroupChain", 
    "_ContactsManager__me_onPluginConnectFailed", 
    "_ContactsManager__ms_onUserPreferencesUpdated", 
    "_ContactsManager__onSeqTaskRequested", 
    "_ContactsManager__onSeqsInited", 
    "_ContactsManager__presence", 
    "_ContactsManager__rqRestrictions", 
    "_ContactsManager__seq", 
    "_ContactsManager__subsBatch", 
    "_ContactsManager__subsRestrictions", 
    "_ContactsManager__tasks", 
    "_ContactsManager__us_onRestoredFromCache", 
    "_ContactsManager__voip", 
    "_checkCooldown", 
    "_processCooldown", 
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "canApproveFriendship", 
    "canCancelFriendship", 
    "cancelFriendship", 
    "clear", 
    "getFriendshipRqs", 
    "getUserScope", 
    "isInited", 
    "moveFriendToGroup", 
    "playerCtx", 
    "registerHandlers", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "switch", 
    "unregisterHandlers", 
    "unsetMuted", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__addTasks

- Kind: method
- Signature: (self, actionID, jid, shadowMode, *tasks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleDisconnected

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleRosterItemRemoved

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleRosterItemSet

- Kind: method
- Signature: (self, jid, name, groups, sub, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleRosterQuery

- Kind: method
- Signature: (self, iqID, jid, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleRosterResult

- Kind: method
- Signature: (self, generator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleSubscriptionRequest

- Kind: method
- Signature: (self, subs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__makeChangeGroupsChain

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__makeRemoveItemsByGroupChain

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__me_onPluginConnectFailed

- Kind: method
- Signature: (self, protoType, _, tries)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__ms_onUserPreferencesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__onSeqTaskRequested

- Kind: method
- Signature: (self, task)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__onSeqsInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__us_onRestoredFromCache

- Kind: method
- Signature: (self, stateGenerator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._checkCooldown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager._processCooldown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.addFriend

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.addGroup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.addIgnored

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.approveFriendship

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.canApproveFriendship

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.canCancelFriendship

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.cancelFriendship

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.getFriendshipRqs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.getUserScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.moveFriendToGroup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.registerHandlers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.removeFriend

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.removeGroup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.removeIgnored

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.removeNote

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.renameGroup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.requestFriendship

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.setMuted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.setNote

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.unregisterHandlers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.ContactsManager.unsetMuted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ContactsManager"
}

### messenger.proto.xmpp.contacts.DISCONNECT_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AUTHENTICATION", 
    "BY_REQUEST", 
    "OTHER_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.GroupFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_GroupFindCriteria__groups", 
    "filter"
  ], 
  "bases": [
    "messenger.proto.xmpp.find_criteria.ItemsFindCriteria"
  ]
}

### messenger.proto.xmpp.contacts.GroupFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.GroupFindCriteria"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IBattleSessionProvider"
}

### messenger.proto.xmpp.contacts.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.IConnectionManager"
}

### messenger.proto.xmpp.contacts.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### messenger.proto.xmpp.contacts.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IIGRController"
}

### messenger.proto.xmpp.contacts.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.IIGRController"
}

### messenger.proto.xmpp.contacts.IS_IGR_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.proto.xmpp.contacts.ItemsFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ItemsFindCriteria__itemTypes", 
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.xmpp.contacts.ItemsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ItemsFindCriteria"
}

### messenger.proto.xmpp.contacts.LIMIT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CHANNEL_INVALID_LENGTH", 
    "GROUP_INVALID_LENGTH", 
    "MAX_BLOCK_ITEMS", 
    "MAX_GROUP", 
    "MAX_ROSTER_ITEMS", 
    "NOTE_INVALID_LENGTH", 
    "PWD_INVALID_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### messenger.proto.xmpp.contacts.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### messenger.proto.xmpp.contacts.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.MessengerStorageDescriptor"
}

### messenger.proto.xmpp.contacts.MutedOnlyFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.xmpp.contacts.MutedOnlyFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.MutedOnlyFindCriteria"
}

### messenger.proto.xmpp.contacts.PRESENCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### messenger.proto.xmpp.contacts.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PlayerCtxStorage"
}

### messenger.proto.xmpp.contacts.PresenceQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getStatus", 
    "isMucNsUsed", 
    "setArenaGuiLabel", 
    "setGameServerHost", 
    "setIgrID", 
    "setIgrRoomID"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.contacts.PresenceQuery.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PresenceQuery"
}

### messenger.proto.xmpp.contacts.PresenceQuery.isMucNsUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PresenceQuery"
}

### messenger.proto.xmpp.contacts.PresenceQuery.setArenaGuiLabel

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PresenceQuery"
}

### messenger.proto.xmpp.contacts.PresenceQuery.setGameServerHost

- Kind: method
- Signature: (self, host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PresenceQuery"
}

### messenger.proto.xmpp.contacts.PresenceQuery.setIgrID

- Kind: method
- Signature: (self, igrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PresenceQuery"
}

### messenger.proto.xmpp.contacts.PresenceQuery.setIgrRoomID

- Kind: method
- Signature: (self, igrRoomID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.PresenceQuery"
}

### messenger.proto.xmpp.contacts.ProtoFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ProtoFindCriteria__protoType", 
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.xmpp.contacts.ProtoFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.ProtoFindCriteria"
}

### messenger.proto.xmpp.contacts.QUERY_SIGN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_NAME", 
    "DATABASE_ID", 
    "GROUP_NAME", 
    "NOTE_TEXT", 
    "OPT_GROUP_NAME", 
    "SHADOW_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.RqFriendshipCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.xmpp.contacts.RqFriendshipCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.RqFriendshipCriteria"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_SeqTaskQueue__isSuspend", 
    "_SeqTaskQueue__multi", 
    "_SeqTaskQueue__onInited", 
    "_SeqTaskQueue__others", 
    "_SeqTaskQueue__queue", 
    "_SeqTaskQueue__wait", 
    "addMultiRq", 
    "fini", 
    "handleIQ", 
    "init", 
    "isInited", 
    "onInited", 
    "release", 
    "suspend", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.SeqTaskQueue._SeqTaskQueue__onInited

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue.addMultiRq

- Kind: method
- Signature: (self, task)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue.init

- Kind: method
- Signature: (self, *queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.SeqTaskQueue.sync

- Kind: method
- Signature: (self, index, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.SeqTaskQueue"
}

### messenger.proto.xmpp.contacts.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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

### messenger.proto.xmpp.contacts.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.USER_TAG"
}

### messenger.proto.xmpp.contacts.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.USER_TAG"
}

### messenger.proto.xmpp.contacts.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.USER_TAG"
}

### messenger.proto.xmpp.contacts.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.USER_TAG"
}

### messenger.proto.xmpp.contacts.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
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

### messenger.proto.xmpp.contacts.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.UsersStorage"
}

### messenger.proto.xmpp.contacts.VoipHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VoipHandler__voip_onChannelEntered", 
    "_VoipHandler__voip_onChannelLeft", 
    "addListeners", 
    "playerCtx", 
    "removeListeners", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.VoipHandler._VoipHandler__voip_onChannelEntered

- Kind: method
- Signature: (self, uri, isTestChannel, isRejoin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.VoipHandler"
}

### messenger.proto.xmpp.contacts.VoipHandler._VoipHandler__voip_onChannelLeft

- Kind: method
- Signature: (self, _, wasTest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.VoipHandler"
}

### messenger.proto.xmpp.contacts.VoipHandler.addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.VoipHandler"
}

### messenger.proto.xmpp.contacts.VoipHandler.removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.VoipHandler"
}

### messenger.proto.xmpp.contacts.XMPP_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_ITEMS", 
    "EMPTY_ITEM", 
    "PERSISTENT_BLOCKING_LIST", 
    "ROSTER_BLOCK_ITEM", 
    "ROSTER_BLOCK_ITEMS", 
    "ROSTER_ITEM", 
    "ROSTER_ITEMS", 
    "ROSTER_LIST", 
    "SUB_PENDING", 
    "SUB_PENDING_ITEMS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.XmppCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### messenger.proto.xmpp.contacts.XmppCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.XmppCooldownManager"
}

### messenger.proto.xmpp.contacts.XmppCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.XmppCooldownManager"
}

### messenger.proto.xmpp.contacts._EVENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ALL", 
    "CONNECTED", 
    "DISCONNECTED", 
    "IQ", 
    "LOG", 
    "LOGIN", 
    "MESSAGE", 
    "MESSAGE_ERROR", 
    "PRESENCE", 
    "PRESENCE_ERROR", 
    "ROSTER_ITEM_REMOVED", 
    "ROSTER_ITEM_SET", 
    "ROSTER_QUERY", 
    "ROSTER_RESULT", 
    "SUBSCRIPTION_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts._LOG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BLOCK_LIST", 
    "CONNECTION", 
    "GENERIC", 
    "GLOOX_SOURCE", 
    "GLOOX_XML", 
    "GROUP", 
    "LOGIN", 
    "MESSAGE", 
    "OBSOLETE", 
    "PY_WRAPPER", 
    "RESOURCE", 
    "ROSTER", 
    "SETTINGS", 
    "SUBSCRIPTION", 
    "SYNC", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts._MAX_TRIES_FAILED_IN_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.contacts._MAX_TRIES_FAILED_IN_LOBBY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.contacts._SUB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "PENDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts._UserPresence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_UserPresence__createQuery", 
    "_UserPresence__onIGRTypeChanged", 
    "_UserPresence__scope", 
    "addListeners", 
    "connectionMgr", 
    "getUserScope", 
    "igrCtrl", 
    "removeListeners", 
    "sendPresence", 
    "sessionProvider", 
    "switch"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.contacts._UserPresence._UserPresence__createQuery

- Kind: method
- Signature: (self, presence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts._UserPresence"
}

### messenger.proto.xmpp.contacts._UserPresence._UserPresence__onIGRTypeChanged

- Kind: method
- Signature: (self, igrID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts._UserPresence"
}

### messenger.proto.xmpp.contacts._UserPresence.addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts._UserPresence"
}

### messenger.proto.xmpp.contacts._UserPresence.getUserScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts._UserPresence"
}

### messenger.proto.xmpp.contacts._UserPresence.removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts._UserPresence"
}

### messenger.proto.xmpp.contacts._UserPresence.sendPresence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts._UserPresence"
}

### messenger.proto.xmpp.contacts._UserPresence.switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts._UserPresence"
}

### messenger.proto.xmpp.contacts.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.contacts.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### messenger.proto.xmpp.contacts.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### messenger.proto.xmpp.contacts.local_query

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_sign", 
    "_validate"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.contacts.local_query._validate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.local_query"
}

### messenger.proto.xmpp.contacts.makeContactJID

- Kind: function
- Signature: (dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.contacts.xmpp_query

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "messenger.proto.xmpp.decorators.local_query"
  ]
}

### messenger.proto.xmpp.contacts.xmpp_query._validate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.xmpp_query"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.contacts.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.CLIENT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.CONTACT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.CONTACT_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ChatCoolDownError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ChatCoolDownError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ChatCoolDownError — INHERITS → messenger.proto.shared_errors.ClientActionError (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientActionError.createAction (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientActionError.getActionID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientActionError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientActionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientActionError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ClientContactError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientContactError.createError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientContactError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ClientError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientError.createError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientError.getErrorID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientError.getErrorName (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientError — INHERITS → messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientEventsHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ClientIntLimitError — DECLARES_METHOD → messenger.proto.xmpp.contacts.ClientIntLimitError.createError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ClientIntLimitError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ContactJID — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactJID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactJID — INHERITS → messenger.proto.xmpp.jid.JID (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ContactJID — INHERITS → messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue._doRunFirstTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue._getIQGenerator (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue._getSyncGenerator (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue._handleTasksResult (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue._notifyShadowDone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue._notifyShadowFail (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.addTasks (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.release (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.removeTasks (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.runFirstTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.setIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.suspend (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactTaskQueue.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactTaskQueue — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__addTasks (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleConnected (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleRosterItemRemoved (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleRosterItemSet (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleRosterQuery (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleRosterResult (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__handleSubscriptionRequest (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__makeChangeGroupsChain (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__makeRemoveItemsByGroupChain (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__me_onPluginConnectFailed (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__onSeqTaskRequested (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__onSeqsInited (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._ContactsManager__us_onRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._checkCooldown (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager._processCooldown (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.addFriend (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.addGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.addIgnored (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.approveFriendship (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.canApproveFriendship (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.canCancelFriendship (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.cancelFriendship (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.getFriendshipRqs (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.getUserScope (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.isInited (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.removeFriend (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.removeGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.removeIgnored (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.removeNote (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.renameGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.requestFriendship (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.setMuted (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.setNote (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.switch (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.ContactsManager.unsetMuted (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ContactsManager — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.contacts.DISCONNECT_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.GroupFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.contacts.GroupFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.contacts.GroupFindCriteria — INHERITS → messenger.proto.xmpp.find_criteria.ItemsFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.xmpp.contacts.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.initiateConnection (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.isDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.isStandalone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.setLastLogin (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.areaID (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.availableHosts (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.connectionMethod (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.databaseID (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.lastLoginName (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.loginName (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.peripheryID (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.serverUserName (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.contacts.IConnectionManager.url (Runtime property descriptor)
- messenger.proto.xmpp.contacts.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.IIGRController — DECLARES_METHOD → messenger.proto.xmpp.contacts.IIGRController.getRoomType (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IIGRController — DECLARES_METHOD → messenger.proto.xmpp.contacts.IIGRController.getXPFactor (Runtime class dictionary)
- messenger.proto.xmpp.contacts.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ItemsFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.contacts.ItemsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ItemsFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.contacts.LIMIT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.xmpp.contacts.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.contacts.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.contacts.MutedOnlyFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.contacts.MutedOnlyFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.contacts.MutedOnlyFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.contacts.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.contacts.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.contacts.PresenceQuery.getStatus (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.contacts.PresenceQuery.isMucNsUsed (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.contacts.PresenceQuery.setArenaGuiLabel (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.contacts.PresenceQuery.setGameServerHost (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.contacts.PresenceQuery.setIgrID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PresenceQuery — DECLARES_METHOD → messenger.proto.xmpp.contacts.PresenceQuery.setIgrRoomID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.PresenceQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.contacts.ProtoFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.contacts.ProtoFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.contacts.ProtoFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.contacts.QUERY_SIGN — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.RqFriendshipCriteria — DECLARES_METHOD → messenger.proto.xmpp.contacts.RqFriendshipCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.contacts.RqFriendshipCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue._SeqTaskQueue__onInited (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue.addMultiRq (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue.fini (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue.init (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue.isInited (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue.release (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue.suspend (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — DECLARES_METHOD → messenger.proto.xmpp.contacts.SeqTaskQueue.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.SeqTaskQueue — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.contacts.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.contacts.VoipHandler — DECLARES_METHOD → messenger.proto.xmpp.contacts.VoipHandler._VoipHandler__voip_onChannelEntered (Runtime class dictionary)
- messenger.proto.xmpp.contacts.VoipHandler — DECLARES_METHOD → messenger.proto.xmpp.contacts.VoipHandler._VoipHandler__voip_onChannelLeft (Runtime class dictionary)
- messenger.proto.xmpp.contacts.VoipHandler — DECLARES_METHOD → messenger.proto.xmpp.contacts.VoipHandler.addListeners (Runtime class dictionary)
- messenger.proto.xmpp.contacts.VoipHandler — DECLARES_METHOD → messenger.proto.xmpp.contacts.VoipHandler.removeListeners (Runtime class dictionary)
- messenger.proto.xmpp.contacts.VoipHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.XMPP_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.XmppCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.XmppCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.contacts.XmppCooldownManager — DECLARES_METHOD → messenger.proto.xmpp.contacts.XmppCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.xmpp.contacts.XmppCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- messenger.proto.xmpp.contacts._EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts._LOG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts._SUB — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts._UserPresence — DECLARES_METHOD → messenger.proto.xmpp.contacts._UserPresence._UserPresence__createQuery (Runtime class dictionary)
- messenger.proto.xmpp.contacts._UserPresence — DECLARES_METHOD → messenger.proto.xmpp.contacts._UserPresence._UserPresence__onIGRTypeChanged (Runtime class dictionary)
- messenger.proto.xmpp.contacts._UserPresence — DECLARES_METHOD → messenger.proto.xmpp.contacts._UserPresence.addListeners (Runtime class dictionary)
- messenger.proto.xmpp.contacts._UserPresence — DECLARES_METHOD → messenger.proto.xmpp.contacts._UserPresence.getUserScope (Runtime class dictionary)
- messenger.proto.xmpp.contacts._UserPresence — DECLARES_METHOD → messenger.proto.xmpp.contacts._UserPresence.removeListeners (Runtime class dictionary)
- messenger.proto.xmpp.contacts._UserPresence — DECLARES_METHOD → messenger.proto.xmpp.contacts._UserPresence.sendPresence (Runtime class dictionary)
- messenger.proto.xmpp.contacts._UserPresence — DECLARES_METHOD → messenger.proto.xmpp.contacts._UserPresence.switch (Runtime class dictionary)
- messenger.proto.xmpp.contacts._UserPresence — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.contacts.local_query — DECLARES_METHOD → messenger.proto.xmpp.contacts.local_query._validate (Runtime class dictionary)
- messenger.proto.xmpp.contacts.local_query — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.contacts.xmpp_query — DECLARES_METHOD → messenger.proto.xmpp.contacts.xmpp_query._validate (Runtime class dictionary)
- messenger.proto.xmpp.contacts.xmpp_query — INHERITS → messenger.proto.xmpp.decorators.local_query (Runtime class __bases__)
- messenger.proto.xmpp.contacts — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- messenger.proto.xmpp.contacts — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.contacts — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- messenger.proto.xmpp.contacts — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.proto.xmpp.contacts — IMPORTS → messenger.proto.notations (Runtime module namespace reference)
- messenger.proto.xmpp.contacts — IMPORTS → messenger.proto.xmpp.contacts.block_tasks (Runtime module namespace reference)
- messenger.proto.xmpp.contacts — IMPORTS → messenger.proto.xmpp.contacts.note_tasks (Runtime module namespace reference)
- messenger.proto.xmpp.contacts — IMPORTS → messenger.proto.xmpp.contacts.roster_tasks (Runtime module namespace reference)
- messenger.proto.xmpp.contacts — IMPORTS → messenger.proto.xmpp.contacts.sub_helper (Runtime module namespace reference)
- messenger.proto.xmpp.contacts — IMPORTS → messenger.proto.xmpp.contacts.sub_tasks (Runtime module namespace reference)
- messenger.proto.xmpp.contacts — IMPORTS → messenger.proto.xmpp.contacts.tasks (Runtime module namespace reference)
- messenger.proto.xmpp.contacts — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:28Z | runtime_introspection | Read-only REPL inventory: 278 symbols and 281 relationships.
