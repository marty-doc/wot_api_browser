# messenger.proto.entities runtime API

- Module: messenger.proto.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:25Z
- Symbols: 275
- Resources: 0

## Runtime symbols

### messenger.proto.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BattleUserEntity", 
    "ChannelEntity", 
    "ChannelEvents", 
    "ChatEntity", 
    "ClanInfo", 
    "CurrentBattleUserEntity", 
    "CurrentLobbyUserEntity", 
    "GAME_ONLINE_STATUS", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "LobbyUserEntity", 
    "MESSAGES_HISTORY_MAX_LEN", 
    "MESSENGER_COMMAND_TYPE", 
    "MemberEntity", 
    "MemberEvents", 
    "MessengerStorageDescriptor", 
    "OutChatCommand", 
    "PRIMARY_CHANNEL_ORDER", 
    "ReceivedBattleChatCommand", 
    "ReceivedUnitChatCommand", 
    "ReprInjector", 
    "SequenceIDGenerator", 
    "SharedUserEntity", 
    "USER_DEFAULT_NAME_PREFIX", 
    "USER_GUI_TYPE", 
    "USER_TAG", 
    "UserEntity", 
    "UserEntityScope", 
    "UsersStorage", 
    "_ChatCommand", 
    "_g_namesGenerator", 
    "_generateUserName", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "i18n", 
    "listvalues", 
    "typing"
  ]
}

### messenger.proto.entities.BattleUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getScope", 
    "_sessionProvider", 
    "getFullName", 
    "setSharedProps"
  ], 
  "bases": [
    "messenger.proto.entities.UserEntity"
  ]
}

### messenger.proto.entities.BattleUserEntity._getScope

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.BattleUserEntity"
}

### messenger.proto.entities.BattleUserEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.BattleUserEntity"
}

### messenger.proto.entities.BattleUserEntity.setSharedProps

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.BattleUserEntity"
}

### messenger.proto.entities.ChannelEntity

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

### messenger.proto.entities.ChannelEntity._onMemberStatusChanged

- Kind: method
- Signature: (self, member)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.addMembers

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.addMessage

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.addUnreadMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.clearHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.clearMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.clearUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getPrimaryOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getProtoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.getUnreadMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.hasMember

- Kind: method
- Signature: (self, memberID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.haveMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.isBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.isLazy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.isMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.isPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.isSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.removeMembers

- Kind: method
- Signature: (self, membersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.setClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.setMessageShown

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEntity"
}

### messenger.proto.entities.ChannelEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChannelEvents__eventManager", 
    "clear", 
    "onChannelInfoUpdated", 
    "onConnectStateChanged", 
    "onMemberStatusChanged", 
    "onMembersListChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.entities.ChannelEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChannelEvents"
}

### messenger.proto.entities.ChatEntity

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

### messenger.proto.entities.ChatEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChatEntity"
}

### messenger.proto.entities.ChatEntity.getPersistentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChatEntity"
}

### messenger.proto.entities.ChatEntity.getProtoType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChatEntity"
}

### messenger.proto.entities.ChatEntity.setPersistentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ChatEntity"
}

### messenger.proto.entities.ClanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.entities.ClanInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ClanInfo"
}

### messenger.proto.entities.ClanInfo.isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ClanInfo"
}

### messenger.proto.entities.ClanInfo.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ClanInfo"
}

### messenger.proto.entities.CurrentBattleUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getGuiType", 
    "getTags", 
    "isCurrentPlayer"
  ], 
  "bases": [
    "messenger.proto.entities.BattleUserEntity"
  ]
}

### messenger.proto.entities.CurrentBattleUserEntity.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.CurrentBattleUserEntity"
}

### messenger.proto.entities.CurrentBattleUserEntity.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.CurrentBattleUserEntity"
}

### messenger.proto.entities.CurrentBattleUserEntity.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.CurrentBattleUserEntity"
}

### messenger.proto.entities.CurrentLobbyUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getGuiType", 
    "getTags", 
    "isCurrentPlayer", 
    "isOnline"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.entities.CurrentLobbyUserEntity.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.CurrentLobbyUserEntity"
}

