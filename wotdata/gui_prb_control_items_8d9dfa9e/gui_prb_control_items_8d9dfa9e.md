# gui.prb_control.items runtime API

- Module: gui.prb_control.items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:00Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.prb_control.items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "CreationResult", 
    "FUNCTIONAL_FLAG", 
    "FunctionalState", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_TO_QUEUE_TYPE", 
    "PlayerDecorator", 
    "PlayerPrbInfo", 
    "PlayerUnitInfo", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_PREBATTLE_TYPE", 
    "ReprInjector", 
    "SelectResult", 
    "ValidationResult", 
    "namedtuple", 
    "prb_items", 
    "prb_seqs", 
    "stronghold_items", 
    "unit_items", 
    "unit_seqs"
  ]
}

### gui.prb_control.items.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.CreationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(creationFlags, initFlags)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "creationFlags", 
    "initFlags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.items.CreationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.CreationResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.CreationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.CreationResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.CreationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.CreationResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.items.CreationResult.creationFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.CreationResult"
}

### gui.prb_control.items.CreationResult.initFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.CreationResult"
}

### gui.prb_control.items.FUNCTIONAL_FLAG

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

### gui.prb_control.items.FunctionalState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_FunctionalState__getQueueTypeByPrbType", 
    "ctrlTypeID", 
    "doLeaveToAcceptInvite", 
    "entityTypeID", 
    "funcFlags", 
    "funcState", 
    "hasLockedState", 
    "hasModalEntity", 
    "isInLegacy", 
    "isInPreQueue", 
    "isInSpecialPrebattle", 
    "isInUnit", 
    "isIntroMode", 
    "isNavigationDisabled", 
    "isQueueSelected", 
    "isReadyActionSupported", 
    "rosterType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.FunctionalState.doLeaveToAcceptInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.FunctionalState.isInLegacy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.FunctionalState.isInPreQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.FunctionalState.isInSpecialPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.FunctionalState.isInUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.FunctionalState.isNavigationDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.FunctionalState.isQueueSelected

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.FunctionalState.isReadyActionSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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

### gui.prb_control.items.PlayerDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isCreator", 
    "isReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.PlayerPrbInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "accID", 
    "badges", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "getBadge", 
    "getEnhancementModules", 
    "getEnhancementVisibility", 
    "getFullName", 
    "getVehicle", 
    "group", 
    "igrType", 
    "inBattle", 
    "isCreator", 
    "isCurrentPlayer", 
    "isOffline", 
    "isReady", 
    "isVehicleSpecified", 
    "lobbyContext", 
    "name", 
    "regionCode", 
    "role", 
    "roster", 
    "state", 
    "time", 
    "vehCompDescr", 
    "vehEnhancements"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.PlayerPrbInfo.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.getEnhancementModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.getEnhancementVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.getFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isClan", 
      "isRegion"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.inBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.isOffline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerPrbInfo.isVehicleSpecified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "accID", 
    "accountWTR", 
    "badges", 
    "canAssignToSlot", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "extraData", 
    "getAvailableSlots", 
    "getBadge", 
    "getExtraData", 
    "getFullName", 
    "getRegion", 
    "getSlotsToVehicles", 
    "getTimeJoin", 
    "getVehiclesCDs", 
    "getVehiclesToSlot", 
    "getVehiclesToSlots", 
    "hasPremium", 
    "igrType", 
    "isCommander", 
    "isCurrentPlayer", 
    "isFinishAssembling", 
    "isInArena", 
    "isInQueue", 
    "isInSearch", 
    "isInSlot", 
    "isInvite", 
    "isLegionary", 
    "isOffline", 
    "isReady", 
    "itemsCache", 
    "lobbyContext", 
    "name", 
    "rating", 
    "regionCode", 
    "role", 
    "slotIdx", 
    "timeJoin", 
    "unit", 
    "unitMgrID", 
    "vehDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.PlayerUnitInfo.canAssignToSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getAvailableSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allSlots"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getBadge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getExtraData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getRegion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getSlotsToVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allSlots"
    ], 
    "code_flags": 3, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getTimeJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getVehiclesToSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.getVehiclesToSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allSlots"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isFinishAssembling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isLegionary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.PlayerUnitInfo.isOffline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.items.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.items.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.items.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.items.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.items.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.SelectResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.items.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.SelectResult"
}

