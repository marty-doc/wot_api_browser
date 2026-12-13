# smoke_screen runtime API

- Module: smoke_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:09Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### smoke_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "DebugGizmo", 
    "ENVIRONMENT_EFFECTS_CONFIG_FILE", 
    "Math", 
    "ResMgr", 
    "SmokeScreen", 
    "_DEFAULT_SMOKE_COLOR", 
    "_DEFAULT_SMOKE_INTENSITY", 
    "_SHOW_DEBUG_SMOKE", 
    "_SmokeDebugVisualization", 
    "_logger", 
    "absolute_import", 
    "division", 
    "effectsFromSection", 
    "logging", 
    "vehicles"
  ]
}

### smoke_screen.DebugGizmo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "attachTo", 
    "attachToMatrix", 
    "attachToPosition", 
    "setMatrix", 
    "visible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### smoke_screen.DebugGizmo.attachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.DebugGizmo"
}

### smoke_screen.DebugGizmo.attachToMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.DebugGizmo"
}

### smoke_screen.DebugGizmo.attachToPosition

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.DebugGizmo"
}

### smoke_screen.DebugGizmo.setMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.DebugGizmo"
}

### smoke_screen.DebugGizmo.visible

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.DebugGizmo"
}

### smoke_screen.ENVIRONMENT_EFFECTS_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### smoke_screen.SmokeScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SmokeScreen__loadSmokeScreen", 
    "_SmokeScreen__stopSmokeScreen", 
    "activeVignetteEquipmentID", 
    "enableSmokePostEffect", 
    "renderSettings", 
    "stop", 
    "vignetteEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### smoke_screen.SmokeScreen._SmokeScreen__loadSmokeScreen

- Kind: method
- Signature: (self, equipmentID, position, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.SmokeScreen"
}

### smoke_screen.SmokeScreen._SmokeScreen__stopSmokeScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.SmokeScreen"
}

### smoke_screen.SmokeScreen.enableSmokePostEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.SmokeScreen"
}

### smoke_screen.SmokeScreen.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen.SmokeScreen"
}

### smoke_screen._DEFAULT_SMOKE_INTENSITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### smoke_screen._SHOW_DEBUG_SMOKE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### smoke_screen._SmokeDebugVisualization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SmokeDebugVisualization__mkMatrix", 
    "_SmokeDebugVisualization__onUpdate", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### smoke_screen._SmokeDebugVisualization._SmokeDebugVisualization__mkMatrix

- Kind: method
- Signature: (self, radius, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen._SmokeDebugVisualization"
}

### smoke_screen._SmokeDebugVisualization._SmokeDebugVisualization__onUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen._SmokeDebugVisualization"
}

### smoke_screen._SmokeDebugVisualization.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "smoke_screen._SmokeDebugVisualization"
}

### smoke_screen._logger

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

### smoke_screen.effectsFromSection

- Kind: function
- Signature: (section)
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

- smoke_screen.DebugGizmo — DECLARES_METHOD → smoke_screen.DebugGizmo.attachTo (Runtime class dictionary)
- smoke_screen.DebugGizmo — DECLARES_METHOD → smoke_screen.DebugGizmo.attachToMatrix (Runtime class dictionary)
- smoke_screen.DebugGizmo — DECLARES_METHOD → smoke_screen.DebugGizmo.attachToPosition (Runtime class dictionary)
- smoke_screen.DebugGizmo — DECLARES_METHOD → smoke_screen.DebugGizmo.setMatrix (Runtime class dictionary)
- smoke_screen.DebugGizmo — DECLARES_METHOD → smoke_screen.DebugGizmo.visible (Runtime class dictionary)
- smoke_screen.DebugGizmo — INHERITS → __builtin__.object (Runtime class __bases__)
- smoke_screen.SmokeScreen — DECLARES_METHOD → smoke_screen.SmokeScreen._SmokeScreen__loadSmokeScreen (Runtime class dictionary)
- smoke_screen.SmokeScreen — DECLARES_METHOD → smoke_screen.SmokeScreen._SmokeScreen__stopSmokeScreen (Runtime class dictionary)
- smoke_screen.SmokeScreen — DECLARES_METHOD → smoke_screen.SmokeScreen.enableSmokePostEffect (Runtime class dictionary)
- smoke_screen.SmokeScreen — DECLARES_METHOD → smoke_screen.SmokeScreen.stop (Runtime class dictionary)
- smoke_screen.SmokeScreen — INHERITS → __builtin__.object (Runtime class __bases__)
- smoke_screen._SmokeDebugVisualization — DECLARES_METHOD → smoke_screen._SmokeDebugVisualization._SmokeDebugVisualization__mkMatrix (Runtime class dictionary)
- smoke_screen._SmokeDebugVisualization — DECLARES_METHOD → smoke_screen._SmokeDebugVisualization._SmokeDebugVisualization__onUpdate (Runtime class dictionary)
- smoke_screen._SmokeDebugVisualization — DECLARES_METHOD → smoke_screen._SmokeDebugVisualization.stop (Runtime class dictionary)
- smoke_screen._SmokeDebugVisualization — INHERITS → __builtin__.object (Runtime class __bases__)
- smoke_screen — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- smoke_screen — IMPORTS → BigWorld (Runtime module namespace reference)
- smoke_screen — IMPORTS → Math (Runtime module namespace reference)
- smoke_screen — IMPORTS → ResMgr (Runtime module namespace reference)
- smoke_screen — IMPORTS → items.vehicles (Runtime module namespace reference)
- smoke_screen — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:09Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 21 relationships.
