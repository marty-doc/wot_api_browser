# gui.wgcg.base.contexts runtime API

- Module: gui.wgcg.base.contexts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:49Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### gui.wgcg.base.contexts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountsInfoBaseCtx", 
    "CommonWebRequestCtx", 
    "CreateApplicationCtx", 
    "DEFAULT_COOLDOWN", 
    "IItemsCache", 
    "LogInCtx", 
    "LogOutCtx", 
    "PaginatorCtx", 
    "PingCtx", 
    "ReprInjector", 
    "RequestCtx", 
    "TotalInfoCtx", 
    "WebRequestDataType", 
    "dependency", 
    "items", 
    "makeTupleByDict"
  ]
}

### gui.wgcg.base.contexts.AccountsInfoBaseCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAccountsIDs"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.base.contexts.AccountsInfoBaseCtx.getAccountsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.AccountsInfoBaseCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CommonWebRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.wgcg.base.contexts.CommonWebRequestCtx._getOwnClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CommonWebRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CommonWebRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CommonWebRequestCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CommonWebRequestCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CommonWebRequestCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CommonWebRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CreateApplicationCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getClanDbIDs", 
    "getComment", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.base.contexts.CreateApplicationCtx.getClanDbIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CreateApplicationCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CreateApplicationCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CreateApplicationCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CreateApplicationCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.CreateApplicationCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.CreateApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.DEFAULT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.wgcg.base.contexts.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.wgcg.base.contexts.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

### gui.wgcg.base.contexts.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

### gui.wgcg.base.contexts.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.base.contexts.IItemsCache"
}

### gui.wgcg.base.contexts.LogInCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "getTokenID", 
    "getUserDatabaseID", 
    "isJwt"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.base.contexts.LogInCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.LogInCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.LogInCtx.getTokenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.LogInCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.LogInCtx.getUserDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.LogInCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.LogInCtx.isJwt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.LogInCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.LogOutCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.base.contexts.LogOutCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.LogOutCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PaginatorCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getLimit", 
    "getOffset", 
    "getTotalCount", 
    "isGetTotalCount"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.base.contexts.PaginatorCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PaginatorCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PaginatorCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PaginatorCtx.getLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PaginatorCtx.getOffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PaginatorCtx.getTotalCount

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PaginatorCtx.isGetTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PingCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRequestType", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.base.contexts.PingCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PingCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.PingCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.PingCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.base.contexts.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_waitingID", 
    "clear", 
    "getCooldown", 
    "getRequestType", 
    "getSingulizerKey", 
    "getWaitingID", 
    "isProcessing", 
    "onResponseReceived", 
    "setWaitingID", 
    "startProcessing", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.base.contexts.RequestCtx.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.getSingulizerKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.getWaitingID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.isProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.onResponseReceived

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.setWaitingID

- Kind: method
- Signature: (self, waitingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.startProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.RequestCtx.stopProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.RequestCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.TotalInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getID"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.base.contexts.TotalInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.TotalInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.TotalInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.TotalInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.TotalInfoCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.base.contexts.TotalInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.base.contexts.WebRequestDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.base.contexts.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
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

- gui.wgcg.base.contexts.AccountsInfoBaseCtx — DECLARES_METHOD → gui.wgcg.base.contexts.AccountsInfoBaseCtx.getAccountsIDs (Runtime class dictionary)
- gui.wgcg.base.contexts.AccountsInfoBaseCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.base.contexts.CommonWebRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.CreateApplicationCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CreateApplicationCtx.getClanDbIDs (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CreateApplicationCtx.getComment (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CreateApplicationCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CreateApplicationCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CreateApplicationCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx — DECLARES_METHOD → gui.wgcg.base.contexts.CreateApplicationCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.base.contexts.CreateApplicationCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.IItemsCache — DECLARES_METHOD → gui.wgcg.base.contexts.IItemsCache.fini (Runtime class dictionary)
- gui.wgcg.base.contexts.IItemsCache — DECLARES_METHOD → gui.wgcg.base.contexts.IItemsCache.init (Runtime class dictionary)
- gui.wgcg.base.contexts.IItemsCache — DECLARES_METHOD → gui.wgcg.base.contexts.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.wgcg.base.contexts.IItemsCache — DECLARES_METHOD → gui.wgcg.base.contexts.IItemsCache.update (Runtime class dictionary)
- gui.wgcg.base.contexts.IItemsCache — DECLARES_PROPERTY → gui.wgcg.base.contexts.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.wgcg.base.contexts.IItemsCache — DECLARES_PROPERTY → gui.wgcg.base.contexts.IItemsCache.items (Runtime property descriptor)
- gui.wgcg.base.contexts.IItemsCache — DECLARES_PROPERTY → gui.wgcg.base.contexts.IItemsCache.waitForSync (Runtime property descriptor)
- gui.wgcg.base.contexts.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.wgcg.base.contexts.LogInCtx — DECLARES_METHOD → gui.wgcg.base.contexts.LogInCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.LogInCtx — DECLARES_METHOD → gui.wgcg.base.contexts.LogInCtx.getTokenID (Runtime class dictionary)
- gui.wgcg.base.contexts.LogInCtx — DECLARES_METHOD → gui.wgcg.base.contexts.LogInCtx.getUserDatabaseID (Runtime class dictionary)
- gui.wgcg.base.contexts.LogInCtx — DECLARES_METHOD → gui.wgcg.base.contexts.LogInCtx.isJwt (Runtime class dictionary)
- gui.wgcg.base.contexts.LogInCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.LogOutCtx — DECLARES_METHOD → gui.wgcg.base.contexts.LogOutCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.LogOutCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PaginatorCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PaginatorCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PaginatorCtx.getFields (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PaginatorCtx.getLimit (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PaginatorCtx.getOffset (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PaginatorCtx.getTotalCount (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PaginatorCtx.isGetTotalCount (Runtime class dictionary)
- gui.wgcg.base.contexts.PaginatorCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.PingCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PingCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.PingCtx — DECLARES_METHOD → gui.wgcg.base.contexts.PingCtx.isCaching (Runtime class dictionary)
- gui.wgcg.base.contexts.PingCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.ReprInjector — DECLARES_METHOD → gui.wgcg.base.contexts.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.base.contexts.ReprInjector — DECLARES_METHOD → gui.wgcg.base.contexts.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.base.contexts.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.clear (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.getSingulizerKey (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.getWaitingID (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.isProcessing (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.onResponseReceived (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.setWaitingID (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.startProcessing (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — DECLARES_METHOD → gui.wgcg.base.contexts.RequestCtx.stopProcessing (Runtime class dictionary)
- gui.wgcg.base.contexts.RequestCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.base.contexts.TotalInfoCtx — DECLARES_METHOD → gui.wgcg.base.contexts.TotalInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.TotalInfoCtx — DECLARES_METHOD → gui.wgcg.base.contexts.TotalInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.base.contexts.TotalInfoCtx — DECLARES_METHOD → gui.wgcg.base.contexts.TotalInfoCtx.getID (Runtime class dictionary)
- gui.wgcg.base.contexts.TotalInfoCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.base.contexts.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.base.contexts — IMPORTS → gui.clans.items (Runtime module namespace reference)
- gui.wgcg.base.contexts — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:49Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 65 relationships.
