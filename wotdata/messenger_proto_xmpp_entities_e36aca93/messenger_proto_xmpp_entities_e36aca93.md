# messenger.proto.xmpp.entities runtime API

- Module: messenger.proto.xmpp.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:12Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ChannelEntity", 
    "GAME_ONLINE_STATUS", 
    "LobbyUserEntity", 
    "MESSAGE_LIMIT", 
    "MESSAGE_TYPE", 
    "MemberEntity", 
    "MessengerStorageDescriptor", 
    "PRESENCE", 
    "PROTO_TYPE", 
    "ReprInjector", 
    "ShownMessagesStorage", 
    "USER_TAG", 
    "XMPPChatChannelEntity", 
    "XMPPChatSessionGameMember", 
    "XMPPChatSessionNonGameMember", 
    "XMPPMUCOccupant", 
    "XMPPMucChannelEntity", 
    "XMPPUserEntity", 
    "XMPP_BAN_COMPONENT", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XmppClanChannelEntity", 
    "XmppSystemChannelEntity", 
    "_XMPPChannelEntity", 
    "_XMPPMemberEntity", 
    "absolute_import", 
    "createItem", 
    "deque", 
    "makeClanRoomJID", 
    "makeSystemRoomJID"
  ]
}

### messenger.proto.xmpp.entities.ChannelEntity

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

### messenger.proto.xmpp.entities.ChannelEntity._onMemberStatusChanged

- Kind: method
- Signature: (self, member)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.addMembers

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.addMessage

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.addUnreadMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.clearHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.clearMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.clearUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getPrimaryOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getProtoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.getUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.hasMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.haveMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.isBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.isLazy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.isMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.isPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.removeMembers

- Kind: method
- Signature: (self, membersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.setClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.setMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.ChannelEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ChannelEntity", 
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

### messenger.proto.xmpp.entities.GAME_ONLINE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IN_CLAN_CHAT", 
    "IN_SEARCH", 
    "ONLINE", 
    "UNDEFINED", 
    "addBit", 
    "removeBit", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.entities.GAME_ONLINE_STATUS.addBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.GAME_ONLINE_STATUS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.GAME_ONLINE_STATUS.removeBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.GAME_ONLINE_STATUS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.GAME_ONLINE_STATUS.update

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.GAME_ONLINE_STATUS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "bit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_clanInfo", 
    "_getScope", 
    "_globalRating", 
    "_lobbyContext", 
    "_note", 
    "clear", 
    "getClanAbbrev", 
    "getClanInfo", 
    "getClanRole", 
    "getClientInfo", 
    "getFullName", 
    "getGOS", 
    "getGlobalRating", 
    "getGroups", 
    "getNote", 
    "getResourceID", 
    "hasValidRating", 
    "isOnline", 
    "setSharedProps", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.UserEntity"
  ]
}

### messenger.proto.xmpp.entities.LobbyUserEntity._getScope

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getGlobalRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getNote

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.getResourceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.hasValidRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.setSharedProps

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.LobbyUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.LobbyUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.xmpp.entities.MESSAGE_LIMIT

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

### messenger.proto.xmpp.entities.MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.entities.MemberEntity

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

### messenger.proto.xmpp.entities.MemberEntity.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MemberEntity", 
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

### messenger.proto.xmpp.entities.MemberEntity.getFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MemberEntity", 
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

### messenger.proto.xmpp.entities.MemberEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MemberEntity", 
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

### messenger.proto.xmpp.entities.MemberEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MemberEntity", 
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

### messenger.proto.xmpp.entities.MemberEntity.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MemberEntity", 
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

### messenger.proto.xmpp.entities.MemberEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MemberEntity", 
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

### messenger.proto.xmpp.entities.MemberEntity.setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MemberEntity", 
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

### messenger.proto.xmpp.entities.MemberEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MemberEntity", 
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

### messenger.proto.xmpp.entities.MessengerStorageDescriptor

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