### messenger.proto.entities.CurrentLobbyUserEntity.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.CurrentLobbyUserEntity"
}

### messenger.proto.entities.CurrentLobbyUserEntity.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.CurrentLobbyUserEntity"
}

### messenger.proto.entities.CurrentLobbyUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.CurrentLobbyUserEntity"
}

### messenger.proto.entities.GAME_ONLINE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### messenger.proto.entities.GAME_ONLINE_STATUS.addBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.GAME_ONLINE_STATUS"
}

### messenger.proto.entities.GAME_ONLINE_STATUS.removeBit

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.GAME_ONLINE_STATUS"
}

### messenger.proto.entities.GAME_ONLINE_STATUS.update

- Kind: method
- Signature: (cls, status, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.GAME_ONLINE_STATUS"
}

### messenger.proto.entities.IBattleSessionProvider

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

### messenger.proto.entities.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.IBattleSessionProvider"
}

### messenger.proto.entities.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.entities.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ILobbyContext"
}

### messenger.proto.entities.LobbyUserEntity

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

### messenger.proto.entities.LobbyUserEntity._getScope

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getGlobalRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getNote

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.getResourceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.hasValidRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.setSharedProps

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.LobbyUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.LobbyUserEntity"
}

### messenger.proto.entities.MESSAGES_HISTORY_MAX_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.entities.MESSENGER_COMMAND_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.entities.MemberEntity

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

### messenger.proto.entities.MemberEntity.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

### messenger.proto.entities.MemberEntity.getFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

### messenger.proto.entities.MemberEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

### messenger.proto.entities.MemberEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

### messenger.proto.entities.MemberEntity.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

### messenger.proto.entities.MemberEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

### messenger.proto.entities.MemberEntity.setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

### messenger.proto.entities.MemberEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEntity"
}

### messenger.proto.entities.MemberEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MemberEvents__eventManager", 
    "clear", 
    "onMemberStatusChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.entities.MemberEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MemberEvents"
}

### messenger.proto.entities.MessengerStorageDescriptor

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

### messenger.proto.entities.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.MessengerStorageDescriptor"
}

### messenger.proto.entities.OutChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

### messenger.proto.entities.PRIMARY_CHANNEL_ORDER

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

### messenger.proto.entities.ReceivedBattleChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_getCommandSenderVehMarker", 
    "_getCommandVehMarker", 
    "_getSoundNotification", 
    "getCellIndex", 
    "getCommandText", 
    "getCommandType", 
    "getFirstTargetID", 
    "getPosition3D", 
    "getSecondTargetID", 
    "getSenderID", 
    "getSenderVehMarker", 
    "getSoundEventName", 
    "getVehMarker", 
    "getVehMarkers", 
    "hasTarget", 
    "isIgnored", 
    "isMsgOnMarker", 
    "isOnMinimap", 
    "isPrivate", 
    "isPublic", 
    "isReceiver", 
    "isSender", 
    "messageOnMarker", 
    "showMarkerForReceiver", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

### messenger.proto.entities.ReceivedBattleChatCommand._getCommandSenderVehMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand._getCommandVehMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand._getSoundNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getCellIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getCommandText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getCommandType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getFirstTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getPosition3D

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getSecondTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getSenderID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getSenderVehMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getSoundEventName

- Kind: method
- Signature: (self, useSoundNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getVehMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.getVehMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.hasTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.isIgnored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.isMsgOnMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.isOnMinimap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.isPrivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.isPublic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.isReceiver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.isSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.messageOnMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedBattleChatCommand.showMarkerForReceiver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReceivedBattleChatCommand"
}

### messenger.proto.entities.ReceivedUnitChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

### messenger.proto.entities.ReprInjector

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

### messenger.proto.entities.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReprInjector"
}

### messenger.proto.entities.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.ReprInjector"
}

### messenger.proto.entities.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.entities.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

### messenger.proto.entities.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

### messenger.proto.entities.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

### messenger.proto.entities.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

### messenger.proto.entities.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.entities.SequenceIDGenerator"
}

