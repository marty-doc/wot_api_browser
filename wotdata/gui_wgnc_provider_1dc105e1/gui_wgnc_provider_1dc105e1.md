# gui.wgnc.provider runtime API

- Module: gui.wgnc.provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:09Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.wgnc.provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "callable": true
}

### gui.wgnc.provider.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.provider.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.provider.ParseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.wgnc.provider.ReprInjector"
}

### gui.wgnc.provider.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider.ReprInjector"
}

### gui.wgnc.provider.ValidationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 23, 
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
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._NotificationVO.getItemByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._NotificationVO.getItemByType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._NotificationVO.getProxyItemByType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._NotificationVO.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._NotificationVO.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._NotificationVO.showAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._NotificationVO.showItem

- Kind: method
- Signature: (self, notID, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._NotificationVO.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._NotificationVO"
}

### gui.wgnc.provider._WGNCProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider._WGNCProvider__onItemActionFired

- Kind: method
- Signature: (self, notID, actionNames, actorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.fromSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.fromXmlString

- Kind: method
- Signature: (self, xmlString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.getMarkedNots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.getNotItemByName

- Kind: method
- Signature: (self, notID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.getNotItemByType

- Kind: method
- Signature: (self, notID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.getNotMarkedNots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.setNotsAsMarked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.showNoMarkedNots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider._WGNCProvider.showNotItemByName

- Kind: method
- Signature: (self, notID, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.provider._WGNCProvider"
}

### gui.wgnc.provider.fromSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.provider.fromString

- Kind: function
- Signature: (xml)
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

- 2026-12-13T12:31:09Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 32 relationships.
