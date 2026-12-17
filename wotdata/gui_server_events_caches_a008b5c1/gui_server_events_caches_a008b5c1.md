# gui.server_events.caches runtime API

- Module: gui.server_events.caches
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:55Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.server_events.caches

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.server_events.caches._NavigationInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/caches.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.caches._NavigationInfo.getMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/caches.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.caches._NavigationInfo.getVehicleSelectorFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/caches.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.caches._NavigationInfo.setMarathonPrefix

- Kind: method
- Signature: (self, marathonPrefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marathonPrefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/caches.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.caches._NavigationInfo.setMissionsTab

- Kind: method
- Signature: (self, tabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/caches.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.caches._NavigationInfo.setVehicleSelectorFilters

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.caches._NavigationInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/caches.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.caches._g_navInfo

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_marathonPrefix", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "tabID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_vehicleSelectorFilters", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_missionsTab", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.server_events.caches._NavigationInfo"
}

### gui.server_events.caches.clearNavInfo

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/caches.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.caches.getNavInfo

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/caches.py", 
    "first_line": 43, 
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

- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.getMarathonPrefix (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.getMissionsTab (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.getVehicleSelectorFilters (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.setMarathonPrefix (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.setMissionsTab (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — DECLARES_METHOD → gui.server_events.caches._NavigationInfo.setVehicleSelectorFilters (Runtime class dictionary)
- gui.server_events.caches._NavigationInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.caches — EXPOSES_RUNTIME_INSTANCE → gui.server_events.caches._NavigationInfo (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:55Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 8 relationships.
