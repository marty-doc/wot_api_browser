# comp7_light.gui.impl.lobby.season_modifier_presenter runtime API

- Module: comp7_light.gui.impl.lobby.season_modifier_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:18Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.season_modifier_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMP7_LIGHT_SEASON_MODIFIERS_DOMAIN", 
    "Comp7LightModifiersDomainTooltipView", 
    "IComp7LightController", 
    "R", 
    "SeasonModifierModel", 
    "SeasonModifierPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.COMP7_LIGHT_SEASON_MODIFIERS_DOMAIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightModifiersDomainTooltipView__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView"
  ]
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/comp7_light_modifiers_domain_tooltip_view.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getEnabled", 
    "setEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/season_modifier_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/season_modifier_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/season_modifier_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SeasonModifierPresenter__comp7LightController", 
    "_SeasonModifierPresenter__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._SeasonModifierPresenter__updateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/season_modifier_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/season_modifier_presenter.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/season_modifier_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/season_modifier_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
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

- comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.Comp7LightModifiersDomainTooltipView — INHERITS → battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel.getEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._SeasonModifierPresenter__updateData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.SeasonModifierPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.season_modifier_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.season_modifier_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:18Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 57 relationships.
