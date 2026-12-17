# helpers.version runtime API

- Module: helpers.version
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:02Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### helpers.version

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ClientVersionMetaModel", 
    "ClientVersionModel", 
    "LOC_VERSION_FILE_PATH", 
    "LocalizationVersionModel", 
    "ResMgr", 
    "VERSION_FILE_PATH", 
    "_clientVersion", 
    "_clientVersionMetaSchema", 
    "_clientVersionSchema", 
    "_locVersion", 
    "_localizationVersionSchema", 
    "absolute_import", 
    "fields", 
    "getClientVersion", 
    "getLocalizationVersion", 
    "models", 
    "schemas", 
    "section2dict", 
    "typing"
  ]
}

### helpers.version.ClientVersionMetaModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "branch", 
    "buildScriptsRevision", 
    "client", 
    "overrides", 
    "realm"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### helpers.version.ClientVersionMetaModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.version.ClientVersionMetaModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/version.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.version.ClientVersionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "appname", 
    "ingameHelpVersion", 
    "meta", 
    "showLicense", 
    "version"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### helpers.version.ClientVersionModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.version.ClientVersionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/version.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.version.LOC_VERSION_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.version.LocalizationVersionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_reprArgs", 
    "language", 
    "revision", 
    "version"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### helpers.version.LocalizationVersionModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.version.LocalizationVersionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/version.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.version.VERSION_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.version.getClientVersion

- Kind: function
- Signature: (force=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/version.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.version.getLocalizationVersion

- Kind: function
- Signature: (force=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/version.py", 
    "first_line": 118, 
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

- helpers.version.ClientVersionMetaModel — DECLARES_METHOD → helpers.version.ClientVersionMetaModel._reprArgs (Runtime class dictionary)
- helpers.version.ClientVersionMetaModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- helpers.version.ClientVersionModel — DECLARES_METHOD → helpers.version.ClientVersionModel._reprArgs (Runtime class dictionary)
- helpers.version.ClientVersionModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- helpers.version.LocalizationVersionModel — DECLARES_METHOD → helpers.version.LocalizationVersionModel._reprArgs (Runtime class dictionary)
- helpers.version.LocalizationVersionModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- helpers.version — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.version — IMPORTS → dict2model.fields (Runtime module namespace reference)
- helpers.version — IMPORTS → dict2model.models (Runtime module namespace reference)
- helpers.version — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- helpers.version — IMPORTS → section2dict (Runtime module namespace reference)
- helpers.version — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:02Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
