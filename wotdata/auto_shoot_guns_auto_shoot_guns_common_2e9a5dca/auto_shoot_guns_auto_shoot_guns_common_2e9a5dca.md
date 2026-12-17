# auto_shoot_guns.auto_shoot_guns_common runtime API

- Module: auto_shoot_guns.auto_shoot_guns_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:39Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### auto_shoot_guns.auto_shoot_guns_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ASSIST_LOG_FREQUENCY_TIMEOUT", 
    "AutoShootGunState", 
    "AutoShootPredictionState", 
    "BURST_CONFIRMATION_DELTA", 
    "BURST_CONFIRMATION_TIMEOUT", 
    "BURST_VERIFYING_DELTA", 
    "COMBAT_ACTIONS_DELAY", 
    "DISCRETE_SHOOTING_THRESHOLD", 
    "PROJECTILE_INTERVAL_SETTINGS", 
    "PROJECTILE_LOG_FREQUENCY_LIMIT", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "autoShootDynamicAttrFactors"
  ]
}

### auto_shoot_guns.auto_shoot_guns_common.ASSIST_LOG_FREQUENCY_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.AutoShootGunState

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

### auto_shoot_guns.auto_shoot_guns_common.AutoShootPredictionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVATED", 
    "ACTIVATION", 
    "ACTIVE", 
    "CONFIRMABLE", 
    "COOLDOWN", 
    "COOLDOWNABLE", 
    "DEACTIVATION", 
    "DISABLEABLE", 
    "NAMES", 
    "NOT_ACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### auto_shoot_guns.auto_shoot_guns_common.BURST_CONFIRMATION_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.BURST_CONFIRMATION_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.BURST_VERIFYING_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.COMBAT_ACTIONS_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.DISCRETE_SHOOTING_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.PROJECTILE_INTERVAL_SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DEFAULT_PROJECTILE_INTERVAL", 
    "PROJECTILE_INTERVAL_LIMITS"
  ], 
  "bases": []
}

### auto_shoot_guns.auto_shoot_guns_common.PROJECTILE_LOG_FREQUENCY_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### auto_shoot_guns.auto_shoot_guns_common.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.autoShootDynamicAttrFactors

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/auto_shoot_guns/auto_shoot_guns_common.py", 
    "first_line": 62, 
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

- auto_shoot_guns.auto_shoot_guns_common.AutoShootGunState — INHERITS → __builtin__.object (Runtime class __bases__)
- auto_shoot_guns.auto_shoot_guns_common.AutoShootPredictionState — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:39Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 2 relationships.
