# gui.server_events.caches runtime API

- Module: gui.server_events.caches
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:47Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.server_events.caches

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_NavigationInfo", 
    "_g_navInfo", 
    "clearNavInfo", 
    "getNavInfo"
  ]
}

### gui.server_events.caches._NavigationInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getMarathonPrefix", 
    "getMissionsTab", 
    "getVehicleSelectorFilters", 
    "setMarathonPrefix", 
    "setMissionsTab", 
    "setVehicleSelectorFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.caches._NavigationInfo.getMarathonPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

### gui.server_events.caches._NavigationInfo.getMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

### gui.server_events.caches._NavigationInfo.getVehicleSelectorFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

### gui.server_events.caches._NavigationInfo.setMarathonPrefix

- Kind: method
- Signature: (self, marathonPrefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

### gui.server_events.caches._NavigationInfo.setMissionsTab

- Kind: method
- Signature: (self, tabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

### gui.server_events.caches._NavigationInfo.setVehicleSelectorFilters

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo"
}

### gui.server_events.caches._g_navInfo

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.server_events.caches.clearNavInfo

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.caches.getNavInfo

- Kind: function
- Signature: ()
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

- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.getMarathonPrefix (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.getMissionsTab (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.getVehicleSelectorFilters (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.setMarathonPrefix (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.setMissionsTab (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.setVehicleSelectorFilters (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:47Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 7 relationships.
