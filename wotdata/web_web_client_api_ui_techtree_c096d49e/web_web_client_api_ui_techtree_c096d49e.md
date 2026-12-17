# web.web_client_api.ui.techtree runtime API

- Module: web.web_client_api.ui.techtree
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:50Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.techtree

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Field", 
    "IItemsCache", 
    "TechTreeTabWebApiMixin", 
    "W2CSchema", 
    "_OpenTechTreeSchema", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher", 
    "w2c"
  ]
}

### web.web_client_api.ui.techtree.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.techtree.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.techtree.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.techtree.IItemsCache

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

### web.web_client_api.ui.techtree.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

### web.web_client_api.ui.techtree.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache", 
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

### web.web_client_api.ui.techtree.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache", 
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

### web.web_client_api.ui.techtree.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

### web.web_client_api.ui.techtree.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache", 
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

### web.web_client_api.ui.techtree.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache", 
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

### web.web_client_api.ui.techtree.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

### web.web_client_api.ui.techtree.TechTreeTabWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "itemsCache", 
    "openResearch", 
    "openTechTree", 
    "openVehicleHubOverview"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openResearch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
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

### web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openTechTree

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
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

### web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openVehicleHubOverview

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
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

### web.web_client_api.ui.techtree.W2CSchema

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

### web.web_client_api.ui.techtree._OpenTechTreeSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.techtree.w2c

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

- web.web_client_api.ui.techtree.Field — DECLARES_METHOD → web.web_client_api.ui.techtree.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.techtree.Field — DECLARES_METHOD → web.web_client_api.ui.techtree.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.techtree.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.techtree.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.techtree.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ui.techtree.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.techtree.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ui.techtree.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.techtree.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ui.techtree.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.techtree.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ui.techtree.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.techtree.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ui.techtree.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.techtree.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ui.techtree.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.techtree.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ui.techtree.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ui.techtree.TechTreeTabWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openResearch (Runtime class dictionary)
- web.web_client_api.ui.techtree.TechTreeTabWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openTechTree (Runtime class dictionary)
- web.web_client_api.ui.techtree.TechTreeTabWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openVehicleHubOverview (Runtime class dictionary)
- web.web_client_api.ui.techtree.TechTreeTabWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.techtree.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.techtree._OpenTechTreeSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.techtree — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.techtree — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:50Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
