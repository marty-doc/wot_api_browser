# dyn_components_groups runtime API

- Module: dyn_components_groups
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:23Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### dyn_components_groups

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DynComponentsGroupsReader", 
    "DynComponentsGroupsRepo", 
    "IS_CELLAPP", 
    "IS_DEVELOPMENT", 
    "ObjParam", 
    "ResMgr", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_UnregisteredComponentConfig", 
    "absolute_import", 
    "cached_property", 
    "getargspec", 
    "groupComponent", 
    "importClass", 
    "partial"
  ]
}

### dyn_components_groups.DynComponentsGroupsReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createInitParams", 
    "_getParam", 
    "_readGroup", 
    "_readGroups", 
    "getGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_components_groups.DynComponentsGroupsReader._createInitParams

- Kind: method
- Signature: (cls, compCls, cfg, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "compCls", 
      "cfg", 
      "kwargs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.DynComponentsGroupsReader._getParam

- Kind: method
- Signature: (paramName, cfg, kwargs, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "paramName", 
      "cfg", 
      "kwargs", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.DynComponentsGroupsReader._readGroup

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.DynComponentsGroupsReader._readGroups

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.DynComponentsGroupsReader.getGroup

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.DynComponentsGroupsRepo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CONFIG", 
    "_DOMAIN", 
    "_RELOAD", 
    "_reader", 
    "getGroup", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_components_groups.DynComponentsGroupsRepo.getGroup

- Kind: method
- Signature: (cls, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.DynComponentsGroupsRepo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.DynComponentsGroupsRepo.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.DynComponentsGroupsRepo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dyn_components_groups.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dyn_components_groups.ObjParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Obj", 
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### dyn_components_groups.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.ObjParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_components_groups.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ftPath", 
      "xml"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "extensionsOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.ResMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.ResMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dyn_components_groups.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resourceID", 
      "recurse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.SoftException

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

### dyn_components_groups.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dyn_components_groups._UnregisteredComponentConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_components_groups.cached_property

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### dyn_components_groups.getargspec

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/backport/inspect.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.groupComponent

- Kind: function
- Signature: (**specs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/common/dyn_components_groups.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dyn_components_groups.importClass

- Kind: function
- Signature: (classPath, defaultMod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "classPath", 
      "defaultMod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dyn_components_groups.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dyn_components_groups.DynComponentsGroupsReader — DECLARES_METHOD → dyn_components_groups.DynComponentsGroupsReader._createInitParams (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader — DECLARES_METHOD → dyn_components_groups.DynComponentsGroupsReader._getParam (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader — DECLARES_METHOD → dyn_components_groups.DynComponentsGroupsReader._readGroup (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader — DECLARES_METHOD → dyn_components_groups.DynComponentsGroupsReader._readGroups (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader — DECLARES_METHOD → dyn_components_groups.DynComponentsGroupsReader.getGroup (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_components_groups.DynComponentsGroupsRepo — DECLARES_METHOD → dyn_components_groups.DynComponentsGroupsRepo.getGroup (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsRepo — DECLARES_METHOD → dyn_components_groups.DynComponentsGroupsRepo.init (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsRepo — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_components_groups.ObjParam — DECLARES_METHOD → dyn_components_groups.ObjParam._read (Runtime class dictionary)
- dyn_components_groups.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- dyn_components_groups.ResMgr — DECLARES_METHOD → dyn_components_groups.ResMgr.addToCache (Runtime class dictionary)
- dyn_components_groups.ResMgr — DECLARES_METHOD → dyn_components_groups.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- dyn_components_groups.ResMgr — DECLARES_METHOD → dyn_components_groups.ResMgr.isInCache (Runtime class dictionary)
- dyn_components_groups.ResMgr — DECLARES_METHOD → dyn_components_groups.ResMgr.openSection (Runtime class dictionary)
- dyn_components_groups.ResMgr — DECLARES_METHOD → dyn_components_groups.ResMgr.purge (Runtime class dictionary)
- dyn_components_groups.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_components_groups.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dyn_components_groups._UnregisteredComponentConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_components_groups.cached_property — INHERITS → __builtin__.object (Runtime class __bases__)
- dyn_components_groups.partial — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:23Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 21 relationships.
