# gui.battle_results runtime API

- Module: gui.battle_results
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:32Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### gui.battle_results

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BattleResultsService", 
    "EMBLEM_TYPE", 
    "IBattleResultsService", 
    "RequestEmblemContext", 
    "RequestResultsContext", 
    "components", 
    "composer", 
    "context", 
    "emblems", 
    "getBattleResultsServiceConfig", 
    "pbs_helpers", 
    "presenters", 
    "progress", 
    "random_stats_ctrl", 
    "reusable", 
    "service", 
    "settings", 
    "stats_ctrl", 
    "stored_sorting", 
    "templates", 
    "typing"
  ]
}

### gui.battle_results.BattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_BattleResultsService__appliedAddXPBonus", 
    "_BattleResultsService__battleResults", 
    "_BattleResultsService__buy", 
    "_BattleResultsService__eventsManager", 
    "_BattleResultsService__getAdditionalXPBattles", 
    "_BattleResultsService__handleLobbyViewLoaded", 
    "_BattleResultsService__makePremiumState", 
    "_BattleResultsService__notifyBattleResultsPosted", 
    "_BattleResultsService__onAddXPBonusChanged", 
    "_BattleResultsService__onPremiumBought", 
    "_BattleResultsService__onViewLoaded", 
    "_BattleResultsService__playerSatisfactionRatings", 
    "_BattleResultsService__postStatistics", 
    "_BattleResultsService__showResults", 
    "_BattleResultsService__statsCtrls", 
    "_BattleResultsService__updateReusableInfo", 
    "_BattleResultsService__updateStatsCtrl", 
    "appLoader", 
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "battleMatters", 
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
    "itemsCache", 
    "lobbyContext", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "resetPlayerSatisfactionRatings", 
    "saveStatsSorting", 
    "sessionProvider", 
    "submitPlayerSatisfactionRating", 
    "waitForBattleResults", 
    "wotPlusController"
  ], 
  "bases": [
    "skeletons.gui.battle_results.IBattleResultsService"
  ]
}

### gui.battle_results.BattleResultsService._BattleResultsService__getAdditionalXPBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__handleLobbyViewLoaded

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__makePremiumState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__onAddXPBonusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__onPremiumBought

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__onViewLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__postStatistics

- Kind: method
- Signature: (self, reusableInfo, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__showResults

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__updateReusableInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService._BattleResultsService__updateStatsCtrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.requestEmblem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.requestResults

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.resetPlayerSatisfactionRatings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.BattleResultsService.waitForBattleResults

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.BattleResultsService"
}

### gui.battle_results.EMBLEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CLAN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.IBattleResultsService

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

### gui.battle_results.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.IBattleResultsService"
}

### gui.battle_results.RequestEmblemContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RequestEmblemContext__emblemType", 
    "_RequestEmblemContext__formationDBID", 
    "_RequestEmblemContext__textureID", 
    "getEmblemType", 
    "getFormationDBID", 
    "getTextureID", 
    "getUniqueID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.RequestEmblemContext.getEmblemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestEmblemContext"
}

### gui.battle_results.RequestEmblemContext.getFormationDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestEmblemContext"
}

### gui.battle_results.RequestEmblemContext.getTextureID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestEmblemContext"
}

### gui.battle_results.RequestEmblemContext.getUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestEmblemContext"
}

### gui.battle_results.RequestResultsContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_RequestResultsContext__arenaBonusType", 
    "_RequestResultsContext__arenaUniqueID", 
    "_RequestResultsContext__resetCache", 
    "_RequestResultsContext__showIfPosted", 
    "_RequestResultsContext__showImmediately", 
    "getArenaBonusType", 
    "getArenaUniqueID", 
    "needToShowIfPosted", 
    "needToShowImmediately", 
    "resetCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.RequestResultsContext.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

### gui.battle_results.RequestResultsContext.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

### gui.battle_results.RequestResultsContext.needToShowIfPosted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

### gui.battle_results.RequestResultsContext.needToShowImmediately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

### gui.battle_results.RequestResultsContext.resetCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.RequestResultsContext"
}

### gui.battle_results.getBattleResultsServiceConfig

- Kind: function
- Signature: (manager)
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

- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__getAdditionalXPBattles (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__handleLobbyViewLoaded (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__makePremiumState (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__onAddXPBonusChanged (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__onPremiumBought (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__onViewLoaded (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__postStatistics (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__showResults (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__updateReusableInfo (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService._BattleResultsService__updateStatsCtrl (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.init (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.resetPlayerSatisfactionRatings (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.BattleResultsService — DECLARES_METHOD → gui.battle_results.BattleResultsService.waitForBattleResults (Runtime class dictionary)
- gui.battle_results.BattleResultsService — INHERITS → skeletons.gui.battle_results.IBattleResultsService (Runtime class __bases__)
- gui.battle_results.EMBLEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — DECLARES_METHOD → gui.battle_results.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.RequestEmblemContext — DECLARES_METHOD → gui.battle_results.RequestEmblemContext.getEmblemType (Runtime class dictionary)
- gui.battle_results.RequestEmblemContext — DECLARES_METHOD → gui.battle_results.RequestEmblemContext.getFormationDBID (Runtime class dictionary)
- gui.battle_results.RequestEmblemContext — DECLARES_METHOD → gui.battle_results.RequestEmblemContext.getTextureID (Runtime class dictionary)
- gui.battle_results.RequestEmblemContext — DECLARES_METHOD → gui.battle_results.RequestEmblemContext.getUniqueID (Runtime class dictionary)
- gui.battle_results.RequestEmblemContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.RequestResultsContext — DECLARES_METHOD → gui.battle_results.RequestResultsContext.getArenaBonusType (Runtime class dictionary)
- gui.battle_results.RequestResultsContext — DECLARES_METHOD → gui.battle_results.RequestResultsContext.getArenaUniqueID (Runtime class dictionary)
- gui.battle_results.RequestResultsContext — DECLARES_METHOD → gui.battle_results.RequestResultsContext.needToShowIfPosted (Runtime class dictionary)
- gui.battle_results.RequestResultsContext — DECLARES_METHOD → gui.battle_results.RequestResultsContext.needToShowImmediately (Runtime class dictionary)
- gui.battle_results.RequestResultsContext — DECLARES_METHOD → gui.battle_results.RequestResultsContext.resetCache (Runtime class dictionary)
- gui.battle_results.RequestResultsContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results — IMPORTS → gui.battle_results.components (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.composer (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.context (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.emblems (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.pbs_helpers (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.presenters (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.progress (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.random_stats_ctrl (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.reusable (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.service (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.settings (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.stats_ctrl (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.stored_sorting (Runtime module namespace reference)
- gui.battle_results — IMPORTS → gui.battle_results.templates (Runtime module namespace reference)
- gui.battle_results — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:28Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 82 relationships.
