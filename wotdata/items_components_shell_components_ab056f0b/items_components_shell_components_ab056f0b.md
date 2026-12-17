# items.components.shell_components runtime API

- Module: items.components.shell_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:10Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### items.components.shell_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ArmorPiercingType", 
    "DEFAULT_ENABLE_TRACE_RICOCHET", 
    "DamageAbsorptionTypeToLabel", 
    "HighExplosiveImpactParams", 
    "HighExplosiveType", 
    "HollowChargeType", 
    "Optional", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_TYPES", 
    "Set", 
    "ShellType", 
    "SmokeType", 
    "Stun", 
    "Tuple", 
    "Union", 
    "ZERO_FLOAT", 
    "ZERO_TUPLE2", 
    "absolute_import", 
    "createShellType"
  ]
}

### items.components.shell_components.ArmorPiercingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "enableTraceRicochet", 
    "mechanics", 
    "nonPiercingArmorDamage", 
    "normalizationAngle", 
    "protectFromDirectHits", 
    "ricochetAngleCos"
  ], 
  "bases": [
    "items.components.shell_components.ShellType"
  ]
}

### items.components.shell_components.DEFAULT_ENABLE_TRACE_RICOCHET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.shell_components.HighExplosiveImpactParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "armorDamage", 
    "coneAngleCos", 
    "damageAbsorptionType", 
    "deviceDamage", 
    "hasSplash", 
    "isActive", 
    "piercingSpalls", 
    "radius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shell_components.HighExplosiveType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "armorSpalls", 
    "blastWave", 
    "explosionDamageAbsorptionFactor", 
    "explosionDamageFactor", 
    "explosionEdgeDamageFactor", 
    "explosionRadius", 
    "impacts", 
    "maxDamage", 
    "mechanics", 
    "obstaclePenetration", 
    "protectFromDirectHits", 
    "protectFromIndirectHits", 
    "shellFragments", 
    "shellFragmentsDamageAbsorptionFactor", 
    "shieldPenetration"
  ], 
  "bases": [
    "items.components.shell_components.ShellType"
  ]
}

### items.components.shell_components.HighExplosiveType.impacts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.shell_components.HighExplosiveType"
}

### items.components.shell_components.HollowChargeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "enableTraceRicochet", 
    "mechanics", 
    "nonPiercingArmorDamage", 
    "piercingPowerLossFactorByDistance", 
    "protectFromDirectHits", 
    "ricochetAngleCos"
  ], 
  "bases": [
    "items.components.shell_components.ShellType"
  ]
}

### items.components.shell_components.SHELL_MECHANICS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

### items.components.shell_components.SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shell_components.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### items.components.shell_components.ShellType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shell_components.SmokeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "items.components.shell_components.ShellType"
  ]
}

### items.components.shell_components.Stun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "damageDurationCoeff", 
    "damageEffectCoeff", 
    "guaranteedStunDuration", 
    "guaranteedStunEffect", 
    "stunDuration", 
    "stunFactor", 
    "stunRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.shell_components.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### items.components.shell_components.ZERO_FLOAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.components.shell_components.createShellType

- Kind: function
- Signature: (typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/shell_components.py", 
    "first_line": 220, 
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

- items.components.shell_components.ArmorPiercingType — INHERITS → items.components.shell_components.ShellType (Runtime class __bases__)
- items.components.shell_components.HighExplosiveImpactParams — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shell_components.HighExplosiveType — DECLARES_PROPERTY → items.components.shell_components.HighExplosiveType.impacts (Runtime property descriptor)
- items.components.shell_components.HighExplosiveType — INHERITS → items.components.shell_components.ShellType (Runtime class __bases__)
- items.components.shell_components.HollowChargeType — INHERITS → items.components.shell_components.ShellType (Runtime class __bases__)
- items.components.shell_components.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shell_components.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.components.shell_components.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.components.shell_components.ShellType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shell_components.SmokeType — INHERITS → items.components.shell_components.ShellType (Runtime class __bases__)
- items.components.shell_components.Stun — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.shell_components.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:10Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 12 relationships.
