# grinch.gui.battle_hints.battle_hints_schema runtime API

- Module: grinch.gui.battle_hints.battle_hints_schema
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:32Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### grinch.gui.battle_hints.battle_hints_schema

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CHMHistoryType", 
    "CHMLifecycleType", 
    "CHMSoundType", 
    "CHMVisualType", 
    "ClientHintModel", 
    "ClientHintSchema", 
    "ClientHintTextModel", 
    "ClientHintTextSchema", 
    "CommonHintContextModel", 
    "CommonHintPropsModel", 
    "CommonHintPropsSchema", 
    "GrinchEventHintModel", 
    "GrinchEventHintTextModel", 
    "GrinchEventHintTextSchema", 
    "GrinchHintPropsModel", 
    "GrinchHintPropsSchema", 
    "absolute_import", 
    "fields", 
    "hintPropsSchema", 
    "hintSchema", 
    "hintTextSchema", 
    "typing"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel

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

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._createVO

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._formatMessage

- Kind: method
- Signature: (self, message, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.createVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintSchema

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

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_createMessage", 
    "_message", 
    "_reprArgs", 
    "highlight", 
    "key", 
    "message", 
    "raw", 
    "template"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel._createMessage

- Kind: method
- Signature: (raw=, key=, template=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel"
}

### grinch.gui.battle_hints.battle_hints_schema.ClientHintTextSchema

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

### grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ctx", 
    "_prepare", 
    "_reprArgs", 
    "create"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.SchemaDependentModel"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel._prepare

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel"
}

### grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel"
}

### grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel.create

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel"
}

### grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_reprArgs", 
    "_uniqueName", 
    "component", 
    "name", 
    "priority", 
    "scope", 
    "skipOverlay", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesModel"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel"
}

### grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel"
}

### grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsSchema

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
    "dict2model.extensions.battle_type.BattleTypesSchema"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintModel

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
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_subtitle", 
    "hasBanner", 
    "subtitle", 
    "subtitleKey"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextModel"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel.subtitle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel"
}

### grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextSchema"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "icon", 
    "showCountdown"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintPropsModel"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintPropsSchema"
  ]
}

### grinch.gui.battle_hints.battle_hints_schema.hintPropsSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsSchema"
}

### grinch.gui.battle_hints.battle_hints_schema.hintTextSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._createVO (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._formatMessage (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.ClientHintModel._reprArgs (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.canBeShown (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.createVO (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.ClientHintModel.validate (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel — INHERITS → hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintModel — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintSchema — INHERITS → hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel._createMessage (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel._reprArgs (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel — DECLARES_PROPERTY → grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel.message (Runtime property descriptor)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.ClientHintTextSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel._prepare (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel._reprArgs (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel.create (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintContextModel — INHERITS → hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel — DECLARES_METHOD → grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel._reprArgs (Runtime class dictionary)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel — DECLARES_PROPERTY → grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel.uniqueName (Runtime property descriptor)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsModel — INHERITS → dict2model.extensions.battle_type.BattleTypesModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.CommonHintPropsSchema — INHERITS → dict2model.extensions.battle_type.BattleTypesSchema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintModel — INHERITS → hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel — DECLARES_PROPERTY → grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel.subtitle (Runtime property descriptor)
- grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextModel — INHERITS → hints.battle.schemas.base.ClientHintTextModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextSchema — INHERITS → hints.battle.schemas.base.ClientHintTextSchema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsModel — INHERITS → hints_common.battle.schemas.base.CommonHintPropsModel (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsSchema — INHERITS → hints_common.battle.schemas.base.CommonHintPropsSchema (Runtime class __bases__)
- grinch.gui.battle_hints.battle_hints_schema — EXPOSES_RUNTIME_INSTANCE → grinch.gui.battle_hints.battle_hints_schema.GrinchEventHintTextSchema (Instance found in module global namespace)
- grinch.gui.battle_hints.battle_hints_schema — EXPOSES_RUNTIME_INSTANCE → grinch.gui.battle_hints.battle_hints_schema.GrinchHintPropsSchema (Instance found in module global namespace)
- grinch.gui.battle_hints.battle_hints_schema — IMPORTS → dict2model.fields (Runtime module namespace reference)
- grinch.gui.battle_hints.battle_hints_schema — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:56Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 32 relationships.