### messenger.proto.entities.SharedUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.entities.SharedUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.SharedUserEntity"
}

### messenger.proto.entities.SharedUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.SharedUserEntity"
}

### messenger.proto.entities.SharedUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.SharedUserEntity"
}

### messenger.proto.entities.SharedUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.SharedUserEntity"
}

### messenger.proto.entities.USER_DEFAULT_NAME_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.proto.entities.USER_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.entities.USER_TAG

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

### messenger.proto.entities.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.USER_TAG"
}

### messenger.proto.entities.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.USER_TAG"
}

### messenger.proto.entities.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.USER_TAG"
}

### messenger.proto.entities.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.USER_TAG"
}

### messenger.proto.entities.UserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_getScope", 
    "_name", 
    "_scope", 
    "_tags", 
    "_userID", 
    "addTags", 
    "clear", 
    "getFullName", 
    "getGuiType", 
    "getID", 
    "getName", 
    "getScope", 
    "getStorageKey", 
    "getTags", 
    "hasValidName", 
    "isCurrentPlayer", 
    "isFriend", 
    "isIgnored", 
    "isMuted", 
    "isTemporaryIgnored", 
    "removeTags", 
    "setSharedProps", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity"
  ]
}

### messenger.proto.entities.UserEntity._getScope

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.addTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.getStorageKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.hasValidName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.isFriend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.isIgnored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.isMuted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.isTemporaryIgnored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.removeTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.setSharedProps

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UserEntity"
}

### messenger.proto.entities.UserEntityScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.proto.entities.UsersStorage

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

### messenger.proto.entities.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities.UsersStorage"
}

### messenger.proto.entities._ChatCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_clientID", 
    "_protoData", 
    "getClientID", 
    "getCommandText", 
    "getCommandType", 
    "getProtoData", 
    "setClientID"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity"
  ]
}

### messenger.proto.entities._ChatCommand.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

### messenger.proto.entities._ChatCommand.getCommandText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

### messenger.proto.entities._ChatCommand.getCommandType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

### messenger.proto.entities._ChatCommand.getProtoData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

### messenger.proto.entities._ChatCommand.setClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.entities._ChatCommand"
}

### messenger.proto.entities._g_namesGenerator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

### messenger.proto.entities._generateUserName

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.entities.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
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

### messenger.proto.entities.listvalues

- Kind: function
- Signature: (d)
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

