# gui.impl.lobby.mode_selector.items.spec_mode_selector_item runtime API

- Module: gui.impl.lobby.mode_selector.items.spec_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:19Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AutoInvitesRequester", 
    "IGuiLoader", 
    "ModeSelectorLegacyItem", 
    "R", 
    "SpecModeSelectorItem", 
    "backport", 
    "dependency", 
    "first", 
    "operator"
  ]
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AutoInvitesRequester__fetchList", 
    "_AutoInvitesRequester__pe_onPrbAutoInvitesChanged", 
    "getItem", 
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester._AutoInvitesRequester__fetchList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester._AutoInvitesRequester__pe_onPrbAutoInvitesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester.getItem

- Kind: method
- Signature: (self, prbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SpecModeSelectorItem__guiLoader", 
    "_SpecModeSelectorItem__onListReceived", 
    "_SpecModeSelectorItem__requester", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_onDisposing", 
    "_onInitializing", 
    "handleClick"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem._SpecModeSelectorItem__onListReceived

- Kind: method
- Signature: (self, sessions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/spec_mode_selector_item.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.spec_mode_selector_item.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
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

- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester._AutoInvitesRequester__fetchList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester._AutoInvitesRequester__pe_onPrbAutoInvitesChanged (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester.getItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester.request (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester.start (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester.stop (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.AutoInvitesRequester — INHERITS → gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem._SpecModeSelectorItem__onListReceived (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item.SpecModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.spec_mode_selector_item — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:19Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 36 relationships.
