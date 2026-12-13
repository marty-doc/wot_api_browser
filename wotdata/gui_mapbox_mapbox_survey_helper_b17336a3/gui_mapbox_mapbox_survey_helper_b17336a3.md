# gui.mapbox.mapbox_survey_helper runtime API

- Module: gui.mapbox.mapbox_survey_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:26Z
- Symbols: 108
- Resources: 0

## Runtime symbols

### gui.mapbox.mapbox_survey_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "AlternativeOneManyQuestion", 
    "AlternativeQuestion", 
    "Condition", 
    "Enum", 
    "IMapboxController", 
    "IQuestion", 
    "QuantifierTypes", 
    "Question", 
    "QuestionType", 
    "R", 
    "_ImageQuestion", 
    "_InteractiveMapQuestion", 
    "_MulptipleChoiceQuestion", 
    "_STR_PATH", 
    "_SUPPORTED_QUESTION_TYPES", 
    "_TableQuestion", 
    "_TextQuestion", 
    "_VehicleQuestion", 
    "_logger", 
    "backport", 
    "dependency", 
    "findFirst", 
    "findQuestionById", 
    "first", 
    "getQuestionClass", 
    "json", 
    "logging", 
    "replaceHyphenToUnderscore", 
    "typing"
  ]
}

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AlternativeOneManyQuestion__CHOICES_IN_SIMPLE_QUESTION", 
    "_AlternativeOneManyQuestion__MIN_CHOICES_IN_TABLE_QUESTION", 
    "_AlternativeOneManyQuestion__findSavedAnswers", 
    "_AlternativeOneManyQuestion__moveCommonAnswers", 
    "_AlternativeOneManyQuestion__updateAnswers", 
    "synchronizeAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
  ]
}

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__findSavedAnswers

- Kind: method
- Signature: (qId, surveyData, choices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__moveCommonAnswers

- Kind: method
- Signature: (self, qId1, qId2, surveyData, choices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__updateAnswers

- Kind: method
- Signature: (qId, surveyData, leftAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion.synchronizeAnswers

- Kind: method
- Signature: (self, surveyData, altQuestion, newAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_AlternativeQuestion__isSynchronizedAnswers", 
    "_AlternativeQuestion__questionId", 
    "_alternatives", 
    "clear", 
    "getAlternative", 
    "getAlternatives", 
    "getConditions", 
    "getDependedQuestions", 
    "getLinkedQuestionId", 
    "getQuestionId", 
    "getQuestionType", 
    "isReadyToShow", 
    "isSyncronizedAnswers", 
    "selectAlternative"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.IQuestion"
  ]
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getAlternative

- Kind: method
- Signature: (self, questionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getAlternatives

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getDependedQuestions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getLinkedQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.isReadyToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.isSyncronizedAnswers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.AlternativeQuestion.selectAlternative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.AlternativeQuestion"
}

### gui.mapbox.mapbox_survey_helper.Condition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Condition__isRequiredAnswer", 
    "_Condition__mapboxCtrl", 
    "_Condition__quantifier", 
    "_Condition__requiredAnswers", 
    "_Condition__requiredOptionId", 
    "_Condition__requiredQuestionId", 
    "clear", 
    "isValid", 
    "requiredQuestionId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mapbox.mapbox_survey_helper.Condition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Condition"
}

### gui.mapbox.mapbox_survey_helper.Condition.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Condition"
}

### gui.mapbox.mapbox_survey_helper.Condition.requiredQuestionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mapbox.mapbox_survey_helper.Condition"
}

### gui.mapbox.mapbox_survey_helper.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.mapbox.mapbox_survey_helper.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Enum"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mapbox.mapbox_survey_helper.IMapboxController"
}

