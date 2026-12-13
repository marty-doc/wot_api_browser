# gui.shared.gui_items.processors.session_stats runtime API

- Module: gui.shared.gui_items.processors.session_stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:17Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.session_stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "Processor", 
    "ResetSessionStatsProcessor", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "makeI18nError"
  ]
}

### gui.shared.gui_items.processors.session_stats.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.session_stats.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

### gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor"
}

### gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor"
}

### gui.shared.gui_items.processors.session_stats._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.gui_items.processors.session_stats.makeI18nError

- Kind: function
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

- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.session_stats — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.session_stats — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.session_stats — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:17Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
