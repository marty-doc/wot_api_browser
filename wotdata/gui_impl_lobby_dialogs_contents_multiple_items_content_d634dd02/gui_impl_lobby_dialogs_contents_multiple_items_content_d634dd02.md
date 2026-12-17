# gui.impl.lobby.dialogs.contents.multiple_items_content runtime API

- Module: gui.impl.lobby.dialogs.contents.multiple_items_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:28Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.contents.multiple_items_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BaseSubModelView", 
    "ConfirmedItemsPacker", 
    "FittingTypes", 
    "GUI_ITEM_TYPE", 
    "MultipleItemsContent", 
    "typing"
  ]
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/base_sub_model_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getItemClass", 
    "packItems", 
    "packItemsType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker._getItemClass

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_items_packer.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker.packItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "items", 
      "filterFunc", 
      "sortFunction"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_items_packer.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker.packItemsType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "items", 
      "typesToCombine"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_items_packer.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.FittingTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "EQUIPMENT", 
    "MODULE", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "POST_PROGRESSION_MODIFICATION", 
    "POST_PROGRESSION_PAIR_MODIFICATION", 
    "SHELL", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.FittingTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.FittingTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/fitting_types.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent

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

### gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent._determineItemsType

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent", 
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

### gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent._fillItems

- Kind: method
- Signature: (self, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent", 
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

### gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content.BaseSubModelView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker._getItemClass (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker.packItems (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker.packItemsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.ConfirmedItemsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content.FittingTypes — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.FittingTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.FittingTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent._determineItemsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent._fillItems (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.multiple_items_content.MultipleItemsContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.multiple_items_content — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:28Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 21 relationships.
