# story_mode.dyn_objects runtime API

- Module: story_mode.dyn_objects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:56Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### story_mode.dyn_objects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT", 
    "DISTRACTION_ABILITY", 
    "DynObjectsBase", 
    "EQUIPMENT_VISUALS", 
    "RECON_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY_HARD", 
    "StoryModeDynObjects", 
    "absolute_import", 
    "createTerrainCircleSettings", 
    "typing", 
    "viewitems"
  ]
}

### story_mode.dyn_objects.DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.dyn_objects.DISTRACTION_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.dyn_objects.DynObjectsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.dyn_objects.DynObjectsBase.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.DynObjectsBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.DynObjectsBase.getAimingCircleRestrictionEffect

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.DynObjectsBase.getHealPointEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.DynObjectsBase.getInspiringEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.DynObjectsBase.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.RECON_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.dyn_objects.SCC_AIRSTRIKE_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.dyn_objects.SCC_AIRSTRIKE_ABILITY_HARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.dyn_objects.StoryModeDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### story_mode.dyn_objects.StoryModeDynObjects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.StoryModeDynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/dyn_objects.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.StoryModeDynObjects.getAimingCircleRestrictionEffect

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.StoryModeDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/dyn_objects.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.StoryModeDynObjects.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.dyn_objects.StoryModeDynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/dyn_objects.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.createTerrainCircleSettings

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.dyn_objects.viewitems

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

- story_mode.dyn_objects.DynObjectsBase — DECLARES_METHOD → story_mode.dyn_objects.DynObjectsBase.clear (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase — DECLARES_METHOD → story_mode.dyn_objects.DynObjectsBase.destroy (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase — DECLARES_METHOD → story_mode.dyn_objects.DynObjectsBase.getAimingCircleRestrictionEffect (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase — DECLARES_METHOD → story_mode.dyn_objects.DynObjectsBase.getHealPointEffect (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase — DECLARES_METHOD → story_mode.dyn_objects.DynObjectsBase.getInspiringEffect (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase — DECLARES_METHOD → story_mode.dyn_objects.DynObjectsBase.init (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.dyn_objects.StoryModeDynObjects — DECLARES_METHOD → story_mode.dyn_objects.StoryModeDynObjects.destroy (Runtime class dictionary)
- story_mode.dyn_objects.StoryModeDynObjects — DECLARES_METHOD → story_mode.dyn_objects.StoryModeDynObjects.getAimingCircleRestrictionEffect (Runtime class dictionary)
- story_mode.dyn_objects.StoryModeDynObjects — DECLARES_METHOD → story_mode.dyn_objects.StoryModeDynObjects.init (Runtime class dictionary)
- story_mode.dyn_objects.StoryModeDynObjects — INHERITS → dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- story_mode.dyn_objects — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:56Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 12 relationships.
