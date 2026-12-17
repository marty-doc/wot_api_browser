# visual_script.contexts.perks_context runtime API

- Module: visual_script.contexts.perks_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:01Z
- Symbols: 133
- Resources: 0

## Runtime symbols

### visual_script.contexts.perks_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CrewContext", 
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
    "PerkContext", 
    "PerkNotifyState", 
    "PerkState", 
    "SLOT_TYPE", 
    "VScriptContext", 
    "VScriptEnum", 
    "absolute_import", 
    "lzip", 
    "vse_context_effect_forward_event", 
    "vse_forward_event", 
    "vse_func_call", 
    "vse_get_property", 
    "weakref"
  ]
}

### visual_script.contexts.perks_context.CrewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getIsActive", 
    "needTankmanUpdate", 
    "setAmmoChangeFactorForVehicle", 
    "tankmanStatusChangedEffect"
  ], 
  "bases": [
    "visual_script.contexts.perks_context.PerkContext"
  ]
}

### visual_script.contexts.perks_context.CrewContext.getIsActive

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.CrewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.CrewContext.needTankmanUpdate

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.CrewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.CrewContext.setAmmoChangeFactorForVehicle

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.CrewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.CrewContext.tankmanStatusChangedEffect

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

tankmanStatusChangedEffect

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.CrewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit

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

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnInnerDeviceWasCrit", 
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

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnInnerDeviceWasCrit object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnInnerDeviceWasCrit", 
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

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnInnerDeviceWasCrit object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnInnerDeviceWasCrit", 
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

### visual_script.contexts.perks_context.OnInnerDeviceWasCrit.modulesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnInnerDeviceWasCrit"
}

### visual_script.contexts.perks_context.OnTankmanStatusChanged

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

### visual_script.contexts.perks_context.OnTankmanStatusChanged._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnTankmanStatusChanged", 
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

### visual_script.contexts.perks_context.OnTankmanStatusChanged._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new tankmanStatusChangedEffect object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnTankmanStatusChanged", 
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

### visual_script.contexts.perks_context.OnTankmanStatusChanged._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new tankmanStatusChangedEffect object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnTankmanStatusChanged", 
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

### visual_script.contexts.perks_context.OnTankmanStatusChanged.tmanIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnTankmanStatusChanged"
}

### visual_script.contexts.perks_context.OnVehicleAssistIncrease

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

### visual_script.contexts.perks_context.OnVehicleAssistIncrease._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleAssistIncrease", 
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

### visual_script.contexts.perks_context.OnVehicleAssistIncrease._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleAssistIncrease object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleAssistIncrease", 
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

### visual_script.contexts.perks_context.OnVehicleAssistIncrease._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleAssistIncrease object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleAssistIncrease", 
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

### visual_script.contexts.perks_context.OnVehicleAssistIncrease.assistPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleAssistIncrease"
}

### visual_script.contexts.perks_context.OnVehicleBlockDamage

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

### visual_script.contexts.perks_context.OnVehicleBlockDamage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleBlockDamage", 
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

### visual_script.contexts.perks_context.OnVehicleBlockDamage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleBlockDamage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleBlockDamage", 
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

### visual_script.contexts.perks_context.OnVehicleBlockDamage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleBlockDamage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleBlockDamage", 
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

### visual_script.contexts.perks_context.OnVehicleBlockDamage.blockedDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleBlockDamage"
}

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated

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

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated", 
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

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleEquipmentActivated object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated", 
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

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleEquipmentActivated object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated", 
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

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated.cooldownEquipmentIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated"
}

### visual_script.contexts.perks_context.OnVehicleEquipmentActivated.cooldownEquipmentName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleEquipmentActivated"
}

### visual_script.contexts.perks_context.OnVehicleInRange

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

### visual_script.contexts.perks_context.OnVehicleInRange._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange", 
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

### visual_script.contexts.perks_context.OnVehicleInRange._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleInRange object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange", 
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

### visual_script.contexts.perks_context.OnVehicleInRange._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleInRange object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange", 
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

### visual_script.contexts.perks_context.OnVehicleInRange.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

### visual_script.contexts.perks_context.OnVehicleInRange.targetClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

### visual_script.contexts.perks_context.OnVehicleInRange.targetTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleInRange"
}

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange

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

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleRadioDistanceChange", 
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

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleRadioDistanceChange object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleRadioDistanceChange", 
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

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleRadioDistanceChange object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleRadioDistanceChange", 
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

### visual_script.contexts.perks_context.OnVehicleRadioDistanceChange.radioDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleRadioDistanceChange"
}

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle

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

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle", 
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

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleShotDamagedEnemyVehicle object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle", 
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

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleShotDamagedEnemyVehicle object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle", 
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

### visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle.targetId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle"
}

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease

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

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease", 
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

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnVehicleTotalDamageDealtIncrease object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease", 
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

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnVehicleTotalDamageDealtIncrease object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease", 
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

### visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease.totalDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease"
}

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged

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

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnWitnessEnemyDamaged", 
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

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OnWitnessEnemyDamaged object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnWitnessEnemyDamaged", 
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

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OnWitnessEnemyDamaged object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.OnWitnessEnemyDamaged", 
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

### visual_script.contexts.perks_context.OnWitnessEnemyDamaged.targetID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.OnWitnessEnemyDamaged"
}

### visual_script.contexts.perks_context.PerkContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "OnArenaOnBattleStart", 
    "OnEnemyDetected", 
    "OnInnerDeviceWasCrit", 
    "OnNoDamageShot", 
    "OnPerkRestarted", 
    "OnVehicleAssistIncrease", 
    "OnVehicleBlockDamage", 
    "OnVehicleChangeHealth", 
    "OnVehicleChangeShellsByClient", 
    "OnVehicleClipReload", 
    "OnVehicleDamageByEnemy", 
    "OnVehicleDeviceHealed", 
    "OnVehicleDeviceWasCrit", 
    "OnVehicleEquipmentActivated", 
    "OnVehicleEquipmentSwap", 
    "OnVehicleFireStarted", 
    "OnVehicleFireStopped", 
    "OnVehicleGunReloadFinished", 
    "OnVehicleInRange", 
    "OnVehicleOnTargetCrit", 
    "OnVehicleOnTargetKilled", 
    "OnVehicleRadioDistanceChange", 
    "OnVehicleShoot", 
    "OnVehicleShotDamagedEnemyVehicle", 
    "OnVehicleSixthSenseActivate", 
    "OnVehicleStartFwdMoving", 
    "OnVehicleStartMoving", 
    "OnVehicleStopFwdMoving", 
    "OnVehicleStopMoving", 
    "OnVehicleStun", 
    "OnVehicleStunOff", 
    "OnVehicleTankmanHealed", 
    "OnVehicleTankmanWasCrit", 
    "OnVehicleTotalDamageDealtIncrease", 
    "OnWitnessEnemyDamaged", 
    "addFactorModifier", 
    "dropAllPerkModifiers", 
    "getArena", 
    "getLevel", 
    "getPerkID", 
    "getSelf", 
    "getVehicle", 
    "getVehicleID", 
    "notifyOnClient", 
    "notifyOnClientRibbon", 
    "onVehicleDamageReceived", 
    "perkID", 
    "perkLevel", 
    "removeFactorModifiers", 
    "scopeID", 
    "setPerkLevel", 
    "vehicleID"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### visual_script.contexts.perks_context.PerkContext.OnArenaOnBattleStart

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnArenaOnBattleStart

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnEnemyDetected

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnEnemyDetected

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnInnerDeviceWasCrit

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnInnerDeviceWasCrit

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnNoDamageShot

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnNoDamageShot

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnPerkRestarted

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnPerkRestarted

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleAssistIncrease

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleAssistIncrease

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleBlockDamage

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleBlockDamage

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleChangeHealth

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleChangeHealth

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleChangeShellsByClient

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleChangeShellsByClient

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleClipReload

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleClipReload

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleDamageByEnemy

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleDamageByEnemy

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleDeviceHealed

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleDeviceHealed

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleDeviceWasCrit

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleDeviceWasCrit

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleEquipmentActivated

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleEquipmentActivated

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleEquipmentSwap

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleEquipmentSwap

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleFireStarted

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleFireStarted

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleFireStopped

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleFireStopped

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleGunReloadFinished

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleGunReloadFinished

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleInRange

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleInRange

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleOnTargetCrit

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleOnTargetCrit

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleOnTargetKilled

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleOnTargetKilled

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleRadioDistanceChange

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleRadioDistanceChange

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleShoot

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleShoot

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleShotDamagedEnemyVehicle

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleShotDamagedEnemyVehicle

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleSixthSenseActivate

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleSixthSenseActivate

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleStartFwdMoving

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStartFwdMoving

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleStartMoving

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStartMoving

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleStopFwdMoving

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStopFwdMoving

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleStopMoving

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStopMoving

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleStun

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStun

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleStunOff

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleStunOff

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleTankmanHealed

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleTankmanHealed

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleTankmanWasCrit

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleTankmanWasCrit

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnVehicleTotalDamageDealtIncrease

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnVehicleTotalDamageDealtIncrease

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.OnWitnessEnemyDamaged

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

