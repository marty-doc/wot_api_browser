# open_bundle.helpers.server_settings runtime API

- Module: open_bundle.helpers.server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:55Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### open_bundle.helpers.server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BundleConfig", 
    "BundlesConfig", 
    "CellConfig", 
    "CoordinatesConfig", 
    "StepConfig", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "makeTupleByDict", 
    "namedtuple", 
    "viewitems"
  ]
}

### open_bundle.helpers.server_settings.BundleConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BundleConfig__packCellConfigs", 
    "_BundleConfig__packStepConfigs", 
    "defaults"
  ], 
  "bases": [
    "open_bundle.helpers.server_settings._BundleConfig"
  ]
}

### open_bundle.helpers.server_settings.BundleConfig._BundleConfig__packCellConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.server_settings.BundleConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.server_settings.BundleConfig._BundleConfig__packStepConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.server_settings.BundleConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.server_settings.BundleConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.server_settings.BundleConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.server_settings.BundlesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BundlesConfig__bundles", 
    "getBundle", 
    "getBundleIDs", 
    "getBundles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.server_settings.BundlesConfig.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.server_settings.BundlesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.server_settings.BundlesConfig.getBundleIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.server_settings.BundlesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.server_settings.BundlesConfig.getBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.server_settings.BundlesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.server_settings.CellConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_CellConfig__packCoordinatesConfig"
  ], 
  "bases": [
    "open_bundle.helpers.server_settings._CellConfig"
  ]
}

### open_bundle.helpers.server_settings.CellConfig._CellConfig__packCoordinatesConfig

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.server_settings.CellConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.server_settings.CoordinatesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "open_bundle.helpers.server_settings._CoordinatesConfig"
  ]
}

### open_bundle.helpers.server_settings.StepConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "open_bundle.helpers.server_settings._StepConfig"
  ]
}

### open_bundle.helpers.server_settings._logger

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

### open_bundle.helpers.server_settings.makeTupleByDict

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

### open_bundle.helpers.server_settings.namedtuple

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

### open_bundle.helpers.server_settings.viewitems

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

- open_bundle.helpers.server_settings.BundleConfig — DECLARES_METHOD → open_bundle.helpers.server_settings.BundleConfig._BundleConfig__packCellConfigs (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundleConfig — DECLARES_METHOD → open_bundle.helpers.server_settings.BundleConfig._BundleConfig__packStepConfigs (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundleConfig — DECLARES_METHOD → open_bundle.helpers.server_settings.BundleConfig.defaults (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundleConfig — INHERITS → open_bundle.helpers.server_settings._BundleConfig (Runtime class __bases__)
- open_bundle.helpers.server_settings.BundlesConfig — DECLARES_METHOD → open_bundle.helpers.server_settings.BundlesConfig.getBundle (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundlesConfig — DECLARES_METHOD → open_bundle.helpers.server_settings.BundlesConfig.getBundleIDs (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundlesConfig — DECLARES_METHOD → open_bundle.helpers.server_settings.BundlesConfig.getBundles (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundlesConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.server_settings.CellConfig — DECLARES_METHOD → open_bundle.helpers.server_settings.CellConfig._CellConfig__packCoordinatesConfig (Runtime class dictionary)
- open_bundle.helpers.server_settings.CellConfig — INHERITS → open_bundle.helpers.server_settings._CellConfig (Runtime class __bases__)
- open_bundle.helpers.server_settings.CoordinatesConfig — INHERITS → open_bundle.helpers.server_settings._CoordinatesConfig (Runtime class __bases__)
- open_bundle.helpers.server_settings.StepConfig — INHERITS → open_bundle.helpers.server_settings._StepConfig (Runtime class __bases__)
- open_bundle.helpers.server_settings — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.helpers.server_settings — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:55Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 14 relationships.
