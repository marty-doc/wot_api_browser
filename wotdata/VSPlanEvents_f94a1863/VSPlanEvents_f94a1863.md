# VSPlanEvents runtime API

- Module: VSPlanEvents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:21Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### VSPlanEvents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "OnInnerDeviceWasCrit", 
    "OnTankmanStatusChanged", 
    "OnVehicleAssistIncrease", 
    "OnVehicleBlockDamage", 
    "OnVehicleEquipmentActivated", 
    "OnVehicleInRange", 
    "OnVehicleRadioDistanceChange", 
    "OnVehicleShotDamagedEnemyVehicle", 
    "OnVehicleTotalDamageDealtIncrease", 
    "OnWitnessEnemyDamaged", 
    "Optional", 
    "PcVSPlanSimpleEvent", 
    "VSPlanEventPerkData", 
    "absolute_import", 
    "namedtuple"
  ]
}

### VSPlanEvents.OnInnerDeviceWasCrit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnInnerDeviceWasCrit(modulesCount,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modulesCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnInnerDeviceWasCrit._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnInnerDeviceWasCrit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnInnerDeviceWasCrit._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnInnerDeviceWasCrit object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnInnerDeviceWasCrit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnInnerDeviceWasCrit._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnInnerDeviceWasCrit object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnInnerDeviceWasCrit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnInnerDeviceWasCrit.modulesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnInnerDeviceWasCrit"
}

### VSPlanEvents.OnTankmanStatusChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

tankmanStatusChangedEffect(tmanIdx,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "tmanIdx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnTankmanStatusChanged._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnTankmanStatusChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnTankmanStatusChanged._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new tankmanStatusChangedEffect object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnTankmanStatusChanged", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnTankmanStatusChanged._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new tankmanStatusChangedEffect object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnTankmanStatusChanged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnTankmanStatusChanged.tmanIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnTankmanStatusChanged"
}

### VSPlanEvents.OnVehicleAssistIncrease

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnVehicleAssistIncrease(assistPoints,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "assistPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnVehicleAssistIncrease._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleAssistIncrease", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleAssistIncrease._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleAssistIncrease object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleAssistIncrease", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleAssistIncrease._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleAssistIncrease object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleAssistIncrease", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnVehicleAssistIncrease.assistPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleAssistIncrease"
}

### VSPlanEvents.OnVehicleBlockDamage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnVehicleBlockDamage(blockedDamage,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "blockedDamage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnVehicleBlockDamage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleBlockDamage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleBlockDamage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleBlockDamage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleBlockDamage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleBlockDamage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleBlockDamage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleBlockDamage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnVehicleBlockDamage.blockedDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleBlockDamage"
}

### VSPlanEvents.OnVehicleEquipmentActivated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnVehicleEquipmentActivated(cooldownEquipmentIndex, cooldownEquipmentName)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownEquipmentIndex", 
    "cooldownEquipmentName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnVehicleEquipmentActivated._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleEquipmentActivated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleEquipmentActivated._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleEquipmentActivated object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleEquipmentActivated", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleEquipmentActivated._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleEquipmentActivated object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleEquipmentActivated", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnVehicleEquipmentActivated.cooldownEquipmentIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleEquipmentActivated"
}

### VSPlanEvents.OnVehicleEquipmentActivated.cooldownEquipmentName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleEquipmentActivated"
}

### VSPlanEvents.OnVehicleInRange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnVehicleInRange(targetTeam, targetClass, enabled)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "targetClass", 
    "targetTeam"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnVehicleInRange._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleInRange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleInRange._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleInRange object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleInRange", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleInRange._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleInRange object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleInRange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnVehicleInRange.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleInRange"
}

### VSPlanEvents.OnVehicleInRange.targetClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleInRange"
}

### VSPlanEvents.OnVehicleInRange.targetTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleInRange"
}

### VSPlanEvents.OnVehicleRadioDistanceChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnVehicleRadioDistanceChange(radioDistance,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "radioDistance"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnVehicleRadioDistanceChange._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleRadioDistanceChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleRadioDistanceChange._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleRadioDistanceChange object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleRadioDistanceChange", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleRadioDistanceChange._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleRadioDistanceChange object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleRadioDistanceChange", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnVehicleRadioDistanceChange.radioDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleRadioDistanceChange"
}

