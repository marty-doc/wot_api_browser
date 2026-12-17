# SMSequencesComponent runtime API

- Module: SMSequencesComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:38Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### SMSequencesComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "BoolParam", 
    "CGF", 
    "CTRL_MODE_NAME", 
    "DynamicScriptComponent", 
    "GenericComponents", 
    "IntParam", 
    "ListParam", 
    "ObjParam", 
    "SMEffectComponentCommon", 
    "SMSequencesComponent", 
    "SequenceVisibilityMode", 
    "StrParam", 
    "Vector3Param", 
    "absolute_import", 
    "enum", 
    "groupComponent", 
    "typing"
  ]
}

### SMSequencesComponent.BoolParam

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

### SMSequencesComponent.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SMSequencesComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### SMSequencesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.DynamicScriptComponent"
}

### SMSequencesComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.DynamicScriptComponent"
}

### SMSequencesComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.DynamicScriptComponent"
}

### SMSequencesComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.DynamicScriptComponent"
}

### SMSequencesComponent.IntParam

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

### SMSequencesComponent.ListParam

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

### SMSequencesComponent.ListParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.ListParam", 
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

### SMSequencesComponent.ObjParam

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

### SMSequencesComponent.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.ObjParam", 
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

### SMSequencesComponent.SMEffectComponentCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SMEffectComponentCommon__checkSniperModeAvailable", 
    "_SMEffectComponentCommon__onCameraChanged", 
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

### SMSequencesComponent.SMEffectComponentCommon._SMEffectComponentCommon__checkSniperModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._SMEffectComponentCommon__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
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
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon"
}

### SMSequencesComponent.SMEffectComponentCommon._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon"
}

### SMSequencesComponent.SMEffectComponentCommon._isInSniperMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon"
}

### SMSequencesComponent.SMEffectComponentCommon._isVehicleObservedByAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._isVisible

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "param"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._needsListenToSniperMode

- Kind: method
- Signature: (self, visibleTo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibleTo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._onAvatarVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon._updateEffectsStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMEffectComponentCommon.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMEffectComponentCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_SMSequencesComponent__destroyObject", 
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
    "SMSequencesComponent.SMEffectComponentCommon"
  ]
}

### SMSequencesComponent.SMSequencesComponent._SMSequencesComponent__destroyObject

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._animators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.SMSequencesComponent"
}

### SMSequencesComponent.SMSequencesComponent._checkNode

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.SMSequencesComponent"
}

### SMSequencesComponent.SMSequencesComponent._createGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cgfQueue", 
      "bindNode", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._hasAppearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSequencesComponent.SMSequencesComponent"
}

### SMSequencesComponent.SMSequencesComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._startEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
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
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._stopEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent._triggerEffects

- Kind: method
- Signature: (self, triggerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SMSequencesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSequencesComponent.SMSequencesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMSequencesComponent.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SMSequencesComponent.SequenceVisibilityMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "NONE", 
    "OTHERS", 
    "SELF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### SMSequencesComponent.StrParam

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

### SMSequencesComponent.Vector3Param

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

### SMSequencesComponent.groupComponent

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

- SMSequencesComponent.BoolParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSequencesComponent.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- SMSequencesComponent.DynamicScriptComponent — DECLARES_METHOD → SMSequencesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMSequencesComponent.DynamicScriptComponent — DECLARES_METHOD → SMSequencesComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMSequencesComponent.DynamicScriptComponent — DECLARES_METHOD → SMSequencesComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMSequencesComponent.DynamicScriptComponent — DECLARES_METHOD → SMSequencesComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMSequencesComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSequencesComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMSequencesComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSequencesComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMSequencesComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSequencesComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMSequencesComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSequencesComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMSequencesComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMSequencesComponent.IntParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSequencesComponent.ListParam — DECLARES_METHOD → SMSequencesComponent.ListParam._read (Runtime class dictionary)
- SMSequencesComponent.ListParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSequencesComponent.ObjParam — DECLARES_METHOD → SMSequencesComponent.ObjParam._read (Runtime class dictionary)
- SMSequencesComponent.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._SMEffectComponentCommon__checkSniperModeAvailable (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._SMEffectComponentCommon__onCameraChanged (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._activateEffects (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._deactivateEffects (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._isVehicleObservedByAvatar (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._isVisible (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._needsListenToSniperMode (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._onAvatarReady (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._onAvatarVehicleChanged (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._onSniperModeChanged (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon._updateEffectsStatus (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_METHOD → SMSequencesComponent.SMEffectComponentCommon.onDestroy (Runtime class dictionary)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_PROPERTY → SMSequencesComponent.SMEffectComponentCommon._componentConfigs (Runtime property descriptor)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_PROPERTY → SMSequencesComponent.SMEffectComponentCommon._isActive (Runtime property descriptor)
- SMSequencesComponent.SMEffectComponentCommon — DECLARES_PROPERTY → SMSequencesComponent.SMEffectComponentCommon._isInSniperMode (Runtime property descriptor)
- SMSequencesComponent.SMEffectComponentCommon — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._SMSequencesComponent__destroyObject (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._activateEffects (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._checkNode (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._createGameObject (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._deactivateEffects (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._onAppearanceReady (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._onAvatarReady (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._onSniperModeChanged (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._startEffects (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._stopEffects (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent._triggerEffects (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_METHOD → SMSequencesComponent.SMSequencesComponent.onDestroy (Runtime class dictionary)
- SMSequencesComponent.SMSequencesComponent — DECLARES_PROPERTY → SMSequencesComponent.SMSequencesComponent._animators (Runtime property descriptor)
- SMSequencesComponent.SMSequencesComponent — DECLARES_PROPERTY → SMSequencesComponent.SMSequencesComponent._componentConfigs (Runtime property descriptor)
- SMSequencesComponent.SMSequencesComponent — DECLARES_PROPERTY → SMSequencesComponent.SMSequencesComponent._hasAppearance (Runtime property descriptor)
- SMSequencesComponent.SMSequencesComponent — INHERITS → SMSequencesComponent.SMEffectComponentCommon (Runtime class __bases__)
- SMSequencesComponent.SequenceVisibilityMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- SMSequencesComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSequencesComponent.Vector3Param — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSequencesComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- SMSequencesComponent — IMPORTS → CGF (Runtime module namespace reference)
- SMSequencesComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- SMSequencesComponent — IMPORTS → enum (Runtime module namespace reference)
- SMSequencesComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:38Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 56 relationships.
