# open_bundle.gui.impl.lobby.main_view runtime API

- Module: open_bundle.gui.impl.lobby.main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:27Z
- Symbols: 259
- Resources: 0

## Runtime symbols

### open_bundle.gui.impl.lobby.main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "AttachmentsPreviewFeature", 
    "CellModel", 
    "Currency", 
    "Enum", 
    "FixedRewardsTooltip", 
    "GUI_ITEM_TYPE", 
    "IAchievements20EarningController", 
    "ICustomizationService", 
    "IItemsCache", 
    "IOpenBundleController", 
    "ISoundEventChecker", 
    "MainView", 
    "MainViewModel", 
    "Money", 
    "OPEN_BUNDLE_SOUND_SPACE", 
    "ProcessNextStepProcessor", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "_CellState", 
    "absolute_import", 
    "adisp_process", 
    "args2params", 
    "composeBonuses", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "division", 
    "first", 
    "g_messengerEvents", 
    "getVehicleCDForStyle", 
    "hideInvisible", 
    "packBonusModelAndTooltipData", 
    "partial", 
    "replaceNoneKwargsModel", 
    "round", 
    "selectVehicleInHangar", 
    "setEntryPointShown", 
    "showAttachmentsSetPreview", 
    "showBuyGoldForBundle", 
    "showHangar", 
    "showStylePreview", 
    "showVehicleHubOverview", 
    "sortBonuses", 
    "time_utils", 
    "viewvalues"
  ]
}

### open_bundle.gui.impl.lobby.main_view.AttachmentsPreviewFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_PASS", 
    "CHALLENGES", 
    "OPEN_BUNDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### open_bundle.gui.impl.lobby.main_view.CellModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "coordinates", 
    "getBonuses", 
    "getBonusesType", 
    "getCoordinatesType", 
    "getIsRare", 
    "getName", 
    "getProbability", 
    "getState", 
    "getTemplate", 
    "setBonuses", 
    "setIsRare", 
    "setName", 
    "setProbability", 
    "setState", 
    "setTemplate"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### open_bundle.gui.impl.lobby.main_view.CellModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.coordinates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel"
}

### open_bundle.gui.impl.lobby.main_view.CellModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.getCoordinatesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.getIsRare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.getTemplate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.setIsRare

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.CellModel.setTemplate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.CellModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/cell_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### open_bundle.gui.impl.lobby.main_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.impl.lobby.main_view.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FixedRewardsTooltip__fillBonuses", 
    "_FixedRewardsTooltip__fillStepsFixedRewards", 
    "_FixedRewardsTooltip__openBundle", 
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

### open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip._FixedRewardsTooltip__fillBonuses

- Kind: method
- Signature: (self, stepModel, stepInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepModel", 
      "stepInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/tooltips/fixed_rewards_tooltip.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip._FixedRewardsTooltip__fillStepsFixedRewards

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/tooltips/fixed_rewards_tooltip.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/tooltips/fixed_rewards_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip"
}

### open_bundle.gui.impl.lobby.main_view.GUI_ITEM_TYPE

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

### open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService"
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService"
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IItemsCache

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

### open_bundle.gui.impl.lobby.main_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IItemsCache"
}

### open_bundle.gui.impl.lobby.main_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IItemsCache", 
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

### open_bundle.gui.impl.lobby.main_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IItemsCache", 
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

### open_bundle.gui.impl.lobby.main_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IItemsCache"
}

### open_bundle.gui.impl.lobby.main_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IItemsCache", 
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

### open_bundle.gui.impl.lobby.main_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IItemsCache", 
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

### open_bundle.gui.impl.lobby.main_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IItemsCache"
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ISoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.impl.lobby.main_view.ISoundEventChecker.lockPlayingSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ISoundEventChecker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ISoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ISoundEventChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__achievements", 
    "_MainView__calculateProbability", 
    "_MainView__customization", 
    "_MainView__fillBonuses", 
    "_MainView__fillCellBonusInfo", 
    "_MainView__fillCellCoordinates", 
    "_MainView__fillCells", 
    "_MainView__fillFixedReward", 
    "_MainView__fillMainInfo", 
    "_MainView__fillPrice", 
    "_MainView__getCellState", 
    "_MainView__getCurrentStep", 
    "_MainView__getNextStepNumber", 
    "_MainView__isEnoughMoney", 
    "_MainView__itemsCache", 
    "_MainView__lockSpoilerMessages", 
    "_MainView__makeNotificationLockKey", 
    "_MainView__onItemShown", 
    "_MainView__onSettingsChanged", 
    "_MainView__openBundle", 
    "_MainView__processNextStep", 
    "_MainView__selectVehicle", 
    "_MainView__setInterruption", 
    "_MainView__showPreview", 
    "_MainView__soundEventChecker", 
    "_MainView__unlockMessages", 
    "_MainView__unlockSpoilers", 
    "_MainView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__calculateProbability