### VSPlanEvents.OnVehicleShotDamagedEnemyVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnVehicleShotDamagedEnemyVehicle(targetId,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "targetId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnVehicleShotDamagedEnemyVehicle._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleShotDamagedEnemyVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleShotDamagedEnemyVehicle._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleShotDamagedEnemyVehicle object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleShotDamagedEnemyVehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleShotDamagedEnemyVehicle._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleShotDamagedEnemyVehicle object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleShotDamagedEnemyVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnVehicleShotDamagedEnemyVehicle.targetId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleShotDamagedEnemyVehicle"
}

### VSPlanEvents.OnVehicleTotalDamageDealtIncrease

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnVehicleTotalDamageDealtIncrease(totalDamageDealt,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "totalDamageDealt"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnVehicleTotalDamageDealtIncrease._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleTotalDamageDealtIncrease", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleTotalDamageDealtIncrease._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleTotalDamageDealtIncrease object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleTotalDamageDealtIncrease", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnVehicleTotalDamageDealtIncrease._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleTotalDamageDealtIncrease object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnVehicleTotalDamageDealtIncrease", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnVehicleTotalDamageDealtIncrease.totalDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnVehicleTotalDamageDealtIncrease"
}

### VSPlanEvents.OnWitnessEnemyDamaged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OnWitnessEnemyDamaged(targetID,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VSPlanEvents.OnWitnessEnemyDamaged._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnWitnessEnemyDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnWitnessEnemyDamaged._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnWitnessEnemyDamaged object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnWitnessEnemyDamaged", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VSPlanEvents.OnWitnessEnemyDamaged._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnWitnessEnemyDamaged object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VSPlanEvents.OnWitnessEnemyDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### VSPlanEvents.OnWitnessEnemyDamaged.targetID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VSPlanEvents.OnWitnessEnemyDamaged"
}

### VSPlanEvents.PcVSPlanSimpleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ARENA_ON_BATTLE_START", 
    "CLIENT_ACTIVATION_EVENT", 
    "ENEMY_DETECTED", 
    "ON_NO_DAMAGE_SHOT", 
    "VEHICLE_CHANGE_HEALTH", 
    "VEHICLE_CHANGE_SHELLS_BY_CLIENT", 
    "VEHICLE_CLIP_REALOAD_FINISH", 
    "VEHICLE_DAMAGE_BY_ENEMY", 
    "VEHICLE_DAMAGE_RECEIVED", 
    "VEHICLE_DEVICE_HEALED", 
    "VEHICLE_DEVICE_WAS_CRIT", 
    "VEHICLE_EQUIPMENT_SWAP", 
    "VEHICLE_FIRE_STARTED", 
    "VEHICLE_FIRE_STOPPED", 
    "VEHICLE_GUN_REALOAD_FINISHED", 
    "VEHICLE_ON_TARGET_CRIT", 
    "VEHICLE_ON_TARGET_KILLED", 
    "VEHICLE_SHOOT", 
    "VEHICLE_SIXTH_SENSE_ACTIVATE", 
    "VEHICLE_START_FWD_MOVING", 
    "VEHICLE_START_MOVING", 
    "VEHICLE_STOP_FWD_MOVING", 
    "VEHICLE_STOP_MOVING", 
    "VEHICLE_STUN", 
    "VEHICLE_STUN_OFF", 
    "VEHICLE_TANKMAN_HEALED", 
    "VEHICLE_TANKMAN_WAS_CRIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VSPlanEvents.VSPlanEventPerkData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "perkID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VSPlanEvents.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- VSPlanEvents.OnInnerDeviceWasCrit — DECLARES_METHOD → VSPlanEvents.OnInnerDeviceWasCrit._asdict (Runtime class dictionary)
