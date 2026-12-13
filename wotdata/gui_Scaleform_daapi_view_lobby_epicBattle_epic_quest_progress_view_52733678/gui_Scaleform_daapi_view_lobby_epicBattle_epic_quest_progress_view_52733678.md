# gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:59Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EpicQuestProgressInfoMeta", 
    "EpicQuestProgressView", 
    "IBattleResultsComponent", 
    "IBattleResultsService", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updateDataS", 
    "showQuestById"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta.as_updateDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta.showQuestById

- Kind: method
- Signature: (self, id, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EpicQuestProgressView__battleResults", 
    "_EpicQuestProgressView__getRewards", 
    "setArenaUniqueID", 
    "showQuestById", 
    "updateQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EpicQuestProgressInfoMeta.EpicQuestProgressInfoMeta", 
    "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView._EpicQuestProgressView__getRewards

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.setArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.showQuestById

- Kind: method
- Signature: (self, questId, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.updateQuestsInfo

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "setArenaUniqueID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent.setArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService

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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta.as_updateDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta.showQuestById (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView._EpicQuestProgressView__getRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.setArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.showQuestById (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.updateQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView — INHERITS → gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView — INHERITS → gui.Scaleform.daapi.view.meta.EpicQuestProgressInfoMeta.EpicQuestProgressInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent.setArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.postResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:59Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 34 relationships.
