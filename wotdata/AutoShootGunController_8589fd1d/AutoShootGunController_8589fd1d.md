# AutoShootGunController runtime API

- Module: AutoShootGunController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:40Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### AutoShootGunController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AutoShootDispersionState", 
    "AutoShootGunComponentState", 
    "AutoShootGunController", 
    "AutoShootGunState", 
    "BigWorld", 
    "DEFAULT_GUN_AUTOSHOOT", 
    "IAutoShootDispersionState", 
    "IAutoShootGunComponent", 
    "IAutoShootGunComponentState", 
    "IMechanicComponentLogic", 
    "ReprInjector", 
    "UNKNOWN_GUN_INDEX", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createAutoShootingEvents", 
    "division", 
    "typing"
  ]
}

### AutoShootGunController.AutoShootDispersionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromDispersionStatus", 
    "getCurrentDispersionFactor"
  ], 
  "bases": [
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState"
  ]
}

### AutoShootGunController.AutoShootDispersionState.fromDispersionStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootDispersionState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootDispersionState.getCurrentDispersionFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootDispersionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunComponentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "getDefaultShotRatePerSecond", 
    "getGroupShotInterval", 
    "getShotRatePerSecond", 
    "isContinuousShooting", 
    "isShooting"
  ], 
  "bases": [
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState"
  ]
}

### AutoShootGunController.AutoShootGunComponentState.fromComponentStatus

- Kind: method
- Signature: (cls, status, defaultShotRate, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "status", 
      "defaultShotRate", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunComponentState.getDefaultShotRatePerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunComponentState.getGroupShotInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunComponentState.getShotRatePerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunComponentState.isContinuousShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunComponentState.isShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "DEFAULT_COMPONENT_STATE", 
    "DEFAULT_DISPERSION_STATE", 
    "_AutoShootGunController__updateComponentState", 
    "_AutoShootGunController__updateDispersionState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentState", 
    "getDispersionState", 
    "onDestroy", 
    "onDiscreteShot", 
    "set_defaultShotRate", 
    "set_dispersionStatus", 
    "set_stateStatus", 
    "shootingEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### AutoShootGunController.AutoShootGunController._AutoShootGunController__updateComponentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController._AutoShootGunController__updateDispersionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AutoShootGunController.AutoShootGunController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController.getComponentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController.getDispersionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController.onDiscreteShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController.set_defaultShotRate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController.set_dispersionStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController.set_stateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.AutoShootGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AutoShootGunController.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.AutoShootGunController.shootingEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

### AutoShootGunController.AutoShootGunController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

### AutoShootGunController.AutoShootGunState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONTINUOUS_SHOOTING", 
    "DELAY_SHOOT", 
    "DISCRETE_SHOOTING", 
    "NAMES", 
    "NONE", 
    "NOT_SHOOT", 
    "SHOOTING_STATES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AutoShootGunController.DEFAULT_GUN_AUTOSHOOT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "maxShotDispersion", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "groupSize", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "shotDispersionPerShot", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "aimingDelay", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.AutoShoot"
}

### AutoShootGunController.IAutoShootDispersionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getCurrentDispersionFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AutoShootGunController.IAutoShootDispersionState.getCurrentDispersionFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.IAutoShootDispersionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.IAutoShootGunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getComponentState", 
    "getDispersionState"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

### AutoShootGunController.IAutoShootGunComponent.getComponentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.IAutoShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.IAutoShootGunComponent.getDispersionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.IAutoShootGunComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.IAutoShootGunComponentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultShotRatePerSecond", 
    "getGroupShotInterval", 
    "getShotRatePerSecond", 
    "isContinuousShooting", 
    "isShooting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AutoShootGunController.IAutoShootGunComponentState.getDefaultShotRatePerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.IAutoShootGunComponentState.getGroupShotInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.IAutoShootGunComponentState.getShotRatePerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.IAutoShootGunComponentState.isContinuousShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.IAutoShootGunComponentState.isShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.IMechanicComponentLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isValid", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AutoShootGunController.IMechanicComponentLogic.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.IMechanicComponentLogic"
}

### AutoShootGunController.IMechanicComponentLogic.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.IMechanicComponentLogic"
}

### AutoShootGunController.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AutoShootGunController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AutoShootGunController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AutoShootGunController.UNKNOWN_GUN_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AutoShootGunController.VehicleDynamicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AutoShootGunController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AutoShootGunController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AutoShootGunController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

