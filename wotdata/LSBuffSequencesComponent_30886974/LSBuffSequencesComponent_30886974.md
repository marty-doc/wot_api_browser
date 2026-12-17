# LSBuffSequencesComponent runtime API

- Module: LSBuffSequencesComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:09Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### LSBuffSequencesComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BoolParam", 
    "CGF", 
    "GenericComponents", 
    "IntParam", 
    "LSBuffEffectComponentCommon", 
    "LSBuffSequencesComponent", 
    "ListParam", 
    "ObjParam", 
    "StrParam", 
    "Vector3Param", 
    "absolute_import", 
    "groupComponent", 
    "typing"
  ]
}

### LSBuffSequencesComponent.BoolParam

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

### LSBuffSequencesComponent.IntParam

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

### LSBuffSequencesComponent.LSBuffEffectComponentCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_LSBuffEffectComponentCommon__checkSniperModeAvailable", 
    "_LSBuffEffectComponentCommon__onCameraChanged", 
    "_SNIPER_MODES", 
    "_activateEffects", 
    "_componentConfigs", 
    "_deactivateEffects", 
    "_isActive", 
    "_isInSniperMode", 
    "_isVehicleObservedByAvatar", 
    "_isVisible", 
    "_needsListenToSniperMode", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onSniperModeChanged", 
    "_updateEffectsStatus", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon"
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon"
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._isInSniperMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon"
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._isVehicleObservedByAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._isVisible

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "param"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._needsListenToSniperMode

- Kind: method
- Signature: (self, visibleTo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibleTo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._onAvatarVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon._updateEffectsStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffEffectComponentCommon.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/ls_buff_effect_component_common.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSequencesComponent.LSBuffSequencesComponent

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

### LSBuffSequencesComponent.LSBuffSequencesComponent._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._animators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent"
}

### LSBuffSequencesComponent.LSBuffSequencesComponent._checkNode

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent"
}

### LSBuffSequencesComponent.LSBuffSequencesComponent._createGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._hasAppearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent"
}

### LSBuffSequencesComponent.LSBuffSequencesComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._startEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._stopEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent._triggerEffects

- Kind: method
- Signature: (self, triggerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.LSBuffSequencesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.LSBuffSequencesComponent", 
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

### LSBuffSequencesComponent.ListParam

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

### LSBuffSequencesComponent.ListParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.ListParam", 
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

### LSBuffSequencesComponent.ObjParam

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

### LSBuffSequencesComponent.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSequencesComponent.ObjParam", 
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

### LSBuffSequencesComponent.StrParam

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

### LSBuffSequencesComponent.Vector3Param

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

### LSBuffSequencesComponent.groupComponent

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

- LSBuffSequencesComponent.BoolParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSequencesComponent.IntParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._activateEffects (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._deactivateEffects (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._isVehicleObservedByAvatar (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._isVisible (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._needsListenToSniperMode (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._onAvatarReady (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._onAvatarVehicleChanged (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._onSniperModeChanged (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon._updateEffectsStatus (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffEffectComponentCommon.onDestroy (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_PROPERTY → LSBuffSequencesComponent.LSBuffEffectComponentCommon._componentConfigs (Runtime property descriptor)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_PROPERTY → LSBuffSequencesComponent.LSBuffEffectComponentCommon._isActive (Runtime property descriptor)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — DECLARES_PROPERTY → LSBuffSequencesComponent.LSBuffEffectComponentCommon._isInSniperMode (Runtime property descriptor)
- LSBuffSequencesComponent.LSBuffEffectComponentCommon — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._activateEffects (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._checkNode (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._createGameObject (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._deactivateEffects (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._onAppearanceReady (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._onAvatarReady (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._onSniperModeChanged (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._startEffects (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._stopEffects (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent._triggerEffects (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffSequencesComponent.LSBuffSequencesComponent.onDestroy (Runtime class dictionary)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffSequencesComponent.LSBuffSequencesComponent._animators (Runtime property descriptor)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffSequencesComponent.LSBuffSequencesComponent._componentConfigs (Runtime property descriptor)
- LSBuffSequencesComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffSequencesComponent.LSBuffSequencesComponent._hasAppearance (Runtime property descriptor)
- LSBuffSequencesComponent.LSBuffSequencesComponent — INHERITS → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon (Runtime class __bases__)
- LSBuffSequencesComponent.ListParam — DECLARES_METHOD → LSBuffSequencesComponent.ListParam._read (Runtime class dictionary)
- LSBuffSequencesComponent.ListParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSequencesComponent.ObjParam — DECLARES_METHOD → LSBuffSequencesComponent.ObjParam._read (Runtime class dictionary)
- LSBuffSequencesComponent.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSequencesComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSequencesComponent.Vector3Param — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSequencesComponent — IMPORTS → CGF (Runtime module namespace reference)
- LSBuffSequencesComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- LSBuffSequencesComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:09Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 42 relationships.
