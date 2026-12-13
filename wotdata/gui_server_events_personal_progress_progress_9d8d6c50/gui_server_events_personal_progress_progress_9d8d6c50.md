# gui.server_events.personal_progress.progress runtime API

- Module: gui.server_events.personal_progress.progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:56Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### gui.server_events.personal_progress.progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AverageProgress", 
    "BiathlonProgress", 
    "BodyProgress", 
    "CONTAINER", 
    "ClientProgress", 
    "DISPLAY_TYPE", 
    "HeaderProgress", 
    "MULTIPLIER_SCOPE", 
    "MULTIPLIER_TYPE", 
    "ONE_MINUTE", 
    "ORDERED_ICON_IDS", 
    "PARAMS_KEYS", 
    "PERSONAL_MISSIONS", 
    "QUEST_PROGRESS_BASE", 
    "QUEST_PROGRESS_STATE", 
    "R", 
    "UI_HEADER_TYPES", 
    "VehicleTypesProgress", 
    "_MetricsWrappers", 
    "_logger", 
    "backport", 
    "first", 
    "i18n", 
    "logging", 
    "quest_progress", 
    "text_styles", 
    "typing"
  ]
}

### gui.server_events.personal_progress.progress.AverageProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_AverageProgress__counter", 
    "_AverageProgress__headerMultiplier", 
    "_AverageProgress__isChanged", 
    "_AverageProgress__isLocked", 
    "_AverageProgress__limiter", 
    "_AverageProgress__metricsWrapper", 
    "_AverageProgress__templateID", 
    "_AverageProgress__timeLeft", 
    "_commonProgress", 
    "_description", 
    "_generalQuestID", 
    "_progressGetter", 
    "getCounter", 
    "getCounterID", 
    "getCurrent", 
    "getGoal", 
    "postProcess"
  ], 
  "bases": [
    "gui.server_events.personal_progress.progress.BodyProgress"
  ]
}

### gui.server_events.personal_progress.progress.AverageProgress.getCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.AverageProgress"
}

### gui.server_events.personal_progress.progress.AverageProgress.getCounterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.AverageProgress"
}

### gui.server_events.personal_progress.progress.AverageProgress.getCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.AverageProgress"
}

### gui.server_events.personal_progress.progress.AverageProgress.getGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.AverageProgress"
}

### gui.server_events.personal_progress.progress.AverageProgress.postProcess

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.AverageProgress"
}

### gui.server_events.personal_progress.progress.BiathlonProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getBattlesLimit", 
    "getHeaderData", 
    "hasProgressForReset"
  ], 
  "bases": [
    "gui.server_events.personal_progress.progress.HeaderProgress"
  ]
}

### gui.server_events.personal_progress.progress.BiathlonProgress.getBattlesLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BiathlonProgress"
}

### gui.server_events.personal_progress.progress.BiathlonProgress.getHeaderData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BiathlonProgress"
}

### gui.server_events.personal_progress.progress.BiathlonProgress.hasProgressForReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BiathlonProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "COMMON_PROGRESS_IDS", 
    "_BodyProgress__getCommonDescription", 
    "_BodyProgress__headerMultiplier", 
    "_BodyProgress__isChanged", 
    "_BodyProgress__isLocked", 
    "_BodyProgress__limiter", 
    "_BodyProgress__metricsWrapper", 
    "_BodyProgress__templateID", 
    "_BodyProgress__timeLeft", 
    "_commonProgress", 
    "_description", 
    "_generalQuestID", 
    "_getStaticData", 
    "_progressGetter", 
    "acceptWrappersVisitors", 
    "addMetricWrapper", 
    "getContainerType", 
    "getCountDown", 
    "getDescription", 
    "getFullData", 
    "getIconID", 
    "getIconPriority", 
    "getLimiter", 
    "getLocalizationValues", 
    "getMultiplier", 
    "getPriority", 
    "getProgress", 
    "getProgressType", 
    "getTemplateID", 
    "getTimeLeft", 
    "getTitle", 
    "getUniqueBattlesCount", 
    "getUniqueVehicles", 
    "isChanged", 
    "isCumulative", 
    "markAsVisited", 
    "postProcess", 
    "setGeneralQuestID", 
    "setHeaderMuliplier", 
    "setTimeLeft"
  ], 
  "bases": [
    "gui.server_events.personal_progress.progress.ClientProgress"
  ]
}