### AutoShootGunController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AutoShootGunController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AutoShootGunController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AutoShootGunController.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### AutoShootGunController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.VehicleMechanicKey"
}

### AutoShootGunController.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AutoShootGunController.createAutoShootingEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AutoShootGunController.AutoShootDispersionState — DECLARES_METHOD → AutoShootGunController.AutoShootDispersionState.fromDispersionStatus (Runtime class dictionary)
- AutoShootGunController.AutoShootDispersionState — DECLARES_METHOD → AutoShootGunController.AutoShootDispersionState.getCurrentDispersionFactor (Runtime class dictionary)
- AutoShootGunController.AutoShootDispersionState — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState (Runtime class __bases__)
- AutoShootGunController.AutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.AutoShootGunComponentState.fromComponentStatus (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.AutoShootGunComponentState.getDefaultShotRatePerSecond (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.AutoShootGunComponentState.getGroupShotInterval (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.AutoShootGunComponentState.getShotRatePerSecond (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.AutoShootGunComponentState.isContinuousShooting (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.AutoShootGunComponentState.isShooting (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState (Runtime class __bases__)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController._AutoShootGunController__updateComponentState (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController._AutoShootGunController__updateDispersionState (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController._collectComponentParams (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController._onAppearanceReady (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController._onAppearanceReset (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController._onAvatarReady (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController._onComponentAvatarUpdate (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController.getComponentState (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController.getDispersionState (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController.onDestroy (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController.onDiscreteShot (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController.set_defaultShotRate (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController.set_dispersionStatus (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_METHOD → AutoShootGunController.AutoShootGunController.set_stateStatus (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController — DECLARES_PROPERTY → AutoShootGunController.AutoShootGunController.shootingEvents (Runtime property descriptor)
- AutoShootGunController.AutoShootGunController — DECLARES_PROPERTY → AutoShootGunController.AutoShootGunController.vehicleMechanicKey (Runtime property descriptor)
- AutoShootGunController.AutoShootGunController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- AutoShootGunController.AutoShootGunController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- AutoShootGunController.AutoShootGunController — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent (Runtime class __bases__)
- AutoShootGunController.AutoShootGunState — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoShootGunController.IAutoShootDispersionState — DECLARES_METHOD → AutoShootGunController.IAutoShootDispersionState.getCurrentDispersionFactor (Runtime class dictionary)
- AutoShootGunController.IAutoShootDispersionState — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoShootGunController.IAutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.IAutoShootGunComponentState.getDefaultShotRatePerSecond (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.IAutoShootGunComponentState.getGroupShotInterval (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.IAutoShootGunComponentState.getShotRatePerSecond (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.IAutoShootGunComponentState.isContinuousShooting (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState — DECLARES_METHOD → AutoShootGunController.IAutoShootGunComponentState.isShooting (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoShootGunController.IAutoShootGunComponent — DECLARES_METHOD → AutoShootGunController.IAutoShootGunComponent.getComponentState (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponent — DECLARES_METHOD → AutoShootGunController.IAutoShootGunComponent.getDispersionState (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponent — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- AutoShootGunController.IMechanicComponentLogic — DECLARES_PROPERTY → AutoShootGunController.IMechanicComponentLogic.isValid (Runtime property descriptor)
- AutoShootGunController.IMechanicComponentLogic — DECLARES_PROPERTY → AutoShootGunController.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- AutoShootGunController.IMechanicComponentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoShootGunController.ReprInjector — DECLARES_METHOD → AutoShootGunController.ReprInjector.simple (Runtime class dictionary)
- AutoShootGunController.ReprInjector — DECLARES_METHOD → AutoShootGunController.ReprInjector.withParent (Runtime class dictionary)
- AutoShootGunController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_METHOD → AutoShootGunController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent — DECLARES_PROPERTY → AutoShootGunController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- AutoShootGunController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- AutoShootGunController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- AutoShootGunController.VehicleMechanicKey — DECLARES_PROPERTY → AutoShootGunController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- AutoShootGunController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- AutoShootGunController — EXPOSES_RUNTIME_INSTANCE → items.components.component_constants.AutoShoot (Instance found in module global namespace)
- AutoShootGunController — IMPORTS → BigWorld (Runtime module namespace reference)
- AutoShootGunController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:40Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 86 relationships.
