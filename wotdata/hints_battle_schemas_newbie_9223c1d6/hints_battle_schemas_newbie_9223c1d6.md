# hints.battle.schemas.newbie runtime API

- Module: hints.battle.schemas.newbie
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:27Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### hints.battle.schemas.newbie

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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
  "attribute_count": 9, 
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
  "owner_class": "hints.battle.schemas.newbie.ClientHintHistoryModel"
}

### hints.battle.schemas.newbie.ClientHintHistorySchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 21, 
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
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

### hints.battle.schemas.newbie.ClientHintModel._formatMessage

- Kind: method
- Signature: (self, message, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

### hints.battle.schemas.newbie.ClientHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

### hints.battle.schemas.newbie.ClientHintModel.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

### hints.battle.schemas.newbie.ClientHintModel.createVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

### hints.battle.schemas.newbie.ClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.ClientHintModel"
}

### hints.battle.schemas.newbie.ClientHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 9, 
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
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.getDisplayCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.isUserSettingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

### hints.battle.schemas.newbie.INewbieBattleHintsController.resetHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.INewbieBattleHintsController"
}

### hints.battle.schemas.newbie.NewbieClientHintHistoryModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintHistoryModel"
}

### hints.battle.schemas.newbie.NewbieClientHintHistorySchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 11, 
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
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintModel"
}

### hints.battle.schemas.newbie.NewbieClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints.battle.schemas.newbie.NewbieClientHintModel"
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
  "callable": true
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

- 2026-12-13T12:31:27Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 29 relationships.
