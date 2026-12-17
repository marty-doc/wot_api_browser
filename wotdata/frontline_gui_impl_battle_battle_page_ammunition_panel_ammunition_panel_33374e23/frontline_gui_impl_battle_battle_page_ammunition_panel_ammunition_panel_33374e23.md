# frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel runtime API

- Module: frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:09Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BaseAmmunitionPanel", 
    "FLRespawnAmmunitionGroupsController", 
    "FLRespawnAmmunitionPanel", 
    "absolute_import"
  ]
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_controller", 
    "_createAmmunitionGroupsController", 
    "_ctx", 
    "_updateSwitchingProgress", 
    "_vehicle", 
    "changeSelectedSection", 
    "finalize", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "isNewSetupLayoutIndexValid", 
    "onLoading", 
    "update", 
    "updateSection", 
    "updateSectionsWithKeySettings", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._updateSwitchingProgress

- Kind: method
- Signature: (self, isInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.changeSelectedSection

- Kind: method
- Signature: (self, selectedSection, selectedSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedSection", 
      "selectedSlot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid

- Kind: method
- Signature: (self, hudGroupID, newLayoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hudGroupID", 
      "newLayoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "fullUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSectionsWithKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/base.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FLRespawnAmmunitionGroupsController__sessionProvider", 
    "_getGroups"
  ], 
  "bases": [
    "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
  ]
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/ammunition_panel/ammunition_panel.py", 
    "first_line": 9, 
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

- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._updateSwitchingProgress (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.changeSelectedSection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.finalize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getGroupIdBySection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getSectionsByGroup (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.onLoading (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.update (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSectionsWithKeySettings (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.viewModel (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController — INHERITS → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel — INHERITS → gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:09Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
