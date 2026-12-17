# LSBuffWithBoosterSequencesComponent runtime API

- Module: LSBuffWithBoosterSequencesComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:14Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### LSBuffWithBoosterSequencesComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BoolParam", 
    "IntParam", 
    "LSBuffSequencesComponent", 
    "LSBuffWithBoosterSequencesComponent", 
    "ListParam", 
    "ObjParam", 
    "StrParam", 
    "Vector3Param", 
    "_DEFAULTS", 
    "absolute_import", 
    "groupComponent"
  ]
}

### LSBuffWithBoosterSequencesComponent.BoolParam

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

### LSBuffWithBoosterSequencesComponent.IntParam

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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent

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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._animators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent"
}

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._checkNode

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent"
}

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._createGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._hasAppearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent"
}

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._startEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._stopEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._triggerEffects

- Kind: method
- Signature: (self, triggerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffWithBoosterSequencesComponent.LSBuffWithBoosterSequencesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_componentConfigs", 
    "groupComponentConfig", 
    "groupComponentReader"
  ], 
  "bases": [
    "LSBuffSequencesComponent.LSBuffSequencesComponent"
  ]
}

### LSBuffWithBoosterSequencesComponent.LSBuffWithBoosterSequencesComponent._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffWithBoosterSequencesComponent.LSBuffWithBoosterSequencesComponent"
}

### LSBuffWithBoosterSequencesComponent.ListParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffWithBoosterSequencesComponent.ListParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.ListParam", 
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
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffWithBoosterSequencesComponent.ObjParam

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

### LSBuffWithBoosterSequencesComponent.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffWithBoosterSequencesComponent.ObjParam", 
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

### LSBuffWithBoosterSequencesComponent.StrParam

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

### LSBuffWithBoosterSequencesComponent.Vector3Param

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

### LSBuffWithBoosterSequencesComponent._DEFAULTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### LSBuffWithBoosterSequencesComponent.groupComponent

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

- LSBuffWithBoosterSequencesComponent.BoolParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffWithBoosterSequencesComponent.IntParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._activateEffects (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._checkNode (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._createGameObject (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._deactivateEffects (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._onAppearanceReady (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._onAvatarReady (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._onSniperModeChanged (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._startEffects (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._stopEffects (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._triggerEffects (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent.onDestroy (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._animators (Runtime property descriptor)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._componentConfigs (Runtime property descriptor)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent._hasAppearance (Runtime property descriptor)
- LSBuffWithBoosterSequencesComponent.LSBuffSequencesComponent — INHERITS → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon (Runtime class __bases__)
- LSBuffWithBoosterSequencesComponent.LSBuffWithBoosterSequencesComponent — DECLARES_PROPERTY → LSBuffWithBoosterSequencesComponent.LSBuffWithBoosterSequencesComponent._componentConfigs (Runtime property descriptor)
- LSBuffWithBoosterSequencesComponent.LSBuffWithBoosterSequencesComponent — INHERITS → LSBuffSequencesComponent.LSBuffSequencesComponent (Runtime class __bases__)
- LSBuffWithBoosterSequencesComponent.ListParam — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.ListParam._read (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.ListParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffWithBoosterSequencesComponent.ObjParam — DECLARES_METHOD → LSBuffWithBoosterSequencesComponent.ObjParam._read (Runtime class dictionary)
- LSBuffWithBoosterSequencesComponent.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffWithBoosterSequencesComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffWithBoosterSequencesComponent.Vector3Param — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:14Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 25 relationships.
