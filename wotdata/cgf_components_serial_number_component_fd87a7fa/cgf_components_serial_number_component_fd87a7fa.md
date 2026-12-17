# cgf_components.serial_number_component runtime API

- Module: cgf_components.serial_number_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:49Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### cgf_components.serial_number_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "DecalComponent", 
    "EntityGOSync", 
    "SerialNumberComponent", 
    "SerialNumberComponentSystem", 
    "SerialNumberSwitcher", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "loadAppearancePrefab", 
    "partial", 
    "registerComponent"
  ]
}

### cgf_components.serial_number_component.ComponentProperty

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

### cgf_components.serial_number_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.serial_number_component.ComponentProperty", 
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

### cgf_components.serial_number_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

### cgf_components.serial_number_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

### cgf_components.serial_number_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

### cgf_components.serial_number_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.serial_number_component.ComponentProperty"
}

### cgf_components.serial_number_component.DecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getStickerCount", 
    "partHandle", 
    "receiver", 
    "receiverId", 
    "setCounterStickerValue"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.serial_number_component.DecalComponent.getStickerCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStickerCount(self: GenericComponents.DecalComponent) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.serial_number_component.DecalComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getStickerCount(self: GenericComponents.DecalComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_components.serial_number_component.DecalComponent.partHandle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.DecalComponent"
}

### cgf_components.serial_number_component.DecalComponent.receiver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.DecalComponent"
}

### cgf_components.serial_number_component.DecalComponent.receiverId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.serial_number_component.DecalComponent"
}

### cgf_components.serial_number_component.DecalComponent.setCounterStickerValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.serial_number_component.DecalComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.serial_number_component.EntityGOSync

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.serial_number_component.EntityGOSync.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.serial_number_component.EntityGOSync"
}

### cgf_components.serial_number_component.SerialNumberComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "counterValue", 
    "decalComponent", 
    "decalCount", 
    "domain", 
    "editorTitle", 
    "splitNumber"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.serial_number_component.SerialNumberComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_NUMBER", 
    "DecalAccess", 
    "EntityGOSyncAccess", 
    "NumberActivated", 
    "Reactions", 
    "SwitcherActivated", 
    "_SerialNumberComponentSystem__getSerialNumberValue", 
    "_SerialNumberComponentSystem__getVehicle", 
    "_SerialNumberComponentSystem__onLoaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__getSerialNumberValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.serial_number_component.SerialNumberComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__getVehicle

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.serial_number_component.SerialNumberComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__onLoaded

- Kind: method
- Signature: (self, counterValue, root, _, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.serial_number_component.SerialNumberComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "counterValue", 
      "root", 
      "_", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.serial_number_component.SerialNumberComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.serial_number_component.SerialNumberComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.serial_number_component.SerialNumberSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "getPrefabPath", 
    "lamp3digits", 
    "lamp4digits", 
    "lamp5digits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.serial_number_component.SerialNumberSwitcher.getPrefabPath

- Kind: method
- Signature: (self, counterValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.serial_number_component.SerialNumberSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counterValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/serial_number_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.serial_number_component.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.serial_number_component.loadAppearancePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "prefab", 
      "appearance", 
      "postLoadCallback", 
      "removeOnDeath"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.serial_number_component.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.serial_number_component.registerComponent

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

- cgf_components.serial_number_component.ComponentProperty — DECLARES_METHOD → cgf_components.serial_number_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.serial_number_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.serial_number_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.serial_number_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.serial_number_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.serial_number_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.serial_number_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.serial_number_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.serial_number_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.serial_number_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.serial_number_component.DecalComponent — DECLARES_METHOD → cgf_components.serial_number_component.DecalComponent.getStickerCount (Runtime class dictionary)
- cgf_components.serial_number_component.DecalComponent — DECLARES_METHOD → cgf_components.serial_number_component.DecalComponent.setCounterStickerValue (Runtime class dictionary)
- cgf_components.serial_number_component.DecalComponent — DECLARES_PROPERTY → cgf_components.serial_number_component.DecalComponent.partHandle (Runtime property descriptor)
- cgf_components.serial_number_component.DecalComponent — DECLARES_PROPERTY → cgf_components.serial_number_component.DecalComponent.receiver (Runtime property descriptor)
- cgf_components.serial_number_component.DecalComponent — DECLARES_PROPERTY → cgf_components.serial_number_component.DecalComponent.receiverId (Runtime property descriptor)
- cgf_components.serial_number_component.DecalComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.serial_number_component.EntityGOSync — DECLARES_PROPERTY → cgf_components.serial_number_component.EntityGOSync.entity (Runtime property descriptor)
- cgf_components.serial_number_component.EntityGOSync — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.serial_number_component.SerialNumberComponentSystem — DECLARES_METHOD → cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__getSerialNumberValue (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberComponentSystem — DECLARES_METHOD → cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__getVehicle (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberComponentSystem — DECLARES_METHOD → cgf_components.serial_number_component.SerialNumberComponentSystem._SerialNumberComponentSystem__onLoaded (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberComponentSystem — DECLARES_METHOD → cgf_components.serial_number_component.SerialNumberComponentSystem.update (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.serial_number_component.SerialNumberComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.serial_number_component.SerialNumberSwitcher — DECLARES_METHOD → cgf_components.serial_number_component.SerialNumberSwitcher.getPrefabPath (Runtime class dictionary)
- cgf_components.serial_number_component.SerialNumberSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.serial_number_component.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.serial_number_component — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:49Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 24 relationships.