OnWitnessEnemyDamaged

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.addFactorModifier

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.dropAllPerkModifiers

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.getArena

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.getLevel

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.getPerkID

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.getVehicle

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.getVehicleID

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.notifyOnClient

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.notifyOnClientRibbon

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.onVehicleDamageReceived

- Kind: method
- Signature: (self, *args_)
- Evidence: RUNTIME_INTROSPECTION

onVehicleDamageReceived

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.perkID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

### visual_script.contexts.perks_context.PerkContext.perkLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

### visual_script.contexts.perks_context.PerkContext.removeFactorModifiers

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.PerkContext.scopeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

### visual_script.contexts.perks_context.PerkContext.setPerkLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/perks_context.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkContext.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.PerkContext"
}

### visual_script.contexts.perks_context.PerkNotifyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.contexts.perks_context.PerkNotifyState.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkNotifyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/perks_context.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkNotifyState.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.PerkNotifyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/contexts/perks_context.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.PerkState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.contexts.perks_context.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.contexts.perks_context.VScriptContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.contexts.perks_context.VScriptContext._is_sub_class_of

- Kind: method
- Signature: (cls, cls_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.VScriptContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cls_name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.VScriptContext._vse_aspect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.perks_context.VScriptContext"
}

### visual_script.contexts.perks_context.VScriptContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.VScriptContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.VScriptContext.triggerEvent

