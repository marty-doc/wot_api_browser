# frontline.gui.impl.lobby.presenters.frontline_ability_presenter runtime API

- Module: frontline.gui.impl.lobby.presenters.frontline_ability_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:23Z
- Symbols: 322
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AbilitiesTemplates", 
    "AmmunitionPanelConstants", 
    "Array", 
    "BaseSetupModel", 
    "BaseVehSectionContext", 
    "BattleAbilitiesSetupModel", 
    "BattleAbilityDetails", 
    "BattleAbilityLevelModel", 
    "BattleAbilityLevelParamModel", 
    "BattleAbilityProvider", 
    "CATEGORIES_ORDER", 
    "EpicBattleTabs", 
    "EpicMetaGameSkill", 
    "FrontlineAbilityPresenter", 
    "FrontlineConst", 
    "FrontlineInteractor", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "KeyboardSetting", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "R", 
    "SkillOrderTooltip", 
    "SoundGroups", 
    "TEMPLATES", 
    "TankSetupSoundEvents", 
    "absolute_import", 
    "await_callback", 
    "dependency", 
    "g_currentVehicle", 
    "getFrontlineState", 
    "getSkillParams", 
    "typing", 
    "viewitems", 
    "wg_async"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "default", 
    "meters", 
    "percents", 
    "percentsBySecond", 
    "seconds", 
    "skillParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.default

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.meters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.percents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.percentsBySecond

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.seconds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.skillParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "NO_GROUP", 
    "OPTIONAL_DEVICES_AND_BOOSTERS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_constants.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BaseVehSectionContext__slotID", 
    "slotID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext.slotID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "details", 
    "getCategoriesOrder", 
    "getCategoriesOrderType", 
    "getDetailsType", 
    "getIsTypeSelected", 
    "getKeyNames", 
    "getKeyNamesType", 
    "getModeState", 
    "getPointsAmount", 
    "getSlots", 
    "getSlotsType", 
    "getTotalPurchasePrice", 
    "getVehicleType", 
    "onApplyToTypeChanged", 
    "onCurrentAbilityLevelChanged", 
    "setCategoriesOrder", 
    "setIsTypeSelected", 
    "setKeyNames", 
    "setModeState", 
    "setPointsAmount", 
    "setSlots", 
    "setTotalPurchasePrice", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.details

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getCategoriesOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getCategoriesOrderType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getDetailsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getIsTypeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getKeyNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getKeyNamesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getPointsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getTotalPurchasePrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setCategoriesOrder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setIsTypeSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setKeyNames

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setModeState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setPointsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setTotalPurchasePrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_abilities_setup_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getDescription", 
    "getIntCD", 
    "getIsActivated", 
    "getLevelInfos", 
    "getLevelInfosType", 
    "getName", 
    "getSelectedLevel", 
    "setCategory", 
    "setDescription", 
    "setIntCD", 
    "setIsActivated", 
    "setLevelInfos", 
    "setName", 
    "setSelectedLevel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getIsActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getLevelInfos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getLevelInfosType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setIsActivated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setLevelInfos

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setSelectedLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_details.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getParams", 
    "getParamsType", 
    "setId", 
    "setParams"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getParamsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.setParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getName", 
    "getSign", 
    "getValue", 
    "getValueTemplate", 
    "setId", 
    "setName", 
    "setSign", 
    "setValue", 
    "setValueTemplate"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getSign

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getValueTemplate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setSign

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setValueTemplate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/loadout/battle_ability_level_param_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleAbilityProvider__epicMetaGameCtrl", 
    "_BattleAbilityProvider__sessionProvider", 
    "_fillStatus", 
    "_getCategoryRank", 
    "_getCriteria", 
    "_getEpicSkills", 
    "_getItemTypeID", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "getItemsList", 
    "updateArray", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._fillStatus

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getCategoryRank

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getItemTypeID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.fillArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "array", 
      "ctx", 
      "itemFilter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.updateArray

