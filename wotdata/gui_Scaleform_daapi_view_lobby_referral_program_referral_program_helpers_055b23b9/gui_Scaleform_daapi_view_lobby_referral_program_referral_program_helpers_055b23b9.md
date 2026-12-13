# gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers runtime API

- Module: gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:41Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IItemsCache", 
    "RECRUITER_SPA_ID_ATTR", 
    "_getUrl", 
    "absolute_import", 
    "dependency", 
    "getObtainVehicleURL", 
    "getReferralProgramURL", 
    "isCurrentUserRecruit"
  ]
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.RECRUITER_SPA_ID_ATTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers._getUrl

- Kind: function
- Signature: (urlName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.getObtainVehicleURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.getReferralProgramURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.isCurrentUserRecruit

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:41Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 10 relationships.