### messenger.proto.xmpp.entities.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.MessengerStorageDescriptor", 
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

### messenger.proto.xmpp.entities.PRESENCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### messenger.proto.xmpp.entities.PROTO_TYPE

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

### messenger.proto.xmpp.entities.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.entities.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.ShownMessagesStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShownMessagesStorage__channelShownMessageIDs", 
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "getMessages", 
    "setMessages"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.proto.xmpp.entities.ShownMessagesStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.ShownMessagesStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.ShownMessagesStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.ShownMessagesStorage.getMessages

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.ShownMessagesStorage.setMessages

- Kind: method
- Signature: (self, channelID, messageIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.ShownMessagesStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelID", 
      "messageIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/shown_messages_storage.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.USER_TAG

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

### messenger.proto.xmpp.entities.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.USER_TAG", 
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

### messenger.proto.xmpp.entities.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.USER_TAG", 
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

### messenger.proto.xmpp.entities.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.USER_TAG", 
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

### messenger.proto.xmpp.entities.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.USER_TAG", 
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

### messenger.proto.xmpp.entities.XMPPChatChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_contactDBID", 
    "addMembers", 
    "getBanComponent", 
    "getMessageType", 
    "getPersistentState", 
    "isPrivate", 
    "removeMembers", 
    "setContact", 
    "setPersistentState", 
    "setUser"
  ], 
  "bases": [
    "messenger.proto.xmpp.entities._XMPPChannelEntity"
  ]
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.addMembers

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.getBanComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.getMessageType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.getPersistentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.removeMembers

- Kind: method
- Signature: (self, membersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "membersIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.setContact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "jid", 
      "presence", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.setPersistentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatChannelEntity.setUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatChannelEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "jid", 
      "nickname", 
      "presence"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:BigWorld.Presence>"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatSessionGameMember

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDatabaseID"
  ], 
  "bases": [
    "messenger.proto.xmpp.entities._XMPPMemberEntity"
  ]
}

### messenger.proto.xmpp.entities.XMPPChatSessionGameMember.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPChatSessionGameMember", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPChatSessionNonGameMember

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.entities._XMPPMemberEntity"
  ]
}

### messenger.proto.xmpp.entities.XMPPMUCOccupant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_affiliation", 
    "_role"
  ], 
  "bases": [
    "messenger.proto.xmpp.entities._XMPPMemberEntity"
  ]
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_channelType", 
    "_isClan", 
    "_isLazy", 
    "_isSystem", 
    "_password", 
    "addMembers", 
    "getBanComponent", 
    "getMember", 
    "getMessageType", 
    "getPassword", 
    "getPersistentState", 
    "isAlwaysShow", 
    "isClan", 
    "isLazy", 
    "isSystem", 
    "setPassword", 
    "setPersistentState"
  ], 
  "bases": [
    "messenger.proto.xmpp.entities._XMPPChannelEntity"
  ]
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.addMembers

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.getBanComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.getMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.getMessageType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.getPassword

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.getPersistentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.isAlwaysShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.isClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.isLazy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.setPassword

- Kind: method
- Signature: (self, password)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPMucChannelEntity.setPersistentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPMucChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_gos", 
    "_item", 
    "clear", 
    "getClientInfo", 
    "getGOS", 
    "getGroups", 
    "getItem", 
    "getItemType", 
    "getJID", 
    "getPersistentState", 
    "getProtoType", 
    "getResourceID", 
    "getSubscription", 
    "getTags", 
    "isOnline", 
    "removeTags", 
    "setPersistentState", 
    "setSharedProps", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.xmpp.entities.XMPPUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getPersistentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getResourceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.removeTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.setPersistentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.setSharedProps

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPPUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPPUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.xmpp.entities.XMPP_BAN_COMPONENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "CLAN", 
    "PREBATTLE", 
    "PRIVATE", 
    "STANDARD", 
    "USER", 
    "_STRING_TO_BITMASK", 
    "fromString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.entities.XMPP_BAN_COMPONENT.fromString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities.XMPP_BAN_COMPONENT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_constants.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.XMPP_MUC_CHANNEL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.entities.XmppClanChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.entities.XMPPMucChannelEntity"
  ]
}

