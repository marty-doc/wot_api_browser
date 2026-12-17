# SpaceVisibilityFlags runtime API

- Module: SpaceVisibilityFlags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:42Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### SpaceVisibilityFlags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARENA_GAMEPLAY_IDS", 
    "HANGAR_VISIBILITY_TAGS", 
    "LOG_WARNING", 
    "ResMgr", 
    "SoftException", 
    "SpaceVisibilityFlags", 
    "SpaceVisibilityFlagsFactory", 
    "_openSection", 
    "absolute_import", 
    "viewvalues"
  ]
}

### SpaceVisibilityFlags.HANGAR_VISIBILITY_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_BITS_DEFAULT", 
    "FIRST_BIT_RANKED", 
    "FIRST_BIT_REGIONS", 
    "IDS", 
    "LAYERS", 
    "NAMES", 
    "RANKED_TAGS", 
    "REGIONS"
  ], 
  "bases": []
}

### SpaceVisibilityFlags.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### SpaceVisibilityFlags.ResMgr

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

### SpaceVisibilityFlags.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr", 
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

### SpaceVisibilityFlags.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr", 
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

### SpaceVisibilityFlags.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr", 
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

### SpaceVisibilityFlags.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr", 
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

### SpaceVisibilityFlags.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr", 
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

### SpaceVisibilityFlags.SoftException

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

### SpaceVisibilityFlags.SpaceVisibilityFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "FLAGS_CONFIG_SECTION", 
    "_CONFIG_DIRECTORY", 
    "_CONFIG_FILE", 
    "_ERROR_BIT_INDEX", 
    "_HANGAR_CONFIG_SECTION", 
    "_SERVER_FLAGS_NUMBER", 
    "_SpaceVisibilityFlags__formMapping", 
    "_SpaceVisibilityFlags__formSettingPath", 
    "_SpaceVisibilityFlags__isHangarSpace", 
    "getMaskForGameplayID", 
    "getMaskForGameplayIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping

- Kind: method
- Signature: (self, flagsSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flagsSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/SpaceVisibilityFlags.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath

- Kind: method
- Signature: (geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "geometryName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/SpaceVisibilityFlags.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace

- Kind: method
- Signature: (settingsSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingsSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/SpaceVisibilityFlags.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayID

- Kind: method
- Signature: (self, gameplayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameplayID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/SpaceVisibilityFlags.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayIDs

- Kind: method
- Signature: (self, gameplayIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameplayIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/SpaceVisibilityFlags.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpaceVisibilityFlags.SpaceVisibilityFlagsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_g_cache", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SpaceVisibilityFlags.SpaceVisibilityFlagsFactory.create

- Kind: method
- Signature: (geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlagsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "geometryName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/SpaceVisibilityFlags.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpaceVisibilityFlags._openSection

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/SpaceVisibilityFlags.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpaceVisibilityFlags.viewvalues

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
    "first_line": 296, 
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

- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.addToCache (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.isInCache (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.openSection (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.purge (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- SpaceVisibilityFlags.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- SpaceVisibilityFlags.SpaceVisibilityFlagsFactory — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlagsFactory.create (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlagsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayID (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayIDs (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:42Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 15 relationships.