### gui.mapbox.mapbox_survey_helper.IQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "clear", 
    "convertAnswers", 
    "getConditions", 
    "getDependedQuestions", 
    "getLinkedQuestionId", 
    "getOptions", 
    "getQuestionId", 
    "getQuestionType", 
    "isMultipleChoice", 
    "isReadyToShow", 
    "isRequired", 
    "isSyncronizedAnswers", 
    "synchronizeAnswers", 
    "updateDependedQuestions", 
    "validateAnswers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mapbox.mapbox_survey_helper.IQuestion.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.convertAnswers

- Kind: method
- Signature: (self, answers, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.getDependedQuestions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.getLinkedQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.getOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.getQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.isMultipleChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.isReadyToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.isRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.isSyncronizedAnswers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.synchronizeAnswers

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.updateDependedQuestions

- Kind: method
- Signature: (self, questionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.IQuestion.validateAnswers

- Kind: method
- Signature: (self, answers, previousAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.IQuestion"
}

### gui.mapbox.mapbox_survey_helper.QuantifierTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MULTIPLE", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.mapbox.mapbox_survey_helper.QuantifierTypes.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.QuantifierTypes"
}

### gui.mapbox.mapbox_survey_helper.Question

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_Question__answers", 
    "_Question__conditions", 
    "_Question__dependedQuestions", 
    "_Question__guiParameters", 
    "_Question__isMultiple", 
    "_Question__isRequired", 
    "_Question__linkedParameters", 
    "_Question__questionId", 
    "_Question__surveyGroup", 
    "_mapboxCtrl", 
    "clear", 
    "convertAnswers", 
    "getAnswers", 
    "getConditions", 
    "getDependedQuestions", 
    "getImage", 
    "getLinkedQuestionId", 
    "getPathPrefix", 
    "getQuestionId", 
    "getTitleParameters", 
    "isMultipleChoice", 
    "isReadyToShow", 
    "isRequired", 
    "isUsingIcons", 
    "updateDependedQuestions", 
    "validateAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.IQuestion"
  ]
}

### gui.mapbox.mapbox_survey_helper.Question.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.convertAnswers

- Kind: method
- Signature: (self, answers, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.getAnswers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.getDependedQuestions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.getLinkedQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.getPathPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.getQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.getTitleParameters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.isMultipleChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.isReadyToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.isRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.isUsingIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.updateDependedQuestions

- Kind: method
- Signature: (self, questionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.Question.validateAnswers

- Kind: method
- Signature: (self, answers, oldAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper.Question"
}

### gui.mapbox.mapbox_survey_helper.QuestionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ALTERNATIVE", 
    "IMAGE", 
    "INTERACTIVE_MAP", 
    "MULTIPLE_CHOICE", 
    "TABLE", 
    "TEXT", 
    "UNDEFINED", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.mapbox.mapbox_survey_helper._ImageQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuestionType"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

### gui.mapbox.mapbox_survey_helper._ImageQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._ImageQuestion"
}

### gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "convertAnswers", 
    "getQuestionType", 
    "validateAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

### gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.convertAnswers

- Kind: method
- Signature: (self, answers, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion"
}

### gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion"
}

### gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.validateAnswers

- Kind: method
- Signature: (self, answers, oldAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion"
}

### gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuestionType"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

### gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion"
}

### gui.mapbox.mapbox_survey_helper._TableQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TableQuestion__options", 
    "clear", 
    "convertAnswers", 
    "getOptions", 
    "getQuestionType", 
    "validateAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

### gui.mapbox.mapbox_survey_helper._TableQuestion.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

### gui.mapbox.mapbox_survey_helper._TableQuestion.convertAnswers

- Kind: method
- Signature: (self, answers, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

### gui.mapbox.mapbox_survey_helper._TableQuestion.getOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

### gui.mapbox.mapbox_survey_helper._TableQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

### gui.mapbox.mapbox_survey_helper._TableQuestion.validateAnswers

- Kind: method
- Signature: (self, answers, oldAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TableQuestion"
}

### gui.mapbox.mapbox_survey_helper._TextQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuestionType", 
    "validateAnswers"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

### gui.mapbox.mapbox_survey_helper._TextQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TextQuestion"
}

