# messenger.proto.bw.entities runtime API

- Module: messenger.proto.bw.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:21Z
- Symbols: 108
- Resources: 0

## Runtime symbols

### messenger.proto.bw.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BWChannelEntity", 
    "BWChannelLightEntity", 
    "BWMemberEntity", 
    "BWUserEntity", 
    "ChannelDataWrapper", 
    "ChannelEntity", 
    "ChatEntity", 
    "LAZY_CHANNEL", 
    "LOG_ERROR", 
    "LobbyUserEntity", 
    "MemberEntity", 
    "PREBATTLE_CHAT_FLAG_TYPE", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_CHAT_FLAG", 
    "PRIMARY_CHANNEL_ORDER", 
    "PROTO_TYPE", 
    "ReprInjector", 
    "absolute_import", 
    "cgi", 
    "chat_shared", 
    "getPlayerDatabaseID", 
    "passCensor", 
    "unicode", 
    "viewitems"
  ]
}

### messenger.proto.bw.entities.BWChannelEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_nameToInvalidate", 
    "getFullName", 
    "getHistory", 
    "getID", 
    "getName", 
    "getPrebattleType", 
    "getPrimaryOrder", 
    "getProtoType", 
    "haveMembers", 
    "invalidateName", 
    "isAlwaysShow", 
    "isBattle", 
    "isClan", 
    "isLazy", 
    "isPrebattle", 
    "isPrivate", 
    "isSystem", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChannelEntity"
  ]
}

### messenger.proto.bw.entities.BWChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.getPrimaryOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.haveMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.invalidateName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.isAlwaysShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.isBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.isClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.isLazy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.isPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelEntity"
}

### messenger.proto.bw.entities.BWChannelLightEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BWChannelLightEntity__channelID", 
    "getID", 
    "getProtoType", 
    "setID"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity"
  ]
}

### messenger.proto.bw.entities.BWChannelLightEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelLightEntity"
}

### messenger.proto.bw.entities.BWChannelLightEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelLightEntity"
}

### messenger.proto.bw.entities.BWChannelLightEntity.setID

- Kind: method
- Signature: (self, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWChannelLightEntity"
}

### messenger.proto.bw.entities.BWMemberEntity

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

### messenger.proto.bw.entities.BWMemberEntity.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWMemberEntity"
}

### messenger.proto.bw.entities.BWMemberEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWMemberEntity"
}

### messenger.proto.bw.entities.BWUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_isOnline", 
    "clear", 
    "getProtoType", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.bw.entities.BWUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWUserEntity"
}

### messenger.proto.bw.entities.BWUserEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWUserEntity"
}

### messenger.proto.bw.entities.BWUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWUserEntity"
}

### messenger.proto.bw.entities.BWUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.BWUserEntity"
}

### messenger.proto.bw.entities.ChannelDataWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.wrappers._ChannelData"
  ]
}

### messenger.proto.bw.entities.ChannelEntity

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

### messenger.proto.bw.entities.ChannelEntity._onMemberStatusChanged

- Kind: method
- Signature: (self, member)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.addMembers

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.addMessage

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.addUnreadMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.clearHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.clearMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.clearUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getPrimaryOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getProtoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.getUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.hasMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.haveMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.isBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.isLazy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.isMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.isPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.removeMembers

- Kind: method
- Signature: (self, membersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.setClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.setMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChannelEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChannelEntity"
}

### messenger.proto.bw.entities.ChatEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getID", 
    "getPersistentState", 
    "getProtoType", 
    "setPersistentState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.entities.ChatEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChatEntity"
}

### messenger.proto.bw.entities.ChatEntity.getPersistentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChatEntity"
}

### messenger.proto.bw.entities.ChatEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChatEntity"
}

### messenger.proto.bw.entities.ChatEntity.setPersistentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ChatEntity"
}

### messenger.proto.bw.entities.LAZY_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.entities.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.entities.LobbyUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### messenger.proto.bw.entities.LobbyUserEntity._getScope

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getGlobalRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getNote

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.getResourceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.hasValidRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.setSharedProps

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.LobbyUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.LobbyUserEntity"
}

### messenger.proto.bw.entities.MemberEntity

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

### messenger.proto.bw.entities.MemberEntity.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.MemberEntity"
}

### messenger.proto.bw.entities.MemberEntity.getFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.MemberEntity"
}

### messenger.proto.bw.entities.MemberEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.MemberEntity"
}

### messenger.proto.bw.entities.MemberEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.MemberEntity"
}

### messenger.proto.bw.entities.MemberEntity.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.MemberEntity"
}

### messenger.proto.bw.entities.MemberEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.MemberEntity"
}