- Kind: method
- Signature: (self, array, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "array", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "item", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicBattleTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ABILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "epicMetaGameCtrl", 
    "getSkillInfo", 
    "isActivated", 
    "levels", 
    "maxLvl", 
    "price", 
    "skillID", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.getSkillInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/epic_meta_game_ctrl.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.isActivated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_FrontlineAbilityPresenter__applyAbilitiesToTypeSettings", 
    "_FrontlineAbilityPresenter__epicController", 
    "_FrontlineAbilityPresenter__fillDetailsSkillLevels", 
    "_FrontlineAbilityPresenter__getCurrentLayoutItem", 
    "_FrontlineAbilityPresenter__itemsCache", 
    "_FrontlineAbilityPresenter__onApplyToTypeChanged", 
    "_FrontlineAbilityPresenter__onBattleAbilitiesUpdated", 
    "_FrontlineAbilityPresenter__onChangedVehicle", 
    "_FrontlineAbilityPresenter__onCurrentAbilityLevelChanged", 
    "_FrontlineAbilityPresenter__onDealCancelled", 
    "_FrontlineAbilityPresenter__onEpicUpdated", 
    "_FrontlineAbilityPresenter__onGameModeStatusChange", 
    "_FrontlineAbilityPresenter__updateDetails", 
    "_FrontlineAbilityPresenter__updateProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getEvents", 
    "_getKeySettings", 
    "_getSlotIdxByCategory", 
    "_onAdd", 
    "_onRevertItem", 
    "_onSlotSelected", 
    "_revertItem", 
    "_selectItem", 
    "_update", 
    "_updateModel", 
    "_vehicle", 
    "createSlotActions", 
    "createToolTipContent", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__applyAbilitiesToTypeSettings

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__fillDetailsSkillLevels

- Kind: method
- Signature: (self, levels, skillData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "levels", 
      "skillData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__getCurrentLayoutItem

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onApplyToTypeChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onBattleAbilitiesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onChangedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onCurrentAbilityLevelChanged

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onDealCancelled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onEpicUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onGameModeStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getSlotIdxByCategory

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onSlotSelected

- Kind: method
- Signature: (self, slotIndex, sectionName, sectionSwitched)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "sectionName", 
      "sectionSwitched"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._selectItem

- Kind: method
- Signature: (self, slotID, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_ability_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE_ABILITIES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_const.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_FrontlineInteractor__epicController", 
    "_checkboxState", 
    "_createAutoRenewal", 
    "applyAutoRenewal", 
    "applyQuit", 
    "confirm", 
    "getChangedList", 
    "getCheckboxState", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getPendingPurchaseSkillIds", 
    "getSetupLayout", 
    "revert", 
    "setCheckboxState", 
    "showExitConfirmDialog", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.applyAutoRenewal

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getCheckboxState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getPendingPurchaseSkillIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.setCheckboxState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "onlyInstalled"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/interactor.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.GUI_ITEM_TYPE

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

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache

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

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache", 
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

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache", 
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

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache", 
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

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache", 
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

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_get", 
    "_getDefault", 
    "_set", 
    "app", 
    "getCurrentMapping", 
    "getDefaultValue", 
    "getKeyName", 
    "setSystemValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.ControlSetting"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._getDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getCurrentMapping

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getKeyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.setSystemValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "setInteractingItem", 
    "updateDataProviderItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.setInteractingItem

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.updateDataProviderItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_LoadoutPresenterBase__clearInteractor", 
    "_LoadoutPresenterBase__confirmDialogInShowing", 
    "_LoadoutPresenterBase__gui", 
    "_LoadoutPresenterBase__itemsCache", 
    "_LoadoutPresenterBase__loadoutController", 
    "_LoadoutPresenterBase__onAcceptComplete", 
    "_LoadoutPresenterBase__onApply", 
    "_LoadoutPresenterBase__onAutoRenewalChanged", 
    "_LoadoutPresenterBase__onCacheResync", 
    "_LoadoutPresenterBase__onDealCancelled", 
    "_LoadoutPresenterBase__onDealConfirmed", 
    "_LoadoutPresenterBase__onItemUpdated", 
    "_LoadoutPresenterBase__onResetItem", 
    "_LoadoutPresenterBase__onSelectItem", 
    "_LoadoutPresenterBase__onSettingsApplied", 
    "_LoadoutPresenterBase__onShowItemInfo", 
    "_LoadoutPresenterBase__onSpecializationSelect", 
    "_LoadoutPresenterBase__onUpdateFromItem", 
    "_LoadoutPresenterBase__settingsCore", 
    "_LoadoutPresenterBase__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_finalize", 
    "_getCallbacks", 
    "_getDealPanel", 
    "_getEvents", 
    "_interactor", 
    "_onCurrencyUpdate", 
    "_onDragAndDropSlots", 
    "_onLoading", 
    "_onRevert", 
    "_onRevertItem", 
    "_onSlotAction", 
    "_onSlotSelected", 
    "_onSwapSlots", 
    "_revertItem", 
    "_selectItem", 
    "_swapSlots", 
    "_updateDealPanel", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "skipDialog"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onCurrencyUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onDragAndDropSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onRevert

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSlotSelected

- Kind: method
- Signature: (self, slotIndex, sectionName, sectionSwitched)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotIndex", 
      "sectionName", 
      "sectionSwitched"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._selectItem

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._swapSlots

- Kind: method
- Signature: (self, leftID, rightID, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID", 
      "actionType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateInteractor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.SkillOrderTooltip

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
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.TEMPLATES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_AbilitiesTemplates__templateDir", 
      "type": "_wulf.ResAccessor"
    }
  ], 
  "class": "frontline.gui.frontline_helpers.AbilitiesTemplates"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.TankSetupSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.getFrontlineState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.getSkillParams

- Kind: function
- Signature: (skillLevelData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skillLevelData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.frontline_ability_presenter.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.default (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.meters (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.percents (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.percentsBySecond (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.seconds (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates.skillParams (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AbilitiesTemplates — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.AmmunitionPanelConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addArray (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addBool (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addMap (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addReal (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addResource (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addString (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.addViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.invalidate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.remove (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.removeValues (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.reserve (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setArray (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setBool (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setMap (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setReal (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setResource (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setString (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.setViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array.transaction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getFilterType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSlotsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.getTabsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.setSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.dealPanel (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.filter (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel.tabs (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext.slotID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BaseVehSectionContext — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getCategoriesOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getCategoriesOrderType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getDetailsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getIsTypeSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getKeyNames (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getKeyNamesType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getModeState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getPointsAmount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getSlotsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getTotalPurchasePrice (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.getVehicleType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setCategoriesOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setIsTypeSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setKeyNames (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setModeState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setPointsAmount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setTotalPurchasePrice (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.setVehicleType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel.details (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilitiesSetupModel — INHERITS → gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getIntCD (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getIsActivated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getLevelInfos (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getLevelInfosType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.getSelectedLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setIntCD (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setIsActivated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setLevelInfos (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails.setSelectedLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityDetails — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getParams (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.getParamsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.setId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel.setParams (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getSign (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.getValueTemplate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setSign (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel.setValueTemplate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityLevelParamModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._fillStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getCategoryRank (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider._getItemTypeID (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.createSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.fillArray (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.getItemViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.getItemsList (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.updateArray (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider.updateSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.BattleAbilityProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicBattleTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.getSkillInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.category (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill.isActivated (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.EpicMetaGameSkill — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__applyAbilitiesToTypeSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__fillDetailsSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__getCurrentLayoutItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onApplyToTypeChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onBattleAbilitiesUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onChangedVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onCurrentAbilityLevelChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onDealCancelled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onEpicUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onGameModeStatusChange (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateDetails (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getKeySettings (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._getSlotIdxByCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onAdd (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onRevertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._onSlotSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._revertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._selectItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._update (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.createSlotActions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter.updateBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter._vehicle (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineAbilityPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineConst — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor._createAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.applyAutoRenewal (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.applyQuit (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.confirm (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getChangedList (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getCheckboxState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getCurrentLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getInstalledLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getPendingPurchaseSkillIds (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.getSetupLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.revert (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.setCheckboxState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.showExitConfirmDialog (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor.updateFrom (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.FrontlineInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.init (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.update (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.items (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._get (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._getDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting._set (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getCurrentMapping (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getDefaultValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.getKeyName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.setSystemValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting.app (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.KeyboardSetting — INHERITS → account_helpers.settings_core.options.ControlSetting (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutEntityProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase._interactor (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.LoadoutPresenterBase — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.SkillOrderTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter.TankSetupSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter — EXPOSES_RUNTIME_INSTANCE → frontline.gui.frontline_helpers.AbilitiesTemplates (Instance found in module global namespace)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter — IMPORTS → SoundGroups (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.frontline_ability_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:23Z | runtime_introspection | Read-only REPL inventory: 322 symbols and 321 relationships.
