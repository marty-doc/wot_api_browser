# LSBuffSoundComponent runtime API

- Module: LSBuffSoundComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:11Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### LSBuffSoundComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "LSBuffSoundComponent", 
    "LSBuffSoundComponentPlayMode", 
    "ListParam", 
    "ObjParam", 
    "SoundGroups", 
    "StrParam", 
    "absolute_import", 
    "enum", 
    "groupComponent"
  ]
}

### LSBuffSoundComponent.DynamicScriptComponent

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

### LSBuffSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent", 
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

### LSBuffSoundComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent"
}

### LSBuffSoundComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent"
}

### LSBuffSoundComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent", 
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

### LSBuffSoundComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent"
}

### LSBuffSoundComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent", 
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

### LSBuffSoundComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent", 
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

### LSBuffSoundComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent"
}

### LSBuffSoundComponent.LSBuffSoundComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_isVehicleObservedByAvatar", 
    "_needToPlay", 
    "_onAvatarReady", 
    "_playActivation", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy", 
    "soundObject"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBuffSoundComponent.LSBuffSoundComponent._isVehicleObservedByAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSoundComponent.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSoundComponent.LSBuffSoundComponent._needToPlay

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "param"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSoundComponent.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSoundComponent.LSBuffSoundComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSoundComponent.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSoundComponent.LSBuffSoundComponent._playActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSoundComponent.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSoundComponent.LSBuffSoundComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSBuffSoundComponent.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSBuffSoundComponent.LSBuffSoundComponent.soundObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent"
}

### LSBuffSoundComponent.LSBuffSoundComponentPlayMode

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

### LSBuffSoundComponent.ListParam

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

### LSBuffSoundComponent.ListParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.ListParam", 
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

### LSBuffSoundComponent.ObjParam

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

### LSBuffSoundComponent.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.ObjParam", 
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

### LSBuffSoundComponent.StrParam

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

### LSBuffSoundComponent.groupComponent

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

- LSBuffSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffSoundComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffSoundComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffSoundComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffSoundComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffSoundComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffSoundComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffSoundComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffSoundComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffSoundComponent.LSBuffSoundComponentPlayMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- LSBuffSoundComponent.LSBuffSoundComponent — DECLARES_METHOD → LSBuffSoundComponent.LSBuffSoundComponent._isVehicleObservedByAvatar (Runtime class dictionary)
- LSBuffSoundComponent.LSBuffSoundComponent — DECLARES_METHOD → LSBuffSoundComponent.LSBuffSoundComponent._needToPlay (Runtime class dictionary)
- LSBuffSoundComponent.LSBuffSoundComponent — DECLARES_METHOD → LSBuffSoundComponent.LSBuffSoundComponent._onAvatarReady (Runtime class dictionary)
- LSBuffSoundComponent.LSBuffSoundComponent — DECLARES_METHOD → LSBuffSoundComponent.LSBuffSoundComponent._playActivation (Runtime class dictionary)
- LSBuffSoundComponent.LSBuffSoundComponent — DECLARES_METHOD → LSBuffSoundComponent.LSBuffSoundComponent.onDestroy (Runtime class dictionary)
- LSBuffSoundComponent.LSBuffSoundComponent — DECLARES_PROPERTY → LSBuffSoundComponent.LSBuffSoundComponent.soundObject (Runtime property descriptor)
- LSBuffSoundComponent.LSBuffSoundComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffSoundComponent.ListParam — DECLARES_METHOD → LSBuffSoundComponent.ListParam._read (Runtime class dictionary)
- LSBuffSoundComponent.ListParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSoundComponent.ObjParam — DECLARES_METHOD → LSBuffSoundComponent.ObjParam._read (Runtime class dictionary)
- LSBuffSoundComponent.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSoundComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffSoundComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSBuffSoundComponent — IMPORTS → SoundGroups (Runtime module namespace reference)
- LSBuffSoundComponent — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:11Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 25 relationships.