- VSPlanEvents.OnInnerDeviceWasCrit — DECLARES_METHOD → VSPlanEvents.OnInnerDeviceWasCrit._make (Runtime class dictionary)
- VSPlanEvents.OnInnerDeviceWasCrit — DECLARES_METHOD → VSPlanEvents.OnInnerDeviceWasCrit._replace (Runtime class dictionary)
- VSPlanEvents.OnInnerDeviceWasCrit — DECLARES_PROPERTY → VSPlanEvents.OnInnerDeviceWasCrit.modulesCount (Runtime property descriptor)
- VSPlanEvents.OnInnerDeviceWasCrit — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnTankmanStatusChanged — DECLARES_METHOD → VSPlanEvents.OnTankmanStatusChanged._asdict (Runtime class dictionary)
- VSPlanEvents.OnTankmanStatusChanged — DECLARES_METHOD → VSPlanEvents.OnTankmanStatusChanged._make (Runtime class dictionary)
- VSPlanEvents.OnTankmanStatusChanged — DECLARES_METHOD → VSPlanEvents.OnTankmanStatusChanged._replace (Runtime class dictionary)
- VSPlanEvents.OnTankmanStatusChanged — DECLARES_PROPERTY → VSPlanEvents.OnTankmanStatusChanged.tmanIdx (Runtime property descriptor)
- VSPlanEvents.OnTankmanStatusChanged — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnVehicleAssistIncrease — DECLARES_METHOD → VSPlanEvents.OnVehicleAssistIncrease._asdict (Runtime class dictionary)
- VSPlanEvents.OnVehicleAssistIncrease — DECLARES_METHOD → VSPlanEvents.OnVehicleAssistIncrease._make (Runtime class dictionary)
- VSPlanEvents.OnVehicleAssistIncrease — DECLARES_METHOD → VSPlanEvents.OnVehicleAssistIncrease._replace (Runtime class dictionary)
- VSPlanEvents.OnVehicleAssistIncrease — DECLARES_PROPERTY → VSPlanEvents.OnVehicleAssistIncrease.assistPoints (Runtime property descriptor)
- VSPlanEvents.OnVehicleAssistIncrease — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnVehicleBlockDamage — DECLARES_METHOD → VSPlanEvents.OnVehicleBlockDamage._asdict (Runtime class dictionary)
- VSPlanEvents.OnVehicleBlockDamage — DECLARES_METHOD → VSPlanEvents.OnVehicleBlockDamage._make (Runtime class dictionary)
- VSPlanEvents.OnVehicleBlockDamage — DECLARES_METHOD → VSPlanEvents.OnVehicleBlockDamage._replace (Runtime class dictionary)
- VSPlanEvents.OnVehicleBlockDamage — DECLARES_PROPERTY → VSPlanEvents.OnVehicleBlockDamage.blockedDamage (Runtime property descriptor)
- VSPlanEvents.OnVehicleBlockDamage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnVehicleEquipmentActivated — DECLARES_METHOD → VSPlanEvents.OnVehicleEquipmentActivated._asdict (Runtime class dictionary)
- VSPlanEvents.OnVehicleEquipmentActivated — DECLARES_METHOD → VSPlanEvents.OnVehicleEquipmentActivated._make (Runtime class dictionary)
- VSPlanEvents.OnVehicleEquipmentActivated — DECLARES_METHOD → VSPlanEvents.OnVehicleEquipmentActivated._replace (Runtime class dictionary)
- VSPlanEvents.OnVehicleEquipmentActivated — DECLARES_PROPERTY → VSPlanEvents.OnVehicleEquipmentActivated.cooldownEquipmentIndex (Runtime property descriptor)
- VSPlanEvents.OnVehicleEquipmentActivated — DECLARES_PROPERTY → VSPlanEvents.OnVehicleEquipmentActivated.cooldownEquipmentName (Runtime property descriptor)
- VSPlanEvents.OnVehicleEquipmentActivated — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnVehicleInRange — DECLARES_METHOD → VSPlanEvents.OnVehicleInRange._asdict (Runtime class dictionary)
- VSPlanEvents.OnVehicleInRange — DECLARES_METHOD → VSPlanEvents.OnVehicleInRange._make (Runtime class dictionary)
- VSPlanEvents.OnVehicleInRange — DECLARES_METHOD → VSPlanEvents.OnVehicleInRange._replace (Runtime class dictionary)
- VSPlanEvents.OnVehicleInRange — DECLARES_PROPERTY → VSPlanEvents.OnVehicleInRange.enabled (Runtime property descriptor)
- VSPlanEvents.OnVehicleInRange — DECLARES_PROPERTY → VSPlanEvents.OnVehicleInRange.targetClass (Runtime property descriptor)
- VSPlanEvents.OnVehicleInRange — DECLARES_PROPERTY → VSPlanEvents.OnVehicleInRange.targetTeam (Runtime property descriptor)
- VSPlanEvents.OnVehicleInRange — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnVehicleRadioDistanceChange — DECLARES_METHOD → VSPlanEvents.OnVehicleRadioDistanceChange._asdict (Runtime class dictionary)
- VSPlanEvents.OnVehicleRadioDistanceChange — DECLARES_METHOD → VSPlanEvents.OnVehicleRadioDistanceChange._make (Runtime class dictionary)
- VSPlanEvents.OnVehicleRadioDistanceChange — DECLARES_METHOD → VSPlanEvents.OnVehicleRadioDistanceChange._replace (Runtime class dictionary)
- VSPlanEvents.OnVehicleRadioDistanceChange — DECLARES_PROPERTY → VSPlanEvents.OnVehicleRadioDistanceChange.radioDistance (Runtime property descriptor)
- VSPlanEvents.OnVehicleRadioDistanceChange — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnVehicleShotDamagedEnemyVehicle — DECLARES_METHOD → VSPlanEvents.OnVehicleShotDamagedEnemyVehicle._asdict (Runtime class dictionary)
- VSPlanEvents.OnVehicleShotDamagedEnemyVehicle — DECLARES_METHOD → VSPlanEvents.OnVehicleShotDamagedEnemyVehicle._make (Runtime class dictionary)
- VSPlanEvents.OnVehicleShotDamagedEnemyVehicle — DECLARES_METHOD → VSPlanEvents.OnVehicleShotDamagedEnemyVehicle._replace (Runtime class dictionary)
- VSPlanEvents.OnVehicleShotDamagedEnemyVehicle — DECLARES_PROPERTY → VSPlanEvents.OnVehicleShotDamagedEnemyVehicle.targetId (Runtime property descriptor)
- VSPlanEvents.OnVehicleShotDamagedEnemyVehicle — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnVehicleTotalDamageDealtIncrease — DECLARES_METHOD → VSPlanEvents.OnVehicleTotalDamageDealtIncrease._asdict (Runtime class dictionary)
- VSPlanEvents.OnVehicleTotalDamageDealtIncrease — DECLARES_METHOD → VSPlanEvents.OnVehicleTotalDamageDealtIncrease._make (Runtime class dictionary)
- VSPlanEvents.OnVehicleTotalDamageDealtIncrease — DECLARES_METHOD → VSPlanEvents.OnVehicleTotalDamageDealtIncrease._replace (Runtime class dictionary)
- VSPlanEvents.OnVehicleTotalDamageDealtIncrease — DECLARES_PROPERTY → VSPlanEvents.OnVehicleTotalDamageDealtIncrease.totalDamageDealt (Runtime property descriptor)
- VSPlanEvents.OnVehicleTotalDamageDealtIncrease — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.OnWitnessEnemyDamaged — DECLARES_METHOD → VSPlanEvents.OnWitnessEnemyDamaged._asdict (Runtime class dictionary)
- VSPlanEvents.OnWitnessEnemyDamaged — DECLARES_METHOD → VSPlanEvents.OnWitnessEnemyDamaged._make (Runtime class dictionary)
- VSPlanEvents.OnWitnessEnemyDamaged — DECLARES_METHOD → VSPlanEvents.OnWitnessEnemyDamaged._replace (Runtime class dictionary)
- VSPlanEvents.OnWitnessEnemyDamaged — DECLARES_PROPERTY → VSPlanEvents.OnWitnessEnemyDamaged.targetID (Runtime property descriptor)
- VSPlanEvents.OnWitnessEnemyDamaged — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VSPlanEvents.PcVSPlanSimpleEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- VSPlanEvents.VSPlanEventPerkData — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:21Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 55 relationships.
