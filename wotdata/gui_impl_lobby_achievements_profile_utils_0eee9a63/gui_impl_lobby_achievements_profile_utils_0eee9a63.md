# gui.impl.lobby.achievements.profile_utils runtime API

- Module: gui.impl.lobby.achievements.profile_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:17Z
- Symbols: 276
- Resources: 0

## Runtime symbols

### gui.impl.lobby.achievements.profile_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ACHIEVEMENT_SECTION", 
    "ACHIEVEMENT_SECTIONS_INDICES", 
    "AchievementCardModel", 
    "AchievementType", 
    "AdvancedAchievementHintChecker", 
    "AdvancedAchievementIconPosition", 
    "AdvancedAchievementIconSizeMap", 
    "AdvancedAchievementModel", 
    "AdvancedAchievementType", 
    "AdvancedAchievementsCustomizationsBonusPacker", 
    "AdvancedAchievementsDogTagsBonusPacker", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BigWorld", 
    "BonusUIPacker", 
    "BreadcrumbModel", 
    "CUSTOMIZATION_ACHIEVEMENTS_DEPENDENCIES", 
    "CatalogAnimatedDogTagTooltip", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "CustomizationBonusUIPacker", 
    "DateTimeFormatsEnum", 
    "DetailsModel", 
    "DogTagComponentsUIPacker", 
    "DogTagType", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "MAX_PERCENT_VALUE", 
    "ProgressType", 
    "R", 
    "RegularAchievement", 
    "RewardViewDogTagsBonusPacker", 
    "RewardViewRewardsModel", 
    "RewardsModel", 
    "SoftException", 
    "SteppedAchievement", 
    "SubcategoryAdvancedAchievementModel", 
    "TooltipData", 
    "VEHICLE_ACHIEVEMENTS_DEPENDENCIES", 
    "VirtualStepAchievement", 
    "_ACHIEVEMENT_TYPE_MAP", 
    "_receiveRating", 
    "adisp_process", 
    "backport", 
    "componentConfig", 
    "createAdvancedAchievementsCatalogInitAchievementIDs", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "fillAchievementCardModel", 
    "fillAdvancedAchievementModel", 
    "fillBreadcrumbModel", 
    "fillDetailsModel", 
    "fillSubcategoryAdvancedAchievementModel", 
    "first", 
    "formatPercent", 
    "getAchievementByID", 
    "getAdvancedAchievementsBonusPacker", 
    "getAdvancedAchievementsBonusPackersMap", 
    "getAllAchievements", 
    "getCoupledDogTagProgress", 
    "getDefaultBonusPackersMap", 
    "getFormattedValue", 
    "getIntegralFormat", 
    "getLayoutLength", 
    "getMasteryStatistic", 
    "getNationLessName", 
    "getNormalizedValue", 
    "getProfileCommonInfo", 
    "getRating", 
    "getRegionalDateTime", 
    "getRewardViewBonusPacker", 
    "getStagesOfWTR", 
    "getTrophiesData", 
    "getVehicleByName", 
    "isEditingEnabled", 
    "isLayoutEnabled", 
    "isSummaryEnabled", 
    "isWTREnabled", 
    "packBonusModelAndTooltipData", 
    "text_styles", 
    "typing", 
    "vehicles"
  ]
}

### gui.impl.lobby.achievements.profile_utils.ACHIEVEMENT_SECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIsProgressive", 
    "getIsResearchable", 
    "getIsSingleStage", 
    "getNewItemsCount", 
    "getSpecificItemIconName", 
    "getSpecificItemId", 
    "getSpecificItemLevel", 
    "getSpecificItemName", 
    "setIsProgressive", 
    "setIsResearchable", 
    "setIsSingleStage", 
    "setNewItemsCount", 
    "setSpecificItemIconName", 
    "setSpecificItemId", 
    "setSpecificItemLevel", 
    "setSpecificItemName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.details_model.DetailsModel"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsProgressive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsResearchable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsSingleStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getNewItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsProgressive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsResearchable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsSingleStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setNewItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AchievementCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AchievementType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CUMULATIVE", 
    "REGULAR", 
    "STEPPED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AdvancedAchievementHintChecker__settingsCore", 
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker.check