### messenger.proto.bw.entities.MemberEntity.setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.MemberEntity"
}

### messenger.proto.bw.entities.MemberEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.MemberEntity"
}

### messenger.proto.bw.entities.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### messenger.proto.bw.entities.PRIMARY_CHANNEL_ORDER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLAN", 
    "LAZY", 
    "OTHER", 
    "SYSTEM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.entities.PROTO_TYPE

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

### messenger.proto.bw.entities.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.entities.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ReprInjector"
}

### messenger.proto.bw.entities.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.entities.ReprInjector"
}

### messenger.proto.bw.entities.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.entities.passCensor

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw.entities.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### messenger.proto.bw.entities.viewitems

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

- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.getHistory (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.getID (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.getName (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.getPrimaryOrder (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.haveMembers (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.invalidateName (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.isAlwaysShow (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.isClan (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.isLazy (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.isPrivate (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelEntity.update (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelEntity — INHERITS → messenger.proto.entities.ChannelEntity (Runtime class __bases__)
- messenger.proto.bw.entities.BWChannelLightEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelLightEntity.getID (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelLightEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelLightEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelLightEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWChannelLightEntity.setID (Runtime class dictionary)
- messenger.proto.bw.entities.BWChannelLightEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw.entities.BWMemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWMemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.bw.entities.BWMemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWMemberEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw.entities.BWMemberEntity — INHERITS → messenger.proto.entities.MemberEntity (Runtime class __bases__)
- messenger.proto.bw.entities.BWUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWUserEntity.clear (Runtime class dictionary)
- messenger.proto.bw.entities.BWUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWUserEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw.entities.BWUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw.entities.BWUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.BWUserEntity.update (Runtime class dictionary)
- messenger.proto.bw.entities.BWUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.bw.entities.ChannelDataWrapper — INHERITS → messenger.proto.bw.wrappers._ChannelData (Runtime class __bases__)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity._onMemberStatusChanged (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.addMembers (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.addMessage (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.addUnreadMessage (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.clear (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.clearHistory (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.clearMembers (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.clearUnreadMessages (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getClientID (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getHistory (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getMember (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getMembers (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getName (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getPrimaryOrder (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getProtoData (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.getUnreadMessages (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.hasMember (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.haveMembers (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.isJoined (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.isLazy (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.isMessageShown (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.isPrivate (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.removeMembers (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.setClientID (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.setJoined (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.setMessageShown (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChannelEntity.update (Runtime class dictionary)
- messenger.proto.bw.entities.ChannelEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw.entities.ChannelEntity — INHERITS → messenger.proto.events.ChannelEvents (Runtime class __bases__)
- messenger.proto.bw.entities.ChatEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChatEntity.getID (Runtime class dictionary)
- messenger.proto.bw.entities.ChatEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChatEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.bw.entities.ChatEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChatEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw.entities.ChatEntity — DECLARES_METHOD → messenger.proto.bw.entities.ChatEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.bw.entities.ChatEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.entities.LAZY_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity._getScope (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.clear (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getClanAbbrev (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getClanInfo (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getClanRole (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getClientInfo (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getGlobalRating (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getGroups (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getNote (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.getResourceID (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.hasValidRating (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.bw.entities.LobbyUserEntity.update (Runtime class dictionary)
- messenger.proto.bw.entities.LobbyUserEntity — INHERITS → messenger.proto.entities.UserEntity (Runtime class __bases__)
- messenger.proto.bw.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.MemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.bw.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.MemberEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.MemberEntity.getID (Runtime class dictionary)
- messenger.proto.bw.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.MemberEntity.getName (Runtime class dictionary)
- messenger.proto.bw.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.MemberEntity.getStatus (Runtime class dictionary)
- messenger.proto.bw.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.MemberEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.MemberEntity.setStatus (Runtime class dictionary)
- messenger.proto.bw.entities.MemberEntity — DECLARES_METHOD → messenger.proto.bw.entities.MemberEntity.update (Runtime class dictionary)
- messenger.proto.bw.entities.MemberEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw.entities.MemberEntity — INHERITS → messenger.proto.events.MemberEvents (Runtime class __bases__)
- messenger.proto.bw.entities.PRIMARY_CHANNEL_ORDER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.entities.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.entities.ReprInjector — DECLARES_METHOD → messenger.proto.bw.entities.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.bw.entities.ReprInjector — DECLARES_METHOD → messenger.proto.bw.entities.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.bw.entities.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.entities.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw.entities — IMPORTS → cgi (Runtime module namespace reference)
- messenger.proto.bw.entities — IMPORTS → chat_shared (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:21Z | runtime_introspection | Read-only REPL inventory: 108 symbols and 106 relationships.
