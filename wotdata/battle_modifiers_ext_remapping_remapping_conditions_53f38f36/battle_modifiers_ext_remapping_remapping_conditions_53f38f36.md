# battle_modifiers_ext.remapping.remapping_conditions runtime API

- Module: battle_modifiers_ext.remapping.remapping_conditions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:42Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.remapping.remapping_conditions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Dict", 
    "FrozenSet", 
    "GunCaliber", 
    "IRemappingCondition", 
    "NAMES", 
    "RemappingConditionNames", 
    "ShellCaliber", 
    "ShellKind", 
    "TYPE_CHECKING", 
    "_BaseCondition", 
    "_CONDITIONS_FACTORY", 
    "_GunCaliberCondition", 
    "_GunNameCondition", 
    "_NationCondition", 
    "_OutfitCondition", 
    "_RemappingNameCondition", 
    "_ShellCaliberCondition", 
    "_ShellKindCondition", 
    "_ShellShotsCountCondition", 
    "absolute_import", 
    "getConditionClass", 
    "viewitems"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions.FrozenSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.frozenset", 
    "typing.AbstractSet"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions.GunCaliber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME_TO_CALIBER"
  ], 
  "bases": [
    "battle_modifiers_ext.constants_ext.Caliber"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions.IRemappingCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions.IRemappingCondition.getName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions.IRemappingCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions.RemappingConditionNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "GUN_CALIBER", 
    "GUN_NAME", 
    "NATION", 
    "OUTFIT", 
    "REMAPPING_NAME", 
    "SHELL_CALIBER", 
    "SHELL_KIND", 
    "SHELL_SHOTS_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions.ShellCaliber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME_TO_CALIBER"
  ], 
  "bases": [
    "battle_modifiers_ext.constants_ext.Caliber"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions.ShellKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL_IMPROVED", 
    "ALL_KEY", 
    "ALL_REGULAR", 
    "IMPROVED_POSTFIX", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions.ShellKind.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions.ShellKind", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellDescr", 
      "withGold"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/constants_ext.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.remapping.remapping_conditions._BaseCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam", 
    "_remapping", 
    "_remappingName", 
    "getName"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions.IRemappingCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._BaseCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._BaseCondition.getName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._GunCaliberCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._GunCaliberCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._GunCaliberCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._GunNameCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._GunNameCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._GunNameCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._NationCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._NationCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._NationCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._OutfitCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._OutfitCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._OutfitCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._RemappingNameCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._RemappingNameCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._RemappingNameCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._ShellCaliberCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._ShellCaliberCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._ShellCaliberCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._ShellKindCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._ShellKindCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._ShellKindCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions._ShellShotsCountCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION_NAME", 
    "_getParam"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_conditions._BaseCondition"
  ]
}

### battle_modifiers_ext.remapping.remapping_conditions._ShellShotsCountCondition._getParam

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_conditions._ShellShotsCountCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions.getConditionClass

- Kind: function
- Signature: (conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/remapping/remapping_conditions.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.remapping.remapping_conditions.viewitems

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

- battle_modifiers_ext.remapping.remapping_conditions.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions.FrozenSet — INHERITS → __builtin__.frozenset (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions.FrozenSet — INHERITS → typing.AbstractSet (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions.GunCaliber — INHERITS → battle_modifiers_ext.constants_ext.Caliber (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions.IRemappingCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions.IRemappingCondition.getName (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions.IRemappingCondition — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions.RemappingConditionNames — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions.ShellCaliber — INHERITS → battle_modifiers_ext.constants_ext.Caliber (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions.ShellKind — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions.ShellKind.get (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions.ShellKind — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._BaseCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._BaseCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition.getName (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._BaseCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions.IRemappingCondition (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._GunCaliberCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._GunCaliberCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._GunCaliberCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._GunNameCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._GunNameCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._GunNameCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._NationCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._NationCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._NationCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._OutfitCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._OutfitCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._OutfitCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._RemappingNameCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._RemappingNameCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._RemappingNameCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._ShellCaliberCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._ShellCaliberCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._ShellCaliberCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._ShellKindCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._ShellKindCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._ShellKindCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_conditions._ShellShotsCountCondition — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_conditions._ShellShotsCountCondition._getParam (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_conditions._ShellShotsCountCondition — INHERITS → battle_modifiers_ext.remapping.remapping_conditions._BaseCondition (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:42Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 30 relationships.
