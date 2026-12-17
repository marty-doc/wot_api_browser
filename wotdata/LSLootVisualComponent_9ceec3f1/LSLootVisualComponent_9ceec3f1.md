# LSLootVisualComponent runtime API

- Module: LSLootVisualComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:18Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### LSLootVisualComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LSBuffSequencesComponent", 
    "LSLootVisualComponent", 
    "StrParam", 
    "absolute_import", 
    "groupComponent"
  ]
}

### LSLootVisualComponent.LSBuffSequencesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_activateEffects", 
    "_animators", 
    "_checkNode", 
    "_componentConfigs", 
    "_createGameObject", 
    "_deactivateEffects", 
    "_hasAppearance", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onSniperModeChanged", 
    "_startEffects", 
    "_stopEffects", 
    "_triggerEffects", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
  ]
}

### LSLootVisualComponent.LSBuffSequencesComponent._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._animators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

### LSLootVisualComponent.LSBuffSequencesComponent._checkNode

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

### LSLootVisualComponent.LSBuffSequencesComponent._createGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queue", 
      "bindNode", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._hasAppearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent"
}

### LSLootVisualComponent.LSBuffSequencesComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._startEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._stopEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent._triggerEffects

- Kind: method
- Signature: (self, triggerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSBuffSequencesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSBuffSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSequencesComponent.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSLootVisualComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onChangeLootState", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "set_lootState"
  ], 
  "bases": [
    "LSBuffSequencesComponent.LSBuffSequencesComponent"
  ]
}

### LSLootVisualComponent.LSLootVisualComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSLootVisualComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSLootVisualComponent.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSLootVisualComponent._onChangeLootState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSLootVisualComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSLootVisualComponent.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.LSLootVisualComponent.set_lootState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVisualComponent.LSLootVisualComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSLootVisualComponent.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSLootVisualComponent.StrParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSLootVisualComponent.groupComponent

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._activateEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._checkNode (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._createGameObject (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._deactivateEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._onAppearanceReady (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._onAvatarReady (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._onSniperModeChanged (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._startEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._stopEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent._triggerEffects (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSLootVisualComponent.LSBuffSequencesComponent.onDestroy (Runtime class dictionary)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSLootVisualComponent.LSBuffSequencesComponent._animators (Runtime property descriptor)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSLootVisualComponent.LSBuffSequencesComponent._componentConfigs (Runtime property descriptor)
- LSLootVisualComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSLootVisualComponent.LSBuffSequencesComponent._hasAppearance (Runtime property descriptor)
- LSLootVisualComponent.LSBuffSequencesComponent — INHERITS → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon (Runtime class __bases__)
- LSLootVisualComponent.LSLootVisualComponent — DECLARES_METHOD → LSLootVisualComponent.LSLootVisualComponent._onAvatarReady (Runtime class dictionary)
- LSLootVisualComponent.LSLootVisualComponent — DECLARES_METHOD → LSLootVisualComponent.LSLootVisualComponent._onChangeLootState (Runtime class dictionary)
- LSLootVisualComponent.LSLootVisualComponent — DECLARES_METHOD → LSLootVisualComponent.LSLootVisualComponent.set_lootState (Runtime class dictionary)
- LSLootVisualComponent.LSLootVisualComponent — INHERITS → LSBuffSequencesComponent.LSBuffSequencesComponent (Runtime class __bases__)
- LSLootVisualComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:18Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 20 relationships.