### gui.server_events.personal_progress.progress.BodyProgress._BodyProgress__getCommonDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress._getStaticData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.acceptWrappersVisitors

- Kind: method
- Signature: (self, wrappersVisitors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.addMetricWrapper

- Kind: method
- Signature: (self, wrapper, isTopMetric)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getContainerType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getCountDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getFullData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getIconPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getLimiter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getLocalizationValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getProgressType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getTemplateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getUniqueBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.getUniqueVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.isCumulative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.markAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.postProcess

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.setGeneralQuestID

- Kind: method
- Signature: (self, generalQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.setHeaderMuliplier

- Kind: method
- Signature: (self, multiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.BodyProgress.setTimeLeft

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.BodyProgress"
}

### gui.server_events.personal_progress.progress.CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BODY", 
    "HEADER"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.progress.ClientProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_ClientProgress__isChanged", 
    "_ClientProgress__isLocked", 
    "_commonProgress", 
    "_description", 
    "_getOrderType", 
    "_progressGetter", 
    "checkIsCompleted", 
    "getContainerType", 
    "getCurrent", 
    "getDisplayType", 
    "getFormattedMultiplierValue", 
    "getGoal", 
    "getMultiplier", 
    "getProgressID", 
    "getRest", 
    "getState", 
    "getVisibleScope", 
    "hasProgressForReset", 
    "isChanged", 
    "isCompleted", 
    "isInOrGroup", 
    "isLocked", 
    "isMain", 
    "markAsCompleted", 
    "markAsVisited", 
    "postProcess", 
    "setLocked", 
    "setProgressGetter", 
    "setState", 
    "updateProgress"
  ], 
  "bases": [
    "quest_progress.IProgress"
  ]
}

### gui.server_events.personal_progress.progress.ClientProgress._getOrderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.checkIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getContainerType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getFormattedMultiplierValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getGoal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getProgressID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getRest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.getVisibleScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.hasProgressForReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.isInOrGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.isMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.markAsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.markAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.postProcess

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.setLocked

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.setProgressGetter

- Kind: method
- Signature: (self, progressGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.ClientProgress.updateProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.ClientProgress"
}

### gui.server_events.personal_progress.progress.DISPLAY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BIATHLON", 
    "COUNTER", 
    "LIMITED", 
    "NONE", 
    "SERIES", 
    "SIMPLE"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.progress.HeaderProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_HeaderProgress__isChanged", 
    "_HeaderProgress__isLocked", 
    "_HeaderProgress__labelsGetter", 
    "_commonProgress", 
    "_description", 
    "_progressGetter", 
    "_scope", 
    "getBottomLabel", 
    "getContainerType", 
    "getHeaderData", 
    "getHeaderLabel", 
    "getProgress", 
    "getUniqueVehicles", 
    "postProcess", 
    "setCurrentScope", 
    "setLabelsGetter"
  ], 
  "bases": [
    "gui.server_events.personal_progress.progress.ClientProgress"
  ]
}

### gui.server_events.personal_progress.progress.HeaderProgress.getBottomLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.HeaderProgress.getContainerType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.HeaderProgress.getHeaderData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.HeaderProgress.getHeaderLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.HeaderProgress.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.HeaderProgress.getUniqueVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.HeaderProgress.postProcess

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.HeaderProgress.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.HeaderProgress.setLabelsGetter

- Kind: method
- Signature: (self, labelsGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.HeaderProgress"
}

