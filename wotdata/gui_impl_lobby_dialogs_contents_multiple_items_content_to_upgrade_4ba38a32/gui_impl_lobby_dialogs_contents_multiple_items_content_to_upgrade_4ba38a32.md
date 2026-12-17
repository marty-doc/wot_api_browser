# gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade runtime API

- Module: gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:29Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ConfirmedItemsToUpgradePacker", 
    "MultipleItemsContent", 
    "MultipleItemsContentToUpgrade", 
    "typing"
  ]
}

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getItemClass"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_items_packer.ConfirmedItemsPacker"
  ]
}

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker._getItemClass

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_items_packer.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_confirmedItemsPacker", 
    "_determineItemsType", 
    "_fillItems", 
    "_items", 
    "_itemsType", 
    "onLoading"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent._determineItemsType

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent._fillItems

- Kind: method
- Signature: (self, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/multiple_items_content.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContentToUpgrade

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker._getItemClass (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.ConfirmedItemsToUpgradePacker — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_items_packer.ConfirmedItemsPacker (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContentToUpgrade — INHERITS → gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent._determineItemsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade.MultipleItemsContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content_to_upgrade — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:29Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
