# web.web_client_api.request.spa_id runtime API

- Module: web.web_client_api.request.spa_id
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:36Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### web.web_client_api.request.spa_id

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IConnectionManager", 
    "SpaIdWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "w2c"
  ]
}

### web.web_client_api.request.spa_id.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.spa_id.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.spa_id.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.request.spa_id.IConnectionManager"
}

### web.web_client_api.request.spa_id.SpaIdWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "connectionMgr", 
    "spaId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.spa_id.SpaIdWebApiMixin.spaId

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.request.spa_id.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.request.spa_id.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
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

- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.disconnect (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.initiateConnection (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.isConnected (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.isDisconnected (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.isStandalone (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.setLastLogin (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_METHOD → web.web_client_api.request.spa_id.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.areaID (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.availableHosts (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.connectionMethod (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.databaseID (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.lastLoginName (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.loginName (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.peripheryID (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.serverUserName (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.request.spa_id.IConnectionManager.url (Runtime property descriptor)
- web.web_client_api.request.spa_id.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.spa_id.SpaIdWebApiMixin — DECLARES_METHOD → web.web_client_api.request.spa_id.SpaIdWebApiMixin.spaId (Runtime class dictionary)
- web.web_client_api.request.spa_id.SpaIdWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.spa_id.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.request.spa_id — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:36Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 27 relationships.