- Kind: method
- Signature: (self, aliasId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aliasId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconPosition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTTOM", 
    "CENTER", 
    "TOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconSizeMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "PERSONALMISSIONS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "getAchievementScore", 
    "getBackground", 
    "getCategory", 
    "getCurrentValue", 
    "getIconPosition", 
    "getIconSizeMap", 
    "getId", 
    "getIsTrophy", 
    "getKey", 
    "getMaxValue", 
    "getReceivedDate", 
    "getReceivedShortDate", 
    "getStage", 
    "getTheme", 
    "getType", 
    "setAchievementScore", 
    "setBackground", 
    "setCategory", 
    "setCurrentValue", 
    "setIconPosition", 
    "setIconSizeMap", 
    "setId", 
    "setIsTrophy", 
    "setKey", 
    "setMaxValue", 
    "setReceivedDate", 
    "setReceivedShortDate", 
    "setStage", 
    "setTheme", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getAchievementScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getCurrentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIconPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIconSizeMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIsTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getMaxValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getReceivedDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getReceivedShortDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getTheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setAchievementScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setBackground

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setCurrentValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIconPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIconSizeMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIsTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setMaxValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setReceivedDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setReceivedShortDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setTheme

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/advanced_achievement_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CATEGORY", 
    "CUMULATIVE", 
    "SINGLE", 
    "STAGED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusIterator", 
    "_getBonusModel", 
    "_getContentId", 
    "_getCoupledDogTagTooltip", 
    "_getToolTip", 
    "_pack", 
    "_packCoupledDogTag", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
  ]
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getBonusIterator

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 35, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getCoupledDogTagTooltip

- Kind: method
- Signature: (cls, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._packCoupledDogTag

- Kind: method
- Signature: (cls, bonus, component, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "component", 
      "dogTagRecord"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._packDogTag

- Kind: method
- Signature: (cls, bonus, component, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "component", 
      "dogTagRecord"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getAchievementId", 
    "getKey", 
    "setAchievementId", 
    "setKey"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/breadcrumb_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.getAchievementId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/breadcrumb_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/breadcrumb_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.setAchievementId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/breadcrumb_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.setKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.BreadcrumbModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/breadcrumb_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_CatalogAnimatedDogTagTooltip__achievementsController", 
    "_CatalogAnimatedDogTagTooltip__backgroundId", 
    "_CatalogAnimatedDogTagTooltip__composer", 
    "_CatalogAnimatedDogTagTooltip__dogTagsHelper", 
    "_CatalogAnimatedDogTagTooltip__engravingId", 
    "_CatalogAnimatedDogTagTooltip__getRequiredAchievement", 
    "_CatalogAnimatedDogTagTooltip__uiLogger", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "getLogInfo", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._CatalogAnimatedDogTagTooltip__getRequiredAchievement

- Kind: method
- Signature: (self, backgroundId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "backgroundId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._onLoading

- Kind: method
- Signature: (self, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip.getLogInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip"
}

### gui.impl.lobby.achievements.profile_utils.ComponentPurpose

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ComponentViewType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DateTimeFormatsEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getProgressType", 
    "getRewards", 
    "getRewardsType", 
    "getSpecificItemLevel", 
    "setProgressType", 
    "setRewards", 
    "setSpecificItemLevel"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model.AdvancedAchievementModel"
  ]
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/details_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel.getProgressType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/details_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/details_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/details_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel.getSpecificItemLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/details_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel.setProgressType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/details_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/details_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DetailsModel.setSpecificItemLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DetailsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/details_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getDogTagTooltip", 
    "_getToolTip", 
    "_pack", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getDogTagTooltip

- Kind: method
- Signature: (cls, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTagRecord"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._packDogTag

- Kind: method
- Signature: (cls, bonus, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "dogTagRecord"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.DogTagType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.IItemsCache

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

### gui.impl.lobby.achievements.profile_utils.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

### gui.impl.lobby.achievements.profile_utils.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache", 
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

### gui.impl.lobby.achievements.profile_utils.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache", 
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

### gui.impl.lobby.achievements.profile_utils.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

### gui.impl.lobby.achievements.profile_utils.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache", 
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

### gui.impl.lobby.achievements.profile_utils.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache", 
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

### gui.impl.lobby.achievements.profile_utils.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.IItemsCache"
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext"
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore"
}

### gui.impl.lobby.achievements.profile_utils.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.MAX_PERCENT_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.achievements.profile_utils.ProgressType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PERCENTAGE", 
    "STEPPED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.profile_utils.RegularAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getConditionID", 
    "getProgress"
  ], 
  "bases": [
    "advanced_achievements_client.items._BaseGuiAchievement"
  ]
}

### gui.impl.lobby.achievements.profile_utils.RegularAchievement.getChildsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RegularAchievement.getConditionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RegularAchievement.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RegularAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getDogTagProgress", 
    "_getDossier", 
    "_packCoupledDogTag", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker"
  ]
}

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getDogTagProgress

