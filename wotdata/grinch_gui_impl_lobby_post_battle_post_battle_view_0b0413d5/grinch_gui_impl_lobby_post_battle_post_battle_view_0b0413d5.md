# grinch.gui.impl.lobby.post_battle.post_battle_view runtime API

- Module: grinch.gui.impl.lobby.post_battle.post_battle_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:39Z
- Symbols: 187
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby.post_battle.post_battle_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "BattleResultsEnv", 
    "GRINCH_LOCK_SOURCE_NAME", 
    "IBattleResultsService", 
    "IS_DEVELOPMENT", 
    "MODIFIERS_QUEST_REGEX", 
    "PLAYER_TEAMS", 
    "PLAYER_VEHICLE_TYPES", 
    "PlayerActionsView", 
    "PostBattleView", 
    "PostBattleViewModel", 
    "R", 
    "ScoreItemModel", 
    "ScorePlayerModel", 
    "ScoreTypeEnum", 
    "TeamColorEnum", 
    "TeamPlaceIconEnum", 
    "Teams", 
    "VehicleRoleStr", 
    "VehicleTypeEnum", 
    "ViewFlags", 
    "ViewSettings", 
    "Waiting", 
    "_NO_PLATOON", 
    "_SCORING_TO_KEY", 
    "_TANK_TO_ASSIST_POINTS", 
    "_TANK_TO_ROLE", 
    "_TEAMS_TO_ENUM_VALUE", 
    "_TEAM_PLACE_TO_ORDINAL_NUMBER", 
    "absolute_import", 
    "calculatePrize", 
    "dependency", 
    "first", 
    "getDailyModifiersQuest", 
    "getGrinchPostBattleUIDataPacker", 
    "getVehicleClass", 
    "getWeekendQuests", 
    "lockNotificationManager", 
    "re", 
    "typing"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._clearMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.GRINCH_LOCK_SOURCE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_PlayerActionsView__connectionMgr", 
    "_PlayerActionsView__platoonCtrl", 
    "_PlayerActionsView__userStorage", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canActOnPlayer", 
    "_canSendPlatoonInvite", 
    "_finalize", 
    "_getEvents", 
    "_getUserName", 
    "_isInGrinchPlatoon", 
    "_iterateTeamsPlayers", 
    "_onLoading", 
    "_onUserActionReceived", 
    "_updatePlayersState", 
    "addFriend", 
    "blockPlayer", 
    "canInviteToPlatoon", 
    "inviteToPlatoon", 
    "isBlocked", 
    "isFriend", 
    "onPrbEntitySwitched", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerRemoved", 
    "onUnitPlayersListChanged", 
    "prbDispatcher", 
    "prbEntity", 
    "proto", 
    "removeFriend", 
    "showPlayerServiceRecord", 
    "unblockPlayer", 
    "writeMessage"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._canActOnPlayer

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._canSendPlatoonInvite

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._getUserName

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._isInGrinchPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._iterateTeamsPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._onUserActionReceived