- Kind: method
- Signature: (self, cellName, defaultProbability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cellName", 
      "defaultProbability"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillBonuses

- Kind: method
- Signature: (self, cellModel, cellBonusInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cellModel", 
      "cellBonusInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillCellBonusInfo

- Kind: method
- Signature: (self, cellModel, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cellModel", 
      "cellName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillCellCoordinates

- Kind: method
- Signature: (self, cellModel, cell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cellModel", 
      "cell"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillCells

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillFixedReward

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillMainInfo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillPrice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__getCellState

- Kind: method
- Signature: (self, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cellName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__getCurrentStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__getNextStepNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__isEnoughMoney

- Kind: method
- Signature: (self, stepPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepPrice"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__lockSpoilerMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__onItemShown

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__onSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__processNextStep

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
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

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__selectVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__setInterruption

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInterruption"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__showPreview

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__unlockMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__unlockSpoilers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._MainView__updateModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView._onLoading

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/decorators.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/main_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainView"
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getBundleType", 
    "getCells", 
    "getCellsType", 
    "getFinishTime", 
    "getFixedReward", 
    "getFixedRewardType", 
    "getIsInterrupted", 
    "getStartTime", 
    "getStepPriceType", 
    "onItemShown", 
    "play", 
    "resetInterruption", 
    "setBundleType", 
    "setCells", 
    "setFinishTime", 
    "setFixedReward", 
    "setIsInterrupted", 
    "setStartTime", 
    "showPreview", 
    "stepPrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getBundleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getCells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getCellsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getFixedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getFixedRewardType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getIsInterrupted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.getStepPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.setBundleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.setCells

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.setFinishTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.setFixedReward

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.setIsInterrupted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.setStartTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/main_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.MainViewModel.stepPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.MainViewModel"
}

### open_bundle.gui.impl.lobby.main_view.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.impl.lobby.main_view.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money"
}

### open_bundle.gui.impl.lobby.main_view.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money"
}

### open_bundle.gui.impl.lobby.main_view.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money"
}

### open_bundle.gui.impl.lobby.main_view.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money"
}

### open_bundle.gui.impl.lobby.main_view.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money"
}

### open_bundle.gui.impl.lobby.main_view.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money"
}

### open_bundle.gui.impl.lobby.main_view.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money"
}

### open_bundle.gui.impl.lobby.main_view.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.OPEN_BUNDLE_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ProcessNextStepProcessor__achievements", 
    "_ProcessNextStepProcessor__getCompensationValue", 
    "_ProcessNextStepProcessor__giuLoader", 
    "_ProcessNextStepProcessor__openBundle", 
    "_ProcessNextStepProcessor__preformatCompensationValue", 
    "_ProcessNextStepProcessor__pushCommonNotification", 
    "_ProcessNextStepProcessor__pushUnicNotification", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._ProcessNextStepProcessor__getCompensationValue

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._ProcessNextStepProcessor__preformatCompensationValue

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._ProcessNextStepProcessor__pushCommonNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "cellRewards"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._ProcessNextStepProcessor__pushUnicNotification

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### open_bundle.gui.impl.lobby.main_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.ViewImpl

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

### open_bundle.gui.impl.lobby.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewImpl", 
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

### open_bundle.gui.impl.lobby.main_view.ViewSettings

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

### open_bundle.gui.impl.lobby.main_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewSettings", 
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

### open_bundle.gui.impl.lobby.main_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewSettings"
}

### open_bundle.gui.impl.lobby.main_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewSettings"
}

### open_bundle.gui.impl.lobby.main_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewSettings"
}

### open_bundle.gui.impl.lobby.main_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewSettings"
}

### open_bundle.gui.impl.lobby.main_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.main_view.ViewSettings"
}

### open_bundle.gui.impl.lobby.main_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### open_bundle.gui.impl.lobby.main_view._CellState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AVAILABLE", 
    "NEWLY_RECEIVED", 
    "RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### open_bundle.gui.impl.lobby.main_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.composeBonuses

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.createTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/decorators.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.first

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

### open_bundle.gui.impl.lobby.main_view.getVehicleCDForStyle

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

### open_bundle.gui.impl.lobby.main_view.hideInvisible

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

### open_bundle.gui.impl.lobby.main_view.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_packers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.impl.lobby.main_view.replaceNoneKwargsModel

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "ndigits"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.selectVehicleInHangar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemCD", 
      "loadHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.setEntryPointShown

