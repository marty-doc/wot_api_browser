# SMSoundAbstractComponent runtime API

- Module: SMSoundAbstractComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:10Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### SMSoundAbstractComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "EnumParam", 
    "ListParam", 
    "ObjParam", 
    "SMSoundAbstractComponent", 
    "SMSoundComponentPlayMode", 
    "StrParam", 
    "absolute_import", 
    "enum", 
    "groupComponent", 
    "typing"
  ]
}

### SMSoundAbstractComponent.DynamicScriptComponent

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

### SMSoundAbstractComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.DynamicScriptComponent"
}

### SMSoundAbstractComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSoundAbstractComponent.DynamicScriptComponent"
}

### SMSoundAbstractComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSoundAbstractComponent.DynamicScriptComponent"
}

### SMSoundAbstractComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.DynamicScriptComponent"
}

### SMSoundAbstractComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSoundAbstractComponent.DynamicScriptComponent"
}

### SMSoundAbstractComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.DynamicScriptComponent"
}

### SMSoundAbstractComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.DynamicScriptComponent"
}

### SMSoundAbstractComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSoundAbstractComponent.DynamicScriptComponent"
}

### SMSoundAbstractComponent.EnumParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_read"
  ], 
  "bases": [
    "xml_config_specs.StrParam"
  ]
}

### SMSoundAbstractComponent.EnumParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.EnumParam"
}

### SMSoundAbstractComponent.ListParam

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

### SMSoundAbstractComponent.ListParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.ListParam"
}

### SMSoundAbstractComponent.ObjParam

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

### SMSoundAbstractComponent.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.ObjParam"
}

### SMSoundAbstractComponent.SMSoundAbstractComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_isPlayerVehicle", 
    "_needToPlay", 
    "_onAvatarReady", 
    "_play", 
    "_playSound", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SMSoundAbstractComponent.SMSoundAbstractComponent._isPlayerVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.SMSoundAbstractComponent"
}

### SMSoundAbstractComponent.SMSoundAbstractComponent._needToPlay

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.SMSoundAbstractComponent"
}

### SMSoundAbstractComponent.SMSoundAbstractComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.SMSoundAbstractComponent"
}

### SMSoundAbstractComponent.SMSoundAbstractComponent._play

- Kind: method
- Signature: (self, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.SMSoundAbstractComponent"
}

### SMSoundAbstractComponent.SMSoundAbstractComponent._playSound

- Kind: method
- Signature: (self, playTo, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.SMSoundAbstractComponent"
}

### SMSoundAbstractComponent.SMSoundAbstractComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMSoundAbstractComponent.SMSoundAbstractComponent"
}

### SMSoundAbstractComponent.SMSoundComponentPlayMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### SMSoundAbstractComponent.StrParam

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

### SMSoundAbstractComponent.groupComponent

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

- SMSoundAbstractComponent.DynamicScriptComponent — DECLARES_METHOD → SMSoundAbstractComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMSoundAbstractComponent.DynamicScriptComponent — DECLARES_METHOD → SMSoundAbstractComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMSoundAbstractComponent.DynamicScriptComponent — DECLARES_METHOD → SMSoundAbstractComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMSoundAbstractComponent.DynamicScriptComponent — DECLARES_METHOD → SMSoundAbstractComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMSoundAbstractComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSoundAbstractComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMSoundAbstractComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSoundAbstractComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMSoundAbstractComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSoundAbstractComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMSoundAbstractComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMSoundAbstractComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMSoundAbstractComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMSoundAbstractComponent.EnumParam — DECLARES_METHOD → SMSoundAbstractComponent.EnumParam._read (Runtime class dictionary)
- SMSoundAbstractComponent.EnumParam — INHERITS → xml_config_specs.StrParam (Runtime class __bases__)
- SMSoundAbstractComponent.ListParam — DECLARES_METHOD → SMSoundAbstractComponent.ListParam._read (Runtime class dictionary)
- SMSoundAbstractComponent.ListParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSoundAbstractComponent.ObjParam — DECLARES_METHOD → SMSoundAbstractComponent.ObjParam._read (Runtime class dictionary)
- SMSoundAbstractComponent.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSoundAbstractComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSoundAbstractComponent.SMSoundAbstractComponent._isPlayerVehicle (Runtime class dictionary)
- SMSoundAbstractComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSoundAbstractComponent.SMSoundAbstractComponent._needToPlay (Runtime class dictionary)
- SMSoundAbstractComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSoundAbstractComponent.SMSoundAbstractComponent._onAvatarReady (Runtime class dictionary)
- SMSoundAbstractComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSoundAbstractComponent.SMSoundAbstractComponent._play (Runtime class dictionary)
- SMSoundAbstractComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSoundAbstractComponent.SMSoundAbstractComponent._playSound (Runtime class dictionary)
- SMSoundAbstractComponent.SMSoundAbstractComponent — DECLARES_METHOD → SMSoundAbstractComponent.SMSoundAbstractComponent.onDestroy (Runtime class dictionary)
- SMSoundAbstractComponent.SMSoundAbstractComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMSoundAbstractComponent.SMSoundComponentPlayMode — INHERITS → __builtin__.str (Runtime class __bases__)
- SMSoundAbstractComponent.SMSoundComponentPlayMode — INHERITS → enum.Enum (Runtime class __bases__)
- SMSoundAbstractComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- SMSoundAbstractComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- SMSoundAbstractComponent — IMPORTS → enum (Runtime module namespace reference)
- SMSoundAbstractComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:10Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 28 relationships.
