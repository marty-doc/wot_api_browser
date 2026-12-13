# messenger.formatters.chat_message runtime API

- Module: messenger.formatters.chat_message
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:05Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### messenger.formatters.chat_message

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CommonMessageBuilder", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "LobbyMessageBuilder", 
    "MessengerStorageDescriptor", 
    "SquadMessageBuilder", 
    "TeamMessageBuilder", 
    "TimeFormatter", 
    "USER_GUI_TYPE", 
    "UsersStorage", 
    "_BattleMessageBuilder", 
    "absolute_import", 
    "dependency", 
    "escapeSmileys", 
    "g_settings", 
    "isCurrentPlayer", 
    "unicode"
  ]
}

### messenger.formatters.chat_message.CommonMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setColors"
  ], 
  "bases": [
    "messenger.formatters.chat_message._BattleMessageBuilder"
  ]
}

### messenger.formatters.chat_message.CommonMessageBuilder.setColors

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.CommonMessageBuilder"
}

### messenger.formatters.chat_message.IBattleSessionProvider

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

### messenger.formatters.chat_message.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

### messenger.formatters.chat_message.ILobbyContext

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

### messenger.formatters.chat_message.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

### messenger.formatters.chat_message.LobbyMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "build", 
    "getGroup", 
    "getGuiType", 
    "lobbyContext", 
    "setGroup", 
    "setGuiType", 
    "setName", 
    "setText", 
    "setTime", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.chat_message.LobbyMessageBuilder.build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

### messenger.formatters.chat_message.LobbyMessageBuilder.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

### messenger.formatters.chat_message.LobbyMessageBuilder.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

### messenger.formatters.chat_message.LobbyMessageBuilder.setGroup

- Kind: method
- Signature: (self, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

### messenger.formatters.chat_message.LobbyMessageBuilder.setGuiType

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

### messenger.formatters.chat_message.LobbyMessageBuilder.setName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

### messenger.formatters.chat_message.LobbyMessageBuilder.setText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

### messenger.formatters.chat_message.LobbyMessageBuilder.setTime

- Kind: method
- Signature: (self, time_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

### messenger.formatters.chat_message.MessengerStorageDescriptor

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

### messenger.formatters.chat_message.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.MessengerStorageDescriptor"
}

### messenger.formatters.chat_message.SquadMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setColors"
  ], 
  "bases": [
    "messenger.formatters.chat_message._BattleMessageBuilder"
  ]
}

### messenger.formatters.chat_message.SquadMessageBuilder.setColors

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.SquadMessageBuilder"
}

### messenger.formatters.chat_message.TeamMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "setColors"
  ], 
  "bases": [
    "messenger.formatters.chat_message._BattleMessageBuilder"
  ]
}

### messenger.formatters.chat_message.TeamMessageBuilder.setColors

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TeamMessageBuilder"
}

### messenger.formatters.chat_message.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.chat_message.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

### messenger.formatters.chat_message.USER_GUI_TYPE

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

### messenger.formatters.chat_message.UsersStorage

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

### messenger.formatters.chat_message.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

### messenger.formatters.chat_message._BattleMessageBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "build", 
    "sessionProvider", 
    "setColors", 
    "setName", 
    "setText"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.chat_message._BattleMessageBuilder.build

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message._BattleMessageBuilder"
}

### messenger.formatters.chat_message._BattleMessageBuilder.setColors

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message._BattleMessageBuilder"
}

### messenger.formatters.chat_message._BattleMessageBuilder.setName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message._BattleMessageBuilder"
}

### messenger.formatters.chat_message._BattleMessageBuilder.setText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.chat_message._BattleMessageBuilder"
}

### messenger.formatters.chat_message.escapeSmileys

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.chat_message.isCurrentPlayer

- Kind: function
- Signature: (userID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.chat_message.unicode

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.formatters.chat_message.CommonMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.CommonMessageBuilder.setColors (Runtime class dictionary)
- messenger.formatters.chat_message.CommonMessageBuilder — INHERITS → messenger.formatters.chat_message._BattleMessageBuilder (Runtime class __bases__)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_METHOD → messenger.formatters.chat_message.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_PROPERTY → messenger.formatters.chat_message.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_PROPERTY → messenger.formatters.chat_message.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_PROPERTY → messenger.formatters.chat_message.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_PROPERTY → messenger.formatters.chat_message.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_PROPERTY → messenger.formatters.chat_message.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider — DECLARES_PROPERTY → messenger.formatters.chat_message.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.clear (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.update (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_METHOD → messenger.formatters.chat_message.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_PROPERTY → messenger.formatters.chat_message.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.formatters.chat_message.ILobbyContext — DECLARES_PROPERTY → messenger.formatters.chat_message.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.formatters.chat_message.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.LobbyMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.LobbyMessageBuilder.build (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.LobbyMessageBuilder.getGroup (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.LobbyMessageBuilder.getGuiType (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.LobbyMessageBuilder.setGroup (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.LobbyMessageBuilder.setGuiType (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.LobbyMessageBuilder.setName (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.LobbyMessageBuilder.setText (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.LobbyMessageBuilder.setTime (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.MessengerStorageDescriptor — DECLARES_METHOD → messenger.formatters.chat_message.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.formatters.chat_message.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.formatters.chat_message.SquadMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.SquadMessageBuilder.setColors (Runtime class dictionary)
- messenger.formatters.chat_message.SquadMessageBuilder — INHERITS → messenger.formatters.chat_message._BattleMessageBuilder (Runtime class __bases__)
- messenger.formatters.chat_message.TeamMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message.TeamMessageBuilder.setColors (Runtime class dictionary)
- messenger.formatters.chat_message.TeamMessageBuilder — INHERITS → messenger.formatters.chat_message._BattleMessageBuilder (Runtime class __bases__)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — DECLARES_METHOD → messenger.formatters.chat_message.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.USER_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.addUser (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.all (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.clear (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getCount (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getList (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getUser (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.reduce (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.removeTags (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.removeUser (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.setUser (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — DECLARES_METHOD → messenger.formatters.chat_message.UsersStorage.switch (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.formatters.chat_message._BattleMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message._BattleMessageBuilder.build (Runtime class dictionary)
- messenger.formatters.chat_message._BattleMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message._BattleMessageBuilder.setColors (Runtime class dictionary)
- messenger.formatters.chat_message._BattleMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message._BattleMessageBuilder.setName (Runtime class dictionary)
- messenger.formatters.chat_message._BattleMessageBuilder — DECLARES_METHOD → messenger.formatters.chat_message._BattleMessageBuilder.setText (Runtime class dictionary)
- messenger.formatters.chat_message._BattleMessageBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.formatters.chat_message — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:05Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 139 relationships.
