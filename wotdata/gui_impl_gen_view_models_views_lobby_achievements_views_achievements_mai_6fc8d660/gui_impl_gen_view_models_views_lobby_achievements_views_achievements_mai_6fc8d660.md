# gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:21:04Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AchievementsMainViewModel", 
    "AchievementsViews", 
    "AdvancedAchievementsViewModel", 
    "IntEnum", 
    "SummaryViewModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "achievementsModel", 
    "getAchievementsModelType", 
    "getIsOtherPlayer", 
    "getSummaryModelType", 
    "getViewType", 
    "onClose", 
    "setIsOtherPlayer", 
    "setViewType", 
    "summaryModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.achievementsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.getAchievementsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.getIsOtherPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.getSummaryModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.getViewType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.setIsOtherPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.setViewType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.summaryModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "SUMMARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_initialize", 
    "getAchievementsScore", 
    "getCategoryBackgroundName", 
    "getCategoryName", 
    "getCategoryProgress", 
    "getIsOtherPlayer", 
    "getIsSkipAnimation", 
    "getMaxAchievementsScore", 
    "getPrevAchievementsScore", 
    "getPrevCategoryProgress", 
    "getSubcategories", 
    "getSubcategoriesType", 
    "getTrophyType", 
    "getUpcomingAchievements", 
    "getUpcomingAchievementsType", 
    "onAchievementHover", 
    "onAllAnimationEnd", 
    "onAnimationInProgress", 
    "onCupClick", 
    "onOpenDetails", 
    "onOpenTrophies", 
    "setAchievementsScore", 
    "setCategoryBackgroundName", 
    "setCategoryName", 
    "setCategoryProgress", 
    "setIsOtherPlayer", 
    "setIsSkipAnimation", 
    "setMaxAchievementsScore", 
    "setPrevAchievementsScore", 
    "setPrevCategoryProgress", 
    "setSubcategories", 
    "setUpcomingAchievements", 
    "trophy"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getCategoryBackgroundName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getCategoryName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getCategoryProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getIsOtherPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getIsSkipAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getMaxAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getPrevCategoryProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getSubcategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getSubcategoriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getTrophyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getUpcomingAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getUpcomingAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setCategoryBackgroundName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setCategoryName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setCategoryProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setIsOtherPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setIsSkipAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setMaxAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setPrevCategoryProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setSubcategories

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setUpcomingAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.trophy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "_initialize", 
    "background", 
    "backgroundDraft", 
    "getAchievementRibbonLength", 
    "getBackgroundDraftType", 
    "getBackgroundOptions", 
    "getBackgroundOptionsType", 
    "getBackgroundType", 
    "getBattlesLeftCount", 
    "getCurrentMastery", 
    "getCurrentRatingRank", 
    "getCurrentRatingSubRank", 
    "getCustomizationButtonTooltip", 
    "getEditState", 
    "getIsCustomizationButtonEnabled", 
    "getIsCustomizationButtonVisible", 
    "getIsEditOpened", 
    "getIsInCustomizationMode", 
    "getIsOtherPlayer", 
    "getIsSuccessfullyEdited", 
    "getIsSummaryEnabled", 
    "getIsWTREnabled", 
    "getLastVisitDate", 
    "getLastVisitTime", 
    "getNumberOfUniqueAwards", 
    "getOtherPlayerInfoType", 
    "getPersonalScore", 
    "getPrevCurrentRatingRank", 
    "getPrevCurrentRatingSubRank", 
    "getPrevPersonalScore", 
    "getRegistrationDate", 
    "getRequiredNumberOfBattles", 
    "getRibbonDraftType", 
    "getRibbonOptions", 
    "getRibbonOptionsType", 
    "getRibbonType", 
    "getSignificantAchievements", 
    "getSignificantAchievementsType", 
    "getStatistic", 
    "getStatisticType", 
    "getTotalAwards", 
    "getTotalMastery", 
    "onAchievementsSettings", 
    "onCustomizationConfirmed", 
    "onCustomizationDiscard", 
    "onSetBackgroundDraft", 
    "onSetIsInCustomizationMode", 
    "onSetRibbonDraft", 
    "otherPlayerInfo", 
    "ribbon", 
    "ribbonDraft", 
    "setAchievementRibbonLength", 
    "setBackgroundOptions", 
    "setBattlesLeftCount", 
    "setCurrentMastery", 
    "setCurrentRatingRank", 
    "setCurrentRatingSubRank", 
    "setCustomizationButtonTooltip", 
    "setEditState", 
    "setIsCustomizationButtonEnabled", 
    "setIsCustomizationButtonVisible", 
    "setIsEditOpened", 
    "setIsInCustomizationMode", 
    "setIsOtherPlayer", 
    "setIsSuccessfullyEdited", 
    "setIsSummaryEnabled", 
    "setIsWTREnabled", 
    "setLastVisitDate", 
    "setLastVisitTime", 
    "setNumberOfUniqueAwards", 
    "setPersonalScore", 
    "setPrevCurrentRatingRank", 
    "setPrevCurrentRatingSubRank", 
    "setPrevPersonalScore", 
    "setRegistrationDate", 
    "setRequiredNumberOfBattles", 
    "setRibbonOptions", 
    "setSignificantAchievements", 
    "setStatistic", 
    "setTotalAwards", 
    "setTotalMastery"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.background

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.backgroundDraft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getAchievementRibbonLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBackgroundDraftType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBackgroundOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBackgroundOptionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBackgroundType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBattlesLeftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getCurrentMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getCurrentRatingRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getCurrentRatingSubRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getCustomizationButtonTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getEditState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsCustomizationButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsCustomizationButtonVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsEditOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsInCustomizationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsOtherPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsSuccessfullyEdited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsSummaryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsWTREnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getLastVisitDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getLastVisitTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getNumberOfUniqueAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getOtherPlayerInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getPersonalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getPrevCurrentRatingRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getPrevCurrentRatingSubRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getPrevPersonalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRegistrationDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRequiredNumberOfBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRibbonDraftType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRibbonOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRibbonOptionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRibbonType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getSignificantAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getSignificantAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getStatistic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getStatisticType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getTotalAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getTotalMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.otherPlayerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.ribbon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.ribbonDraft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setAchievementRibbonLength

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setBackgroundOptions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setBattlesLeftCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setCurrentMastery

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setCurrentRatingRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setCurrentRatingSubRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setCustomizationButtonTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setEditState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsCustomizationButtonEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsCustomizationButtonVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsEditOpened

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsInCustomizationMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsOtherPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsSuccessfullyEdited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsSummaryEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsWTREnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setLastVisitDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setLastVisitTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setNumberOfUniqueAwards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setPersonalScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setPrevCurrentRatingRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setPrevCurrentRatingSubRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setPrevPersonalScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setRegistrationDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setRequiredNumberOfBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setRibbonOptions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setSignificantAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setStatistic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setTotalAwards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setTotalMastery

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.getAchievementsModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.getIsOtherPlayer (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.getSummaryModelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.getViewType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.setIsOtherPlayer (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.setViewType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.achievementsModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel.summaryModel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsMainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AchievementsViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getAchievementsScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getCategoryBackgroundName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getCategoryName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getCategoryProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getIsOtherPlayer (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getIsSkipAnimation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getMaxAchievementsScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getPrevAchievementsScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getPrevCategoryProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getSubcategories (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getSubcategoriesType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getTrophyType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getUpcomingAchievements (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.getUpcomingAchievementsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setAchievementsScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setCategoryBackgroundName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setCategoryName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setCategoryProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setIsOtherPlayer (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setIsSkipAnimation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setMaxAchievementsScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setPrevAchievementsScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setPrevCategoryProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setSubcategories (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.setUpcomingAchievements (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel.trophy (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.AdvancedAchievementsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getAchievementRibbonLength (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBackgroundDraftType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBackgroundOptions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBackgroundOptionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBackgroundType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getBattlesLeftCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getCurrentMastery (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getCurrentRatingRank (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getCustomizationButtonTooltip (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getEditState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsCustomizationButtonEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsCustomizationButtonVisible (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsEditOpened (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsInCustomizationMode (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsOtherPlayer (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsSuccessfullyEdited (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsSummaryEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getIsWTREnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getLastVisitDate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getLastVisitTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getNumberOfUniqueAwards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getOtherPlayerInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getPersonalScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getPrevCurrentRatingRank (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getPrevCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getPrevPersonalScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRegistrationDate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRequiredNumberOfBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRibbonDraftType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRibbonOptions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRibbonOptionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getRibbonType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getSignificantAchievements (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getSignificantAchievementsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getStatistic (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getStatisticType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getTotalAwards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.getTotalMastery (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setAchievementRibbonLength (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setBackgroundOptions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setBattlesLeftCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setCurrentMastery (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setCurrentRatingRank (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setCustomizationButtonTooltip (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setEditState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsCustomizationButtonEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsCustomizationButtonVisible (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsEditOpened (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsInCustomizationMode (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsOtherPlayer (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsSuccessfullyEdited (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsSummaryEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setIsWTREnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setLastVisitDate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setLastVisitTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setNumberOfUniqueAwards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setPersonalScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setPrevCurrentRatingRank (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setPrevCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setPrevPersonalScore (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setRegistrationDate (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setRequiredNumberOfBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setRibbonOptions (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setSignificantAchievements (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setStatistic (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setTotalAwards (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.setTotalMastery (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.background (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.backgroundDraft (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.otherPlayerInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.ribbon (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel.ribbonDraft (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.SummaryViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.achievements_main_view_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:48:36Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 155 relationships.
