# comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters runtime API

- Module: comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:46Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "Comp7QuestType", 
    "Comp7VehicleProgressHelper", 
    "IComp7WeeklyQuestsController", 
    "_getComp7StyleProgressionQuestIDs", 
    "absolute_import", 
    "commonBattleQuestsProgressFilter", 
    "comp7CommonBattleQuestsProgressFilter", 
    "comp7CustomizationQuestsProgressFilter", 
    "comp7VehicleProgressFilter", 
    "comp7WeeklyQuestsProgressFilter", 
    "dependency", 
    "findFirst", 
    "getComp7ProgressionStyle", 
    "getComp7QuestType", 
    "isComp7Quest", 
    "isQuestCompleted", 
    "packQuestProgressData", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7VehicleProgressHelper__comp7Ctrl", 
    "_getAvgVehicleXp"
  ], 
  "bases": [
    "gui.battle_results.progress.research.VehicleProgressHelper"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper._getAvgVehicleXp

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController"
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters._getComp7StyleProgressionQuestIDs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.commonBattleQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7CommonBattleQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7CustomizationQuestsProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7VehicleProgressFilter

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7WeeklyQuestsProgressFilter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.getComp7ProgressionStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.getComp7QuestType

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.isComp7Quest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.isQuestCompleted

- Kind: function
- Signature: (_, pPrev, pCur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.packQuestProgressData

- Kind: function
- Signature: (qID, allCommonQuests, qProgress, isCompleted)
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

- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper — INHERITS → gui.battle_results.progress.research.VehicleProgressHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:58Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 8 relationships.
