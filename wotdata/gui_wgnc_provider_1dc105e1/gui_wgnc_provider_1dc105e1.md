# gui.wgnc.provider runtime API

- Module: gui.wgnc.provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:45Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.wgnc.provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ParseError", 
    "ReprInjector", 
    "ValidationError", 
    "_NotificationVO", 
    "_WGNCProvider", 
    "fromSection", 
    "fromString", 
    "g_instance", 
    "g_wgncEvents", 
    "time"
  ]
}

### gui.wgnc.provider.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.provider.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.provider.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgnc.provider.ParseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.wgnc.provider.ReprInjector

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

### gui.wgnc.provider.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider.ReprInjector", 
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

### gui.wgnc.provider.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider.ReprInjector", 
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

### gui.wgnc.provider.ValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.wgnc.provider._NotificationVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "actions", 
    "clear", 
    "client", 
    "getItemByName", 
    "getItemByType", 
    "getProxyItemByType", 
    "invoke", 
    "isActive", 
    "items", 
    "marked", 
    "notID", 
    "order", 
    "proxyDataItems", 
    "showAll", 
    "showItem", 
    "ttl", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.provider._NotificationVO.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._NotificationVO.getItemByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._NotificationVO.getItemByType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._NotificationVO.getProxyItemByType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._NotificationVO.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionsNames", 
      "actorName"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._NotificationVO.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._NotificationVO.showAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._NotificationVO.showItem

- Kind: method
- Signature: (self, notID, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._NotificationVO.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_WGNCProvider__isEnabled", 
    "_WGNCProvider__makeAndShow", 
    "_WGNCProvider__nots", 
    "_WGNCProvider__onItemActionFired", 
    "_WGNCProvider__pending", 
    "clear", 
    "doAction", 
    "fromSection", 
    "fromXmlString", 
    "getMarkedNots", 
    "getNotItemByName", 
    "getNotItemByType", 
    "getNotMarkedNots", 
    "setEnabled", 
    "setNotsAsMarked", 
    "showNoMarkedNots", 
    "showNotItemByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.provider._WGNCProvider._WGNCProvider__makeAndShow

- Kind: method
- Signature: (self, notID, ttl, actionsHolder, guiItemsHolder, proxyDataHolder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "notID", 
      "ttl", 
      "actionsHolder", 
      "guiItemsHolder", 
      "proxyDataHolder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider._WGNCProvider__onItemActionFired

- Kind: method
- Signature: (self, notID, actionNames, actorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "notID", 
      "actionNames", 
      "actorName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "notID", 
      "actionsNames", 
      "actorName"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.fromSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.fromXmlString

- Kind: method
- Signature: (self, xmlString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlString"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.getMarkedNots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.getNotItemByName

- Kind: method
- Signature: (self, notID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.getNotItemByType

- Kind: method
- Signature: (self, notID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.getNotMarkedNots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.setNotsAsMarked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.showNoMarkedNots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider._WGNCProvider.showNotItemByName

- Kind: method
- Signature: (self, notID, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notID", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/provider.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider.fromSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/__init__.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.provider.fromString

- Kind: function
- Signature: (xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xml"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/xml/__init__.py", 
    "first_line": 79, 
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

- gui.wgnc.provider.ParseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.provider.ReprInjector — DECLARES_METHOD → gui.wgnc.provider.ReprInjector.simple (Runtime class dictionary)
- gui.wgnc.provider.ReprInjector — DECLARES_METHOD → gui.wgnc.provider.ReprInjector.withParent (Runtime class dictionary)
- gui.wgnc.provider.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.provider.ValidationError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.clear (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.getItemByName (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.getItemByType (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.getProxyItemByType (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.invoke (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.isActive (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.showAll (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.showItem (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — DECLARES_METHOD → gui.wgnc.provider._NotificationVO.validate (Runtime class dictionary)
- gui.wgnc.provider._NotificationVO — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider._WGNCProvider__makeAndShow (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider._WGNCProvider__onItemActionFired (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.clear (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.doAction (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.fromSection (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.fromXmlString (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.getMarkedNots (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.getNotItemByName (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.getNotItemByType (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.getNotMarkedNots (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.setEnabled (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.setNotsAsMarked (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.showNoMarkedNots (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — DECLARES_METHOD → gui.wgnc.provider._WGNCProvider.showNotItemByName (Runtime class dictionary)
- gui.wgnc.provider._WGNCProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.provider — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.wgnc.provider — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:45Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 32 relationships.
