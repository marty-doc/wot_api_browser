# vehicles.mechanics.mechanic_helpers runtime API

- Module: vehicles.mechanics.mechanic_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:46Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "Any", 
    "BigWorld", 
    "Callable", 
    "Dict", 
    "IMechanicComponentLogic", 
    "Optional", 
    "TRACKABLE_VEHICLE_MECHANICS", 
    "TYPE_CHECKING", 
    "Tuple", 
    "VEHICLE_MECHANIC_TAGS", 
    "VehicleMechanicKey", 
    "_DYN_COMPONENTS_NAMES", 
    "absolute_import", 
    "findVehicleMechanicDynamicComponent", 
    "getMechanicFromMechanicsParams", 
    "getPlayerVehicleMechanicComponent", 
    "getVehicleDescrMechanicParams", 
    "getVehicleDescrMechanics", 
    "getVehicleMechanicComponent", 
    "getVehicleMechanicsComponents", 
    "hasVehicleDescrMechanic", 
    "hasVehicleMechanicComponent", 
    "isMechanicInMechanicsParams", 
    "isValidMechanicComponent", 
    "isVehicleMechanicComponent", 
    "viewvalues"
  ]
}

### vehicles.mechanics.mechanic_helpers.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_helpers.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isValid", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic"
}

### vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic"
}

### vehicles.mechanics.mechanic_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicles.mechanics.mechanic_helpers.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicles.mechanics.mechanic_helpers.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### vehicles.mechanics.mechanic_helpers.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_helpers.VehicleMechanicKey"
}

### vehicles.mechanics.mechanic_helpers.findVehicleMechanicDynamicComponent

- Kind: function
- Signature: (dynamicComponents, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.getMechanicFromMechanicsParams

- Kind: function
- Signature: (mechanicParams, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.getPlayerVehicleMechanicComponent

- Kind: function
- Signature: (mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.getVehicleDescrMechanics

- Kind: function
- Signature: (vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.getVehicleMechanicComponent

- Kind: function
- Signature: (vehicle, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.getVehicleMechanicsComponents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.hasVehicleMechanicComponent

- Kind: function
- Signature: (vehicle, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.isMechanicInMechanicsParams

- Kind: function
- Signature: (mechanicParams, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.isValidMechanicComponent

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.isVehicleMechanicComponent

- Kind: function
- Signature: (component, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_helpers.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- vehicles.mechanics.mechanic_helpers.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic — DECLARES_PROPERTY → vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic.isValid (Runtime property descriptor)
- vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic — DECLARES_PROPERTY → vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.VehicleMechanicKey — DECLARES_PROPERTY → vehicles.mechanics.mechanic_helpers.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- vehicles.mechanics.mechanic_helpers.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:46Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 11 relationships.
