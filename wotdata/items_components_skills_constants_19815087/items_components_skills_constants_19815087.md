# items.components.skills_constants runtime API

- Module: items.components.skills_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:12Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### items.components.skills_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ACTIVE_FREE_SKILLS", 
    "ACTIVE_NOT_GROUP_SKILLS", 
    "ACTIVE_SKILLS", 
    "ALL_SKILLS_BY_ROLE_TYPE", 
    "COMMANDER_SKILLS", 
    "COMMON_ROLE", 
    "COMMON_SKILLS", 
    "COMMON_SKILLS_ORDERED", 
    "COMMON_SKILL_ROLE_TYPE", 
    "DRIVER_SKILLS", 
    "GUNNER_SKILLS", 
    "LEARNABLE_ACTIVE_SKILLS", 
    "LEARNABLE_COMMANDER_SKILLS", 
    "LOADER_SKILLS", 
    "ORDERED_ROLES", 
    "OrderedDict", 
    "ParamMeasureType", 
    "ParamSignType", 
    "RADIOMAN_SKILLS", 
    "ROLES", 
    "ROLES_AND_COMMON_SKILLS", 
    "ROLES_BY_SKILLS", 
    "ROLE_LIMITS", 
    "ROLE_NAMES", 
    "SKILLS_BY_ROLES", 
    "SKILLS_BY_ROLES_ORDERED", 
    "SKILL_INDICES", 
    "SKILL_INDICES_ORDERED", 
    "SKILL_NAMES", 
    "SKILL_NAMES_ORDERED", 
    "SkillTypeName", 
    "SkillUtilization", 
    "UNLEARNABLE_SKILLS", 
    "absolute_import", 
    "iteritems", 
    "role", 
    "skill", 
    "skills"
  ]
}

### items.components.skills_constants.ALL_SKILLS_BY_ROLE_TYPE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

### items.components.skills_constants.COMMON_ROLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.skills_constants.COMMON_SKILL_ROLE_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.skills_constants.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### items.components.skills_constants.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.components.skills_constants.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.skills_constants.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.skills_constants.ParamMeasureType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "METERS", 
    "MPH", 
    "PERCENTS", 
    "PERCENT_GAP", 
    "SECONDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.skills_constants.ParamSignType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MINUS", 
    "PLUS", 
    "SIGN_LESS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.skills_constants.ROLE_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMMANDER", 
    "DRIVER", 
    "GUNNER", 
    "LOADER", 
    "RADIOMAN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.skills_constants.SkillTypeName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMANDER_SPECIAL", 
    "COMMON", 
    "MAIN", 
    "SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.skills_constants.SkillUtilization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BONUS_SKILL", 
    "FREE_SKILL", 
    "MAJOR_SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.skills_constants.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.components.skills_constants.role

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.components.skills_constants.skill

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.clear (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.copy (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.fromkeys (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.items (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.iteritems (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.iterkeys (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.itervalues (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.keys (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.move_to_end (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.pop (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.popitem (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.setdefault (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.update (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — DECLARES_METHOD → items.components.skills_constants.OrderedDict.values (Runtime class dictionary)
- items.components.skills_constants.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.components.skills_constants.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- items.components.skills_constants.ParamMeasureType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.skills_constants.ParamSignType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.skills_constants.ROLE_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.skills_constants.SkillTypeName — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.skills_constants.SkillUtilization — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.skills_constants — EXPOSES_RUNTIME_INSTANCE → BWAutoImport.OrderedDict (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:12Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 22 relationships.
