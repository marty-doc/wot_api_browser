# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:08Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EVENT_BOARDS", 
    "EventBoardsFilterPopover", 
    "EventBoardsResultFilterPopoverViewMeta", 
    "absolute_import", 
    "makeFiltersVO", 
    "makeTooltip"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 271, 
  "attribute_names": [
    "AWARDS_CLASS_AT_SPG", 
    "AWARDS_CLASS_HEAVYTANK", 
    "AWARDS_CLASS_LIGHTTANK", 
    "AWARDS_CLASS_MEDIUMTANK", 
    "AWARDS_CLASS_SPG", 
    "AWARDS_LEVEL", 
    "AWARDS_NATION_CHINA", 
    "AWARDS_NATION_CZECH", 
    "AWARDS_NATION_FRANCE", 
    "AWARDS_NATION_GERMANY", 
    "AWARDS_NATION_JAPAN", 
    "AWARDS_NATION_POLAND", 
    "AWARDS_NATION_SWEDEN", 
    "AWARDS_NATION_UK", 
    "AWARDS_NATION_USA", 
    "AWARDS_NATION_USSR", 
    "AWARDS_TOOLTIP_CLASS", 
    "AWARDS_TOOLTIP_LEVEL", 
    "AWARDS_TOOLTIP_NATION", 
    "AWARDS_VEHICLE", 
    "BADGESGROUP_TOOLTIP_HEADER", 
    "BADGE_TOOLTIP_DESCRIPTION", 
    "BLOCK_AWARD", 
    "BLOCK_OBJECTIVE", 
    "BLOCK_TASK", 
    "BUTTON_AWARDS", 
    "BUTTON_AWARDS_TOOLTIP", 
    "BUTTON_REGULATIONS", 
    "BUTTON_REGULATIONS_TOOLTIP", 
    "CONDITION_BATTLETYPE_RANDOM", 
    "CONDITION_BATTLETYPE_RANKED", 
    "CONDITION_BATTLETYPE_SQUADALLOWED", 
    "CONDITION_BATTLETYPE_SQUADNOTALLOWED", 
    "CONDITION_PRIMETIME_ANY", 
    "CONDITION_PRIMETIME_CHOSEN", 
    "CONDITION_VEHICLE_CHOSEN", 
    "CONDITION_VEHICLE_EXIST", 
    "CONDITION_VEHICLE_MISSING", 
    "CONDITION_VEHICLE_SINGLE", 
    "EXCEL_AWARD_TITLE", 
    "EXCEL_BTNCLOSE", 
    "EXCEL_GROUP_TITLE", 
    "EXCEL_HEADER_REASON_BATTLESLEFT", 
    "EXCEL_NODATA", 
    "EXCEL_PARTICIPATE_JOIN", 
    "EXCEL_PARTICIPATE_NOTPARTICIPATED", 
    "EXCEL_SUBHEADER", 
    "HEADER_PARTICIPATE_BUTTON_JOIN", 
    "HEADER_PARTICIPATE_BUTTON_LEAVE", 
    "HEADER_PARTICIPATE_FINISHED", 
    "HEADER_PARTICIPATE_NOTSTARTED", 
    "HEADER_PARTICIPATE_REASON_BYAGE", 
    "HEADER_PARTICIPATE_REASON_CANTJOIN", 
    "HEADER_PARTICIPATE_REASON_LEFTEVENT", 
    "HEADER_PARTICIPATE_STARTED", 
    "HEADER_TIMER", 
    "MAINTENANCE_BODY", 
    "MAINTENANCE_TITLE", 
    "MAINTENANCE_UPDATE", 
    "NOTIFICATION_BUTTONS_DETAILS", 
    "NOTIFICATION_EVENTFINISHED_BODY", 
    "NOTIFICATION_EVENTFINISHED_HEADER", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_CONDITIONSFAILED_BODY", 
    "NOTIFICATION_EVENTJOIN_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTSTARTED_BODY", 
    "NOTIFICATION_EVENTSTARTED_HEADER", 
    "NOTIFICATION_UNKNOWNERROR_BODY", 
    "ORDERS_TITLE", 
    "POPOVER_BUTTONS_CANCEL", 
    "POPOVER_BUTTONS_RATING", 
    "POPOVER_BUTTONS_SELECT", 
    "POPOVER_NOVEHICLES", 
    "POPOVER_RESETFILTER", 
    "POPOVER_TITLE", 
    "POPOVER_TITLE_VEHICLE", 
    "POPOVER_TOOLTIP_CLASS", 
    "POPOVER_TOOLTIP_LEVEL", 
    "POPOVER_TOOLTIP_NATION", 
    "SERVER_LIST", 
    "SERVER_NOSUITABLE_BODY", 
    "SERVER_NOSUITABLE_HEADER", 
    "SERVER_NOSUITABLE_SERVER", 
    "STATUS_BESTRESULTS_MANY", 
    "STATUS_BESTRESULTS_ONE", 
    "STATUS_CANTJOIN_NOTAVAILABLE", 
    "STATUS_CANTJOIN_REASON_BANNED", 
    "STATUS_CANTJOIN_REASON_BYAGE", 
    "STATUS_CANTJOIN_REASON_BYBATTLESCOUNT", 
    "STATUS_CANTJOIN_REASON_BYWINRATEHIGH", 
    "STATUS_CANTJOIN_REASON_BYWINRATELOW", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_MANY", 
    "STATUS_CANTJOIN_REASON_MORETHANONE", 
    "STATUS_CANTJOIN_REASON_OUTOFRATING", 
    "STATUS_CANTJOIN_REASON_SPECIAL", 
    "STATUS_CANTJOIN_REASON_VEHICLESMISSING", 
    "STATUS_PARTICIPATE_CANTJOIN", 
    "STATUS_PARTICIPATE_NEEDMOREBATTLES", 
    "STATUS_PARTICIPATE_NOTPARTICIPATED", 
    "SUMMARY_AVERAGEDAMAGE", 
    "SUMMARY_AVERAGEDAMAGEASSISTED", 
    "SUMMARY_AVERAGEXP", 
    "SUMMARY_BATTLES", 
    "SUMMARY_DAMAGE", 
    "SUMMARY_DAMAGEASSIST", 
    "SUMMARY_DAMAGEBLOCKED", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_AWARD", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_GROUP", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_POSITION", 
    "SUMMARY_DESCRIPTION_MAX_CLASS", 
    "SUMMARY_DESCRIPTION_MAX_ENUM", 
    "SUMMARY_DESCRIPTION_MAX_LEVEL", 
    "SUMMARY_DESCRIPTION_MAX_NATION", 
    "SUMMARY_DESCRIPTION_MAX_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMN_NATION", 
    "SUMMARY_DESCRIPTION_SUMN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMSEQN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUM_CLASS", 
    "SUMMARY_DESCRIPTION_SUM_ENUM", 
    "SUMMARY_DESCRIPTION_SUM_LEVEL", 
    "SUMMARY_DESCRIPTION_SUM_NATION", 
    "SUMMARY_DESCRIPTION_SUM_VEHICLE", 
    "SUMMARY_DESTROYEDVEHICLES", 
    "SUMMARY_FIGHTINSQUAAD", 
    "SUMMARY_FIGHTNOTINSQUAAD", 
    "SUMMARY_ORIGINALXP", 
    "SUMMARY_PARAM_ALL_ENUM", 
    "SUMMARY_PARAM_MAX_DAMAGEASSISTED", 
    "SUMMARY_PARAM_MAX_DAMAGEDEALT", 
    "SUMMARY_PARAM_MAX_ORIGINALXP", 
    "SUMMARY_PARAM_MAX_XP", 
    "SUMMARY_PARAM_SUMALL_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMALL_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMALL_ORIGINALXP", 
    "SUMMARY_PARAM_SUMALL_WINS", 
    "SUMMARY_PARAM_SUMALL_XP", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMMSEQN_XP", 
    "SUMMARY_PARAM_SUMN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMN_XP", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMSEQN_XP", 
    "SUMMARY_POSITION", 
    "SUMMARY_RESULT_DRAW", 
    "SUMMARY_RESULT_ENUM", 
    "SUMMARY_RESULT_LOSS", 
    "SUMMARY_RESULT_WIN", 
    "SUMMARY_STATUS", 
    "SUMMARY_WINRATE", 
    "TABLE_HEADER_PLAYER", 
    "TABLE_HEADER_POSITION", 
    "TABLE_SELECTPARTICIPATEBTN", 
    "TABLE_SELECTRATINGBTN", 
    "TABLE_SELECTREGISTRATIONBTN", 
    "TABLE_STRIPE_ALL_TITLE_ENUM", 
    "TABLE_STRIPE_BRONZE_TITLE", 
    "TABLE_STRIPE_GOLDCUSTOM_TITLE", 
    "TABLE_STRIPE_GOLD_TITLE", 
    "TABLE_STRIPE_IRON_TITLE", 
    "TABLE_STRIPE_SILVER_TITLE", 
    "TABLE_STRIPE_WOOD_TITLE", 
    "TASK_EVENTTYPE_ALL", 
    "TASK_EVENTTYPE_CLASS", 
    "TASK_EVENTTYPE_ENUM", 
    "TASK_EVENTTYPE_LEVEL", 
    "TASK_EVENTTYPE_NATION", 
    "TASK_EVENTTYPE_VEHICLE", 
    "TASK_OBJECTIVE_ALL_ENUM", 
    "TASK_OBJECTIVE_MAX_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_MAX_DAMAGEDEALT", 
    "TASK_OBJECTIVE_MAX_ORIGINALXP", 
    "TASK_OBJECTIVE_MAX_XP", 
    "TASK_OBJECTIVE_SUM_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_SUM_DAMAGEDEALT", 
    "TASK_OBJECTIVE_SUM_ORIGINALXP", 
    "TASK_OBJECTIVE_SUM_WINS", 
    "TASK_OBJECTIVE_SUM_XP", 
    "TASK_OBJPARAM_DAMAGEASSISTED", 
    "TASK_OBJPARAM_DAMAGEDEALT", 
    "TASK_OBJPARAM_ORIGINALXP", 
    "TASK_OBJPARAM_WINS", 
    "TASK_OBJPARAM_XP", 
    "TASK_SELECTION_ENUM", 
    "TASK_SELECTION_MAX", 
    "TASK_SELECTION_SUMALL", 
    "TASK_SELECTION_SUMMSEQN", 
    "TASK_SELECTION_SUMN", 
    "TASK_SELECTION_SUMSEQN", 
    "TIME_DAY_ENUM", 
    "TIME_DAY_TODAY", 
    "TIME_DAY_TOMORROW", 
    "TIME_DAY_YESTERDAY", 
    "TIME_EVENTFINISHED", 
    "TIME_PERIOD_DAY", 
    "TIME_PERIOD_ENUM", 
    "TIME_PERIOD_HOUR", 
    "TIME_PERIOD_MINUTE", 
    "TIME_TIMETO_END", 
    "TIME_TIMETO_ENDREGISTRATION", 
    "TIME_TIMETO_START", 
    "TOOLTIP_AWARDICON", 
    "TOOLTIP_TOP

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_description_max

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_description_sum

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_description_sumn

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_description_sumseqn

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_param_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_result

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.table_stripe_all_title

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.task_eventtype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.task_objective_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.time_day

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.time_period

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.tooltip_top_amount

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.tooltip_top_description_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/EVENT_BOARDS.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "changeFilter", 
    "onWindowClose", 
    "setData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover.changeFilter

- Kind: method
- Signature: (self, lid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_filter_popover.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_filter_popover.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover.setData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventData", 
      "onApply", 
      "leaderboardID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_filter_popover.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setInitDataS", 
    "changeFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsResultFilterPopoverViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta.changeFilter

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsResultFilterPopoverViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.makeFiltersVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "eventType", 
      "filters", 
      "selected", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_description_max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_description_sum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_description_sumn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_description_sumseqn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_param_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.summary_result (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.table_stripe_all_title (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.task_eventtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.task_objective_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.time_day (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.time_period (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.tooltip_top_amount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS.tooltip_top_description_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EVENT_BOARDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsFilterPopover — INHERITS → gui.Scaleform.daapi.view.meta.EventBoardsResultFilterPopoverViewMeta.EventBoardsResultFilterPopoverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover.EventBoardsResultFilterPopoverViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:08Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 22 relationships.
