# gui.Scaleform.framework.entities.BaseDAAPIModule runtime API

- Module: gui.Scaleform.framework.entities.BaseDAAPIModule
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:17Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.BaseDAAPIModule

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseDAAPIModule", 
    "BaseDAAPIModuleMeta", 
    "SoftException", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_destroy", 
    "_getPyReloading", 
    "_populate", 
    "_printOverrideError", 
    "app", 
    "setEnvironment", 
    "setFlashObject", 
    "setPyReloading"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._getPyReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._printOverrideError

- Kind: method
- Signature: (self, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setPyReloading

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta.as_populateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIModule._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta — INHERITS → gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._getPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._printOverrideError (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setEnvironment (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setFlashObject (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.app (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIModule.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIModule — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.BaseDAAPIModule — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:17Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
