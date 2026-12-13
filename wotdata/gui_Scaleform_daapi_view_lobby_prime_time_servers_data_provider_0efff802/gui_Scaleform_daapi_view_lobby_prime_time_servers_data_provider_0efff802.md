# gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider runtime API

- Module: gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:30Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider._makeVO

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.getDefaultSelectedServer

- Kind: method
- Signature: (self, serversList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider.updatePrimeTimes

- Kind: method
- Signature: (self, primeTimesForDay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Kind: method
- Signature: (self, pingStatus, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider._makeVO

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.buildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.rebuildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshRandomItems

- Kind: method
- Signature: (self, indexes, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.refreshSingleItem

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.requestItemAtHandler

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.resetSelectedIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider.setSelectedID

- Kind: method
- Signature: (self, sid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider.ServersDataProvider"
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

- 2026-12-13T12:27:30Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
