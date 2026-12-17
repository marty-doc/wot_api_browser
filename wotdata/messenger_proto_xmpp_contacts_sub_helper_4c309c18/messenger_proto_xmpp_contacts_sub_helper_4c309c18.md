# messenger.proto.xmpp.contacts.sub_helper runtime API

- Module: messenger.proto.xmpp.contacts.sub_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:09Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.contacts.sub_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ApproveSubscriptionTask", 
    "AskSubscriptionTask", 
    "CONTACT_ERROR_ID", 
    "CONTACT_LIMIT", 
    "CancelSubscriptionTask", 
    "ClientContactError", 
    "ClientIntLimitError", 
    "InboundSubscriptionsBatch", 
    "ItemsFindCriteria", 
    "LIMIT_ERROR_ID", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "SubPendingItem", 
    "SubscriptionsRestrictions", 
    "USER_TAG", 
    "UsersStorage", 
    "XMPP_ITEM_TYPE", 
    "_INBOUND_SUB_REMOVE_TAGS", 
    "_LOG", 
    "_SUB", 
    "absolute_import", 
    "entities", 
    "g_logOutput", 
    "g_messengerEvents", 
    "g_settings"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "_tasks", 
    "clone", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "groups", 
      "sub", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "groups", 
      "sub", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.CONTACT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### messenger.proto.xmpp.contacts.sub_helper.CONTACT_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doRun", 
    "isInstantaneous"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_tasks.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.ClientContactError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.ClientContactError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.ClientContactError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.ClientIntLimitError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.ClientIntLimitError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.ClientIntLimitError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/errors.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_approve", 
    "_approveTasks", 
    "_cancel", 
    "_cancelTasks", 
    "_ignore", 
    "_newRqs", 
    "_oldRqs", 
    "_populate", 
    "_reset", 
    "_subs", 
    "_validate", 
    "addSubs", 
    "clear", 
    "process", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._approve

- Kind: method
- Signature: (self, jid, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._cancel

- Kind: method
- Signature: (self, jid, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._ignore

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._populate

- Kind: method
- Signature: (self, taskQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "taskQueue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch.addSubs

- Kind: method
- Signature: (self, subs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch.process

- Kind: method
- Signature: (self, taskQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "taskQueue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.ItemsFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ItemsFindCriteria__itemTypes", 
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.ItemsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.ItemsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/find_criteria.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.LIMIT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### messenger.proto.xmpp.contacts.sub_helper.MessengerStorageDescriptor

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

### messenger.proto.xmpp.contacts.sub_helper.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.MessengerStorageDescriptor", 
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

### messenger.proto.xmpp.contacts.sub_helper.PROTO_TYPE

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

### messenger.proto.xmpp.contacts.sub_helper.SubPendingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_receivedAt", 
    "getItemType", 
    "receivedAt", 
    "setTrusted"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.SubPendingItem.getItemType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.SubPendingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.SubPendingItem.receivedAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.SubPendingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.SubPendingItem.setTrusted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.SubPendingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_cachedRosterCount", 
    "_getRosterCount", 
    "_useCachedCounts", 
    "canAddFriends", 
    "canApproveFriendship", 
    "canCancelFriendship", 
    "setToUseCachedCounts", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions._getRosterCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions.canAddFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions.canApproveFriendship

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions.canCancelFriendship

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions.setToUseCachedCounts

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/sub_helper.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_helper.USER_TAG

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

### messenger.proto.xmpp.contacts.sub_helper.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.USER_TAG", 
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

### messenger.proto.xmpp.contacts.sub_helper.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.USER_TAG", 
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

### messenger.proto.xmpp.contacts.sub_helper.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.USER_TAG", 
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

### messenger.proto.xmpp.contacts.sub_helper.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.USER_TAG", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage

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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_helper.UsersStorage", 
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

### messenger.proto.xmpp.contacts.sub_helper.XMPP_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### messenger.proto.xmpp.contacts.sub_helper._LOG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### messenger.proto.xmpp.contacts.sub_helper._SUB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "PENDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.contacts.sub_helper.g_logOutput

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

- messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.ApproveSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.AskSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.CONTACT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.CONTACT_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask.isInstantaneous (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.CancelSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.ClientContactError — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.ClientContactError.createError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.ClientContactError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.ClientIntLimitError — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.ClientIntLimitError.createError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.ClientIntLimitError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._approve (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._cancel (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._ignore (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._populate (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._reset (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch._validate (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch.addSubs (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch.process (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.InboundSubscriptionsBatch — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.ItemsFindCriteria — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.ItemsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.ItemsFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.LIMIT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.SubPendingItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.SubPendingItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.SubPendingItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.SubPendingItem.receivedAt (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.SubPendingItem — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.SubPendingItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.SubPendingItem — INHERITS → messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions._getRosterCount (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions.canAddFriends (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions.canApproveFriendship (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions.canCancelFriendship (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions.setToUseCachedCounts (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.SubscriptionsRestrictions — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_helper.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_helper.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper.XMPP_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper._LOG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper._SUB — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_helper — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.contacts.sub_helper — IMPORTS → messenger.proto.xmpp.entities (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:09Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 85 relationships.
