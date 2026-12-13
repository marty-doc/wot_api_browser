# LSBuffSoundComponent runtime API

- Module: LSBuffSoundComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:54Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### LSBuffSoundComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "attribute_count": 13, 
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
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent"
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
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent"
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
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent"
}

### LSBuffSoundComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.DynamicScriptComponent"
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
  "attribute_count": 11, 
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
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent"
}

### LSBuffSoundComponent.LSBuffSoundComponent._needToPlay

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent"
}

### LSBuffSoundComponent.LSBuffSoundComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent"
}

### LSBuffSoundComponent.LSBuffSoundComponent._playActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent"
}

### LSBuffSoundComponent.LSBuffSoundComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoundComponent.LSBuffSoundComponent"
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
  "attribute_count": 22, 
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
  "attribute_count": 5, 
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
  "owner_class": "LSBuffSoundComponent.ListParam"
}

### LSBuffSoundComponent.ObjParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "LSBuffSoundComponent.ObjParam"
}

### LSBuffSoundComponent.StrParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "callable": true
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

- 2026-12-13T12:33:54Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 25 relationships.
