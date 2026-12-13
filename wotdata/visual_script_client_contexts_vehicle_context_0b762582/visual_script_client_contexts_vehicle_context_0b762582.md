# visual_script_client.contexts.vehicle_context runtime API

- Module: visual_script_client.contexts.vehicle_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:01Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### visual_script_client.contexts.vehicle_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ASPECT", 
    "SLOT_TYPE", 
    "VScriptContext", 
    "VehicleContextClient", 
    "absolute_import", 
    "vse_get_property", 
    "weakref"
  ]
}

### visual_script_client.contexts.vehicle_context.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### visual_script_client.contexts.vehicle_context.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.contexts.vehicle_context.VScriptContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.contexts.vehicle_context.VScriptContext._is_sub_class_of

- Kind: method
- Signature: (cls, cls_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.vehicle_context.VScriptContext"
}

### visual_script_client.contexts.vehicle_context.VScriptContext._vse_aspect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.contexts.vehicle_context.VScriptContext"
}

### visual_script_client.contexts.vehicle_context.VScriptContext.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.vehicle_context.VScriptContext"
}

### visual_script_client.contexts.vehicle_context.VScriptContext.triggerEvent

- Kind: method
- Signature: (self, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.vehicle_context.VScriptContext"
}

### visual_script_client.contexts.vehicle_context.VehicleContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

### visual_script_client.contexts.vehicle_context.VehicleContextClient.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.vehicle_context.VehicleContextClient"
}

### visual_script_client.contexts.vehicle_context.VehicleContextClient.getSelf

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.contexts.vehicle_context.VehicleContextClient"
}

### visual_script_client.contexts.vehicle_context.vse_get_property

- Kind: function
- Signature: (*args, **kwargs)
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

- visual_script_client.contexts.vehicle_context.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.vehicle_context.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.vehicle_context.VScriptContext — DECLARES_METHOD → visual_script_client.contexts.vehicle_context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context.VScriptContext — DECLARES_METHOD → visual_script_client.contexts.vehicle_context.VScriptContext.destroy (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context.VScriptContext — DECLARES_METHOD → visual_script_client.contexts.vehicle_context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context.VScriptContext — DECLARES_PROPERTY → visual_script_client.contexts.vehicle_context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script_client.contexts.vehicle_context.VScriptContext — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.vehicle_context.VehicleContextClient — DECLARES_METHOD → visual_script_client.contexts.vehicle_context.VehicleContextClient.destroy (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context.VehicleContextClient — DECLARES_METHOD → visual_script_client.contexts.vehicle_context.VehicleContextClient.getSelf (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context.VehicleContextClient — INHERITS → visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client.contexts.vehicle_context — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:01Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
