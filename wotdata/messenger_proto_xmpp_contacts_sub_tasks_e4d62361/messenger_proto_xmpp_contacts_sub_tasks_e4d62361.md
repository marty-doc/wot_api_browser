# messenger.proto.xmpp.contacts.sub_tasks runtime API

- Module: messenger.proto.xmpp.contacts.sub_tasks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:10Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.contacts.sub_tasks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ApproveSubscriptionTask", 
    "AskSubscriptionTask", 
    "CLIENT_ACTION_ID", 
    "CancelSubscriptionTask", 
    "SyncSubscriptionTask", 
    "TaskResult", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "_ChangeSubscriptionTask", 
    "_SUB", 
    "absolute_import", 
    "errors"
  ]
}

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask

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

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask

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

### messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask._getError

- Kind: method
- Signature: (self, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.CLIENT_ACTION_ID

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

### messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask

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

### messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask.isInstantaneous

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask", 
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

### messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doRun", 
    "_doSync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
  ]
}

### messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask._doRun

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/roster_tasks.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask._doSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask", 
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
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/roster_tasks.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.contacts.sub_tasks.TaskResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### messenger.proto.xmpp.contacts.sub_tasks.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG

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

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.USER_TAG", 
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

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.USER_TAG", 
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

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.USER_TAG", 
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

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.USER_TAG", 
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

### messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_auto"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask"
  ]
}

### messenger.proto.xmpp.contacts.sub_tasks._SUB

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask.isInstantaneous (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.TaskResult — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask — INHERITS → messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks._SUB — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks — IMPORTS → messenger.proto.xmpp.errors (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:10Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 26 relationships.
