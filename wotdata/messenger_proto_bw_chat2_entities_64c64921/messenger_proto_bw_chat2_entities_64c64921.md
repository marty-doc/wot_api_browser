# messenger.proto.bw_chat2.entities runtime API

- Module: messenger.proto.bw_chat2.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:24Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "attribute_count": 7, 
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
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity"
}

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity"
}

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity"
}

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.isBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity"
}

### messenger.proto.bw_chat2.entities.BWMemberEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "messenger.proto.bw_chat2.entities.BWMemberEntity"
}

### messenger.proto.bw_chat2.entities.BWMemberEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWMemberEntity"
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.isPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

### messenger.proto.bw_chat2.entities.CHAT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 43, 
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
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.addMembers

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.addMessage

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.addUnreadMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.clearHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.clearMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.clearUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getPrimaryOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getProtoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.getUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.hasMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.haveMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isLazy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.removeMembers

- Kind: method
- Signature: (self, membersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.setClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.setMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

### messenger.proto.bw_chat2.entities.ChannelProtoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ChannelProtoData(chatType, settings)

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

### messenger.proto.bw_chat2.entities.ChannelProtoData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ChannelProtoData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

### messenger.proto.bw_chat2.entities.ChannelProtoData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ChannelProtoData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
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
  "attribute_count": 19, 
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
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

### messenger.proto.bw_chat2.entities.MemberEntity.getFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

### messenger.proto.bw_chat2.entities.MemberEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

### messenger.proto.bw_chat2.entities.MemberEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

### messenger.proto.bw_chat2.entities.MemberEntity.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

### messenger.proto.bw_chat2.entities.MemberEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

### messenger.proto.bw_chat2.entities.MemberEntity.setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

### messenger.proto.bw_chat2.entities.MemberEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

### messenger.proto.bw_chat2.entities.PROTO_TYPE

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

### messenger.proto.bw_chat2.entities._BWChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "messenger.proto.bw_chat2.entities._BWChannelEntity"
}

### messenger.proto.bw_chat2.entities._BWChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.entities._BWChannelEntity"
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

- 2026-12-13T12:34:24Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 70 relationships.