### messenger.proto.xmpp.entities.XmppSystemChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.entities.XMPPMucChannelEntity"
  ]
}

### messenger.proto.xmpp.entities._XMPPChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_isStored", 
    "_jid", 
    "_name", 
    "_onShownMessagesRestoredFromCache", 
    "_shownMessageIDs", 
    "addMember", 
    "clear", 
    "getBanComponent", 
    "getFullName", 
    "getID", 
    "getMessageType", 
    "getName", 
    "getPersistentState", 
    "getProtoType", 
    "isMessageShown", 
    "removeMember", 
    "setJoined", 
    "setMessageShown", 
    "setName", 
    "setPersistentState", 
    "setStored", 
    "shownMessagesStorage"
  ], 
  "bases": [
    "messenger.proto.entities.ChannelEntity"
  ]
}

### messenger.proto.xmpp.entities._XMPPChannelEntity._onShownMessagesRestoredFromCache

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.addMember

- Kind: method
- Signature: (self, member)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "member"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.getBanComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.getMessageType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.getPersistentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.isMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.removeMember

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isJoined"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.setMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.setName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.setPersistentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPChannelEntity.setStored

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPChannelEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPMemberEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dbID", 
    "clear", 
    "getDatabaseID", 
    "getProtoType", 
    "isOnline"
  ], 
  "bases": [
    "messenger.proto.entities.MemberEntity"
  ]
}

### messenger.proto.xmpp.entities._XMPPMemberEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPMemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPMemberEntity.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPMemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPMemberEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPMemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities._XMPPMemberEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.entities._XMPPMemberEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/entities.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.createItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "databaseID", 
      "itemType", 
      "trusted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "True"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_items.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.entities.makeClanRoomJID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clandDbId", 
      "channelType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.entities.makeSystemRoomJID

