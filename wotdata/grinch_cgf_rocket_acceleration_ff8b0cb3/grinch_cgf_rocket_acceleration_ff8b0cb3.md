# grinch.cgf.rocket_acceleration runtime API

- Module: grinch.cgf.rocket_acceleration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:59Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### grinch.cgf.rocket_acceleration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "RocketAccelerationAbilityStateListener", 
    "SoundEvents", 
    "VSEComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch.cgf.rocket_acceleration.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.rocket_acceleration.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.rocket_acceleration.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

### grinch.cgf.rocket_acceleration.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

### grinch.cgf.rocket_acceleration.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

### grinch.cgf.rocket_acceleration.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

### grinch.cgf.rocket_acceleration.RocketAccelerationAbilityStateListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "end", 
    "endDuration", 
    "idle", 
    "soundActiveNPC", 
    "soundActivePC", 
    "soundDisable", 
    "soundEmpty", 
    "soundReady", 
    "soundStopNPC", 
    "soundStopPC", 
    "sound_l", 
    "sound_r", 
    "start", 
    "startDuration", 
    "vseComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.rocket_acceleration.SoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ROCKET_ACCELERATION_ACTIVE_NPC", 
    "ROCKET_ACCELERATION_ACTIVE_PC", 
    "ROCKET_ACCELERATION_DISABLE", 
    "ROCKET_ACCELERATION_EMPTY", 
    "ROCKET_ACCELERATION_READY", 
    "ROCKET_ACCELERATION_STOP_NPC", 
    "ROCKET_ACCELERATION_STOP_PC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.rocket_acceleration.VSEComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "context", 
    "setInputParameter", 
    "setOptionalInputParam", 
    "setVariables", 
    "start", 
    "stop", 
    "triggerEvent"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### grinch.cgf.rocket_acceleration.VSEComponent.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent"
}

### grinch.cgf.rocket_acceleration.VSEComponent.setInputParameter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.rocket_acceleration.VSEComponent.setOptionalInputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.rocket_acceleration.VSEComponent.setVariables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool


Attributes JSON:
{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.rocket_acceleration.VSEComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.VSEComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.rocket_acceleration.VSEComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.VSEComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.rocket_acceleration.VSEComponent.triggerEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.rocket_acceleration.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- grinch.cgf.rocket_acceleration.ComponentProperty — DECLARES_METHOD → grinch.cgf.rocket_acceleration.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.rocket_acceleration.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.rocket_acceleration.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.rocket_acceleration.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.rocket_acceleration.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.rocket_acceleration.RocketAccelerationAbilityStateListener — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.rocket_acceleration.SoundEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.rocket_acceleration.VSEComponent — DECLARES_METHOD → grinch.cgf.rocket_acceleration.VSEComponent.setInputParameter (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent — DECLARES_METHOD → grinch.cgf.rocket_acceleration.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent — DECLARES_METHOD → grinch.cgf.rocket_acceleration.VSEComponent.setVariables (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent — DECLARES_METHOD → grinch.cgf.rocket_acceleration.VSEComponent.start (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent — DECLARES_METHOD → grinch.cgf.rocket_acceleration.VSEComponent.stop (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent — DECLARES_METHOD → grinch.cgf.rocket_acceleration.VSEComponent.triggerEvent (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent — DECLARES_PROPERTY → grinch.cgf.rocket_acceleration.VSEComponent.context (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.VSEComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- grinch.cgf.rocket_acceleration — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:59Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