### gui.mapbox.mapbox_survey_helper._TextQuestion.validateAnswers

- Kind: method
- Signature: (self, answers, oldAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._TextQuestion"
}

### gui.mapbox.mapbox_survey_helper._VehicleQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "convertAnswers", 
    "getQuestionType"
  ], 
  "bases": [
    "gui.mapbox.mapbox_survey_helper.Question"
  ]
}

### gui.mapbox.mapbox_survey_helper._VehicleQuestion.convertAnswers

- Kind: method
- Signature: (self, answers, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._VehicleQuestion"
}

### gui.mapbox.mapbox_survey_helper._VehicleQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_survey_helper._VehicleQuestion"
}

### gui.mapbox.mapbox_survey_helper._logger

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

### gui.mapbox.mapbox_survey_helper.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mapbox.mapbox_survey_helper.findQuestionById

- Kind: function
- Signature: (qId, questions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mapbox.mapbox_survey_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mapbox.mapbox_survey_helper.getQuestionClass

- Kind: function
- Signature: (questionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mapbox.mapbox_survey_helper.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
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

- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__findSavedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__moveCommonAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion._AlternativeOneManyQuestion__updateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion.synchronizeAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeOneManyQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.AlternativeQuestion (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getAlternative (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getAlternatives (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getConditions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getLinkedQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.isReadyToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.isSyncronizedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.AlternativeQuestion.selectAlternative (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.AlternativeQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.IQuestion (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.Condition — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Condition.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Condition — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Condition.isValid (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Condition — DECLARES_PROPERTY → gui.mapbox.mapbox_survey_helper.Condition.requiredQuestionId (Runtime property descriptor)
- gui.mapbox.mapbox_survey_helper.Condition — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.Enum — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Enum._convert (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.isActive (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.isEnabled (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IMapboxController.showSurvey (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IMapboxController — DECLARES_PROPERTY → gui.mapbox.mapbox_survey_helper.IMapboxController.surveyManager (Runtime property descriptor)
- gui.mapbox.mapbox_survey_helper.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.getConditions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.getDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.getLinkedQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.getOptions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.getQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.isMultipleChoice (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.isReadyToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.isRequired (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.isSyncronizedAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.synchronizeAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.updateDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.IQuestion.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.IQuestion — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.QuantifierTypes — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.QuantifierTypes.hasValue (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.QuantifierTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.QuestionType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.getAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.getConditions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.getDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.getImage (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.getLinkedQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.getPathPrefix (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.getQuestionId (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.getTitleParameters (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.isMultipleChoice (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.isReadyToShow (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.isRequired (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.isUsingIcons (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.updateDependedQuestions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper.Question.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper.Question — INHERITS → gui.mapbox.mapbox_survey_helper.IQuestion (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._ImageQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._ImageQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._ImageQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._InteractiveMapQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._MulptipleChoiceQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._TableQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._TableQuestion.clear (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._TableQuestion.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._TableQuestion.getOptions (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._TableQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._TableQuestion.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TableQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._TextQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._TextQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TextQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._TextQuestion.validateAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._TextQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper._VehicleQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._VehicleQuestion.convertAnswers (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._VehicleQuestion — DECLARES_METHOD → gui.mapbox.mapbox_survey_helper._VehicleQuestion.getQuestionType (Runtime class dictionary)
- gui.mapbox.mapbox_survey_helper._VehicleQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.Question (Runtime class __bases__)
- gui.mapbox.mapbox_survey_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.mapbox.mapbox_survey_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper — IMPORTS → json (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper — IMPORTS → logging (Runtime module namespace reference)
- gui.mapbox.mapbox_survey_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:26Z | runtime_introspection | Read-only REPL inventory: 108 symbols and 108 relationships.
