# gui.doc_loaders.surveys_loader runtime API

- Module: gui.doc_loaders.surveys_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:02Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.doc_loaders.surveys_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AlternativeOneManyQuestion", 
    "AlternativeQuestion", 
    "Condition", 
    "QuantifierTypes", 
    "SoftException", 
    "_AdditionalParam", 
    "_GuiParams", 
    "_Responses", 
    "_SURVEYS", 
    "_SURVEYS_XML_PATH", 
    "_Survey", 
    "_TextParams", 
    "_logger", 
    "_readAlternativeQuestion", 
    "_readCondition", 
    "_readConditions", 
    "_readGuiParameters", 
    "_readLinkedParameters", 
    "_readOptions", 
    "_readQuestion", 
    "_readResponses", 
    "_readSomeSourceSection", 
    "_readSourceSection", 
    "_readSurveys", 
    "absolute_import", 
    "defaultdict", 
    "findFirst", 
    "findQuestionById", 
    "getQuestionClass", 
    "getSurvey", 
    "logging", 
    "namedtuple", 
    "resource_helper"
  ]
}

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__findSavedAnswers

- Kind: method
- Signature: (qId, surveyData, choices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "qId", 
      "surveyData", 
      "choices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__moveCommonAnswers

- Kind: method
- Signature: (self, qId1, qId2, surveyData, choices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "qId1", 
      "qId2", 
      "surveyData", 
      "choices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__updateAnswers

- Kind: method
- Signature: (qId, surveyData, leftAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "qId", 
      "surveyData", 
      "leftAnswers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion.synchronizeAnswers

- Kind: method
- Signature: (self, surveyData, altQuestion, newAnswers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "surveyData", 
      "altQuestion", 
      "newAnswers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.doc_loaders.surveys_loader.AlternativeQuestion.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getAlternative

- Kind: method
- Signature: (self, questionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questionId"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getAlternatives

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getDependedQuestions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questionId"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getLinkedQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getQuestionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.getQuestionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.isReadyToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.isSyncronizedAnswers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.AlternativeQuestion.selectAlternative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.AlternativeQuestion", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.Condition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.doc_loaders.surveys_loader.Condition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.Condition.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.Condition.requiredQuestionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader.Condition"
}

### gui.doc_loaders.surveys_loader.QuantifierTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.doc_loaders.surveys_loader.QuantifierTypes.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader.QuantifierTypes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.SoftException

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

### gui.doc_loaders.surveys_loader._AdditionalParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AdditionalParam(fromQuestion, answers, options)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "answers", 
    "fromQuestion", 
    "options"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.surveys_loader._AdditionalParam._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam", 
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

### gui.doc_loaders.surveys_loader._AdditionalParam._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AdditionalParam object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam", 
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

### gui.doc_loaders.surveys_loader._AdditionalParam._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AdditionalParam object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam", 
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

### gui.doc_loaders.surveys_loader._AdditionalParam.answers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

### gui.doc_loaders.surveys_loader._AdditionalParam.fromQuestion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

### gui.doc_loaders.surveys_loader._AdditionalParam.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._AdditionalParam"
}

### gui.doc_loaders.surveys_loader._GuiParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_GuiParams(pathPrefix, image, showIcons, useMapId, useLinkedParams)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "image", 
    "pathPrefix", 
    "showIcons", 
    "useLinkedParams", 
    "useMapId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.surveys_loader._GuiParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams", 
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

### gui.doc_loaders.surveys_loader._GuiParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _GuiParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams", 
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

### gui.doc_loaders.surveys_loader._GuiParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _GuiParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams", 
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

### gui.doc_loaders.surveys_loader._GuiParams.image

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

### gui.doc_loaders.surveys_loader._GuiParams.pathPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

### gui.doc_loaders.surveys_loader._GuiParams.showIcons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

### gui.doc_loaders.surveys_loader._GuiParams.useLinkedParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

### gui.doc_loaders.surveys_loader._GuiParams.useMapId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._GuiParams"
}

### gui.doc_loaders.surveys_loader._Responses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Responses(variants, responseGroups)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "responseGroups", 
    "variants"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.surveys_loader._Responses._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._Responses", 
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

### gui.doc_loaders.surveys_loader._Responses._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Responses object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._Responses", 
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

### gui.doc_loaders.surveys_loader._Responses._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Responses object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._Responses", 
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

### gui.doc_loaders.surveys_loader._Responses.responseGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Responses"
}

### gui.doc_loaders.surveys_loader._Responses.variants

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Responses"
}

### gui.doc_loaders.surveys_loader._SURVEYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.doc_loaders.surveys_loader._SURVEYS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.surveys_loader._Survey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Survey(surveyGroup, surveyId, questions)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "questions", 
    "surveyGroup", 
    "surveyId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.surveys_loader._Survey._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._Survey", 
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

### gui.doc_loaders.surveys_loader._Survey._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Survey object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._Survey", 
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

### gui.doc_loaders.surveys_loader._Survey._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Survey object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._Survey", 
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

### gui.doc_loaders.surveys_loader._Survey.questions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

### gui.doc_loaders.surveys_loader._Survey.surveyGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

### gui.doc_loaders.surveys_loader._Survey.surveyId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._Survey"
}

### gui.doc_loaders.surveys_loader._TextParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TextParams(param, isJoined)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isJoined", 
    "param"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.doc_loaders.surveys_loader._TextParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams", 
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