### gui.server_events.personal_progress.progress.MULTIPLIER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CARD", 
    "POST_BATTLE"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.progress.MULTIPLIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ATTEMPTS", 
    "PROGRESS"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.progress.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.personal_progress.progress.PERSONAL_MISSIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 264, 
  "attribute_names": [
    "ALLIANCE_0_DETAILS", 
    "ALLIANCE_0_NAME", 
    "ALLIANCE_1_DETAILS", 
    "ALLIANCE_1_NAME", 
    "ALLIANCE_2_DETAILS", 
    "ALLIANCE_2_NAME", 
    "ALLIANCE_3_DETAILS", 
    "ALLIANCE_3_NAME", 
    "ALLIANCE_ALL_DETAILS_ENUM", 
    "ALLIANCE_ALL_NAME_ENUM", 
    "AWARDSSCREEN_ACCEPTBTN_LABEL", 
    "AWARDSSCREEN_CLOSEBTN_LABEL", 
    "AWARDSSCREEN_DESCRIPTION_EMAILCONFIRMATION", 
    "AWARDSSCREEN_HEADER", 
    "AWARDSSCREEN_HEADEREXTRA", 
    "AWARDSSCREEN_HEADER_FULLYCOMPLETED", 
    "AWARDSVIEW_CLOSEBTN_LABEL", 
    "AWARDSVIEW_DESCRIPTION", 
    "AWARDSVIEW_MAINAWARDS_TITLE", 
    "AWARDSVIEW_VEHICLEAWARD_MAINAWARD", 
    "BONUS_DESCR_ALL_ENUM", 
    "BONUS_DESCR_ATTEMPTS_CARD", 
    "BONUS_DESCR_ATTEMPTS_POSTBATTLE", 
    "BONUS_DESCR_PROGRESS_CARD", 
    "BONUS_DESCR_PROGRESS_POSTBATTLE", 
    "BONUS_MULTIPLIER_ATTEMPTS", 
    "BONUS_MULTIPLIER_PROGRESS", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE0", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE1", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE2", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE3", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE_ENUM", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TITLE", 
    "CONDITIONS_BATTLESLEFT_BOTTOMLABEL", 
    "CONDITIONS_BIATHLON_LABEL_ADD", 
    "CONDITIONS_BIATHLON_LABEL_MAIN", 
    "CONDITIONS_COMPLETED_BOTTOMLABEL", 
    "CONDITIONS_COUNTER_LABEL_ADD", 
    "CONDITIONS_COUNTER_LABEL_MAIN", 
    "CONDITIONS_CURRENTPROGRESS_BOTTOMLABEL", 
    "CONDITIONS_FAILED_BOTTOMLABEL", 
    "CONDITIONS_LIMITED_LABEL_ADD", 
    "CONDITIONS_LIMITED_LABEL_MAIN", 
    "CONDITIONS_LIMITER_LABEL", 
    "CONDITIONS_LIMITER_NEW_LABEL", 
    "CONDITIONS_ORGROUP", 
    "CONDITIONS_SERIES_LABEL_ADD", 
    "CONDITIONS_SERIES_LABEL_MAIN", 
    "CONDITIONS_UNLIMITED_LABEL_ADD", 
    "CONDITIONS_UNLIMITED_LABEL_MAIN", 
    "DETAILEDVIEW_COMPLETEBTNLABEL", 
    "DETAILEDVIEW_CONDITIONLABEL", 
    "DETAILEDVIEW_CONDITIONSFULLYLABEL", 
    "DETAILEDVIEW_CONDITIONSLABEL", 
    "DETAILEDVIEW_DISCARDBTNLABEL", 
    "DETAILEDVIEW_INFOPANEL_HEADER", 
    "DETAILEDVIEW_ORCONDITION", 
    "DETAILEDVIEW_RECRUITBTNLABEL", 
    "DETAILEDVIEW_RETRYBTNLABEL", 
    "DETAILEDVIEW_STARTBTNLABEL", 
    "DETAILEDVIEW_STATUS_COMPLETED", 
    "DETAILEDVIEW_STATUS_FULLYCOMPLETED", 
    "DETAILEDVIEW_STATUS_INPROGRESS", 
    "DETAILEDVIEW_STATUS_NA", 
    "DETAILEDVIEW_STATUS_RETURNSHEET", 
    "DETAILEDVIEW_STATUS_SHEETUSED", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_LOCKED", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_BUTTON", 
    "FOURFREESHEETSOBTAINEDPOPUP_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_PAWNEDDESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_PAWNEDDESCR", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLE", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLERIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLE", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLERIGHT", 
    "FREESHEETPOPOVER_FREESHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_FREESHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR_NOONE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_TITLE", 
    "HEADER_BACKBTN_DESCRLABEL_CAMPAIGN", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_OPERATION", 
    "HEADER_BACKBTN_LABEL", 
    "NAVIGATION_BACKBUTTON_ASSEMBLING", 
    "NAVIGATION_BACKBUTTON_CAMPAIGNSELECTOR", 
    "NAVIGATION_BACKBUTTON_DASHBOARD", 
    "NAVIGATION_BACKBUTTON_MISSIONS", 
    "NAVIGATION_BACKBUTTON_REWARDS", 
    "OPERATIONINFO_AWARDSBUTTON_LABEL", 
    "OPERATIONINFO_CHAINVEHREQ", 
    "OPERATIONINFO_LABEL", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_DAYS", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_LESSTHANDAY", 
    "OPERATIONINFO_TITLE", 
    "OPERATIONS_COMPLETED_DESC", 
    "OPERATIONS_CURRENT_DESC", 
    "OPERATIONS_FULLYCOMPLETED_DESC", 
    "OPERATIONS_LOCKED_DESC", 
    "OPERATIONS_TITLE1", 
    "OPERATIONS_TITLE10", 
    "OPERATIONS_TITLE11", 
    "OPERATIONS_TITLE2", 
    "OPERATIONS_TITLE3", 
    "OPERATIONS_TITLE4", 
    "OPERATIONS_TITLE5", 
    "OPERATIONS_TITLE6", 
    "OPERATIONS_TITLE7", 
    "OPERATIONS_TITLE8", 
    "OPERATIONS_TITLE9", 
    "OPERATIONS_UNLOCKED_DESC", 
    "OPERATIONTITLE_LABEL_DONE", 
    "OPERATIONTITLE_LABEL_EXCELLENTDONE", 
    "OPERATIONTITLE_LABEL_INPROGRESS_PM2", 
    "OPERATIONTITLE_LABEL_INPROGRESS_REGULAR", 
    "OPERATIONTITLE_LABEL_LOCKED", 
    "OPERATIONTITLE_LABEL_NOTSTARTED", 
    "OPERATIONTITLE_LABEL_NOTSTARTEDNOVEHICLE", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_PM2", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_REGULAR", 
    "OPERATIONTITLE_LABEL_TOMASTER", 
    "OPERATIONTITLE_LABEL_UNLOCKED_PM2", 
    "OPERATIONTITLE_LABEL_UNLOCKED_REGULAR", 
    "OPERATIONTITLE_TITLE", 
    "OPERATIONUNLOCKEDWINDOW_AWARDTEXT", 
    "OPERATIONUNLOCKEDWINDOW_DESCR", 
    "OPERATIONUNLOCKEDWINDOW_HEADER", 
    "OPERATIONUNLOCKEDWINDOW_NEXTBUTTON", 
    "OPERATIONUNLOCKEDWINDOW_TITLE", 
    "PAGES_BUTTON_INFOPAGE_DESCRIPTION", 
    "PAGES_BUTTON_VIDEO_DESCRIPTION", 
    "PERSONALMISSIONAWARDVIEW_AWARD_FREESHEET", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_ADDITIONALAWARDS", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_MAINAWARDS", 
    "PERSONALMISSIONAWARDVIEW_SUBTITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_ONE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_PERFECT", 
    "PERSONALMISSIONFIRSTENTRYVIEW_ACKNOWLEDGEBTN", 
    "PERSONALMISSIONFIRSTENTRYVIEW_DETAILEDDESCRIPTION_BTNBACK", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTCHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTGUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_CHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_ENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_GUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_RADIO", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_RECRUITBTN", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_TITLE", 
    "PERSONALMISSIONS_VIDEO_TITLE",

### gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.chainNameByVehicleType

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.PERSONAL_MISSIONS"
}

### gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.PERSONAL_MISSIONS"
}

### gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.getAllianceDetails

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.PERSONAL_MISSIONS"
}

### gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.getAllianceName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.PERSONAL_MISSIONS"
}

### gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.getMultiplierDescr

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.PERSONAL_MISSIONS"
}

### gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Kind: method
- Signature: (cls, mpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.PERSONAL_MISSIONS"
}

### gui.server_events.personal_progress.progress.QUEST_PROGRESS_BASE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 104, 
  "attribute_names": [
    "ADD_ORDER_TYPE", 
    "COMPLETED_STATE", 
    "FAILED_STATE", 
    "HEADER_PROGRESS_BIG_BITMAP_FILL", 
    "HEADER_PROGRESS_BIG_BITMAP_FILL_HEIGHT", 
    "HEADER_PROGRESS_BITMAP_FILL", 
    "HEADER_PROGRESS_BITMAP_FILL_HEIGHT", 
    "HEADER_PROGRESS_BLOCK_COMPLETED", 
    "HEADER_PROGRESS_BLOCK_FAILED", 
    "HEADER_PROGRESS_BLOCK_IN_PROGRESS", 
    "HEADER_PROGRESS_BLOCK_NOT_STARTED", 
    "HEADER_PROGRESS_LINKAGE_BIATHLON", 
    "HEADER_PROGRESS_LINKAGE_BIG_BIATHLON", 
    "HEADER_PROGRESS_LINKAGE_BIG_COUNTER", 
    "HEADER_PROGRESS_LINKAGE_BIG_SERIES", 
    "HEADER_PROGRESS_LINKAGE_COUNTER", 
    "HEADER_PROGRESS_LINKAGE_LIMITED", 
    "HEADER_PROGRESS_LINKAGE_NONE", 
    "HEADER_PROGRESS_LINKAGE_SERIES", 
    "HEADER_PROGRESS_LINKAGE_SIMPLE", 
    "HEADER_PROGRESS_TYPE_BIATHLON", 
    "HEADER_PROGRESS_TYPE_COUNTER", 
    "HEADER_PROGRESS_TYPE_LIMITED", 
    "HEADER_PROGRESS_TYPE_NONE", 
    "HEADER_PROGRESS_TYPE_SERIES", 
    "HEADER_PROGRESS_TYPE_SIMPLE", 
    "ICON_CONDITION_SIZE_128_DECOR", 
    "ICON_CONDITION_SIZE_90", 
    "IN_PROGRESS_STATE", 
    "MAIN_ORDER_TYPE", 
    "NOT_STARTED_STATE", 
    "ORDER_TYPES", 
    "PRELIMINARY_FAILED_STATE", 
    "PROGRESS_DASHED_BIG_DASH", 
    "PROGRESS_DASHED_BIG_DASH_ICON", 
    "PROGRESS_DASHED_DASH", 
    "PROGRESS_DASHED_DASH_ICON", 
    "PROGRESS_DASHED_DASH_STATE_CURRENT", 
    "PROGRESS_DASHED_DASH_STATE_EMPTY", 
    "PROGRESS_DASHED_DASH_STATE_FAILED", 
    "PROGRESS_DASHED_DASH_STATE_SUCCESS", 
    "PROGRESS_SCOPE_BATTLE", 
    "PROGRESS_SCOPE_HANGAR", 
    "PROGRESS_SOLID_BIG_SEPARATOR_CMPNT", 
    "PROGRESS_SOLID_POINT_STATE_CURRENT", 
    "PROGRESS_SOLID_POINT_STATE_NEXT", 
    "PROGRESS_SOLID_POINT_STATE_PREV", 
    "PROGRESS_SOLID_SEPARATOR_CMPNT", 
    "QP_METRIC_LIMITER_CMP_TAB", 
    "QP_METRIC_LIMITER_CMP_TOP", 
    "QP_METRIC_RANGE_VALUES_CMP_TAB", 
    "QP_METRIC_RANGE_VALUES_CMP_TOP", 
    "QP_METRIC_SIMPLE_CMP_TAB", 
    "QP_METRIC_SIMPLE_CMP_TOP", 
    "QP_METRIC_SIMPLE_VALUE_CMP_TAB", 
    "QP_METRIC_SIMPLE_VALUE_CMP_TOP", 
    "QP_METRIC_TIMER_CMP_TAB", 
    "QP_METRIC_TIMER_CMP_TOP", 
    "QP_METRIC_TYPE_LIMITER", 
    "QP_METRIC_TYPE_RANGE", 
    "QP_METRIC_TYPE_SIMPLE", 
    "QP_METRIC_TYPE_SIMPLE_VALUE", 
    "QP_METRIC_TYPE_TIMER", 
    "QP_METRIC_TYPE_VEHICLES", 
    "QP_METRIC_VEHICLES_CMP_TAB", 
    "QP_METRIC_VEHICLES_CMP_TOP", 
    "QP_OR_CONDITION_ICON_AWARD", 
    "QP_OR_CONDITION_ICON_TAB", 
    "QP_OR_CONDITION_ICON_TOP", 
    "QP_TAB_ALERT_LABEL", 
    "QP_TEXT_COLOR_STATE_COMPLETED", 
    "QP_TEXT_COLOR_STATE_COMPLETED_VALUE", 
    "QP_TEXT_COLOR_STATE_FAILD", 
    "QP_TEXT_COLOR_STATE_FAILD_VALUE", 
    "QP_TEXT_COLOR_STATE_IN_PROGRESS", 
    "QP_TEXT_COLOR_STATE_IN_PROGRESS_VALUE", 
    "QP_TIMER_STATE_CRITICAL", 
    "QP_TIMER_STATE_NORMAL", 
    "QP_TIMER_STATE_WARNING", 
    "QP_TIMER_STATE_WAS_COMPLETED", 
    "QP_VIEW_RENDERER_CONDITION_AWARD", 
    "QP_VIEW_RENDERER_QUEST_AWARD", 
    "QP_VIEW_RENDERER_TAB", 
    "QP_VIEW_RENDERER_TOP", 
    "QUEST_PROGRESS_BAR_HEXAGON_100", 
    "QUEST_PROGRESS_BAR_HEXAGON_40", 
    "QUEST_PROGRESS_BAR_HEXAGON_94", 
    "QUEST_PROGRESS_BAR_RADIAL_100", 
    "QUEST_PROGRESS_BAR_RADIAL_42", 
    "QUEST_PROGRESS_BAR_RADIAL_54", 
    "QUEST_PROGRESS_BAR_RHOMBUS_42", 
    "QUEST_PROGRESS_BAR_RHOMBUS_58", 
    "QUEST_PROGRESS_BAR_TYPE_CUMULATIVE", 
    "QUEST_PROGRESS_BAR_TYPE_REGULARE", 
    "QUEST_PROGRESS_METRICS_SKIP_TAB", 
    "QUEST_PROGRESS_STATES", 
    "VIEW_TYPES", 
    "VIEW_TYPE_QUEST_AWARD", 
    "VIEW_TYPE_TAB", 
    "VIEW_TYPE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.progress.QUEST_PROGRESS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_STATES", 
    "FAILED", 
    "FINISHED_STATES", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "PRELIMINARY_COMPLETED", 
    "PRELIMINARY_FAILED"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.progress.VehicleTypesProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDoneTargets", 
    "getLocalizationValues"
  ], 
  "bases": [
    "gui.server_events.personal_progress.progress.BodyProgress"
  ]
}

