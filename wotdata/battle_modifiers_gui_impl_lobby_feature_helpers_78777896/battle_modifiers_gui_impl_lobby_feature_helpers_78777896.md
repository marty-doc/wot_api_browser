# battle_modifiers.gui.impl.lobby.feature.helpers runtime API

- Module: battle_modifiers.gui.impl.lobby.feature.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:32Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### battle_modifiers.gui.impl.lobby.feature.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GAMEPLAY_IMPACT_MAP", 
    "LimitModel", 
    "LimitType", 
    "MOD_TYPE_MAP", 
    "ModifierModel", 
    "Optional", 
    "PHYS_TYPE_MAP", 
    "TYPE_CHECKING", 
    "USE_TYPE_MAP", 
    "_invalidateLimits", 
    "_packLimitModel", 
    "absolute_import", 
    "packModifierModel"
  ]
}

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getLimitType", 
    "getValue", 
    "setLimitType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/limit_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.getLimitType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/limit_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/limit_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.setLimitType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/limit_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/limit_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.LimitType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "MAX", 
    "MIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getGameplayImpact", 
    "getLimits", 
    "getLimitsType", 
    "getModificationType", 
    "getPhysicalType", 
    "getResName", 
    "getUseType", 
    "getValue", 
    "setGameplayImpact", 
    "setLimits", 
    "setModificationType", 
    "setPhysicalType", 
    "setResName", 
    "setUseType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getGameplayImpact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getLimitsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getModificationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getPhysicalType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getResName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getUseType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setGameplayImpact

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setLimits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setModificationType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setPhysicalType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setResName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setUseType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/feature/modifier_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers.gui.impl.lobby.feature.helpers._invalidateLimits

- Kind: function
- Signature: (modifier, limitsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modifier", 
      "limitsModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/feature/helpers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers._packLimitModel

- Kind: function
- Signature: (value, limitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "limitType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/feature/helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.feature.helpers.packModifierModel

- Kind: function
- Signature: (modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/feature/helpers.py", 
    "first_line": 16, 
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

- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel._initialize (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.getLimitType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.getValue (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.setLimitType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel.setValue (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.feature.helpers.LimitType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel._initialize (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getGameplayImpact (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getLimits (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getLimitsType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getModificationType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getPhysicalType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getResName (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getUseType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.getValue (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setGameplayImpact (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setLimits (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setModificationType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setPhysicalType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setResName (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setUseType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel.setValue (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.feature.helpers.ModifierModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:32Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 24 relationships.