### gui.doc_loaders.surveys_loader._TextParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TextParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams", 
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

### gui.doc_loaders.surveys_loader._TextParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TextParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams", 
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

### gui.doc_loaders.surveys_loader._TextParams.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams"
}

### gui.doc_loaders.surveys_loader._TextParams.param

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.surveys_loader._TextParams"
}

### gui.doc_loaders.surveys_loader._logger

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

### gui.doc_loaders.surveys_loader._readAlternativeQuestion

- Kind: function
- Signature: (surveyGroup, questionSection, questionTypes, qId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "surveyGroup", 
      "questionSection", 
      "questionTypes", 
      "qId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readCondition

- Kind: function
- Signature: (section, isRequired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "isRequired"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readConditions

- Kind: function
- Signature: (section, isRequired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "isRequired"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readGuiParameters

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readLinkedParameters

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readOptions

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readQuestion

- Kind: function
- Signature: (surveyGroup, questionSection, questionTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "surveyGroup", 
      "questionSection", 
      "questionTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readResponses

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readSomeSourceSection

- Kind: function
- Signature: (section, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readSourceSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader._readSurveys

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
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.doc_loaders.surveys_loader.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.findQuestionById

- Kind: function
- Signature: (qId, questions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "qId", 
      "questions"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.getQuestionClass

- Kind: function
- Signature: (questionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questionType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/mapbox/mapbox_survey_helper.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.getSurvey

- Kind: function
- Signature: (bonusType, surveyId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusType", 
      "surveyId"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/surveys_loader.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.surveys_loader.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__findSavedAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__moveCommonAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion._AlternativeOneManyQuestion__updateAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion.synchronizeAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeOneManyQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.AlternativeQuestion (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.clear (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.getAlternative (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.getAlternatives (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.getConditions (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.getDependedQuestions (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.getLinkedQuestionId (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.getQuestionId (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.getQuestionType (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.isReadyToShow (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.isSyncronizedAnswers (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — DECLARES_METHOD → gui.doc_loaders.surveys_loader.AlternativeQuestion.selectAlternative (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.AlternativeQuestion — INHERITS → gui.mapbox.mapbox_survey_helper.IQuestion (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.Condition — DECLARES_METHOD → gui.doc_loaders.surveys_loader.Condition.clear (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.Condition — DECLARES_METHOD → gui.doc_loaders.surveys_loader.Condition.isValid (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.Condition — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader.Condition.requiredQuestionId (Runtime property descriptor)
- gui.doc_loaders.surveys_loader.Condition — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.QuantifierTypes — DECLARES_METHOD → gui.doc_loaders.surveys_loader.QuantifierTypes.hasValue (Runtime class dictionary)
- gui.doc_loaders.surveys_loader.QuantifierTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._AdditionalParam — DECLARES_METHOD → gui.doc_loaders.surveys_loader._AdditionalParam._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._AdditionalParam — DECLARES_METHOD → gui.doc_loaders.surveys_loader._AdditionalParam._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._AdditionalParam — DECLARES_METHOD → gui.doc_loaders.surveys_loader._AdditionalParam._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._AdditionalParam — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._AdditionalParam.answers (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._AdditionalParam — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._AdditionalParam.fromQuestion (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._AdditionalParam — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._AdditionalParam.options (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._AdditionalParam — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._GuiParams — DECLARES_METHOD → gui.doc_loaders.surveys_loader._GuiParams._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._GuiParams — DECLARES_METHOD → gui.doc_loaders.surveys_loader._GuiParams._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._GuiParams — DECLARES_METHOD → gui.doc_loaders.surveys_loader._GuiParams._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._GuiParams — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._GuiParams.image (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._GuiParams.pathPrefix (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._GuiParams.showIcons (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._GuiParams.useLinkedParams (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._GuiParams.useMapId (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._GuiParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._Responses — DECLARES_METHOD → gui.doc_loaders.surveys_loader._Responses._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Responses — DECLARES_METHOD → gui.doc_loaders.surveys_loader._Responses._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Responses — DECLARES_METHOD → gui.doc_loaders.surveys_loader._Responses._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Responses — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._Responses.responseGroups (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Responses — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._Responses.variants (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Responses — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._Survey — DECLARES_METHOD → gui.doc_loaders.surveys_loader._Survey._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Survey — DECLARES_METHOD → gui.doc_loaders.surveys_loader._Survey._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Survey — DECLARES_METHOD → gui.doc_loaders.surveys_loader._Survey._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._Survey — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._Survey.questions (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Survey — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._Survey.surveyGroup (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Survey — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._Survey.surveyId (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._Survey — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader._TextParams — DECLARES_METHOD → gui.doc_loaders.surveys_loader._TextParams._asdict (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._TextParams — DECLARES_METHOD → gui.doc_loaders.surveys_loader._TextParams._make (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._TextParams — DECLARES_METHOD → gui.doc_loaders.surveys_loader._TextParams._replace (Runtime class dictionary)
- gui.doc_loaders.surveys_loader._TextParams — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._TextParams.isJoined (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._TextParams — DECLARES_PROPERTY → gui.doc_loaders.surveys_loader._TextParams.param (Runtime property descriptor)
- gui.doc_loaders.surveys_loader._TextParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.surveys_loader.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.doc_loaders.surveys_loader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.doc_loaders.surveys_loader — IMPORTS → logging (Runtime module namespace reference)
- gui.doc_loaders.surveys_loader — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:02Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 63 relationships.