### gui.server_events.personal_progress.progress.VehicleTypesProgress.getDoneTargets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.VehicleTypesProgress"
}

### gui.server_events.personal_progress.progress.VehicleTypesProgress.getLocalizationValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress.VehicleTypesProgress"
}

### gui.server_events.personal_progress.progress._MetricsWrappers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_MetricsWrappers__topMetricIdx", 
    "_MetricsWrappers__wrappers", 
    "addMetricWrapper", 
    "getMetrics", 
    "getTopMetricIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.progress._MetricsWrappers.addMetricWrapper

- Kind: method
- Signature: (self, wrapper, isTopMetric)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress._MetricsWrappers"
}

### gui.server_events.personal_progress.progress._MetricsWrappers.getMetrics

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress._MetricsWrappers"
}

### gui.server_events.personal_progress.progress._MetricsWrappers.getTopMetricIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.progress._MetricsWrappers"
}

### gui.server_events.personal_progress.progress._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.server_events.personal_progress.progress.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.personal_progress.progress.AverageProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.AverageProgress.getCounter (Runtime class dictionary)
- gui.server_events.personal_progress.progress.AverageProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.AverageProgress.getCounterID (Runtime class dictionary)
- gui.server_events.personal_progress.progress.AverageProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.AverageProgress.getCurrent (Runtime class dictionary)
- gui.server_events.personal_progress.progress.AverageProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.AverageProgress.getGoal (Runtime class dictionary)
- gui.server_events.personal_progress.progress.AverageProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.AverageProgress.postProcess (Runtime class dictionary)
- gui.server_events.personal_progress.progress.AverageProgress — INHERITS → gui.server_events.personal_progress.progress.BodyProgress (Runtime class __bases__)
- gui.server_events.personal_progress.progress.BiathlonProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BiathlonProgress.getBattlesLimit (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BiathlonProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BiathlonProgress.getHeaderData (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BiathlonProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BiathlonProgress.hasProgressForReset (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BiathlonProgress — INHERITS → gui.server_events.personal_progress.progress.HeaderProgress (Runtime class __bases__)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress._BodyProgress__getCommonDescription (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress._getStaticData (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.acceptWrappersVisitors (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.addMetricWrapper (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getContainerType (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getCountDown (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getDescription (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getFullData (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getIconID (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getIconPriority (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getLimiter (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getLocalizationValues (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getMultiplier (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getPriority (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getProgress (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getProgressType (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getTemplateID (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getTimeLeft (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getTitle (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getUniqueBattlesCount (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.getUniqueVehicles (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.isChanged (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.isCumulative (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.markAsVisited (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.postProcess (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.setGeneralQuestID (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.setHeaderMuliplier (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.BodyProgress.setTimeLeft (Runtime class dictionary)
- gui.server_events.personal_progress.progress.BodyProgress — INHERITS → gui.server_events.personal_progress.progress.ClientProgress (Runtime class __bases__)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress._getOrderType (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.checkIsCompleted (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getContainerType (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getCurrent (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getDisplayType (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getFormattedMultiplierValue (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getGoal (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getMultiplier (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getProgressID (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getRest (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getState (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.getVisibleScope (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.hasProgressForReset (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.isChanged (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.isCompleted (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.isInOrGroup (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.isLocked (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.isMain (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.markAsCompleted (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.markAsVisited (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.postProcess (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.setLocked (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.setProgressGetter (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.setState (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.ClientProgress.updateProgress (Runtime class dictionary)
- gui.server_events.personal_progress.progress.ClientProgress — INHERITS → quest_progress.IProgress (Runtime class __bases__)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.getBottomLabel (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.getContainerType (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.getHeaderData (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.getHeaderLabel (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.getProgress (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.getUniqueVehicles (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.postProcess (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.setCurrentScope (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.HeaderProgress.setLabelsGetter (Runtime class dictionary)
- gui.server_events.personal_progress.progress.HeaderProgress — INHERITS → gui.server_events.personal_progress.progress.ClientProgress (Runtime class __bases__)
- gui.server_events.personal_progress.progress.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.server_events.personal_progress.progress.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.server_events.personal_progress.progress.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.server_events.personal_progress.progress.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.server_events.personal_progress.progress.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.server_events.personal_progress.progress.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.progress.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.server_events.personal_progress.progress.PERSONAL_MISSIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.progress.QUEST_PROGRESS_BASE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.progress.VehicleTypesProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.VehicleTypesProgress.getDoneTargets (Runtime class dictionary)
- gui.server_events.personal_progress.progress.VehicleTypesProgress — DECLARES_METHOD → gui.server_events.personal_progress.progress.VehicleTypesProgress.getLocalizationValues (Runtime class dictionary)
- gui.server_events.personal_progress.progress.VehicleTypesProgress — INHERITS → gui.server_events.personal_progress.progress.BodyProgress (Runtime class __bases__)
- gui.server_events.personal_progress.progress._MetricsWrappers — DECLARES_METHOD → gui.server_events.personal_progress.progress._MetricsWrappers.addMetricWrapper (Runtime class dictionary)
- gui.server_events.personal_progress.progress._MetricsWrappers — DECLARES_METHOD → gui.server_events.personal_progress.progress._MetricsWrappers.getMetrics (Runtime class dictionary)
- gui.server_events.personal_progress.progress._MetricsWrappers — DECLARES_METHOD → gui.server_events.personal_progress.progress._MetricsWrappers.getTopMetricIdx (Runtime class dictionary)
- gui.server_events.personal_progress.progress._MetricsWrappers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.progress — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.personal_progress.progress — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.server_events.personal_progress.progress — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.server_events.personal_progress.progress — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.server_events.personal_progress.progress — IMPORTS → logging (Runtime module namespace reference)
- gui.server_events.personal_progress.progress — IMPORTS → quest_progress (Runtime module namespace reference)
- gui.server_events.personal_progress.progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:56Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 97 relationships.
