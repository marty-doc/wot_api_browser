# DestructibleStickers runtime API

- Module: DestructibleStickers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:10Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### DestructibleStickers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "DamageFromShotDecoder", 
    "DestructibleStickers", 
    "GpuDecals", 
    "INVALID_EFFECT_INDEX", 
    "VEHICLE_HIT_EFFECT", 
    "VehicleStickers", 
    "_logger", 
    "absolute_import", 
    "game_events", 
    "logging", 
    "math_utils", 
    "resolveDamageStickerPrefab", 
    "resolvePrefabStickerID", 
    "typing"
  ]
}

### DestructibleStickers.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DestructibleStickers.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

### DestructibleStickers.DestructibleStickers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DestructibleStickers__LOD_DISTANCE", 
    "_DestructibleStickers__addLegacyDamageSticker", 
    "_DestructibleStickers__addParametrizedDamageSticker", 
    "_DestructibleStickers__delLegacyDamageSticker", 
    "addDamageSticker", 
    "delDamageSticker", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DestructibleStickers.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker

- Kind: method
- Signature: (self, code, stickerID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

### DestructibleStickers.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker

- Kind: method
- Signature: (self, code, prefabEffIndex, hitType, data, collisionComponent, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

### DestructibleStickers.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker

- Kind: method
- Signature: (self, damageSticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

### DestructibleStickers.DestructibleStickers.addDamageSticker

- Kind: method
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

### DestructibleStickers.DestructibleStickers.delDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

### DestructibleStickers.DestructibleStickers.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

### DestructibleStickers.INVALID_EFFECT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructibleStickers.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### DestructibleStickers.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructibleStickers.VEHICLE_HIT_EFFECT"
}

### DestructibleStickers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### DestructibleStickers.resolveDamageStickerPrefab

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructibleStickers.resolvePrefabStickerID

- Kind: function
- Signature: (prefabEffIndex, hitType)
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

- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — DECLARES_METHOD → DestructibleStickers.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleStickers.DestructibleStickers — DECLARES_METHOD → DestructibleStickers.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers — DECLARES_METHOD → DestructibleStickers.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers — DECLARES_METHOD → DestructibleStickers.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers — DECLARES_METHOD → DestructibleStickers.DestructibleStickers.addDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers — DECLARES_METHOD → DestructibleStickers.DestructibleStickers.delDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers — DECLARES_METHOD → DestructibleStickers.DestructibleStickers.destroy (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers — INHERITS → __builtin__.object (Runtime class __bases__)
- DestructibleStickers.VEHICLE_HIT_EFFECT — DECLARES_METHOD → DestructibleStickers.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- DestructibleStickers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- DestructibleStickers — IMPORTS → BigWorld (Runtime module namespace reference)
- DestructibleStickers — IMPORTS → CGF (Runtime module namespace reference)
- DestructibleStickers — IMPORTS → GpuDecals (Runtime module namespace reference)
- DestructibleStickers — IMPORTS → VehicleStickers (Runtime module namespace reference)
- DestructibleStickers — IMPORTS → cgf_modules.game_events (Runtime module namespace reference)
- DestructibleStickers — IMPORTS → logging (Runtime module namespace reference)
- DestructibleStickers — IMPORTS → math_utils (Runtime module namespace reference)
- DestructibleStickers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:10Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 29 relationships.
