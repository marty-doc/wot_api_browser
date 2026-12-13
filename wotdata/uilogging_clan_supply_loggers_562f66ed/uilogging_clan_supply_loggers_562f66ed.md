# uilogging.clan_supply.loggers runtime API

- Module: uilogging.clan_supply.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:06Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### uilogging.clan_supply.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ClanSupplyEventLogger", 
    "ClanSupplyLogAction", 
    "FEATURE", 
    "MetricsLogger", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "g_clanCache", 
    "json"
  ]
}

### uilogging.clan_supply.loggers.ClanSupplyEventLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_eventParent", 
    "logCloseEvent", 
    "logOpenEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.clan_supply.loggers.ClanSupplyEventLogger.logCloseEvent

- Kind: method
- Signature: (self, item, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.clan_supply.loggers.ClanSupplyEventLogger"
}

### uilogging.clan_supply.loggers.ClanSupplyEventLogger.logOpenEvent

- Kind: method
- Signature: (self, item, parentScreen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.clan_supply.loggers.ClanSupplyEventLogger"
}

### uilogging.clan_supply.loggers.ClanSupplyLogAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CLOSE", 
    "OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.clan_supply.loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.clan_supply.loggers.MetricsLogger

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

### uilogging.clan_supply.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.clan_supply.loggers.MetricsLogger"
}

### uilogging.clan_supply.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.clan_supply.loggers.MetricsLogger"
}

### uilogging.clan_supply.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.clan_supply.loggers.MetricsLogger"
}

### uilogging.clan_supply.loggers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.clan_supply.loggers.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.clan_supply.loggers.ClanSupplyEventLogger — DECLARES_METHOD → uilogging.clan_supply.loggers.ClanSupplyEventLogger.logCloseEvent (Runtime class dictionary)
- uilogging.clan_supply.loggers.ClanSupplyEventLogger — DECLARES_METHOD → uilogging.clan_supply.loggers.ClanSupplyEventLogger.logOpenEvent (Runtime class dictionary)
- uilogging.clan_supply.loggers.ClanSupplyEventLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.clan_supply.loggers.ClanSupplyLogAction — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.clan_supply.loggers.MetricsLogger — DECLARES_METHOD → uilogging.clan_supply.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.clan_supply.loggers.MetricsLogger — DECLARES_METHOD → uilogging.clan_supply.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.clan_supply.loggers.MetricsLogger — DECLARES_METHOD → uilogging.clan_supply.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.clan_supply.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.clan_supply.loggers — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- uilogging.clan_supply.loggers — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:06Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