- Kind: method
- Signature: (cls, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker", 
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

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._packCoupledDogTag

- Kind: method
- Signature: (cls, bonus, component, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "component", 
      "dogTagRecord"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._packDogTag

- Kind: method
- Signature: (cls, bonus, component, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "component", 
      "dogTagRecord"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getAnimation", 
    "getCurrentProgress", 
    "setAnimation", 
    "setCurrentProgress"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
  ]
}

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/reward_view_rewards_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.getAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/reward_view_rewards_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/reward_view_rewards_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.setAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/reward_view_rewards_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/reward_view_rewards_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBackgroundId", 
    "getDogTagType", 
    "getEngravingId", 
    "getId", 
    "getPurpose", 
    "setBackgroundId", 
    "setDogTagType", 
    "setEngravingId", 
    "setId", 
    "setPurpose"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getBackgroundId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getDogTagType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getEngravingId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.getPurpose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setBackgroundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setDogTagType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setEngravingId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.RewardsModel.setPurpose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.lobby.achievements.profile_utils.SteppedAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getFakeAchievementForStage"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

### gui.impl.lobby.achievements.profile_utils.SteppedAchievement.getChildsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SteppedAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SteppedAchievement.getFakeAchievementForStage

- Kind: method
- Signature: (self, stageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SteppedAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stageID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getBubbles", 
    "getPrevAchievementScore", 
    "getPrevValue", 
    "setBubbles", 
    "setPrevAchievementScore", 
    "setPrevValue"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model.AdvancedAchievementModel"
  ]
}

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/subcategory_advanced_achievement_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getBubbles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/subcategory_advanced_achievement_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getPrevAchievementScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/subcategory_advanced_achievement_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getPrevValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/subcategory_advanced_achievement_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setBubbles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/subcategory_advanced_achievement_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setPrevAchievementScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/subcategory_advanced_achievement_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setPrevValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/subcategory_advanced_achievement_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.achievements.profile_utils.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.achievements.profile_utils.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

### gui.impl.lobby.achievements.profile_utils.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

### gui.impl.lobby.achievements.profile_utils.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

### gui.impl.lobby.achievements.profile_utils.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

### gui.impl.lobby.achievements.profile_utils.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.profile_utils.TooltipData"
}

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TYPE", 
    "_VirtualStepAchievement__realProgress", 
    "_VirtualStepAchievement__stepData", 
    "getFakeAchievementForStage", 
    "getNextOrLastStageID", 
    "getOwnScore", 
    "getProgress", 
    "getRewards"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getFakeAchievementForStage

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getNextOrLastStageID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getOwnScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/items.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils._receiveRating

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.achievements.profile_utils.adisp_process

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

### gui.impl.lobby.achievements.profile_utils.componentConfig

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### gui.impl.lobby.achievements.profile_utils.createAdvancedAchievementsCatalogInitAchievementIDs