### gui.prb_control.items.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.SelectResult"
}

### gui.prb_control.items.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.items.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.ValidationResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.ValidationResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.items.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.items.ValidationResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.items.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.ValidationResult"
}

### gui.prb_control.items.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.ValidationResult"
}

### gui.prb_control.items.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.ValidationResult"
}

### gui.prb_control.items.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.items.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.CreationResult — DECLARES_METHOD → gui.prb_control.items.CreationResult._asdict (Runtime class dictionary)
- gui.prb_control.items.CreationResult — DECLARES_METHOD → gui.prb_control.items.CreationResult._make (Runtime class dictionary)
- gui.prb_control.items.CreationResult — DECLARES_METHOD → gui.prb_control.items.CreationResult._replace (Runtime class dictionary)
- gui.prb_control.items.CreationResult — DECLARES_PROPERTY → gui.prb_control.items.CreationResult.creationFlags (Runtime property descriptor)
- gui.prb_control.items.CreationResult — DECLARES_PROPERTY → gui.prb_control.items.CreationResult.initFlags (Runtime property descriptor)
- gui.prb_control.items.CreationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — DECLARES_METHOD → gui.prb_control.items.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.items.FunctionalState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.items.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.items.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.items.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.items.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.items.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.items.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.PlayerDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.getEnhancementModules (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.getEnhancementVisibility (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.getVehicle (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.inBattle (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.isReady (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — DECLARES_METHOD → gui.prb_control.items.PlayerPrbInfo.isVehicleSpecified (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getAvailableSlots (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getExtraData (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getRegion (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getSlotsToVehicles (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getTimeJoin (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getVehiclesCDs (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getVehiclesToSlot (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.getVehiclesToSlots (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isCommander (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isInArena (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isInSearch (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isInvite (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isLegionary (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — DECLARES_METHOD → gui.prb_control.items.PlayerUnitInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.ReprInjector — DECLARES_METHOD → gui.prb_control.items.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.items.ReprInjector — DECLARES_METHOD → gui.prb_control.items.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.items.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.SelectResult — DECLARES_METHOD → gui.prb_control.items.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.items.SelectResult — DECLARES_METHOD → gui.prb_control.items.SelectResult._make (Runtime class dictionary)
- gui.prb_control.items.SelectResult — DECLARES_METHOD → gui.prb_control.items.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.items.SelectResult — DECLARES_PROPERTY → gui.prb_control.items.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.items.SelectResult — DECLARES_PROPERTY → gui.prb_control.items.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.items.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.ValidationResult — DECLARES_METHOD → gui.prb_control.items.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.items.ValidationResult — DECLARES_METHOD → gui.prb_control.items.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.items.ValidationResult — DECLARES_METHOD → gui.prb_control.items.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.items.ValidationResult — DECLARES_PROPERTY → gui.prb_control.items.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.items.ValidationResult — DECLARES_PROPERTY → gui.prb_control.items.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.items.ValidationResult — DECLARES_PROPERTY → gui.prb_control.items.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.items.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items — IMPORTS → gui.prb_control.items.prb_items (Runtime module namespace reference)
- gui.prb_control.items — IMPORTS → gui.prb_control.items.prb_seqs (Runtime module namespace reference)
- gui.prb_control.items — IMPORTS → gui.prb_control.items.stronghold_items (Runtime module namespace reference)
- gui.prb_control.items — IMPORTS → gui.prb_control.items.unit_items (Runtime module namespace reference)
- gui.prb_control.items — IMPORTS → gui.prb_control.items.unit_seqs (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:00Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 76 relationships.
