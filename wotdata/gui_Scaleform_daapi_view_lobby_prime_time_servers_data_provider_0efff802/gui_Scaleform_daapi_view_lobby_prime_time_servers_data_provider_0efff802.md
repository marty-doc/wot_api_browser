# gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider runtime API

- Module: gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:52Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "PrimeTimesServersDataProvider", 
    "R", 
    "ServersDataProvider", 
    "absolute_import", 
    "backport"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PrimeTimesServersDataProvider__getMaxPrimeTimes", 
    "_makeVO", 
    "getDefaultSelectedServer", 
    "updatePrimeTimes"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._PrimeTimesServersDataProvider__getMaxPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._makeVO

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.getDefaultSelectedServer

- Kind: method
- Signature: (self, serversList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serversList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.updatePrimeTimes

- Kind: method
- Signature: (self, primeTimesForDay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primeTimesForDay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_servers_data_provider.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_ServersDataProvider__PING_MAX_VALUE", 
    "_ServersDataProvider__checkPingForValidStatus", 
    "_ServersDataProvider__clearLists", 
    "_ServersDataProvider__connectionManager", 
    "_ServersDataProvider__getUpdatedPingStatus", 
    "_ServersDataProvider__onSettingsChanged", 
    "_ServersDataProvider__settingsCore", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getSelectedID", 
    "getSelectedIdx", 
    "getVO", 
    "isColorBlind", 
    "pyGetSelectedIdx", 
    "rebuildList", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "requestItemAtHandler", 
    "resetSelectedIndex", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__checkPingForValidStatus

- Kind: method
- Signature: (incomeStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "incomeStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Kind: method
- Signature: (self, pingStatus, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pingStatus", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._makeVO

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.buildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.isColorBlind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.rebuildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshRandomItems

- Kind: method
- Signature: (self, indexes, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "indexes", 
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshSingleItem

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.requestItemAtHandler

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.resetSelectedIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.setSelectedID

- Kind: method
- Signature: (self, sid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/servers_data_provider.py", 
    "first_line": 70, 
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

- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._PrimeTimesServersDataProvider__getMaxPrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.getDefaultSelectedServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.updatePrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider — INHERITS → gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__checkPingForValidStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.resetSelectedIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.isColorBlind (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:52Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