- Kind: function
- Signature: (bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/account_settings.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.showAttachmentsSetPreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "setTokenID", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 3204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.showBuyGoldForBundle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fullPrice", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shop.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.showStylePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehCD", 
      "style", 
      "descr", 
      "backCallback"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.main_view.showVehicleHubOverview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "intCD", 
      "vehicleStrCD", 
      "style", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.main_view.sortBonuses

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

### open_bundle.gui.impl.lobby.main_view.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.gui.impl.lobby.main_view.AttachmentsPreviewFeature — INHERITS → enum.Enum (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.getBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.getBonusesType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.getCoordinatesType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.getIsRare (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.getName (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.getProbability (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.getState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.getTemplate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.setBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.setIsRare (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.setName (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.setProbability (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.setState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.CellModel.setTemplate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.CellModel — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.CellModel.coordinates (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.CellModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.Currency — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Currency.convertExternal (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Currency — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Currency.currencyExternalName (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Currency — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Currency.currencyInternalName (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.Enum — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Enum._convert (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip._FixedRewardsTooltip__fillBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip._FixedRewardsTooltip__fillStepsFixedRewards (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.FixedRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController.pause (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController.resume (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IAchievements20EarningController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.buyItems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.closeCustomization (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.createCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.destroyCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.fini (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getAnchorParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCamouflages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getHightlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getItemByCD (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getItemByID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getItems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getPaints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getSelectionMode (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getStyles (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.highlightRegions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.init (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.isRegionSelected (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.resetHighlighting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.selectRegions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.sellItem (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.setDOFenabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.setDOFparams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.showCustomization (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.startHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.stopHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.ICustomizationService.isOver3dScene (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.IItemsCache — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IItemsCache.fini (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IItemsCache — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IItemsCache.init (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IItemsCache — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IItemsCache.onDisconnected (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IItemsCache — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IItemsCache.update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IItemsCache — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.IItemsCache — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.IItemsCache.items (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.IItemsCache — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.IItemsCache.waitForSync (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ISoundEventChecker — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ISoundEventChecker — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ISoundEventChecker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getCellsType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getFinishTime (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getFixedReward (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getFixedRewardType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getIsInterrupted (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getStartTime (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.getStepPriceType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.setBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.setCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.setFinishTime (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.setFixedReward (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.setIsInterrupted (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainViewModel.setStartTime (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.MainViewModel.stepPrice (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.MainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__calculateProbability (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillCellCoordinates (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillFixedReward (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillMainInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__fillPrice (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__getCellState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__getCurrentStep (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__getNextStepNumber (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__isEnoughMoney (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__lockSpoilerMessages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__makeNotificationLockKey (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__onItemShown (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__onSettingsChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__processNextStep (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__selectVehicle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__setInterruption (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__showPreview (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__unlockMessages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__unlockSpoilers (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._MainView__updateModel (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._getCallbacks (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView.createToolTip (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.MainView.getTooltipData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.MainView — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.MainView.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.MainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money._Money__convert (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money._copy (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money._setValue (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.apply (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.copy (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.exchange (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.extractMoneyDict (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.get (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.getCurrency (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.getNegative (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.getPositive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.getSetCurrencies (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.getShortage (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.getSignValue (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.hasMoney (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.isCompound (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.isCurrencyDefined (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.isDefined (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.isSet (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.items (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.iterallitems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.iteritems (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.makeFrom (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.makeFromMoneyTuple (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.makeMoney (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.replace (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.replaceAll (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.toAbs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.toDict (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.toDictsList (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.toMoneyTuple (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.toNonNegative (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.Money.toSignDict (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.Money.bpcoin (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.Money.credits (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.Money.crystal (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.Money.currencies (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.Money.equipCoin (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.Money.eventCoin (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.Money — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.Money.gold (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._ProcessNextStepProcessor__getCompensationValue (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._ProcessNextStepProcessor__preformatCompensationValue (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._ProcessNextStepProcessor__pushCommonNotification (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._ProcessNextStepProcessor__pushUnicNotification (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._errorHandler (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._request (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor._successHandler (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ProcessNextStepProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ViewFlags — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewFlags.getViewType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl.createPopOver (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl.createToolTip (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ViewSettings — DECLARES_METHOD → open_bundle.gui.impl.lobby.main_view.ViewSettings.clear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.main_view.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.ViewSettings.flags (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.ViewSettings.layoutID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.ViewSettings.model (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.ViewSettings.proxy (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.ViewSettings — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.main_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view._CellState — INHERITS → __builtin__.str (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view._CellState — INHERITS → enum.Enum (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.main_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- open_bundle.gui.impl.lobby.main_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.main_view — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:27Z | runtime_introspection | Read-only REPL inventory: 259 symbols and 243 relationships.
