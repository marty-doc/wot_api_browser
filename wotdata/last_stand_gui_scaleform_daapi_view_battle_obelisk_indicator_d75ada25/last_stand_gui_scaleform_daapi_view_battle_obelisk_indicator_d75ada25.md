# last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:56Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IItemsCache", 
    "LSObeliskIndicator", 
    "LSObeliskInfoComponent", 
    "ObeliskInfoStates", 
    "ObeliskMeta", 
    "absolute_import", 
    "dependency"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache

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

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache", 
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

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache", 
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

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache", 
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

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache", 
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

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LSObeliskIndicator__itemsCache", 
    "_dispose", 
    "_onObeliskObserved", 
    "_onStateChange", 
    "_populate"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/obelisk_indicator.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._onObeliskObserved

- Kind: method
- Signature: (self, obeliskIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obeliskIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/obelisk_indicator.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._onStateChange

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/obelisk_indicator.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/obelisk_indicator.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAvatarReady", 
    "getInstance", 
    "onDamageReceived", 
    "onDeath", 
    "onDestroy", 
    "set_isPresent", 
    "set_observedObeliskCD"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSObeliskInfoComponent.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSObeliskInfoComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSObeliskInfoComponent.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDeath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSObeliskInfoComponent.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSObeliskInfoComponent.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.set_isPresent

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSObeliskInfoComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.set_observedObeliskCD

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSObeliskInfoComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskInfoStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEATH", 
    "HIDE", 
    "HIT", 
    "SHOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setNameS", 
    "as_setStateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta.as_setNameS

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ObeliskMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta.as_setStateS

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ObeliskMeta.py", 
    "first_line": 11, 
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

- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._onObeliskObserved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._onStateChange (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator — INHERITS → last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDamageReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDeath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.set_isPresent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.set_observedObeliskCD (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskInfoStates — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta.as_setNameS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta.as_setStateS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:56Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 26 relationships.