- Kind: method
- Signature: (self, actionID, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._updatePlayersState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.addFriend

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.blockPlayer

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.canInviteToPlatoon

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.inviteToPlatoon

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.isBlocked

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.isFriend

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayerAdded

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayerRemoved

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.removeFriend

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.showPlayerServiceRecord

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.unblockPlayer

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.writeMessage

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_PostBattleView__battleResults", 
    "_PostBattleView__getQuests", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battleResultsData", 
    "_createScoreModel", 
    "_fillModel", 
    "_fillPlayerModel", 
    "_fillQuests", 
    "_fillScoreList", 
    "_getCommonData", 
    "_getEvents", 
    "_getPlayerData", 
    "_getReusableData", 
    "_getVehicleByPlayerName", 
    "_getVehiclesByTeam", 
    "_iterateTeamsPlayers", 
    "_onClose", 
    "_onLoaded", 
    "_onLoading", 
    "_onSelectedPlayerChange", 
    "_setBattleOverTimestamp", 
    "_setBattleResult", 
    "_setPlayersList", 
    "refreshView", 
    "viewModel"
  ], 
  "bases": [
    "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._PostBattleView__getQuests

- Kind: method
- Signature: (self, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._createScoreModel

- Kind: method
- Signature: (self, scoringType, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillPlayerModel

- Kind: method
- Signature: (self, playerModel, vehicleData, playerSquadIndex, isPlayerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillQuests

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillScoreList

- Kind: method
- Signature: (self, model, vehicleData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getCommonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getPlayerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getReusableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getVehicleByPlayerName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getVehiclesByTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._iterateTeamsPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onSelectedPlayerChange

- Kind: method
- Signature: (self, selectedPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setBattleOverTimestamp

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setBattleResult

- Kind: method
- Signature: (self, model, totalProgressionPointsEarned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setPlayersList

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView.refreshView

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_initialize", 
    "currentPlayer", 
    "getBattleOverTimestamp", 
    "getBattleScoreCoins", 
    "getClassBonusCoins", 
    "getCurrentPlayerType", 
    "getCyanPlayers", 
    "getCyanPlayersType", 
    "getDailyQuests", 
    "getDailyQuestsType", 
    "getMagentaPlayers", 
    "getMagentaPlayersType", 
    "getPlayerPlace", 
    "getSelectedPlayerScoreItems", 
    "getSelectedPlayerScoreItemsType", 
    "getTeamColor", 
    "getTeamOrder", 
    "getTeamOrderType", 
    "getTeamPlace", 
    "getTotalCoinsEarned", 
    "getYellowPlayers", 
    "getYellowPlayersType", 
    "onAddFriend", 
    "onBlockPlayer", 
    "onClose", 
    "onInviteToPlatoon", 
    "onRemoveFriend", 
    "onSelectedPlayerChange", 
    "onShowPlayerServiceRecord", 
    "onUnblockPlayer", 
    "onWriteMessage", 
    "setBattleOverTimestamp", 
    "setBattleScoreCoins", 
    "setClassBonusCoins", 
    "setCyanPlayers", 
    "setDailyQuests", 
    "setMagentaPlayers", 
    "setPlayerPlace", 
    "setSelectedPlayerScoreItems", 
    "setTeamColor", 
    "setTeamOrder", 
    "setTeamPlace", 
    "setTotalCoinsEarned", 
    "setYellowPlayers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.currentPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getBattleOverTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getBattleScoreCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getClassBonusCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCurrentPlayerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCyanPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCyanPlayersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getDailyQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getDailyQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getMagentaPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getMagentaPlayersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getPlayerPlace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getSelectedPlayerScoreItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getSelectedPlayerScoreItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamOrderType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamPlace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTotalCoinsEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getYellowPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getYellowPlayersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setBattleOverTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setBattleScoreCoins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setClassBonusCoins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setCyanPlayers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setDailyQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setMagentaPlayers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setPlayerPlace

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setSelectedPlayerScoreItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamColor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamOrder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamPlace

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTotalCoinsEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setYellowPlayers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getScore", 
    "getType", 
    "setScore", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.getScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.setScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getCanInviteToPlatoon", 
    "getDatabaseID", 
    "getIsBlocked", 
    "getIsCurrentPlayer", 
    "getIsFriend", 
    "getIsPlayerPlatoon", 
    "getIsSelectedPlayer", 
    "getName", 
    "getPlatoon", 
    "getScore", 
    "getVehicle", 
    "setCanInviteToPlatoon", 
    "setDatabaseID", 
    "setIsBlocked", 
    "setIsCurrentPlayer", 
    "setIsFriend", 
    "setIsPlayerPlatoon", 
    "setIsSelectedPlayer", 
    "setName", 
    "setPlatoon", 
    "setScore", 
    "setVehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getCanInviteToPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsFriend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsPlayerPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsSelectedPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setCanInviteToPlatoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsBlocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsCurrentPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsFriend

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsPlayerPlatoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsSelectedPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setPlatoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ABILITYASSIST", 
    "BASEDEFENDED", 
    "DAMAGECAUSED", 
    "DELIVERED", 
    "DESTROYED", 
    "RAM", 
    "SPOTANDDAMAGEASSIST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.TeamColorEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CYAN", 
    "MAGENTA", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.TeamPlaceIconEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FIRST", 
    "NONE", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Teams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BOTS", 
    "CYAN", 
    "MGNT", 
    "NONE", 
    "YELL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleRoleStr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HEAVYTANK", 
    "LIGHTTANK", 
    "MEDIUMTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view._NO_PLATOON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.calculatePrize

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.getDailyModifiersQuest

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.getGrinchPostBattleUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.getVehicleClass

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.getWeekendQuests

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.impl.lobby.post_battle.post_battle_view.lockNotificationManager

- Kind: function
- Signature: (*args, **kwargs)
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

- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv.start (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv.stop (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.fini (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.init (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.postResult (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.requestResults (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._canActOnPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._canSendPlatoonInvite (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._getEvents (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._getUserName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._isInGrinchPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._iterateTeamsPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._onUserActionReceived (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._updatePlayersState (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.addFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.blockPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.canInviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.inviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.isBlocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.isFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitMembersListChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayerAdded (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayerRemoved (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayersListChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.removeFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.showPlayerServiceRecord (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.unblockPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.writeMessage (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.prbDispatcher (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.prbEntity (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getBattleOverTimestamp (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getBattleScoreCoins (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getClassBonusCoins (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCurrentPlayerType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCyanPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCyanPlayersType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getDailyQuests (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getDailyQuestsType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getMagentaPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getMagentaPlayersType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getPlayerPlace (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getSelectedPlayerScoreItems (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getSelectedPlayerScoreItemsType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamColor (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamOrder (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamOrderType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamPlace (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTotalCoinsEarned (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getYellowPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getYellowPlayersType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setBattleOverTimestamp (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setBattleScoreCoins (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setClassBonusCoins (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setCyanPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setDailyQuests (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setMagentaPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setPlayerPlace (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setSelectedPlayerScoreItems (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamColor (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamOrder (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamPlace (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTotalCoinsEarned (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setYellowPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.currentPlayer (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._PostBattleView__getQuests (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._createScoreModel (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillModel (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillPlayerModel (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillQuests (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillScoreList (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getCommonData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getEvents (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getPlayerData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getReusableData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getVehicleByPlayerName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getVehiclesByTeam (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._iterateTeamsPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onClose (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onLoaded (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onSelectedPlayerChange (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setBattleOverTimestamp (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setBattleResult (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setPlayersList (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView.refreshView (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView — INHERITS → grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.getScore (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.getType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.setScore (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.setType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getCanInviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getDatabaseID (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsBlocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsCurrentPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsPlayerPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsSelectedPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getScore (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getVehicle (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setCanInviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setDatabaseID (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsBlocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsCurrentPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsPlayerPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsSelectedPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setScore (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setVehicle (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.TeamColorEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.TeamPlaceIconEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Teams — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleRoleStr — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags.getViewType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.model (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.cancelCallback (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.close (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getWaiting (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getWaitingView (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.hide (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isOpened (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isResumeLocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isSuspended (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isVisible (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.resume (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.rollback (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.show (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.snapshort (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — DECLARES_METHOD → grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.suspend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.post_battle_view — IMPORTS → re (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.post_battle_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:08Z | runtime_introspection | Read-only REPL inventory: 187 symbols and 180 relationships.
