# messenger.proto.shared_find_criteria runtime API

- Module: messenger.proto.shared_find_criteria
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:01Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### messenger.proto.shared_find_criteria

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FriendsFindCriteria", 
    "IEntityFindCriteria", 
    "IgnoredFindCriteria", 
    "LOG_WARNING", 
    "MutedFindCriteria", 
    "MutualFriendsFindCriteria", 
    "OnlineFindCriteria", 
    "PendingFriendsCandidatesFindCriteria", 
    "ProtoFindCriteria", 
    "USER_TAG", 
    "UserTagsFindCriteria", 
    "absolute_import"
  ]
}

### messenger.proto.shared_find_criteria.FriendsFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### messenger.proto.shared_find_criteria.IEntityFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.shared_find_criteria.IEntityFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.IEntityFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.IgnoredFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setOnlineMode"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### messenger.proto.shared_find_criteria.IgnoredFindCriteria.setOnlineMode

- Kind: method
- Signature: (self, onlineMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.IgnoredFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlineMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.shared_find_criteria.MutedFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### messenger.proto.shared_find_criteria.MutualFriendsFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.FriendsFindCriteria"
  ]
}

### messenger.proto.shared_find_criteria.MutualFriendsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.MutualFriendsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.OnlineFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_checkOnlineMode", 
    "filter", 
    "getOnlineMode", 
    "setOnlineMode"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.shared_find_criteria.OnlineFindCriteria._checkOnlineMode

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.OnlineFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.OnlineFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.OnlineFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.OnlineFindCriteria.getOnlineMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.OnlineFindCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.OnlineFindCriteria.setOnlineMode

- Kind: method
- Signature: (self, onlineMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.OnlineFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlineMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.PendingFriendsCandidatesFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### messenger.proto.shared_find_criteria.ProtoFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ProtoFindCriteria__protoType", 
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### messenger.proto.shared_find_criteria.ProtoFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.ProtoFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.USER_TAG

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

### messenger.proto.shared_find_criteria.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.USER_TAG", 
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

### messenger.proto.shared_find_criteria.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.USER_TAG", 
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

### messenger.proto.shared_find_criteria.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.USER_TAG", 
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

### messenger.proto.shared_find_criteria.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.USER_TAG", 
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

### messenger.proto.shared_find_criteria.UserTagsFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addTags", 
    "filter", 
    "removeTags"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.OnlineFindCriteria"
  ]
}

### messenger.proto.shared_find_criteria.UserTagsFindCriteria.addTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.UserTagsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.UserTagsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.UserTagsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_find_criteria.UserTagsFindCriteria.removeTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_find_criteria.UserTagsFindCriteria", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_find_criteria.py", 
    "first_line": 55, 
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

- messenger.proto.shared_find_criteria.FriendsFindCriteria — INHERITS → messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.IEntityFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.IEntityFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.IEntityFindCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.shared_find_criteria.IgnoredFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.IgnoredFindCriteria.setOnlineMode (Runtime class dictionary)
- messenger.proto.shared_find_criteria.IgnoredFindCriteria — INHERITS → messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.MutedFindCriteria — INHERITS → messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.MutualFriendsFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.MutualFriendsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.MutualFriendsFindCriteria — INHERITS → messenger.proto.shared_find_criteria.FriendsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.OnlineFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.OnlineFindCriteria._checkOnlineMode (Runtime class dictionary)
- messenger.proto.shared_find_criteria.OnlineFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.OnlineFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.OnlineFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.OnlineFindCriteria.getOnlineMode (Runtime class dictionary)
- messenger.proto.shared_find_criteria.OnlineFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.OnlineFindCriteria.setOnlineMode (Runtime class dictionary)
- messenger.proto.shared_find_criteria.OnlineFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.PendingFriendsCandidatesFindCriteria — INHERITS → messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.ProtoFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.ProtoFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.ProtoFindCriteria — INHERITS → messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.USER_TAG — DECLARES_METHOD → messenger.proto.shared_find_criteria.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.USER_TAG — DECLARES_METHOD → messenger.proto.shared_find_criteria.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.USER_TAG — DECLARES_METHOD → messenger.proto.shared_find_criteria.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.USER_TAG — DECLARES_METHOD → messenger.proto.shared_find_criteria.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.shared_find_criteria.UserTagsFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.UserTagsFindCriteria.addTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.UserTagsFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.UserTagsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.UserTagsFindCriteria — DECLARES_METHOD → messenger.proto.shared_find_criteria.UserTagsFindCriteria.removeTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.UserTagsFindCriteria — INHERITS → messenger.proto.shared_find_criteria.OnlineFindCriteria (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:01Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 25 relationships.
