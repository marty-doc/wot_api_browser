# comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider runtime API

- Module: comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:34Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Any", 
    "Comp7CoreModifiersDataProvider", 
    "Comp7CoreSubModifiers", 
    "GameplayImpact", 
    "List", 
    "ModifiersDataProvider", 
    "Tuple", 
    "absolute_import"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_domain", 
    "_readClientDomain", 
    "isHiddenModifier"
  ], 
  "bases": [
    "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider._readClientDomain

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_modifiers_data_provider.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider.isHiddenModifier

- Kind: method
- Signature: (cls, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_modifiers_data_provider.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7CoreSubModifiers__subModesProviders", 
    "providers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers.providers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers"
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.GameplayImpact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "HIDDEN", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "NEGATIVE", 
    "POSITIVE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ModifiersDataProvider__domains", 
    "_ModifiersDataProvider__modifiers", 
    "_ModifiersDataProvider__modifiersByDomain", 
    "_readClientDomain", 
    "getDomainModifiers", 
    "getDomains", 
    "getModifiers", 
    "isHiddenModifier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider._readClientDomain

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getDomainModifiers

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getDomains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.isHiddenModifier

- Kind: method
- Signature: (cls, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Tuple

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
    "__builtin__.tuple"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider._readClientDomain (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreModifiersDataProvider — INHERITS → battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers.providers (Runtime property descriptor)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Comp7CoreSubModifiers — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.GameplayImpact — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List — INHERITS → __builtin__.list (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider._readClientDomain (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getDomainModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getDomains (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.getModifiers (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.ModifiersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:34Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
