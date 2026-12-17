# vehicle_systems.components.decal_manager runtime API

- Module: vehicle_systems.components.decal_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:18Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### vehicle_systems.components.decal_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "DecalComponent", 
    "DecalComponentSystem", 
    "GenericComponents", 
    "GpuDecals", 
    "SlotMarkerComponent", 
    "TankPartIndexes", 
    "TankPartNames", 
    "absolute_import", 
    "findParentVehicleAppearance"
  ]
}

### vehicle_systems.components.decal_manager.DecalComponent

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

### vehicle_systems.components.decal_manager.DecalComponent.getStickerCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStickerCount(self: GenericComponents.DecalComponent) -> int


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getStickerCount(self: GenericComponents.DecalComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.decal_manager.DecalComponent.partHandle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent"
}

### vehicle_systems.components.decal_manager.DecalComponent.receiver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent"
}

### vehicle_systems.components.decal_manager.DecalComponent.receiverId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent"
}

### vehicle_systems.components.decal_manager.DecalComponent.setCounterStickerValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.decal_manager.DecalComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DecalActivated", 
    "DecalComponentAccess", 
    "DecalReceiverActivated", 
    "DecalReceiverDeactivated", 
    "DecalReceiverWithSlotActivated", 
    "Reactions", 
    "ReceiverAccess", 
    "_DecalComponentSystem__bindReceiver", 
    "_DecalComponentSystem__isReceiverBinded", 
    "_DecalComponentSystem__unbindReceiver", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__bindReceiver

- Kind: method
- Signature: (decal, receiver, receiverAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "decal", 
      "receiver", 
      "receiverAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/decal_manager.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__isReceiverBinded

- Kind: method
- Signature: (decal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "decal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/decal_manager.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__unbindReceiver

- Kind: method
- Signature: (decal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "decal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/decal_manager.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.decal_manager.DecalComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.DecalComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/decal_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.decal_manager.SlotMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "slotName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_systems.components.decal_manager.SlotMarkerComponent.slotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.decal_manager.SlotMarkerComponent"
}

### vehicle_systems.components.decal_manager.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.decal_manager.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.decal_manager.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.decal_manager.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.decal_manager.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.decal_manager.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.decal_manager.findParentVehicleAppearance

- Kind: function
- Signature: (gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 243, 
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

- vehicle_systems.components.decal_manager.DecalComponentSystem — DECLARES_METHOD → vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__bindReceiver (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponentSystem — DECLARES_METHOD → vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__isReceiverBinded (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponentSystem — DECLARES_METHOD → vehicle_systems.components.decal_manager.DecalComponentSystem._DecalComponentSystem__unbindReceiver (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponentSystem — DECLARES_METHOD → vehicle_systems.components.decal_manager.DecalComponentSystem.update (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.decal_manager.DecalComponent — DECLARES_METHOD → vehicle_systems.components.decal_manager.DecalComponent.getStickerCount (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponent — DECLARES_METHOD → vehicle_systems.components.decal_manager.DecalComponent.setCounterStickerValue (Runtime class dictionary)
- vehicle_systems.components.decal_manager.DecalComponent — DECLARES_PROPERTY → vehicle_systems.components.decal_manager.DecalComponent.partHandle (Runtime property descriptor)
- vehicle_systems.components.decal_manager.DecalComponent — DECLARES_PROPERTY → vehicle_systems.components.decal_manager.DecalComponent.receiver (Runtime property descriptor)
- vehicle_systems.components.decal_manager.DecalComponent — DECLARES_PROPERTY → vehicle_systems.components.decal_manager.DecalComponent.receiverId (Runtime property descriptor)
- vehicle_systems.components.decal_manager.DecalComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.decal_manager.SlotMarkerComponent — DECLARES_PROPERTY → vehicle_systems.components.decal_manager.SlotMarkerComponent.slotName (Runtime property descriptor)
- vehicle_systems.components.decal_manager.SlotMarkerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.decal_manager.TankPartIndexes — DECLARES_METHOD → vehicle_systems.components.decal_manager.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.components.decal_manager.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.decal_manager.TankPartNames — DECLARES_METHOD → vehicle_systems.components.decal_manager.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.decal_manager.TankPartNames — DECLARES_METHOD → vehicle_systems.components.decal_manager.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.decal_manager.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.decal_manager — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.decal_manager — IMPORTS → GenericComponents (Runtime module namespace reference)
- vehicle_systems.components.decal_manager — IMPORTS → GpuDecals (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:18Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 21 relationships.
