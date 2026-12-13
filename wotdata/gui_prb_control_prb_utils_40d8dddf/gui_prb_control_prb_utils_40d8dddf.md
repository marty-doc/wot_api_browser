# gui.prb_control.prb_utils runtime API

- Module: gui.prb_control.prb_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:05Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### gui.prb_control.prb_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLES_SELECTOR_ITEMS", 
    "BATTLES_SELECTOR_SQUAD_ITEMS", 
    "BATTLE_CTRL_NAMES", 
    "COLUMN_SETTINGS", 
    "FUNCTIONAL_FLAG", 
    "PRB_CLIENT_COMBINED_IDS", 
    "PREBATTLE_TYPE_TO_QUEUE_TYPE", 
    "QUEUE_TYPE_TO_PREBATTLE_TYPE", 
    "REQUEST_TYPE", 
    "REQUEST_TYPE_NAMES", 
    "SoftException", 
    "_ARENA_GUI_TYPE_BY_QUEUE_TYPE", 
    "_FUNCTIONAL_FLAG_NAMES", 
    "_logger", 
    "addArenaDescrs", 
    "addArenaGUITypeByQueueType", 
    "addBannerEntryPointLUIRule", 
    "addBannerEntryPointValidatorMethod", 
    "addBattleItemToColumnSelector", 
    "addBattleSelectorItem", 
    "addBattleSelectorSquadItem", 
    "addFunctionalFlags", 
    "addModeSelectorItem", 
    "addPrbClientCombinedIds", 
    "addPrbTypeToQueueType", 
    "addProviderBattleQueueCls", 
    "addQueueTypeToPrbType", 
    "addSquadFinder", 
    "addSupportedEntryByAction", 
    "addSupportedQueues", 
    "addSupportedUnitByType", 
    "addSupportedUnitEntryByAction", 
    "addSupportedUnitEntryByType", 
    "initBattleCtrlIDs", 
    "initGuiTypes", 
    "initHangarGuiConsts", 
    "initPrbTypeToClientID", 
    "initRequestType", 
    "initScaleformGuiTypes", 
    "logging", 
    "registerArenaDescrs", 
    "registerBannerEntryPointLUIRule", 
    "registerBannerEntryPointValidator", 
    "registerBattleQueueProvider", 
    "registerCanSelectPrbEntity", 
    "registerEntryPoint", 
    "registerModeSelectorItem", 
    "registerQueueEntity", 
    "registerSquadFinder", 
    "registerUnitEntity", 
    "registerUnitEntryPoint", 
    "registerUnitEntryPointByType"
  ]
}

### gui.prb_control.prb_utils.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.prb_utils.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.prb_utils.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.prb_control.prb_utils._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.prb_control.prb_utils.addArenaDescrs

- Kind: function
- Signature: (arenaGuiType, arenaDescrClass, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addArenaGUITypeByQueueType

- Kind: function
- Signature: (queueType, arenaGuiType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addBannerEntryPointLUIRule

- Kind: function
- Signature: (alias, ruleID, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addBannerEntryPointValidatorMethod

- Kind: function
- Signature: (alias, validator, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addBattleItemToColumnSelector

- Kind: function
- Signature: (prbActionName, selectorColumn, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addBattleSelectorItem

- Kind: function
- Signature: (prbActionName, prbActionConstructor, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addBattleSelectorSquadItem

- Kind: function
- Signature: (prbActionName, prbActionConstructor, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addFunctionalFlags

- Kind: function
- Signature: (extFunctionalFlag, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addModeSelectorItem

- Kind: function
- Signature: (prbActionName, modeSelectorItem, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addPrbClientCombinedIds

- Kind: function
- Signature: (prbType, value, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addPrbTypeToQueueType

- Kind: function
- Signature: (queueType, prbType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addProviderBattleQueueCls

- Kind: function
- Signature: (queueType, providerCls, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addQueueTypeToPrbType

- Kind: function
- Signature: (queueType, prbType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addSquadFinder

- Kind: function
- Signature: (arenaGuiType, squadFinderClass, rosterClass, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addSupportedEntryByAction

- Kind: function
- Signature: (prbActionName, prbEntryPoint, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addSupportedQueues

- Kind: function
- Signature: (queueType, prbEntity, canSelectPrbEntityFun, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addSupportedUnitByType

- Kind: function
- Signature: (prbType, prbEntity, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addSupportedUnitEntryByAction

- Kind: function
- Signature: (prbActionName, prbEntryPoint, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.addSupportedUnitEntryByType

- Kind: function
- Signature: (prbType, prbEntryPoint, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.initBattleCtrlIDs

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.initGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.initHangarGuiConsts

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.initPrbTypeToClientID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.initRequestType

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.initScaleformGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerArenaDescrs

- Kind: function
- Signature: (guiType, arenaDescrClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerBannerEntryPointLUIRule

- Kind: function
- Signature: (alias, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerBannerEntryPointValidator

- Kind: function
- Signature: (alias, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerBattleQueueProvider

- Kind: function
- Signature: (queueType, providerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerCanSelectPrbEntity

- Kind: function
- Signature: (queueType, itemFun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerModeSelectorItem

- Kind: function
- Signature: (prbActionName, itemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerQueueEntity

- Kind: function
- Signature: (queueType, queueCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerSquadFinder

- Kind: function
- Signature: (guiType, squadFinderClass, rosterClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerUnitEntity

- Kind: function
- Signature: (pbrType, entityCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerUnitEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.prb_utils.registerUnitEntryPointByType

- Kind: function
- Signature: (pbrType, entryPointCls)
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

- gui.prb_control.prb_utils.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.prb_utils.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.prb_utils.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.prb_utils — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.prb_utils — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:05Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 5 relationships.