- Kind: function
- Signature: (achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.createBackportTooltipDecorator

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
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.createTooltipContentDecorator

- Kind: function
- Signature: (uiParent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "uiParent"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.fillAchievementCardModel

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

### gui.impl.lobby.achievements.profile_utils.fillAdvancedAchievementModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievement", 
      "achievementModel", 
      "withCurrentStage"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.fillBreadcrumbModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievement", 
      "breadcrumbModel"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.fillDetailsModel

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

### gui.impl.lobby.achievements.profile_utils.fillSubcategoryAdvancedAchievementModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "achievement", 
      "bubbles", 
      "prevScore", 
      "prevValue", 
      "achievementModel"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.first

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

### gui.impl.lobby.achievements.profile_utils.formatPercent

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getAchievementByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievementID", 
      "achievementCategory", 
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getAdvancedAchievementsBonusPacker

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
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getAdvancedAchievementsBonusPackersMap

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
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getAllAchievements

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

### gui.impl.lobby.achievements.profile_utils.getCoupledDogTagProgress

- Kind: function
- Signature: (accDossierDescr, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "accDossierDescr", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_processors.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getDefaultBonusPackersMap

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getFormattedValue

- Kind: function
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getIntegralFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_system_locale.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getLayoutLength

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

### gui.impl.lobby.achievements.profile_utils.getMasteryStatistic

- Kind: function
- Signature: (dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getNationLessName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getNormalizedValue

- Kind: function
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getProfileCommonInfo

- Kind: function
- Signature: (dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getRating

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

### gui.impl.lobby.achievements.profile_utils.getRegionalDateTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "timestamp", 
      "dateTimeFormat", 
      "isConvertedToLocal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getRewardViewBonusPacker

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
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getStagesOfWTR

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

### gui.impl.lobby.achievements.profile_utils.getTrophiesData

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
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.getVehicleByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.profile_utils.isEditingEnabled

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

### gui.impl.lobby.achievements.profile_utils.isLayoutEnabled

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

### gui.impl.lobby.achievements.profile_utils.isSummaryEnabled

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

### gui.impl.lobby.achievements.profile_utils.isWTREnabled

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

### gui.impl.lobby.achievements.profile_utils.packBonusModelAndTooltipData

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
    "filename": "scripts/client/gui/impl/lobby/common/view_helpers.py", 
    "first_line": 21, 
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

- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsProgressive (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsResearchable (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getIsSingleStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemIconName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemLevel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.getSpecificItemName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsProgressive (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsResearchable (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setIsSingleStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemIconName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemLevel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AchievementCardModel.setSpecificItemName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AchievementCardModel — INHERITS → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.details_model.DetailsModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AchievementType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker.check (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementHintChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconPosition — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementIconSizeMap — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getAchievementScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getCurrentValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIconPosition (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIconSizeMap (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getIsTrophy (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getKey (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getMaxValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getReceivedDate (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getReceivedShortDate (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getTheme (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.getType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setAchievementScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setCurrentValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIconPosition (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIconSizeMap (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setIsTrophy (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setKey (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setMaxValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setReceivedDate (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setReceivedShortDate (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setTheme (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel.setType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsCustomizationsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getBonusIterator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getCoupledDogTagTooltip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._packCoupledDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker._packDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.DogTagComponentsUIPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BreadcrumbModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.getAchievementId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.getKey (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.setAchievementId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.BreadcrumbModel.setKey (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.BreadcrumbModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._CatalogAnimatedDogTagTooltip__getRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._onLoaded (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip.getLogInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.CatalogAnimatedDogTagTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ComponentPurpose — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ComponentViewType — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.DateTimeFormatsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DetailsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DetailsModel.getProgressType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DetailsModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DetailsModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DetailsModel.getSpecificItemLevel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DetailsModel.setProgressType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DetailsModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DetailsModel.setSpecificItemLevel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DetailsModel — INHERITS → gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model.AdvancedAchievementModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getDogTagTooltip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker._packDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.DogTagComponentsUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.DogTagType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.ProgressType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RegularAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RegularAchievement.getChildsIterator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RegularAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RegularAchievement.getConditionID (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RegularAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RegularAchievement.getProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RegularAchievement — INHERITS → advanced_achievements_client.items._BaseGuiAchievement (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getDogTagProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._getDossier (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._packCoupledDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker._packDogTag (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewDogTagsBonusPacker — INHERITS → gui.impl.lobby.achievements.profile_utils.AdvancedAchievementsDogTagsBonusPacker (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.getAnimation (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.setAnimation (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardViewRewardsModel — INHERITS → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.getBackgroundId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.getDogTagType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.getEngravingId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.getId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.getPurpose (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.setBackgroundId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.setDogTagType (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.setEngravingId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.setId (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.RewardsModel.setPurpose (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.RewardsModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.SteppedAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SteppedAchievement.getChildsIterator (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SteppedAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SteppedAchievement.getFakeAchievementForStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SteppedAchievement — INHERITS → advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getBubbles (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getPrevAchievementScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.getPrevValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setBubbles (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setPrevAchievementScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel.setPrevValue (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.SubcategoryAdvancedAchievementModel — INHERITS → gui.impl.gen.view_models.views.lobby.achievements.advanced_achievement_model.AdvancedAchievementModel (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.TooltipData — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.TooltipData — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.TooltipData — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.achievements.profile_utils.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.achievements.profile_utils.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getFakeAchievementForStage (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getNextOrLastStageID (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getOwnScore (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getProgress (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement — DECLARES_METHOD → gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement.getRewards (Runtime class dictionary)
- gui.impl.lobby.achievements.profile_utils.VirtualStepAchievement — INHERITS → advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- gui.impl.lobby.achievements.profile_utils — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.achievements.profile_utils — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.achievements.profile_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:17Z | runtime_introspection | Read-only REPL inventory: 276 symbols and 242 relationships.
