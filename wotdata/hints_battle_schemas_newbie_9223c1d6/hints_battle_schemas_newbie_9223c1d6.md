# hints.battle.schemas.newbie runtime API

- Module: hints.battle.schemas.newbie
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:16Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### hints.battle.schemas.newbie

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CHMLifecycleType", 
    "CHMSoundType", 
    "CHMTextType", 
    "CHMVisualType", 
    "ClientHintHistoryModel", 
    "ClientHintHistorySchema", 
    "ClientHintModel", 
    "ClientHintSchema", 
    "HMCContextType", 
    "HMCPropsType", 
    "INewbieBattleHintsController", 
    "NewbieClientHintHistoryModel", 
    "NewbieClientHintHistorySchema", 
    "NewbieClientHintModel", 
    "_DEFAULT_DISPLAY_COUNT", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fields", 
    "getLogger", 
    "hintSchema", 
    "typing", 
    "validate"
  ]
}

### hints.battle.schemas.newbie.ClientHintHistoryModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_reprArgs", 
    "cooldown", 
    "modifyPriority", 
    "perBattleCount", 
    "totalDisplayCount"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### hints.battle.schemas.newbie.ClientHintHistoryModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintHistoryModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.ClientHintHistorySchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints.battle.schemas.newbie.ClientHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO", 
    "_formatMessage", 
    "_reprArgs", 
    "_sessionProvider", 
    "canBeShown", 
    "createVO", 
    "history", 
    "lifecycle", 
    "sound", 
    "text", 
    "validate", 
    "visual"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintModel", 
    "py2to3.patched_typing.Generic"
  ]
}

### hints.battle.schemas.newbie.ClientHintModel._createVO

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.ClientHintModel._formatMessage

- Kind: method
- Signature: (self, message, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.ClientHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.ClientHintModel.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "historyStorage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.ClientHintModel.createVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.ClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### hints.battle.schemas.newbie.ClientHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "historySchema", 
    "soundSchema", 
    "textSchema", 
    "visualSchema"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintSchema"
  ]
}

### hints.battle.schemas.newbie.INewbieBattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "getDisplayCount", 
    "isEnabled", 
    "isUserSettingEnabled", 
    "resetHistory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.getDisplayCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.isUserSettingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.resetHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.NewbieClientHintHistoryModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_reprArgs", 
    "displayCount"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintHistoryModel"
  ]
}

### hints.battle.schemas.newbie.NewbieClientHintHistoryModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintHistoryModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/newbie.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.NewbieClientHintHistorySchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintHistorySchema"
  ]
}

### hints.battle.schemas.newbie.NewbieClientHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newbieHintsCtrl", 
    "canBeShown", 
    "validate"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

### hints.battle.schemas.newbie.NewbieClientHintModel.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "historyStorage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/hints/battle/schemas/newbie.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints.battle.schemas.newbie.NewbieClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/newbie.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### hints.battle.schemas.newbie._DEFAULT_DISPLAY_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### hints.battle.schemas.newbie._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### hints.battle.schemas.newbie.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/newbie.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- hints.battle.schemas.newbie.ClientHintHistoryModel — DECLARES_METHOD → hints.battle.schemas.newbie.ClientHintHistoryModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintHistoryModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintHistorySchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.newbie.ClientHintModel._createVO (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.newbie.ClientHintModel._formatMessage (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.newbie.ClientHintModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.newbie.ClientHintModel.canBeShown (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.newbie.ClientHintModel.createVO (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel — DECLARES_METHOD → hints.battle.schemas.newbie.ClientHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.newbie.ClientHintModel — INHERITS → hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintModel — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- hints.battle.schemas.newbie.ClientHintSchema — INHERITS → hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- hints.battle.schemas.newbie.INewbieBattleHintsController — DECLARES_METHOD → hints.battle.schemas.newbie.INewbieBattleHintsController.fini (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController — DECLARES_METHOD → hints.battle.schemas.newbie.INewbieBattleHintsController.getDisplayCount (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController — DECLARES_METHOD → hints.battle.schemas.newbie.INewbieBattleHintsController.isEnabled (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController — DECLARES_METHOD → hints.battle.schemas.newbie.INewbieBattleHintsController.isUserSettingEnabled (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController — DECLARES_METHOD → hints.battle.schemas.newbie.INewbieBattleHintsController.resetHistory (Runtime class dictionary)
- hints.battle.schemas.newbie.INewbieBattleHintsController — INHERITS → __builtin__.object (Runtime class __bases__)
- hints.battle.schemas.newbie.NewbieClientHintHistoryModel — DECLARES_METHOD → hints.battle.schemas.newbie.NewbieClientHintHistoryModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.newbie.NewbieClientHintHistoryModel — INHERITS → hints.battle.schemas.base.ClientHintHistoryModel (Runtime class __bases__)
- hints.battle.schemas.newbie.NewbieClientHintHistorySchema — INHERITS → hints.battle.schemas.base.ClientHintHistorySchema (Runtime class __bases__)
- hints.battle.schemas.newbie.NewbieClientHintModel — DECLARES_METHOD → hints.battle.schemas.newbie.NewbieClientHintModel.canBeShown (Runtime class dictionary)
- hints.battle.schemas.newbie.NewbieClientHintModel — DECLARES_METHOD → hints.battle.schemas.newbie.NewbieClientHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.newbie.NewbieClientHintModel — INHERITS → hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- hints.battle.schemas.newbie — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- hints.battle.schemas.newbie — IMPORTS → dict2model.fields (Runtime module namespace reference)
- hints.battle.schemas.newbie — IMPORTS → dict2model.validate (Runtime module namespace reference)
- hints.battle.schemas.newbie — IMPORTS → helpers.dependency (Runtime module namespace reference)
- hints.battle.schemas.newbie — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:16Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 29 relationships.
