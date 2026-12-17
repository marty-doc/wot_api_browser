# messenger.proto.bw_chat2.entities runtime API

- Module: messenger.proto.bw_chat2.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:37Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BWBattleChannelEntity", 
    "BWMemberEntity", 
    "BWUnitChannelEntity", 
    "CHAT_TYPE", 
    "ChannelEntity", 
    "ChannelProtoData", 
    "MemberEntity", 
    "PREBATTLE_TYPE_NAMES", 
    "PROTO_TYPE", 
    "_BWChannelEntity", 
    "absolute_import", 
    "channel_num_gen"
  ]
}

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getFullName", 
    "getID", 
    "getName", 
    "isBattle"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.entities._BWChannelEntity"
  ]
}

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.isBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.BWMemberEntity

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

### messenger.proto.bw_chat2.entities.BWMemberEntity.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWMemberEntity", 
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

### messenger.proto.bw_chat2.entities.BWMemberEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWMemberEntity", 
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

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getFullName", 
    "getID", 
    "getName", 
    "getPrebattleType", 
    "isPrebattle"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.entities._BWChannelEntity"
  ]
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.isPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.CHAT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ARENA", 
    "UNIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.entities.ChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_clientID", 
    "_data", 
    "_history", 
    "_isJoined", 
    "_members", 
    "_onMemberStatusChanged", 
    "_unreadMessages", 
    "addMembers", 
    "addMessage", 
    "addUnreadMessage", 
    "clear", 
    "clearHistory", 
    "clearMembers", 
    "clearUnreadMessages", 
    "getClientID", 
    "getFullName", 
    "getHistory", 
    "getMember", 
    "getMembers", 
    "getName", 
    "getPrebattleType", 
    "getPrimaryOrder", 
    "getProtoData", 
    "getUnreadMessages", 
    "hasMember", 
    "haveMembers", 
    "isBattle", 
    "isJoined", 
    "isLazy", 
    "isMessageShown", 
    "isPrebattle", 
    "isPrivate", 
    "isSystem", 
    "removeMembers", 
    "setClientID", 
    "setJoined", 
    "setMessageShown", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity", 
    "messenger.proto.events.ChannelEvents"
  ]
}

### messenger.proto.bw_chat2.entities.ChannelEntity._onMemberStatusChanged

- Kind: method
- Signature: (self, member)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "member"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.addMembers

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.addMessage

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.addUnreadMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.clearHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.clearMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.clearUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getPrimaryOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getProtoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.hasMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.haveMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isLazy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.removeMembers

- Kind: method
- Signature: (self, membersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "membersIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.setClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isJoined"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.setMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.entities.ChannelProtoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ChannelProtoData(chatType, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chatType", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.bw_chat2.entities.ChannelProtoData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelProtoData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ChannelProtoData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.ChannelProtoData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ChannelProtoData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.entities.ChannelProtoData.chatType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

### messenger.proto.bw_chat2.entities.ChannelProtoData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

### messenger.proto.bw_chat2.entities.MemberEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_memberID", 
    "_nickName", 
    "_status", 
    "getDatabaseID", 
    "getFullName", 
    "getID", 
    "getName", 
    "getStatus", 
    "isOnline", 
    "lobbyContext", 
    "setStatus", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity", 
    "messenger.proto.events.MemberEvents"
  ]
}

### messenger.proto.bw_chat2.entities.MemberEntity.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.MemberEntity.getFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isClan", 
      "isRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.MemberEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.MemberEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.MemberEntity.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.MemberEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.MemberEntity.setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities.MemberEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.entities.PROTO_TYPE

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

### messenger.proto.bw_chat2.entities._BWChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getProtoType", 
    "isSystem"
  ], 
  "bases": [
    "messenger.proto.entities.ChannelEntity"
  ]
}

### messenger.proto.bw_chat2.entities._BWChannelEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities._BWChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.entities._BWChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities._BWChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/entities.py", 
    "first_line": 20, 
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

- messenger.proto.bw_chat2.entities.BWBattleChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWBattleChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity — INHERITS → messenger.proto.bw_chat2.entities._BWChannelEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.BWMemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWMemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWMemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWMemberEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWMemberEntity — INHERITS → messenger.proto.entities.MemberEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.BWUnitChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity — INHERITS → messenger.proto.bw_chat2.entities._BWChannelEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.CHAT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity._onMemberStatusChanged (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.addMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.addMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.addUnreadMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.clearHistory (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.clearMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.clearUnreadMessages (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getClientID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getHistory (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getMember (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getPrimaryOrder (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getProtoData (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.getUnreadMessages (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.hasMember (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.haveMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.isJoined (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.isLazy (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.isMessageShown (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.isPrivate (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.removeMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.setClientID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.setJoined (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.setMessageShown (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelEntity.update (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.ChannelEntity — INHERITS → messenger.proto.events.ChannelEvents (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.ChannelProtoData — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelProtoData._asdict (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelProtoData — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelProtoData._make (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelProtoData — DECLARES_METHOD → messenger.proto.bw_chat2.entities.ChannelProtoData._replace (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelProtoData — DECLARES_PROPERTY → messenger.proto.bw_chat2.entities.ChannelProtoData.chatType (Runtime property descriptor)
- messenger.proto.bw_chat2.entities.ChannelProtoData — DECLARES_PROPERTY → messenger.proto.bw_chat2.entities.ChannelProtoData.settings (Runtime property descriptor)
- messenger.proto.bw_chat2.entities.ChannelProtoData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.MemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.MemberEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.MemberEntity.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.MemberEntity.getName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.MemberEntity.getStatus (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.MemberEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.MemberEntity.setStatus (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities.MemberEntity.update (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.MemberEntity — INHERITS → messenger.proto.events.MemberEvents (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.entities._BWChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities._BWChannelEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.entities._BWChannelEntity — DECLARES_METHOD → messenger.proto.bw_chat2.entities._BWChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.bw_chat2.entities._BWChannelEntity — INHERITS → messenger.proto.entities.ChannelEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:37Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 70 relationships.