- Kind: method
- Signature: (self, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.VScriptContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.contexts.perks_context.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.contexts.perks_context.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.contexts.perks_context.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

### visual_script.contexts.perks_context.vse_context_effect_forward_event

- Kind: function
- Signature: (name, argsSpecs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "argsSpecs"
    ], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.vse_forward_event

- Kind: function
- Signature: (name, argsSpecs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "argsSpecs"
    ], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.vse_func_call

- Kind: function
- Signature: (res, args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "res", 
      "args"
    ], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### visual_script.contexts.perks_context.vse_get_property

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 63, 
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

- visual_script.contexts.perks_context.CrewContext — DECLARES_METHOD → visual_script.contexts.perks_context.CrewContext.getIsActive (Runtime class dictionary)
- visual_script.contexts.perks_context.CrewContext — DECLARES_METHOD → visual_script.contexts.perks_context.CrewContext.needTankmanUpdate (Runtime class dictionary)
- visual_script.contexts.perks_context.CrewContext — DECLARES_METHOD → visual_script.contexts.perks_context.CrewContext.setAmmoChangeFactorForVehicle (Runtime class dictionary)
- visual_script.contexts.perks_context.CrewContext — DECLARES_METHOD → visual_script.contexts.perks_context.CrewContext.tankmanStatusChangedEffect (Runtime class dictionary)
- visual_script.contexts.perks_context.CrewContext — INHERITS → visual_script.contexts.perks_context.PerkContext (Runtime class __bases__)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit — DECLARES_METHOD → visual_script.contexts.perks_context.OnInnerDeviceWasCrit._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit — DECLARES_METHOD → visual_script.contexts.perks_context.OnInnerDeviceWasCrit._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit — DECLARES_METHOD → visual_script.contexts.perks_context.OnInnerDeviceWasCrit._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnInnerDeviceWasCrit.modulesCount (Runtime property descriptor)
- visual_script.contexts.perks_context.OnInnerDeviceWasCrit — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnTankmanStatusChanged — DECLARES_METHOD → visual_script.contexts.perks_context.OnTankmanStatusChanged._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnTankmanStatusChanged — DECLARES_METHOD → visual_script.contexts.perks_context.OnTankmanStatusChanged._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnTankmanStatusChanged — DECLARES_METHOD → visual_script.contexts.perks_context.OnTankmanStatusChanged._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnTankmanStatusChanged — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnTankmanStatusChanged.tmanIdx (Runtime property descriptor)
- visual_script.contexts.perks_context.OnTankmanStatusChanged — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleAssistIncrease._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleAssistIncrease._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleAssistIncrease._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleAssistIncrease.assistPoints (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleAssistIncrease — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleBlockDamage — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleBlockDamage._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleBlockDamage — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleBlockDamage._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleBlockDamage — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleBlockDamage._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleBlockDamage — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleBlockDamage.blockedDamage (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleBlockDamage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleEquipmentActivated._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleEquipmentActivated._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleEquipmentActivated._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleEquipmentActivated.cooldownEquipmentIndex (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleEquipmentActivated.cooldownEquipmentName (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleEquipmentActivated — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleInRange — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleInRange._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleInRange — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleInRange._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleInRange — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleInRange._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleInRange — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleInRange.enabled (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleInRange — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleInRange.targetClass (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleInRange — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleInRange.targetTeam (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleInRange — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleRadioDistanceChange._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleRadioDistanceChange.radioDistance (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleRadioDistanceChange — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle.targetId (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleShotDamagedEnemyVehicle — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease — DECLARES_METHOD → visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease.totalDamageDealt (Runtime property descriptor)
- visual_script.contexts.perks_context.OnVehicleTotalDamageDealtIncrease — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged — DECLARES_METHOD → visual_script.contexts.perks_context.OnWitnessEnemyDamaged._asdict (Runtime class dictionary)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged — DECLARES_METHOD → visual_script.contexts.perks_context.OnWitnessEnemyDamaged._make (Runtime class dictionary)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged — DECLARES_METHOD → visual_script.contexts.perks_context.OnWitnessEnemyDamaged._replace (Runtime class dictionary)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged — DECLARES_PROPERTY → visual_script.contexts.perks_context.OnWitnessEnemyDamaged.targetID (Runtime property descriptor)
- visual_script.contexts.perks_context.OnWitnessEnemyDamaged — INHERITS → __builtin__.tuple (Runtime class __bases__)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnArenaOnBattleStart (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnEnemyDetected (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnInnerDeviceWasCrit (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnNoDamageShot (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnPerkRestarted (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleAssistIncrease (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleBlockDamage (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleChangeHealth (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleChangeShellsByClient (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleClipReload (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleDamageByEnemy (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleDeviceHealed (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleDeviceWasCrit (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleEquipmentActivated (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleEquipmentSwap (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleFireStarted (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleFireStopped (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleGunReloadFinished (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleInRange (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleOnTargetCrit (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleOnTargetKilled (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleRadioDistanceChange (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleShoot (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleShotDamagedEnemyVehicle (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleSixthSenseActivate (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleStartFwdMoving (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleStartMoving (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleStopFwdMoving (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleStopMoving (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleStun (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleStunOff (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleTankmanHealed (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleTankmanWasCrit (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnVehicleTotalDamageDealtIncrease (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.OnWitnessEnemyDamaged (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.addFactorModifier (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.dropAllPerkModifiers (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.getArena (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.getLevel (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.getPerkID (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.getSelf (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.getVehicle (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.getVehicleID (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.notifyOnClient (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.notifyOnClientRibbon (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.onVehicleDamageReceived (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.removeFactorModifiers (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_METHOD → visual_script.contexts.perks_context.PerkContext.setPerkLevel (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkContext — DECLARES_PROPERTY → visual_script.contexts.perks_context.PerkContext.perkID (Runtime property descriptor)
- visual_script.contexts.perks_context.PerkContext — DECLARES_PROPERTY → visual_script.contexts.perks_context.PerkContext.perkLevel (Runtime property descriptor)
- visual_script.contexts.perks_context.PerkContext — DECLARES_PROPERTY → visual_script.contexts.perks_context.PerkContext.scopeID (Runtime property descriptor)
- visual_script.contexts.perks_context.PerkContext — DECLARES_PROPERTY → visual_script.contexts.perks_context.PerkContext.vehicleID (Runtime property descriptor)
- visual_script.contexts.perks_context.PerkContext — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script.contexts.perks_context.PerkNotifyState — DECLARES_METHOD → visual_script.contexts.perks_context.PerkNotifyState.vs_enum (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkNotifyState — DECLARES_METHOD → visual_script.contexts.perks_context.PerkNotifyState.vs_name (Runtime class dictionary)
- visual_script.contexts.perks_context.PerkNotifyState — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.contexts.perks_context.PerkState — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.contexts.perks_context.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.contexts.perks_context.VScriptContext — DECLARES_METHOD → visual_script.contexts.perks_context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptContext — DECLARES_METHOD → visual_script.contexts.perks_context.VScriptContext.destroy (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptContext — DECLARES_METHOD → visual_script.contexts.perks_context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptContext — DECLARES_PROPERTY → visual_script.contexts.perks_context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.contexts.perks_context.VScriptContext — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.contexts.perks_context.VScriptEnum — DECLARES_METHOD → visual_script.contexts.perks_context.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum — DECLARES_METHOD → visual_script.contexts.perks_context.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum — DECLARES_METHOD → visual_script.contexts.perks_context.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum — DECLARES_METHOD → visual_script.contexts.perks_context.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum — DECLARES_METHOD → visual_script.contexts.perks_context.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.contexts.perks_context.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.contexts.perks_context — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:01Z | runtime_introspection | Read-only REPL inventory: 133 symbols and 128 relationships.
