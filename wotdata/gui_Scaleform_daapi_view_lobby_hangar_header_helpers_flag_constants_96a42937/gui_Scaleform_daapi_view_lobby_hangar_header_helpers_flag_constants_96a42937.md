# gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:12Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleQuestsFlag", 
    "ElenQuestsFlag", 
    "MapboxQuestsFlag", 
    "MarathonQuestsFlag", 
    "PersonalMissionsFlag", 
    "QuestFlagTypes", 
    "RankedQuestsFlag", 
    "absolute_import", 
    "registerQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "_getQuests", 
    "_limitedUIController", 
    "_questController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag._getLabelAndFlagType

- Kind: method
- Signature: (cls, totalCount, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag._getQuests

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ElenQuestsFlag__connectionMgr", 
    "_ElenQuestsFlag__eventsController", 
    "_QUEST_TYPE", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MapboxQuestsFlag__mapboxController", 
    "_QUEST_TYPE", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_MarathonQuestsFlag__marathonsCtrl", 
    "_QUEST_TYPE", 
    "formatQuests", 
    "isFlagSuitable", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.isFlagSuitable

- Kind: method
- Signature: (cls, questType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PersonalMissionsFlag__eventsCache", 
    "_PersonalMissionsFlag__limitedUIController", 
    "_PersonalMissionsFlag__lobbyContext", 
    "_PersonalMissionsFlag__showAvailablePMOperation", 
    "formatQuests", 
    "isFlagSuitable", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag._PersonalMissionsFlag__showAvailablePMOperation

- Kind: method
- Signature: (cls, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.isFlagSuitable

- Kind: method
- Signature: (cls, questType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ROYALE", 
    "ELEN", 
    "EPIC", 
    "MAPBOX", 
    "MARATHON", 
    "PERSONAL_MISSIONS", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_RankedQuestsFlag__rankedController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.registerQuestFlag

- Kind: function
- Signature: (questFlagType, flagCls)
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

- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag._getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag._PersonalMissionsFlag__showAvailablePMOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:12Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 24 relationships.