- messenger.proto.entities.BattleUserEntity — DECLARES_METHOD → messenger.proto.entities.BattleUserEntity._getScope (Runtime class dictionary)
- messenger.proto.entities.BattleUserEntity — DECLARES_METHOD → messenger.proto.entities.BattleUserEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.BattleUserEntity — DECLARES_METHOD → messenger.proto.entities.BattleUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.entities.BattleUserEntity — INHERITS → messenger.proto.entities.UserEntity (Runtime class __bases__)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity._onMemberStatusChanged (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.addMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.addMessage (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.addUnreadMessage (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.clear (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.clearHistory (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.clearMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.clearUnreadMessages (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getClientID (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getHistory (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getMember (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getName (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getPrimaryOrder (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getProtoData (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.getUnreadMessages (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.hasMember (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.haveMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.isJoined (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.isLazy (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.isMessageShown (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.isPrivate (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.removeMembers (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.setClientID (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.setJoined (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.setMessageShown (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — DECLARES_METHOD → messenger.proto.entities.ChannelEntity.update (Runtime class dictionary)
- messenger.proto.entities.ChannelEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.entities.ChannelEntity — INHERITS → messenger.proto.events.ChannelEvents (Runtime class __bases__)
- messenger.proto.entities.ChannelEvents — DECLARES_METHOD → messenger.proto.entities.ChannelEvents.clear (Runtime class dictionary)
- messenger.proto.entities.ChannelEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ChatEntity — DECLARES_METHOD → messenger.proto.entities.ChatEntity.getID (Runtime class dictionary)
- messenger.proto.entities.ChatEntity — DECLARES_METHOD → messenger.proto.entities.ChatEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.entities.ChatEntity — DECLARES_METHOD → messenger.proto.entities.ChatEntity.getProtoType (Runtime class dictionary)
- messenger.proto.entities.ChatEntity — DECLARES_METHOD → messenger.proto.entities.ChatEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.entities.ChatEntity — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ClanInfo — DECLARES_METHOD → messenger.proto.entities.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.entities.ClanInfo — DECLARES_METHOD → messenger.proto.entities.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.entities.ClanInfo — DECLARES_METHOD → messenger.proto.entities.ClanInfo.update (Runtime class dictionary)
- messenger.proto.entities.ClanInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.CurrentBattleUserEntity — DECLARES_METHOD → messenger.proto.entities.CurrentBattleUserEntity.getGuiType (Runtime class dictionary)
- messenger.proto.entities.CurrentBattleUserEntity — DECLARES_METHOD → messenger.proto.entities.CurrentBattleUserEntity.getTags (Runtime class dictionary)
- messenger.proto.entities.CurrentBattleUserEntity — DECLARES_METHOD → messenger.proto.entities.CurrentBattleUserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.proto.entities.CurrentBattleUserEntity — INHERITS → messenger.proto.entities.BattleUserEntity (Runtime class __bases__)
- messenger.proto.entities.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.CurrentLobbyUserEntity.getGuiType (Runtime class dictionary)
- messenger.proto.entities.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.CurrentLobbyUserEntity.getTags (Runtime class dictionary)
- messenger.proto.entities.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.CurrentLobbyUserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.proto.entities.CurrentLobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.CurrentLobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.entities.CurrentLobbyUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.entities.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.entities.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.entities.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.entities.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.entities.GAME_ONLINE_STATUS — DECLARES_METHOD → messenger.proto.entities.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.entities.GAME_ONLINE_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.entities.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.entities.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.entities.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.entities.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.entities.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.entities.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.entities.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.proto.entities.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.clear (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.update (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_METHOD → messenger.proto.entities.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.proto.entities.ILobbyContext — DECLARES_PROPERTY → messenger.proto.entities.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.proto.entities.ILobbyContext — DECLARES_PROPERTY → messenger.proto.entities.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.proto.entities.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity._getScope (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.clear (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getClanAbbrev (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getClanInfo (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getClanRole (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getClientInfo (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getGlobalRating (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getGroups (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getNote (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.getResourceID (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.hasValidRating (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — DECLARES_METHOD → messenger.proto.entities.LobbyUserEntity.update (Runtime class dictionary)
- messenger.proto.entities.LobbyUserEntity — INHERITS → messenger.proto.entities.UserEntity (Runtime class __bases__)
- messenger.proto.entities.MESSENGER_COMMAND_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.MemberEntity — DECLARES_METHOD → messenger.proto.entities.MemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.entities.MemberEntity — DECLARES_METHOD → messenger.proto.entities.MemberEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.MemberEntity — DECLARES_METHOD → messenger.proto.entities.MemberEntity.getID (Runtime class dictionary)
- messenger.proto.entities.MemberEntity — DECLARES_METHOD → messenger.proto.entities.MemberEntity.getName (Runtime class dictionary)
- messenger.proto.entities.MemberEntity — DECLARES_METHOD → messenger.proto.entities.MemberEntity.getStatus (Runtime class dictionary)
- messenger.proto.entities.MemberEntity — DECLARES_METHOD → messenger.proto.entities.MemberEntity.isOnline (Runtime class dictionary)
- messenger.proto.entities.MemberEntity — DECLARES_METHOD → messenger.proto.entities.MemberEntity.setStatus (Runtime class dictionary)
- messenger.proto.entities.MemberEntity — DECLARES_METHOD → messenger.proto.entities.MemberEntity.update (Runtime class dictionary)
- messenger.proto.entities.MemberEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.entities.MemberEntity — INHERITS → messenger.proto.events.MemberEvents (Runtime class __bases__)
- messenger.proto.entities.MemberEvents — DECLARES_METHOD → messenger.proto.entities.MemberEvents.clear (Runtime class dictionary)
- messenger.proto.entities.MemberEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.entities.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.entities.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.entities.OutChatCommand — INHERITS → messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.entities.PRIMARY_CHANNEL_ORDER — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand._getCommandSenderVehMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand._getCommandVehMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand._getSoundNotification (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getCellIndex (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getCommandText (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getCommandType (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getFirstTargetID (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getPosition3D (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getSecondTargetID (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getSenderID (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getSenderVehMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getSoundEventName (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getVehMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.getVehMarkers (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.hasTarget (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.isIgnored (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.isMsgOnMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.isOnMinimap (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.isPrivate (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.isPublic (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.isReceiver (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.isSender (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.messageOnMarker (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — DECLARES_METHOD → messenger.proto.entities.ReceivedBattleChatCommand.showMarkerForReceiver (Runtime class dictionary)
- messenger.proto.entities.ReceivedBattleChatCommand — INHERITS → messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.entities.ReceivedUnitChatCommand — INHERITS → messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.entities.ReprInjector — DECLARES_METHOD → messenger.proto.entities.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.entities.ReprInjector — DECLARES_METHOD → messenger.proto.entities.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.entities.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.entities.SequenceIDGenerator.clear (Runtime class dictionary)
- messenger.proto.entities.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.entities.SequenceIDGenerator.max (Runtime class dictionary)
- messenger.proto.entities.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.entities.SequenceIDGenerator.next (Runtime class dictionary)
- messenger.proto.entities.SequenceIDGenerator — DECLARES_PROPERTY → messenger.proto.entities.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- messenger.proto.entities.SequenceIDGenerator — DECLARES_PROPERTY → messenger.proto.entities.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- messenger.proto.entities.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.SharedUserEntity — DECLARES_METHOD → messenger.proto.entities.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.entities.SharedUserEntity — DECLARES_METHOD → messenger.proto.entities.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.entities.SharedUserEntity — DECLARES_METHOD → messenger.proto.entities.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.entities.SharedUserEntity — DECLARES_METHOD → messenger.proto.entities.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.entities.SharedUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.entities.USER_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.USER_TAG — DECLARES_METHOD → messenger.proto.entities.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.entities.USER_TAG — DECLARES_METHOD → messenger.proto.entities.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.entities.USER_TAG — DECLARES_METHOD → messenger.proto.entities.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.entities.USER_TAG — DECLARES_METHOD → messenger.proto.entities.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.entities.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities.UserEntityScope — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity._getScope (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.addTags (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.clear (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.getFullName (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.getGuiType (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.getID (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.getName (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.getScope (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.getStorageKey (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.getTags (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.hasValidName (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.isFriend (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.isIgnored (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.isMuted (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.isTemporaryIgnored (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.removeTags (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.entities.UserEntity — DECLARES_METHOD → messenger.proto.entities.UserEntity.update (Runtime class dictionary)
- messenger.proto.entities.UserEntity — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.all (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — DECLARES_METHOD → messenger.proto.entities.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.entities.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.entities._ChatCommand — DECLARES_METHOD → messenger.proto.entities._ChatCommand.getClientID (Runtime class dictionary)
- messenger.proto.entities._ChatCommand — DECLARES_METHOD → messenger.proto.entities._ChatCommand.getCommandText (Runtime class dictionary)
- messenger.proto.entities._ChatCommand — DECLARES_METHOD → messenger.proto.entities._ChatCommand.getCommandType (Runtime class dictionary)
- messenger.proto.entities._ChatCommand — DECLARES_METHOD → messenger.proto.entities._ChatCommand.getProtoData (Runtime class dictionary)
- messenger.proto.entities._ChatCommand — DECLARES_METHOD → messenger.proto.entities._ChatCommand.setClientID (Runtime class dictionary)
- messenger.proto.entities._ChatCommand — INHERITS → messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.entities.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.entities — EXPOSES_RUNTIME_INSTANCE → ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- messenger.proto.entities — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.proto.entities — IMPORTS → helpers.i18n (Runtime module namespace reference)
- messenger.proto.entities — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:25Z | runtime_introspection | Read-only REPL inventory: 275 symbols and 275 relationships.
