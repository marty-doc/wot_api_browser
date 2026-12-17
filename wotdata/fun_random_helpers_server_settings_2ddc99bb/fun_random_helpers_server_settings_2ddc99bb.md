# fun_random.helpers.server_settings runtime API

- Module: fun_random.helpers.server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:21Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### fun_random.helpers.server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_ASSETS_PACK", 
    "DEFAULT_PRIORITY", 
    "DEFAULT_SETTINGS_KEY", 
    "FunMetaProgressionConfig", 
    "FunProgressionConfig", 
    "FunRandomConfig", 
    "FunSubModeClientConfig", 
    "FunSubModeConfig", 
    "FunSubModeFiltrationConfig", 
    "FunSubModeImpl", 
    "FunSubModeSeasonalityConfig", 
    "UNKNOWN_EVENT_ID", 
    "UNKNOWN_WWISE_REMAPPING", 
    "absolute_import", 
    "makeTupleByDict", 
    "namedtuple", 
    "viewitems"
  ]
}

### fun_random.helpers.server_settings.DEFAULT_ASSETS_PACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.helpers.server_settings.DEFAULT_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.helpers.server_settings.DEFAULT_SETTINGS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.helpers.server_settings.FunMetaProgressionConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FunMetaProgressionConfig__packProgressionsConfigs", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunMetaProgressionConfig"
  ]
}

### fun_random.helpers.server_settings.FunMetaProgressionConfig._FunMetaProgressionConfig__packProgressionsConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunMetaProgressionConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunMetaProgressionConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunMetaProgressionConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunProgressionConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunProgressionConfig"
  ]
}

### fun_random.helpers.server_settings.FunProgressionConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunProgressionConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunRandomConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FunRandomConfig__filterAllowedFields", 
    "_FunRandomConfig__packMetaProgressionConfig", 
    "_FunRandomConfig__packSubModesConfigs", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunRandomConfig"
  ]
}

### fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__filterAllowedFields

- Kind: method
- Signature: (cls, data, allowedFields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "allowedFields"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__packMetaProgressionConfig

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__packSubModesConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunRandomConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunRandomConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunRandomConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunSubModeClientConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunSubModeClientConfig"
  ]
}

### fun_random.helpers.server_settings.FunSubModeClientConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeClientConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunSubModeConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FunSubModeConfig__filterAllowedFields", 
    "_FunSubModeConfig__packConfigPart", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunSubModeConfig"
  ]
}

### fun_random.helpers.server_settings.FunSubModeConfig._FunSubModeConfig__filterAllowedFields

- Kind: method
- Signature: (cls, data, allowedFields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "allowedFields"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunSubModeConfig._FunSubModeConfig__packConfigPart

- Kind: method
- Signature: (cls, configPartCls, configPartName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "configPartCls", 
      "configPartName", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunSubModeConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunSubModeFiltrationConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings.FunSubModeFiltrationConfig"
  ]
}

### fun_random.helpers.server_settings.FunSubModeFiltrationConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeFiltrationConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunSubModeImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.helpers.server_settings.FunSubModeSeasonalityConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FunSubModeSeasonalityConfig__packSeasonalityConfig", 
    "asDict", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings.FunSubModeSeasonalityConfig"
  ]
}

### fun_random.helpers.server_settings.FunSubModeSeasonalityConfig._FunSubModeSeasonalityConfig__packSeasonalityConfig

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeSeasonalityConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunSubModeSeasonalityConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeSeasonalityConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.FunSubModeSeasonalityConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.helpers.server_settings.FunSubModeSeasonalityConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/helpers/server_settings.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.UNKNOWN_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.helpers.server_settings.UNKNOWN_WWISE_REMAPPING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.helpers.server_settings.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.helpers.server_settings.namedtuple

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

### fun_random.helpers.server_settings.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.helpers.server_settings.FunMetaProgressionConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunMetaProgressionConfig._FunMetaProgressionConfig__packProgressionsConfigs (Runtime class dictionary)
- fun_random.helpers.server_settings.FunMetaProgressionConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunMetaProgressionConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunMetaProgressionConfig — INHERITS → fun_random.helpers.server_settings._FunMetaProgressionConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunProgressionConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunProgressionConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunProgressionConfig — INHERITS → fun_random.helpers.server_settings._FunProgressionConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunRandomConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__filterAllowedFields (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__packMetaProgressionConfig (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunRandomConfig._FunRandomConfig__packSubModesConfigs (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunRandomConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunRandomConfig.replace (Runtime class dictionary)
- fun_random.helpers.server_settings.FunRandomConfig — INHERITS → fun_random.helpers.server_settings._FunRandomConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeClientConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunSubModeClientConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeClientConfig — INHERITS → fun_random.helpers.server_settings._FunSubModeClientConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunSubModeConfig._FunSubModeConfig__filterAllowedFields (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunSubModeConfig._FunSubModeConfig__packConfigPart (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunSubModeConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeConfig — INHERITS → fun_random.helpers.server_settings._FunSubModeConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeFiltrationConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunSubModeFiltrationConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeFiltrationConfig — INHERITS → fun_random.helpers.server_settings.FunSubModeFiltrationConfig (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.helpers.server_settings.FunSubModeSeasonalityConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunSubModeSeasonalityConfig._FunSubModeSeasonalityConfig__packSeasonalityConfig (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeSeasonalityConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunSubModeSeasonalityConfig.asDict (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeSeasonalityConfig — DECLARES_METHOD → fun_random.helpers.server_settings.FunSubModeSeasonalityConfig.defaults (Runtime class dictionary)
- fun_random.helpers.server_settings.FunSubModeSeasonalityConfig — INHERITS → fun_random.helpers.server_settings.FunSubModeSeasonalityConfig (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:21Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 24 relationships.
