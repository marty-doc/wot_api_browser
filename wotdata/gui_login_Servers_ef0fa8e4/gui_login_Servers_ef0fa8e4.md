# gui.login.Servers runtime API

- Module: gui.login.Servers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:36Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.login.Servers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BigWorld", 
    "DevelopmentServers", 
    "Event", 
    "GUI_SETTINGS", 
    "REQUEST_RATE", 
    "Servers", 
    "Settings", 
    "g_preDefinedHosts"
  ]
}

### gui.login.Servers.DevelopmentServers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fini", 
    "updateServerList"
  ], 
  "bases": [
    "gui.login.Servers.Servers"
  ]
}

### gui.login.Servers.DevelopmentServers.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.DevelopmentServers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Servers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.DevelopmentServers.updateServerList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.DevelopmentServers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Servers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.login.Servers.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.login.Servers.REQUEST_RATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Servers.Servers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Servers__onServerUpdate", 
    "_setServerList", 
    "fini", 
    "onServersStatusChanged", 
    "selectedServer", 
    "selectedServerIdx", 
    "serverList", 
    "setServerPreselection", 
    "startListenCsisQuery", 
    "updateServerList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.login.Servers.Servers._Servers__onServerUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.Servers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/login/Servers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.Servers._setServerList

- Kind: method
- Signature: (self, baseServerList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.Servers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "baseServerList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Servers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.Servers.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.Servers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Servers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.Servers.selectedServer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Servers.Servers"
}

### gui.login.Servers.Servers.selectedServerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Servers.Servers"
}

### gui.login.Servers.Servers.serverList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.Servers.Servers"
}

### gui.login.Servers.Servers.setServerPreselection

- Kind: method
- Signature: (self, peripheryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.Servers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Servers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.Servers.startListenCsisQuery

- Kind: method
- Signature: (self, startListen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.Servers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startListen"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Servers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.Servers.updateServerList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.Servers.Servers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/login/Servers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.login.Servers.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.login.Servers.DevelopmentServers — DECLARES_METHOD → gui.login.Servers.DevelopmentServers.fini (Runtime class dictionary)
- gui.login.Servers.DevelopmentServers — DECLARES_METHOD → gui.login.Servers.DevelopmentServers.updateServerList (Runtime class dictionary)
- gui.login.Servers.DevelopmentServers — INHERITS → gui.login.Servers.Servers (Runtime class __bases__)
- gui.login.Servers.Event — DECLARES_METHOD → gui.login.Servers.Event.clear (Runtime class dictionary)
- gui.login.Servers.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.login.Servers.REQUEST_RATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Servers.Servers — DECLARES_METHOD → gui.login.Servers.Servers._Servers__onServerUpdate (Runtime class dictionary)
- gui.login.Servers.Servers — DECLARES_METHOD → gui.login.Servers.Servers._setServerList (Runtime class dictionary)
- gui.login.Servers.Servers — DECLARES_METHOD → gui.login.Servers.Servers.fini (Runtime class dictionary)
- gui.login.Servers.Servers — DECLARES_METHOD → gui.login.Servers.Servers.setServerPreselection (Runtime class dictionary)
- gui.login.Servers.Servers — DECLARES_METHOD → gui.login.Servers.Servers.startListenCsisQuery (Runtime class dictionary)
- gui.login.Servers.Servers — DECLARES_METHOD → gui.login.Servers.Servers.updateServerList (Runtime class dictionary)
- gui.login.Servers.Servers — DECLARES_PROPERTY → gui.login.Servers.Servers.selectedServer (Runtime property descriptor)
- gui.login.Servers.Servers — DECLARES_PROPERTY → gui.login.Servers.Servers.selectedServerIdx (Runtime property descriptor)
- gui.login.Servers.Servers — DECLARES_PROPERTY → gui.login.Servers.Servers.serverList (Runtime property descriptor)
- gui.login.Servers.Servers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.login.Servers — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.Servers — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.login.Servers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.login.Servers — IMPORTS → Settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:36Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 20 relationships.
