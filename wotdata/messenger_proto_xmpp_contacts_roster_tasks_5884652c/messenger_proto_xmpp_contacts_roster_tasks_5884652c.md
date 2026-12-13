# messenger.proto.xmpp.contacts.roster_tasks runtime API

- Module: messenger.proto.xmpp.contacts.roster_tasks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:29Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.contacts.roster_tasks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "AddRosterItemTask", 
    "CLIENT_ACTION_ID", 
    "CLIENT_LOG_AREA", 
    "ChangeRosterItemGroupsTask", 
    "ChangeRosterItemsGroupsChain", 
    "ContactItem", 
    "ContactTask", 
    "EmptyGroupsTask", 
    "ItemsFindCriteria", 
    "PROTO_TYPE", 
    "ROSTER_CONTEXT", 
    "RemoveNotesTask", 
    "RemoveRosterItemTask", 
    "RemoveRosterItemsGroupsChain", 
    "RosterItem", 
    "RosterItemTask", 
    "RosterResultTask", 
    "SeqTask", 
    "SoftException", 
    "SyncSubscriptionTask", 
    "TaskResult", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "XMPP_ITEM_TYPE", 
    "_RosterItemsGroupsChain", 
    "_syncEmptyGroups", 
    "_syncRosterItem", 
    "absolute_import", 
    "canNoteAutoDelete", 
    "entities", 
    "errors", 
    "g_logOutput", 
    "g_messengerEvents"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "_doSync", 
    "_getError"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.CLIENT_ACTION_ID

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

### messenger.proto.xmpp.contacts.roster_tasks.CLIENT_LOG_AREA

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

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_doRun", 
    "_doSync", 
    "_exclude", 
    "_getError", 
    "clear", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "canShadowMode", 
    "clone", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask", 
    "messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain.canShadowMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_jid", 
    "_removeResource", 
    "_resources", 
    "_setResource", 
    "_sub", 
    "_tags", 
    "_trusted", 
    "clear", 
    "getClientInfo", 
    "getGroups", 
    "getItemType", 
    "getJID", 
    "getPresence", 
    "getResources", 
    "getSubscription", 
    "getSubscriptionFrom", 
    "getSubscriptionTo", 
    "getTags", 
    "isOnline", 
    "isTrusted", 
    "removeTags", 
    "replace", 
    "setTrusted", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem._removeResource

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem._setResource

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getPresence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getSubscriptionFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getSubscriptionTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.isOnline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.isTrusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.removeTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.replace

- Kind: method
- Signature: (self, newItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactItem.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_doNotify", 
    "_doSync", 
    "_getUser", 
    "_jid", 
    "_name", 
    "canShadowMode", 
    "clear", 
    "clone", 
    "createSeqTask", 
    "getContext", 
    "getJID", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.IQTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask._doNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask._getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask.canShadowMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask.createSeqTask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ContactTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRun", 
    "isInstantaneous"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.ItemsFindCriteria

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

### messenger.proto.xmpp.contacts.roster_tasks.ItemsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.ItemsFindCriteria"
}

### messenger.proto.xmpp.contacts.roster_tasks.PROTO_TYPE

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

### messenger.proto.xmpp.contacts.roster_tasks.ROSTER_CONTEXT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PUSH_ROSTER_ITEM", 
    "REMOVE_ROSTER_ITEM", 
    "REQUEST_ROSTER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.SeqTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask.result

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_doRun", 
    "_doSync", 
    "_getError", 
    "getContext"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_doRun", 
    "_doSync", 
    "canShadowMode", 
    "clone", 
    "createSeqTask", 
    "error", 
    "getContext", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask", 
    "messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.canShadowMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.createSeqTask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.error

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_groups", 
    "_updateSubTags", 
    "getGroups", 
    "getItemType", 
    "getJID", 
    "getPresence", 
    "getTags", 
    "replace", 
    "setTrusted", 
    "update"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem._updateSubTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getPresence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem.replace

- Kind: method
- Signature: (self, newItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItem.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItem"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_doSync", 
    "_groups", 
    "clear", 
    "getContext"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.ContactTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "run", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.SeqTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask.sync

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.SeqTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isRequired", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.IQTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.SeqTask.isRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.SeqTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.SeqTask.sync

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.SeqTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRun", 
    "_doSync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask"
}

### messenger.proto.xmpp.contacts.roster_tasks.TaskResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLEAR", 
    "CLONE", 
    "CREATE_SEQ", 
    "REMOVE", 
    "RUNNING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks.USER_ACTION_ID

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

### messenger.proto.xmpp.contacts.roster_tasks.USER_TAG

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

### messenger.proto.xmpp.contacts.roster_tasks.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.USER_TAG"
}

### messenger.proto.xmpp.contacts.roster_tasks.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.USER_TAG"
}

### messenger.proto.xmpp.contacts.roster_tasks.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.USER_TAG"
}

### messenger.proto.xmpp.contacts.roster_tasks.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks.USER_TAG"
}

### messenger.proto.xmpp.contacts.roster_tasks.XMPP_ITEM_TYPE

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

### messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain.next

- Kind: method
- Signature: (self, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain"
}

### messenger.proto.xmpp.contacts.roster_tasks._syncEmptyGroups

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.contacts.roster_tasks._syncRosterItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.contacts.roster_tasks.canNoteAutoDelete

- Kind: function
- Signature: (contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.contacts.roster_tasks.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.AddRosterItemTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.CLIENT_LOG_AREA — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemGroupsTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.ChangeRosterItemsGroupsChain — INHERITS → messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem._removeResource (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem._setResource (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getPresence (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getResources (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getSubscription (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getSubscriptionFrom (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getSubscriptionTo (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.getTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.isTrusted (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.replace (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactItem.update (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactItem — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask._doNotify (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask._getUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask.createSeqTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask.getContext (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask.getJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ContactTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ContactTask — INHERITS → messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask.isInstantaneous (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.EmptyGroupsTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.ItemsFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.ItemsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.ItemsFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.ROSTER_CONTEXT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveNotesTask — INHERITS → messenger.proto.xmpp.contacts.tasks.SeqTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask.getContext (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.createSeqTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.error (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.getContext (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.RemoveRosterItemsGroupsChain — INHERITS → messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask.getContext (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask — INHERITS → messenger.proto.xmpp.contacts.tasks.ContactTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem._updateSubTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getPresence (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem.getTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem.replace (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterItem.update (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterItem — INHERITS → messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask.run (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.RosterResultTask — INHERITS → messenger.proto.xmpp.contacts.tasks.SeqTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.SeqTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.SeqTask.isRequired (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.SeqTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.SeqTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.SeqTask — INHERITS → messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.TaskResult — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks.XMPP_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain — DECLARES_METHOD → messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain.next (Runtime class dictionary)
- messenger.proto.xmpp.contacts.roster_tasks._RosterItemsGroupsChain — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.roster_tasks — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.contacts.roster_tasks — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.contacts.roster_tasks — IMPORTS → messenger.proto.xmpp.errors (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:29Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 111 relationships.
