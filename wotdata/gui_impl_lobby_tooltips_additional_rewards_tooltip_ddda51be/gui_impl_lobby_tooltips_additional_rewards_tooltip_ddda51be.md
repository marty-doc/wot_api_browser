# gui.impl.lobby.tooltips.additional_rewards_tooltip runtime API

- Module: gui.impl.lobby.tooltips.additional_rewards_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:58Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tooltips.additional_rewards_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AdditionalBattlePassRewardsTooltip", 
    "AdditionalRewardsTooltip", 
    "AdditionalRewardsTooltipModel", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IconBonusModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "fillViewModelsArray"
  ]
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip._onLoading

- Kind: method
- Signature: (self, packedBonuses, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedBonuses"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip"
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip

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
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusModels", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "packedBonuses", 
      "showCount"
    ], 
    "code_flags": 79, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip"
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBonus", 
    "getBonusType", 
    "getDescription", 
    "getDescriptionCount", 
    "getHeaderCount", 
    "getHeaderText", 
    "setBonus", 
    "setDescription", 
    "setDescriptionCount", 
    "setHeaderCount", 
    "setHeaderText"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getDescriptionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getHeaderCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setDescriptionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setHeaderCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setHeaderText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.GUI_ITEM_TYPE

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

### gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings"
}

### gui.impl.lobby.tooltips.additional_rewards_tooltip.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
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

- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalBattlePassRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getBonus (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getBonusType (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getDescriptionCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.getHeaderText (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setBonus (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setDescriptionCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setHeaderCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel.setHeaderText (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.additional_rewards_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:58Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 52 relationships.
