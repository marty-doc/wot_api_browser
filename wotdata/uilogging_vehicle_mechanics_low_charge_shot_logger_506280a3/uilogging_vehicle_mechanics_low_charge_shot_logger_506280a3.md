# uilogging.vehicle_mechanics.low_charge_shot.logger runtime API

- Module: uilogging.vehicle_mechanics.low_charge_shot.logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:15Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### uilogging.vehicle_mechanics.low_charge_shot.logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CommonLogActions", 
    "FEATURE_LOW_CHARGE_SHOT", 
    "LOW_CHARGE_SHOT_SCREEN", 
    "LowChargeShotItems", 
    "LowChargeShotUILogger", 
    "MetricsLogger", 
    "absolute_import"
  ]
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "KEYDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.FEATURE_LOW_CHARGE_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.LOW_CHARGE_SHOT_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AIMING_CIRCLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "onAlmostFinishedClicked", 
    "onAlmostFinishedEnded", 
    "onAlmostFinishedStarted"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedClicked

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger"
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger"
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger"
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger"
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger"
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger — DECLARES_METHOD → uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedClicked (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger — DECLARES_METHOD → uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedEnded (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger — DECLARES_METHOD → uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedStarted (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger — DECLARES_METHOD → uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger — DECLARES_METHOD → uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger — DECLARES_METHOD → uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:15Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
