# visual_script_client.bitmask_blocks runtime API

- Module: visual_script_client.bitmask_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:08Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### visual_script_client.bitmask_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ASPECT", 
    "BitMask", 
    "BitMaskBase", 
    "CollisionFlags", 
    "EQUIPMENT_ERROR_STATES", 
    "VEHICLE_HIT_FLAGS", 
    "absolute_import"
  ]
}

### visual_script_client.bitmask_blocks.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.bitmask_blocks.BitMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_MASK_TYPES", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.bitmask_blocks_common.BitMaskBase"
  ]
}

### visual_script_client.bitmask_blocks.BitMask.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.bitmask_blocks.BitMask", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/bitmask_blocks.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.bitmask_blocks.BitMaskBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MASK_TYPES", 
    "_addInputNode", 
    "_getValue", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.bitmask_blocks_common.BitMaskMeta"
  ]
}

### visual_script_client.bitmask_blocks.BitMaskBase._addInputNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.bitmask_blocks.BitMaskBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/bitmask_blocks_common.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.bitmask_blocks.BitMaskBase._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.bitmask_blocks.BitMaskBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/bitmask_blocks_common.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.bitmask_blocks.BitMaskBase.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.bitmask_blocks.BitMaskBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/bitmask_blocks_common.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.bitmask_blocks.CollisionFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.bitmask_blocks.EQUIPMENT_ERROR_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ALREADY_ACTIVATED", 
    "CANNOT_BE_ACTIVATED", 
    "CAN_BE_ACTIVATED", 
    "GUN_TEMPERATURE_LOW", 
    "NOT_SUITABLE_LOADING_STATE", 
    "NO_DAMAGED_ENEMY_VEHICLES", 
    "VEHICLE_IS_NOT_DAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.bitmask_blocks.VEHICLE_HIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ARMOR_WITH_ZERO_DF_NOT_PIERCED_BY_PROJECTILE", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_EXPLOSION", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_PROJECTILE", 
    "ATTACK_IS_COMPRESSION", 
    "ATTACK_IS_DIRECT_PROJECTILE", 
    "ATTACK_IS_EXTERNAL_EXPLOSION", 
    "ATTACK_IS_RICOCHET_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_EXPLOSION", 
    "CHASSIS_DAMAGED_BY_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_RAMMING", 
    "DEVICE_DAMAGED_BY_EXPLOSION", 
    "DEVICE_DAMAGED_BY_PROJECTILE", 
    "DEVICE_NOT_PIERCED_BY_PROJECTILE", 
    "DEVICE_PIERCED_BY_EXPLOSION", 
    "DEVICE_PIERCED_BY_PROJECTILE", 
    "FIRE_STARTED", 
    "GUN_DAMAGED_BY_EXPLOSION", 
    "GUN_DAMAGED_BY_PROJECTILE", 
    "HAS_DESTRUCTIBLE_TARGET", 
    "IS_ANY_DAMAGE_MASK", 
    "IS_ANY_IMPACT_MASK", 
    "IS_ANY_PIERCING_BY_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_DAMAGE_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_MASK", 
    "IS_SHELL_HIT_TO_VEHICLE_MASK", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_WITH_DAMAGE_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_EXPLOSION", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_PROJECTILE", 
    "RICOCHET", 
    "STUN_STARTED", 
    "VEHICLE_KILLED", 
    "VEHICLE_WAS_DEAD_BEFORE_ATTACK", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script_client.bitmask_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.bitmask_blocks.BitMaskBase — DECLARES_METHOD → visual_script_client.bitmask_blocks.BitMaskBase._addInputNode (Runtime class dictionary)
- visual_script_client.bitmask_blocks.BitMaskBase — DECLARES_METHOD → visual_script_client.bitmask_blocks.BitMaskBase._getValue (Runtime class dictionary)
- visual_script_client.bitmask_blocks.BitMaskBase — DECLARES_METHOD → visual_script_client.bitmask_blocks.BitMaskBase.initParams (Runtime class dictionary)
- visual_script_client.bitmask_blocks.BitMaskBase — INHERITS → visual_script.bitmask_blocks_common.BitMaskMeta (Runtime class __bases__)
- visual_script_client.bitmask_blocks.BitMaskBase — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.bitmask_blocks.BitMask — DECLARES_METHOD → visual_script_client.bitmask_blocks.BitMask.blockAspects (Runtime class dictionary)
- visual_script_client.bitmask_blocks.BitMask — INHERITS → visual_script.bitmask_blocks_common.BitMaskBase (Runtime class __bases__)
- visual_script_client.bitmask_blocks.CollisionFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.bitmask_blocks.EQUIPMENT_ERROR_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.bitmask_blocks.VEHICLE_HIT_FLAGS — INHERITS → constants.BIN_FLAGS (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:08Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
