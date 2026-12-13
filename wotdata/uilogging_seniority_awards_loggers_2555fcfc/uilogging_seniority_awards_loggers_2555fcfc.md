# uilogging.seniority_awards.loggers runtime API

- Module: uilogging.seniority_awards.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:14Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### uilogging.seniority_awards.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CoinsNotificationLogger", 
    "LogLevels", 
    "MetricsLogger", 
    "RewardNotificationLogger", 
    "SeniorityAwardsFeatures", 
    "SeniorityAwardsLogActions", 
    "SeniorityAwardsLogButtons", 
    "SeniorityAwardsLogKeys", 
    "SeniorityAwardsLogSpaces", 
    "SeniorityAwardsMetricsLogger", 
    "TYPE_CHECKING", 
    "VehicleSelectionErrorNotificationsLogger", 
    "VehicleSelectionNotificationLogger", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "noexcept"
  ]
}

### uilogging.seniority_awards.loggers.CoinsNotificationLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

### uilogging.seniority_awards.loggers.CoinsNotificationLogger.handleClickAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.CoinsNotificationLogger"
}

### uilogging.seniority_awards.loggers.CoinsNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.CoinsNotificationLogger"
}

### uilogging.seniority_awards.loggers.LogLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.seniority_awards.loggers.MetricsLogger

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

### uilogging.seniority_awards.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.MetricsLogger"
}

### uilogging.seniority_awards.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.MetricsLogger"
}

### uilogging.seniority_awards.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.MetricsLogger"
}

### uilogging.seniority_awards.loggers.RewardNotificationLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

### uilogging.seniority_awards.loggers.RewardNotificationLogger.handleClickAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.RewardNotificationLogger"
}

### uilogging.seniority_awards.loggers.RewardNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.RewardNotificationLogger"
}

### uilogging.seniority_awards.loggers.SeniorityAwardsFeatures

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FEATURE", 
    "VEHICLE_SELECTION_FEATURE", 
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

### uilogging.seniority_awards.loggers.SeniorityAwardsLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "DISPLAYED", 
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

### uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CLAIM_BUTTON", 
    "SELECT_BUTTON", 
    "SHOP_BUTTON", 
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

### uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COINS_NOTIFICATION", 
    "MULTIPLE_TOKENS_NOTIFICATION_ERROR", 
    "REWARD_NOTIFICATION", 
    "TIMEOUT_NOTIFICATION_ERROR", 
    "VEHICLE_SELECTION_NOTIFICATION", 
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

### uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HANGAR", 
    "NOTIFICATION_CENTER", 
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

### uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.seniority_awards.loggers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "handleMultipleTokensError", 
    "handleTimeoutError"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger.handleMultipleTokensError

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger"
}

### uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger.handleTimeoutError

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger"
}

### uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

### uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger.handleClickAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger"
}

### uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger"
}

### uilogging.seniority_awards.loggers._logger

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

### uilogging.seniority_awards.loggers.noexcept

- Kind: function
- Signature: (func)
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

- uilogging.seniority_awards.loggers.CoinsNotificationLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.CoinsNotificationLogger.handleClickAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.CoinsNotificationLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.CoinsNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.CoinsNotificationLogger — INHERITS → uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.LogLevels — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.seniority_awards.loggers.MetricsLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.seniority_awards.loggers.MetricsLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.seniority_awards.loggers.MetricsLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.RewardNotificationLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.RewardNotificationLogger.handleClickAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.RewardNotificationLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.RewardNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.RewardNotificationLogger — INHERITS → uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsFeatures — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsFeatures — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogButtons — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsLogSpaces — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger.handleMultipleTokensError (Runtime class dictionary)
- uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger.handleTimeoutError (Runtime class dictionary)
- uilogging.seniority_awards.loggers.VehicleSelectionErrorNotificationsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger.handleClickAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger — DECLARES_METHOD → uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- uilogging.seniority_awards.loggers.VehicleSelectionNotificationLogger — INHERITS → uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- uilogging.seniority_awards.loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.seniority_awards.loggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:14Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 30 relationships.
