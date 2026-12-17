# gui.prb_control.entities.e_sport.unit.public.entity runtime API

- Module: gui.prb_control.entities.e_sport.unit.public.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:15Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.e_sport.unit.public.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "DynamicRosterSettings", 
    "ESportActionsValidator", 
    "ESportBrowserEntity", 
    "ESportBrowserEntryPoint", 
    "ESportEntity", 
    "ESportEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PublicBrowserEntity", 
    "PublicBrowserEntryPoint", 
    "PublicDynamicRosterSettings", 
    "PublicEntity", 
    "PublicEntryPoint", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "UNIT_BROWSER_TYPE", 
    "UnitsListRequester", 
    "account_helpers", 
    "g_eventDispatcher"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings._extractSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createLevelsValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/actions_validator.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnit", 
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "getIntroType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._getUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._loadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._showWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._unloadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity.getIntroType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createActionsHandler"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.ESportEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.PREBATTLE_TYPE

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

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "doSelectAction", 
    "fini", 
    "getBrowser", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.DynamicRosterSettings"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings._extractSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createRosterSettings", 
    "doSelectAction", 
    "getQueueType", 
    "unit_onUnitPlayerRoleChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportEntity"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.QUEUE_TYPE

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

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult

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

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult", 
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

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult", 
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

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult", 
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

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult"
}

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult"
}

### gui.prb_control.entities.e_sport.unit.public.entity.UNIT_BROWSER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "NOT_RATED_UNITS"
  ], 
  "bases": []
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_UnitsListRequester__navLeft", 
    "_UnitsListRequester__navRight", 
    "_UnitsListRequester__recenter", 
    "_UnitsListRequester__refresh", 
    "_UnitsListRequester__unitBrowser_onUnitsListReceived", 
    "_UnitsListRequester__unitBrowser_onUnitsListUpdated", 
    "addCacheItem", 
    "getCacheItem", 
    "itemsCache", 
    "removeCacheItem", 
    "request", 
    "setSelectedID", 
    "start", 
    "stop", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__navLeft

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__navRight

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__recenter

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__refresh

- Kind: method
- Signature: (self, browser, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browser"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.addCacheItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.getCacheItem

- Kind: method
- Signature: (self, cfdUnitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cfdUnitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.removeCacheItem

- Kind: method
- Signature: (self, cfdUnitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cfdUnitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.request

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.setSelectedID

- Kind: method
- Signature: (self, selectedID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.subscribe

- Kind: method
- Signature: (self, unitTypeFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitTypeFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/requester.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.public.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings — INHERITS → gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._getUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._showWindow (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitBrowserEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity — INHERITS → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntryPoint — INHERITS → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings — INHERITS → gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity — INHERITS → gui.prb_control.entities.e_sport.unit.entity.ESportEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntryPoint — INHERITS → gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.public.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.e_sport.unit.public.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__navLeft (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__navRight (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__recenter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__refresh (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.addCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.getCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.removeCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.setSelectedID (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.subscribe (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester — INHERITS → gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.public.entity — IMPORTS → account_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:15Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 54 relationships.
