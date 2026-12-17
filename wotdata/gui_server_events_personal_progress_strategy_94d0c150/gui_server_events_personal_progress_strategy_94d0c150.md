# gui.server_events.personal_progress.strategy runtime API

- Module: gui.server_events.personal_progress.strategy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:27Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.server_events.personal_progress.strategy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AverageProgressGetter", 
    "BiathlonLabelGetter", 
    "BiathlonProgressGetter", 
    "BinaryProgressGetter", 
    "CounterLabelGetter", 
    "CounterProgressGetter", 
    "ILabelGetter", 
    "IProgressGetter", 
    "LimitedTriesLabelGetter", 
    "PERSONAL_MISSIONS", 
    "QUEST_PROGRESS_BASE", 
    "QUEST_PROGRESS_STATE", 
    "SeriesLabelGetter", 
    "ValueProgressGetter", 
    "_logger", 
    "i18n", 
    "logging", 
    "text_styles", 
    "typing"
  ]
}

### gui.server_events.personal_progress.strategy.AverageProgressGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAverageGoal", 
    "getAverageValue"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.ValueProgressGetter"
  ]
}

### gui.server_events.personal_progress.strategy.AverageProgressGetter.getAverageGoal

- Kind: method
- Signature: (cls, progress, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.AverageProgressGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progress", 
      "counter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.AverageProgressGetter.getAverageValue

- Kind: method
- Signature: (cls, progress, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.AverageProgressGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progress", 
      "counter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.BiathlonLabelGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getCompleteLabel", 
    "getHeaderLabel"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.ILabelGetter"
  ]
}

### gui.server_events.personal_progress.strategy.BiathlonLabelGetter._getCompleteLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.BiathlonLabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.BiathlonLabelGetter.getHeaderLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.BiathlonLabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.BiathlonProgressGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBiathlonProgress", 
    "getCurrent", 
    "getGoal"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.IProgressGetter"
  ]
}

### gui.server_events.personal_progress.strategy.BiathlonProgressGetter.getBiathlonProgress

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.BiathlonProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.BiathlonProgressGetter.getCurrent

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.BiathlonProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.BiathlonProgressGetter.getGoal

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.BiathlonProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.BinaryProgressGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MAX_GOAL_VALUE", 
    "getCurrent", 
    "getGoal"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.IProgressGetter"
  ]
}

### gui.server_events.personal_progress.strategy.BinaryProgressGetter.getCurrent

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.BinaryProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.BinaryProgressGetter.getGoal

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.BinaryProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.CounterLabelGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getHeaderLabel"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.ILabelGetter"
  ]
}

### gui.server_events.personal_progress.strategy.CounterLabelGetter.getHeaderLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.CounterLabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.CounterProgressGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCurrent", 
    "getGoal"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.IProgressGetter"
  ]
}

### gui.server_events.personal_progress.strategy.CounterProgressGetter.getCurrent

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.CounterProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.CounterProgressGetter.getGoal

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.CounterProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.ILabelGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCompleteLabel", 
    "getBottomLabel", 
    "getHeaderLabel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.strategy.ILabelGetter._getCompleteLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.ILabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.ILabelGetter.getBottomLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.ILabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.ILabelGetter.getHeaderLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.ILabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.IProgressGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCurrent", 
    "getGoal"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.strategy.IProgressGetter.getCurrent

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.IProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.IProgressGetter.getGoal

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.IProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getBottomLabel", 
    "getHeaderLabel"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.ILabelGetter"
  ]
}

### gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter.getBottomLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter.getHeaderLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 260, 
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

### gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.chainNameByVehicleType

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.getAllianceDetails

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.getAllianceName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.getMultiplierDescr

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Kind: method
- Signature: (cls, mpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mpType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.QUEST_PROGRESS_BASE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 100, 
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

### gui.server_events.personal_progress.strategy.QUEST_PROGRESS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.server_events.personal_progress.strategy.SeriesLabelGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getHeaderLabel"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.ILabelGetter"
  ]
}

### gui.server_events.personal_progress.strategy.SeriesLabelGetter.getHeaderLabel

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.SeriesLabelGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.ValueProgressGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCurrent", 
    "getGoal"
  ], 
  "bases": [
    "gui.server_events.personal_progress.strategy.IProgressGetter"
  ]
}

### gui.server_events.personal_progress.strategy.ValueProgressGetter.getCurrent

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.ValueProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy.ValueProgressGetter.getGoal

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.strategy.ValueProgressGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/strategy.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.strategy._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.personal_progress.strategy.AverageProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.AverageProgressGetter.getAverageGoal (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.AverageProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.AverageProgressGetter.getAverageValue (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.AverageProgressGetter — INHERITS → gui.server_events.personal_progress.strategy.ValueProgressGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.BiathlonLabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.BiathlonLabelGetter._getCompleteLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.BiathlonLabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.BiathlonLabelGetter.getHeaderLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.BiathlonLabelGetter — INHERITS → gui.server_events.personal_progress.strategy.ILabelGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.BiathlonProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.BiathlonProgressGetter.getBiathlonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.BiathlonProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.BiathlonProgressGetter.getCurrent (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.BiathlonProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.BiathlonProgressGetter.getGoal (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.BiathlonProgressGetter — INHERITS → gui.server_events.personal_progress.strategy.IProgressGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.BinaryProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.BinaryProgressGetter.getCurrent (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.BinaryProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.BinaryProgressGetter.getGoal (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.BinaryProgressGetter — INHERITS → gui.server_events.personal_progress.strategy.IProgressGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.CounterLabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.CounterLabelGetter.getHeaderLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.CounterLabelGetter — INHERITS → gui.server_events.personal_progress.strategy.ILabelGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.CounterProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.CounterProgressGetter.getCurrent (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.CounterProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.CounterProgressGetter.getGoal (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.CounterProgressGetter — INHERITS → gui.server_events.personal_progress.strategy.IProgressGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.ILabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.ILabelGetter._getCompleteLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.ILabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.ILabelGetter.getBottomLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.ILabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.ILabelGetter.getHeaderLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.ILabelGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.IProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.IProgressGetter.getCurrent (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.IProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.IProgressGetter.getGoal (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.IProgressGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter.getBottomLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter.getHeaderLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.LimitedTriesLabelGetter — INHERITS → gui.server_events.personal_progress.strategy.ILabelGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.PERSONAL_MISSIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.QUEST_PROGRESS_BASE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.SeriesLabelGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.SeriesLabelGetter.getHeaderLabel (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.SeriesLabelGetter — INHERITS → gui.server_events.personal_progress.strategy.ILabelGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy.ValueProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.ValueProgressGetter.getCurrent (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.ValueProgressGetter — DECLARES_METHOD → gui.server_events.personal_progress.strategy.ValueProgressGetter.getGoal (Runtime class dictionary)
- gui.server_events.personal_progress.strategy.ValueProgressGetter — INHERITS → gui.server_events.personal_progress.strategy.IProgressGetter (Runtime class __bases__)
- gui.server_events.personal_progress.strategy — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.personal_progress.strategy — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.server_events.personal_progress.strategy — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.server_events.personal_progress.strategy — IMPORTS → logging (Runtime module namespace reference)
- gui.server_events.personal_progress.strategy — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:27Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 46 relationships.
