# gui.prb_control.prb_utils runtime API

- Module: gui.prb_control.prb_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:06Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### gui.prb_control.prb_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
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
  "attribute_count": 39, 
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
  "attribute_count": 48, 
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
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "arenaGuiType", 
      "arenaDescrClass", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addArenaGUITypeByQueueType

- Kind: function
- Signature: (queueType, arenaGuiType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "queueType", 
      "arenaGuiType", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addBannerEntryPointLUIRule

- Kind: function
- Signature: (alias, ruleID, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "alias", 
      "ruleID", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addBannerEntryPointValidatorMethod

- Kind: function
- Signature: (alias, validator, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "alias", 
      "validator", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addBattleItemToColumnSelector

- Kind: function
- Signature: (prbActionName, selectorColumn, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbActionName", 
      "selectorColumn", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addBattleSelectorItem

- Kind: function
- Signature: (prbActionName, prbActionConstructor, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbActionName", 
      "prbActionConstructor", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addBattleSelectorSquadItem

- Kind: function
- Signature: (prbActionName, prbActionConstructor, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbActionName", 
      "prbActionConstructor", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addFunctionalFlags

- Kind: function
- Signature: (extFunctionalFlag, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extFunctionalFlag", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addModeSelectorItem

- Kind: function
- Signature: (prbActionName, modeSelectorItem, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbActionName", 
      "modeSelectorItem", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addPrbClientCombinedIds

- Kind: function
- Signature: (prbType, value, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbType", 
      "value", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addPrbTypeToQueueType

- Kind: function
- Signature: (queueType, prbType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "queueType", 
      "prbType", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addProviderBattleQueueCls

- Kind: function
- Signature: (queueType, providerCls, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "queueType", 
      "providerCls", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addQueueTypeToPrbType

- Kind: function
- Signature: (queueType, prbType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "queueType", 
      "prbType", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addSquadFinder

- Kind: function
- Signature: (arenaGuiType, squadFinderClass, rosterClass, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "arenaGuiType", 
      "squadFinderClass", 
      "rosterClass", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addSupportedEntryByAction

- Kind: function
- Signature: (prbActionName, prbEntryPoint, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbActionName", 
      "prbEntryPoint", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addSupportedQueues

- Kind: function
- Signature: (queueType, prbEntity, canSelectPrbEntityFun, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "queueType", 
      "prbEntity", 
      "canSelectPrbEntityFun", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addSupportedUnitByType

- Kind: function
- Signature: (prbType, prbEntity, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbType", 
      "prbEntity", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addSupportedUnitEntryByAction

- Kind: function
- Signature: (prbActionName, prbEntryPoint, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbActionName", 
      "prbEntryPoint", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.addSupportedUnitEntryByType

- Kind: function
- Signature: (prbType, prbEntryPoint, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prbType", 
      "prbEntryPoint", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.initBattleCtrlIDs

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.initGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.initHangarGuiConsts

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.initPrbTypeToClientID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/channel_num_gen.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.initRequestType

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.initScaleformGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerArenaDescrs

- Kind: function
- Signature: (guiType, arenaDescrClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "arenaDescrClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerBannerEntryPointLUIRule

- Kind: function
- Signature: (alias, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "alias", 
      "ruleID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerBannerEntryPointValidator

- Kind: function
- Signature: (alias, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "alias", 
      "validator"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerBattleQueueProvider

- Kind: function
- Signature: (queueType, providerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "providerCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerCanSelectPrbEntity

- Kind: function
- Signature: (queueType, itemFun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "itemFun"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionName", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerModeSelectorItem

- Kind: function
- Signature: (prbActionName, itemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prbActionName", 
      "itemCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerQueueEntity

- Kind: function
- Signature: (queueType, queueCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "queueCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerSquadFinder

- Kind: function
- Signature: (guiType, squadFinderClass, rosterClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "guiType", 
      "squadFinderClass", 
      "rosterClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerUnitEntity

- Kind: function
- Signature: (pbrType, entityCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pbrType", 
      "entityCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerUnitEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionName", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.prb_utils.registerUnitEntryPointByType

- Kind: function
- Signature: (pbrType, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pbrType", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:28:06Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 5 relationships.
