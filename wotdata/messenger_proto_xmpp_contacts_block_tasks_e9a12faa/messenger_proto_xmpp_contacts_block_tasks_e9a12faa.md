# messenger.proto.xmpp.contacts.block_tasks runtime API

- Module: messenger.proto.xmpp.contacts.block_tasks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:28Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.contacts.block_tasks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AddBlockItemTask", 
    "BlockItem", 
    "BlockListResultTask", 
    "CLIENT_ACTION_ID", 
    "CLIENT_LOG_AREA", 
    "ContactJID", 
    "ContactTask", 
    "IQTask", 
    "ItemsFindCriteria", 
    "PROTO_TYPE", 
    "RemoveBlockItemTask", 
    "SeqTask", 
    "SoftException", 
    "SyncBlockItemTask", 
    "TaskResult", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "XMPP_ITEM_TYPE", 
    "_BlockItemTask", 
    "_syncBlockItem", 
    "absolute_import", 
    "blocking_cmd", 
    "entities", 
    "errors", 
    "findFirst", 
    "g_logOutput", 
    "viewitems"
  ]
}

### messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "set"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.block_tasks._BlockItemTask"
  ]
}

### messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask.set

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks.BlockItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_setResource", 
    "getItemType", 
    "isOnline", 
    "setTrusted"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

### messenger.proto.xmpp.contacts.block_tasks.BlockItem._setResource

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.BlockItem"
}

### messenger.proto.xmpp.contacts.block_tasks.BlockItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.BlockItem"
}

### messenger.proto.xmpp.contacts.block_tasks.BlockItem.isOnline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.BlockItem"
}

### messenger.proto.xmpp.contacts.block_tasks.BlockItem.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.BlockItem"
}

### messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRun", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.SeqTask"
  ]
}

### messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask"
}

### messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask.result

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask"
}

### messenger.proto.xmpp.contacts.block_tasks.CLIENT_ACTION_ID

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

### messenger.proto.xmpp.contacts.block_tasks.CLIENT_LOG_AREA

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

### messenger.proto.xmpp.contacts.block_tasks.ContactJID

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

### messenger.proto.xmpp.contacts.block_tasks.ContactJID.getBareJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactJID"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask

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

### messenger.proto.xmpp.contacts.block_tasks.ContactTask._doNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask._getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask.canShadowMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask.createSeqTask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ContactTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ContactTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_doRun", 
    "_error", 
    "_getError", 
    "_iqID", 
    "_shadowPath", 
    "canShadowMode", 
    "clear", 
    "error", 
    "getID", 
    "getShadowData", 
    "handleIQ", 
    "result", 
    "run", 
    "set", 
    "setID", 
    "setShadowMode"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks._Task"
  ]
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.canShadowMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.error

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.getShadowData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.result

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.set

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.setID

- Kind: method
- Signature: (self, iqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.IQTask.setShadowMode

- Kind: method
- Signature: (self, actionID, isFinal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.IQTask"
}

### messenger.proto.xmpp.contacts.block_tasks.ItemsFindCriteria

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

### messenger.proto.xmpp.contacts.block_tasks.ItemsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.ItemsFindCriteria"
}

### messenger.proto.xmpp.contacts.block_tasks.PROTO_TYPE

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

### messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "set"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.block_tasks._BlockItemTask"
  ]
}

### messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask.set

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks.SeqTask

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

### messenger.proto.xmpp.contacts.block_tasks.SeqTask.isRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.SeqTask"
}

### messenger.proto.xmpp.contacts.block_tasks.SeqTask.sync

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.SeqTask"
}

### messenger.proto.xmpp.contacts.block_tasks.SoftException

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

### messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_doRun", 
    "_handlers", 
    "set"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.IQTask"
  ]
}

### messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask.set

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks.TaskResult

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

### messenger.proto.xmpp.contacts.block_tasks.USER_ACTION_ID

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

### messenger.proto.xmpp.contacts.block_tasks.USER_TAG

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

### messenger.proto.xmpp.contacts.block_tasks.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.USER_TAG"
}

### messenger.proto.xmpp.contacts.block_tasks.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.USER_TAG"
}

### messenger.proto.xmpp.contacts.block_tasks.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.USER_TAG"
}

### messenger.proto.xmpp.contacts.block_tasks.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks.USER_TAG"
}

### messenger.proto.xmpp.contacts.block_tasks.XMPP_ITEM_TYPE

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

### messenger.proto.xmpp.contacts.block_tasks._BlockItemTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doSync", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.ContactTask"
  ]
}

### messenger.proto.xmpp.contacts.block_tasks._BlockItemTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks._BlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks._BlockItemTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.block_tasks._BlockItemTask"
}

### messenger.proto.xmpp.contacts.block_tasks._syncBlockItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.contacts.block_tasks.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.contacts.block_tasks.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.contacts.block_tasks.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask.set (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.AddBlockItemTask — INHERITS → messenger.proto.xmpp.contacts.block_tasks._BlockItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.BlockItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.BlockItem._setResource (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.BlockItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.BlockItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.BlockItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.BlockItem.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.BlockItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.BlockItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.BlockItem — INHERITS → messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.BlockListResultTask — INHERITS → messenger.proto.xmpp.contacts.tasks.SeqTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.CLIENT_LOG_AREA — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.ContactJID — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactJID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactJID — INHERITS → messenger.proto.xmpp.jid.JID (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.ContactJID — INHERITS → messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask._doNotify (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask._getUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask.createSeqTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask.getContext (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask.getJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ContactTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ContactTask — INHERITS → messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.error (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.getID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.getShadowData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.run (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.set (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.setID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.IQTask.setShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.IQTask — INHERITS → messenger.proto.xmpp.contacts.tasks._Task (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.ItemsFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.ItemsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.ItemsFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask.set (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.RemoveBlockItemTask — INHERITS → messenger.proto.xmpp.contacts.block_tasks._BlockItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.SeqTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.SeqTask.isRequired (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.SeqTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.SeqTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.SeqTask — INHERITS → messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask.set (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.SyncBlockItemTask — INHERITS → messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.TaskResult — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks.XMPP_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks._BlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks._BlockItemTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks._BlockItemTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.block_tasks._BlockItemTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.block_tasks._BlockItemTask — INHERITS → messenger.proto.xmpp.contacts.tasks.ContactTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.block_tasks — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.contacts.block_tasks — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.contacts.block_tasks — IMPORTS → messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp.contacts.block_tasks — IMPORTS → messenger.proto.xmpp.extensions.blocking_cmd (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:28Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 71 relationships.