- Kind: function
- Signature: (room=, channelType=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "room", 
      "channelType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 254, 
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

- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity._onMemberStatusChanged (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.addMembers (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.addUnreadMessage (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.clearHistory (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.clearMembers (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.clearUnreadMessages (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getClientID (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getHistory (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getMember (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getMembers (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getName (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getPrimaryOrder (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getProtoData (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.getUnreadMessages (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.hasMember (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.haveMembers (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.isJoined (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.isLazy (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.isMessageShown (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.isPrivate (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.removeMembers (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.setClientID (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.setJoined (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.setMessageShown (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.ChannelEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.entities.ChannelEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.ChannelEntity — INHERITS → messenger.proto.events.ChannelEvents (Runtime class __bases__)
- messenger.proto.xmpp.entities.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.xmpp.entities.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.xmpp.entities.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.xmpp.entities.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.xmpp.entities.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.xmpp.entities.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.xmpp.entities.GAME_ONLINE_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity._getScope (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getClanAbbrev (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getClanRole (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getFullName (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getGlobalRating (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getNote (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.getResourceID (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.hasValidRating (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.LobbyUserEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.entities.LobbyUserEntity — INHERITS → messenger.proto.entities.UserEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.MESSAGE_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.MemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.MemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.entities.MemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.MemberEntity.getFullName (Runtime class dictionary)
- messenger.proto.xmpp.entities.MemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.MemberEntity.getID (Runtime class dictionary)
- messenger.proto.xmpp.entities.MemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.MemberEntity.getName (Runtime class dictionary)
- messenger.proto.xmpp.entities.MemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.MemberEntity.getStatus (Runtime class dictionary)
- messenger.proto.xmpp.entities.MemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.MemberEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.entities.MemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.MemberEntity.setStatus (Runtime class dictionary)
- messenger.proto.xmpp.entities.MemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.MemberEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.entities.MemberEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.MemberEntity — INHERITS → messenger.proto.events.MemberEvents (Runtime class __bases__)
- messenger.proto.xmpp.entities.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.xmpp.entities.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.entities.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.entities.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.ReprInjector — DECLARES_METHOD → messenger.proto.xmpp.entities.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.xmpp.entities.ReprInjector — DECLARES_METHOD → messenger.proto.xmpp.entities.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.xmpp.entities.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.ShownMessagesStorage — DECLARES_METHOD → messenger.proto.xmpp.entities.ShownMessagesStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.entities.ShownMessagesStorage — DECLARES_METHOD → messenger.proto.xmpp.entities.ShownMessagesStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.entities.ShownMessagesStorage — DECLARES_METHOD → messenger.proto.xmpp.entities.ShownMessagesStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.entities.ShownMessagesStorage — DECLARES_METHOD → messenger.proto.xmpp.entities.ShownMessagesStorage.getMessages (Runtime class dictionary)
- messenger.proto.xmpp.entities.ShownMessagesStorage — DECLARES_METHOD → messenger.proto.xmpp.entities.ShownMessagesStorage.setMessages (Runtime class dictionary)
- messenger.proto.xmpp.entities.ShownMessagesStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.entities.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.entities.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.entities.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.entities.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.entities.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.entities.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.entities.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.entities.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.entities.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.addMembers (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.getBanComponent (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.getMessageType (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.isPrivate (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.removeMembers (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.setContact (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatChannelEntity.setUser (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatChannelEntity — INHERITS → messenger.proto.xmpp.entities._XMPPChannelEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.XMPPChatSessionGameMember — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPChatSessionGameMember.getDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPChatSessionGameMember — INHERITS → messenger.proto.xmpp.entities._XMPPMemberEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.XMPPChatSessionNonGameMember — INHERITS → messenger.proto.xmpp.entities._XMPPMemberEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.XMPPMUCOccupant — INHERITS → messenger.proto.xmpp.entities._XMPPMemberEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.addMembers (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.getBanComponent (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.getMember (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.getMessageType (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.getPassword (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.isAlwaysShow (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.isClan (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.isLazy (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.setPassword (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPMucChannelEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPMucChannelEntity — INHERITS → messenger.proto.xmpp.entities._XMPPChannelEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getItem (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getJID (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getProtoType (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getResourceID (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getSubscription (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.getTags (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPPUserEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPPUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.XMPP_BAN_COMPONENT — DECLARES_METHOD → messenger.proto.xmpp.entities.XMPP_BAN_COMPONENT.fromString (Runtime class dictionary)
- messenger.proto.xmpp.entities.XMPP_BAN_COMPONENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.XMPP_MUC_CHANNEL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.entities.XmppClanChannelEntity — INHERITS → messenger.proto.xmpp.entities.XMPPMucChannelEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.XmppSystemChannelEntity — INHERITS → messenger.proto.xmpp.entities.XMPPMucChannelEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity._onShownMessagesRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.addMember (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.getBanComponent (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.getID (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.getMessageType (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.getName (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.getProtoType (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.isMessageShown (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.removeMember (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.setJoined (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.setMessageShown (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.setName (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPChannelEntity.setStored (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPChannelEntity — INHERITS → messenger.proto.entities.ChannelEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities._XMPPMemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPMemberEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPMemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPMemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPMemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPMemberEntity.getProtoType (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPMemberEntity — DECLARES_METHOD → messenger.proto.xmpp.entities._XMPPMemberEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.entities._XMPPMemberEntity — INHERITS → messenger.proto.entities.MemberEntity (Runtime class __bases__)
- messenger.proto.xmpp.entities.deque — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:12Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 159 relationships.
