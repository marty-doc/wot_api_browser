# advent_calendar.gui.feature.processor runtime API

- Module: advent_calendar.gui.feature.processor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:14Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### advent_calendar.gui.feature.processor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AdventCalendarDoorsProcessor", 
    "BigWorld", 
    "Processor", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor"
}

### advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor"
}

### advent_calendar.gui.feature.processor.Processor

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

### advent_calendar.gui.feature.processor.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

### advent_calendar.gui.feature.processor._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor — DECLARES_METHOD → advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor._errorHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor — DECLARES_METHOD → advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor._request (Runtime class dictionary)
- advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor._Processor__confirm (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor._Processor__validate (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor._errorHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor._getResCodeHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor._lockedVehicleHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor._request (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor._response (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor._successHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor.addPlugin (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor.addPlugins (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor.getPluginsByType (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — DECLARES_METHOD → advent_calendar.gui.feature.processor.Processor.request (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.feature.processor — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.feature.processor — IMPORTS → BigWorld (Runtime module namespace reference)
- advent_calendar.gui.feature.processor — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:14Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 19 relationships.
