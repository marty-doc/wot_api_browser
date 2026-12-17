# last_stand.gui.battle_hints.battle_hints_schemas runtime API

- Module: last_stand.gui.battle_hints.battle_hints_schemas
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:20Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_hints.battle_hints_schemas

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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
    "HMCPropsType", 
    "HTML_TEMPLATE_PATH", 
    "LSHintContextModel", 
    "LSHintModel", 
    "LSHintTextModel", 
    "LSHintTextSchema", 
    "R", 
    "absolute_import", 
    "backport", 
    "fields", 
    "hintContextSchema", 
    "hintSchema", 
    "hintTextSchema", 
    "makeHtmlString", 
    "schemas", 
    "validate", 
    "validateHintTextTemplate"
  ]
}

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel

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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._createVO

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel", 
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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._formatMessage

- Kind: method
- Signature: (self, message, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel", 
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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel", 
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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel", 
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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.createVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel", 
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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel", 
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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintSchema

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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel._createMessage

- Kind: method
- Signature: (raw=, key=, template=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "raw", 
      "key", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel.message

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel"
}

### last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextSchema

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

### last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel._prepare

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel.create

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/schemas/base.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_hints.battle_hints_schemas.HTML_TEMPLATE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintContextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "extraPadding", 
    "isAdaptive", 
    "offsetY"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintContextModel"
  ]
}

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintModel"
  ]
}

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel._createVO

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_hints/battle_hints_schemas.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_messagePinnable", 
    "_reprArgs", 
    "_templateSmall", 
    "messagePinnable", 
    "templatePinnable", 
    "templateSmall"
  ], 
  "bases": [
    "hints.battle.schemas.base.ClientHintTextModel"
  ]
}

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_hints/battle_hints_schemas.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel.messagePinnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel"
}

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel.templateSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel"
}

### last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextSchema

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
    "hints.battle.schemas.base.ClientHintTextSchema"
  ]
}

### last_stand.gui.battle_hints.battle_hints_schemas.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.battle_hints.battle_hints_schemas.validateHintTextTemplate

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/hints/battle/schemas/base.py", 
    "first_line": 288, 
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

- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._createVO (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._formatMessage (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel._reprArgs (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.canBeShown (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.createVO (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel.validate (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel — INHERITS → hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintModel — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintSchema — INHERITS → hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel._createMessage (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel._reprArgs (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel — DECLARES_PROPERTY → last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel.message (Runtime property descriptor)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.ClientHintTextSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel._prepare (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel._reprArgs (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel.create (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.CommonHintContextModel — INHERITS → hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintContextModel — INHERITS → hints_common.battle.schemas.base.CommonHintContextModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel._createVO (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintModel — INHERITS → hints.battle.schemas.base.ClientHintModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel — DECLARES_METHOD → last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel._reprArgs (Runtime class dictionary)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel — DECLARES_PROPERTY → last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel.messagePinnable (Runtime property descriptor)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel — DECLARES_PROPERTY → last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel.templateSmall (Runtime property descriptor)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextModel — INHERITS → hints.battle.schemas.base.ClientHintTextModel (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas.LSHintTextSchema — INHERITS → hints.battle.schemas.base.ClientHintTextSchema (Runtime class __bases__)
- last_stand.gui.battle_hints.battle_hints_schemas — IMPORTS → dict2model.fields (Runtime module namespace reference)
- last_stand.gui.battle_hints.battle_hints_schemas — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- last_stand.gui.battle_hints.battle_hints_schemas — IMPORTS → dict2model.validate (Runtime module namespace reference)
- last_stand.gui.battle_hints.battle_hints_schemas — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:20Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 30 relationships.
