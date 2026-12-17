# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:11Z
- Symbols: 374
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "BigWorld", 
    "EVENTBOARDS_ALIASES", 
    "EVENT_BOARDS", 
    "EVENT_BUS_SCOPE", 
    "EventBoardsAwardGroup", 
    "EventBoardsMaintenance", 
    "EventBoardsPagination", 
    "EventBoardsTableView", 
    "EventBoardsTableViewMeta", 
    "EventSettings", 
    "IConnectionManager", 
    "IEventBoardController", 
    "IItemsCache", 
    "LeaderBoard", 
    "LeaderboardData", 
    "LobbySubView", 
    "MyInfo", 
    "ONE_MINUTE", 
    "RES_ICONS", 
    "SFViewLoadParams", 
    "TOOLTIPS", 
    "_es", 
    "_ms", 
    "_psr", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "events", 
    "formatErrorTextWithIcon", 
    "formatUpdateTime", 
    "g_eventBus", 
    "getFullName", 
    "getStatusCountStyle", 
    "getStatusTitleStyle", 
    "icons", 
    "makeAwardGroupDataTooltipVO", 
    "makeCantJoinReasonTextVO", 
    "makeEventBoardsTableDataVO", 
    "makeEventBoardsTableViewStatusVO", 
    "makeParameterTooltipVO", 
    "makeTableHeaderVO", 
    "makeTableViewBackgroundVO", 
    "makeTableViewHeaderVO", 
    "makeTooltip", 
    "namedtuple", 
    "partial", 
    "text_styles", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENTBOARDS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AWARD_STRIPE_RENDERER", 
    "BASE_PLAYER_AWARD_RENDERER", 
    "BASE_PLAYER_BATTLE_RENDERER", 
    "EVENTBOARDS_AWARD_RENDERER_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_LINKAGE", 
    "EVENTBOARDS_DETAILS_AWARDS_VIEW", 
    "EVENTBOARDS_DETAILS_BATTLE_ALIAS", 
    "EVENTBOARDS_DETAILS_BATTLE_LINKAGE", 
    "EVENTBOARDS_DETAILS_BATTLE_VIEW", 
    "EVENTBOARDS_DETAILS_BROWSER_ALIAS", 
    "EVENTBOARDS_DETAILS_BROWSER_LINKAGE", 
    "EVENTBOARDS_DETAILS_BROWSER_VIEW", 
    "EVENTBOARDS_DETAILS_CONTAINER_VIEW", 
    "EVENTBOARDS_DETAILS_VEHICLES_ALIAS", 
    "EVENTBOARDS_DETAILS_VEHICLES_LINKAGE", 
    "EVENTBOARDS_DETAILS_VEHICLES_VIEW", 
    "RESULT_FILTER_POPOVER_ALIAS", 
    "RESULT_FILTER_POPOVER_VEHICLES_ALIAS", 
    "TOP_PLAYER_AWARD_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_max

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sum

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sumn

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sumseqn

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_param_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_result

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.table_stripe_all_title

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_eventtype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_objective_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.time_day

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.time_period

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.tooltip_top_amount

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.tooltip_top_description_all

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "setActiveRewardGroup", 
    "showGroup"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AwardGroupsMeta.AwardGroupsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup.setActiveRewardGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_award_group.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup.showGroup

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_award_group.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_maintenance.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "showPage", 
    "updatePage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PaginationMeta.PaginationMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination.showPage

- Kind: method
- Signature: (self, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_pagination.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination.updatePage

- Kind: method
- Signature: (self, page, pagesAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "page", 
      "pagesAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_pagination.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "MAX_AWARD_GROUPS", 
    "MAX_CATEGORY", 
    "MIN_CATEGORY", 
    "MY_RANK", 
    "TOP_POSITION_RANK", 
    "_EventBoardsTableView__calculateRewardCategories", 
    "_EventBoardsTableView__cleanUp", 
    "_EventBoardsTableView__fetchEventData", 
    "_EventBoardsTableView__fetchLeaderboardPageData", 
    "_EventBoardsTableView__fetchMyLeaderboardInfo", 
    "_EventBoardsTableView__getCategoryByRank", 
    "_EventBoardsTableView__getMyPosition", 
    "_EventBoardsTableView__getPositionByRank", 
    "_EventBoardsTableView__moveToMyPlace", 
    "_EventBoardsTableView__onViewLoaded", 
    "_EventBoardsTableView__scrollToRank", 
    "_EventBoardsTableView__setMaintenance", 
    "_EventBoardsTableView__setPlayerData", 
    "_EventBoardsTableView__setWaiting", 
    "_EventBoardsTableView__updateHeader", 
    "_EventBoardsTableView__updatePage", 
    "_EventBoardsTableView__updateRewardCategoriesPlayers", 
    "_EventBoardsTableView__updateStatus", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "changeLeaderboard", 
    "closeView", 
    "eventData", 
    "eventsController", 
    "getEventID", 
    "itemsCache", 
    "leaderboardID", 
    "onRefresh", 
    "onShowRewardCategory", 
    "onStepPage", 
    "participateStatusClick", 
    "playerClick", 
    "setMyPlace", 
    "showNextAward"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.EventBoardsTableViewMeta.EventBoardsTableViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__calculateRewardCategories

- Kind: method
- Signature: (self, rewardGroups, leaderboardViewSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardGroups", 
      "leaderboardViewSize"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchEventData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchLeaderboardPageData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getCategoryByRank

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getMyPosition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getPositionByRank

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__moveToMyPlace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__scrollToRank

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setMaintenance

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setPlayerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setWaiting

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updatePage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateRewardCategoriesPlayers

- Kind: method
- Signature: (self, rewardCategories, rewards, excelItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rewardCategories", 
      "rewards", 
      "excelItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.changeLeaderboard

- Kind: method
- Signature: (self, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leaderboardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.eventData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.leaderboardID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onShowRewardCategory

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categoryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onStepPage

- Kind: method
- Signature: (self, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.participateStatusClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.playerClick

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.setMyPlace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.showNextAward

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_table_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "as_setAwardsStripesS", 
    "as_setBackgroundS", 
    "as_setEmptyDataS", 
    "as_setHeaderDataS", 
    "as_setMaintenanceS", 
    "as_setMyPlaceS", 
    "as_setMyPlaceTooltipS", 
    "as_setMyPlaceVisibleS", 
    "as_setScrollPosS", 
    "as_setStatusDataS", 
    "as_setStatusVisibleS", 
    "as_setTableDataS", 
    "as_setTableHeaderDataS", 
    "as_setWaitingS", 
    "closeView", 
    "participateStatusClick", 
    "playerClick", 
    "setMyPlace", 
    "showNextAward"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setAwardsStripesS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setBackgroundS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setEmptyDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setHeaderDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMaintenanceS

- Kind: method
- Signature: (self, visible, message1, message2, buttonLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "visible", 
      "message1", 
      "message2", 
      "buttonLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceTooltipS

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceVisibleS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setScrollPosS

- Kind: method
- Signature: (self, value, centered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "centered"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setStatusDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setStatusVisibleS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setTableDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setTableHeaderDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setWaitingS

- Kind: method
- Signature: (self, visible, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "visible", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.participateStatusClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.playerClick

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.setMyPlace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.showNextAward

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsTableViewMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "EVENT_DAYS_LEFT_TO_START", 
    "EVENT_FINISHED_DURATION", 
    "EVENT_STARTED_DURATION_PERCENTAGE", 
    "EVENT_TO_END_DATA_DURATION_PERCENTAGE", 
    "_CUSTOM_UI_BATTLE_TYPES", 
    "_EventSettings__getImage", 
    "_EventSettings__makeLeaderboards", 
    "_EventSettings__mapping", 
    "_EventSettings__onImageReceive", 
    "_EventSettings__prefetchImages", 
    "_EventSettings__requestImage", 
    "getAvailableServers", 
    "getBattleType", 
    "getCardinality", 
    "getDistance", 
    "getEndDate", 
    "getEndDateTs", 
    "getEventID", 
    "getFormattedRemainingTime", 
    "getImages", 
    "getIsSquadAllowed", 
    "getKeyArtBig", 
    "getKeyArtSmall", 
    "getLeaderboard", 
    "getLeaderboardID", 
    "getLeaderboardViewSize", 
    "getLeaderboards", 
    "getLimits", 
    "getManual", 
    "getMethod", 
    "getName", 
    "getObjectiveParameter", 
    "getPageSize", 
    "getParticipantsFreezeDeadline", 
    "getParticipantsFreezeDeadlineTs", 
    "getPrimeTimes", 
    "getPromoBonuses", 
    "getPublishDate", 
    "getRewardingDate", 
    "getRewardsByRank", 
    "getStartDate", 
    "getStartDateTs", 
    "getType", 
    "hasCustomUI", 
    "isActive", 
    "isAfterEnd", 
    "isAtBeginning", 
    "isAvailableServer", 
    "isEndSoon", 
    "isFinished", 
    "isRegistrationFinishSoon", 
    "isRegistrationFinished", 
    "isStartSoon", 
    "isStarted", 
    "removeImages", 
    "setData", 
    "setImages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__getImage

- Kind: method
- Signature: (self, url, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__makeLeaderboards

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__onImageReceive

- Kind: method
- Signature: (self, url, img)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "img"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__prefetchImages

- Kind: method
- Signature: (self, prefetchKeyArtBig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefetchKeyArtBig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__requestImage

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getAvailableServers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getCardinality

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEndDateTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getFormattedRemainingTime

- Kind: method
- Signature: (self, dateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dateType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getImages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getIsSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getKeyArtBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getKeyArtSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboard

- Kind: method
- Signature: (self, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leaderboardID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboardID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboardViewSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getManual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getObjectiveParameter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPageSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getParticipantsFreezeDeadline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getParticipantsFreezeDeadlineTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPromoBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPublishDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getRewardingDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getRewardsByRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getStartDateTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.hasCustomUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAfterEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAtBeginning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAvailableServer

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isEndSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isRegistrationFinishSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isRegistrationFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isStartSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.removeImages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.setData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.setImages

- Kind: method
- Signature: (self, images, prefetchKeyArtBig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "images", 
      "prefetchKeyArtBig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getEvents

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getEventsSettingsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getHangarFlag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getHangarFlagData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getLeaderboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getMyEventsTopData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getPlayerProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.isElenQuestsStatusWrong

- Kind: method
- Signature: (self, currentEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.joinEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.leaveEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.updateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CALCULATION_METHODS_EXPECTED_FIELDS", 
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_META", 
    "EXPECTED_FIELDS_META_REWARDS", 
    "_LeaderBoard__isDataStructureValid", 
    "getExcelItems", 
    "getLastLeaderboardRecalculationTS", 
    "getLeaderboardID", 
    "getLeaderboardType", 
    "getNextLeaderboardRecalculationTS", 
    "getPageNumber", 
    "getPagesAmount", 
    "getRecalculationInterval", 
    "getRewards", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard._LeaderBoard__isDataStructureValid

- Kind: method
- Signature: (self, rawData, infoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rawData", 
      "infoType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getExcelItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLastLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLeaderboardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getNextLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getPagesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getRecalculationInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.setData

- Kind: method
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "rawData", 
      "leaderboardID", 
      "infoType", 
      "leaderboardType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LeaderboardData(excelItems, pageNumber)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "excelItems", 
    "pageNumber"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LeaderboardData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LeaderboardData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData.excelItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData.pageNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MyInfo(fullData, pageNumber, rank, battlesCount)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battlesCount", 
    "fullData", 
    "pageNumber", 
    "rank"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MyInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MyInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo", 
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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.fullData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.pageNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4802, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rentType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "part"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view._es

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CANCELED", 
    "JOINED", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view._psr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BYAGE", 
    "BYBAN", 
    "BYBATTLESCOUNT", 
    "BYWINRATE", 
    "SPECIALACCOUNT", 
    "VEHICLESMISSING", 
    "WASUNREGISTERED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.adisp_process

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.formatErrorTextWithIcon

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/formaters.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.formatUpdateTime

- Kind: function
- Signature: (recalculationTS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recalculationTS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/formaters.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.getFullName

- Kind: function
- Signature: (name, clanAbbrev, clanColor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "clanAbbrev", 
      "clanColor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/formaters.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.getStatusCountStyle

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/formaters.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.getStatusTitleStyle

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/formaters.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeAwardGroupDataTooltipVO

- Kind: function
- Signature: (rewardCategories, enabledAncors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewardCategories", 
      "enabledAncors"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeCantJoinReasonTextVO

- Kind: function
- Signature: (event, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "playerData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeEventBoardsTableDataVO

- Kind: function
- Signature: (rewardCategories, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewardCategories", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeEventBoardsTableViewStatusVO

- Kind: function
- Signature: (title, tooltip, info, value1, value2, value3, showPoints, buttonLabel, buttonTooltip, buttonVisible, buttonEnabled, titleTooltip, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 13, 
    "argument_names": [
      "title", 
      "tooltip", 
      "info", 
      "value1", 
      "value2", 
      "value3", 
      "showPoints", 
      "buttonLabel", 
      "buttonTooltip", 
      "buttonVisible", 
      "buttonEnabled", 
      "titleTooltip", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeParameterTooltipVO

- Kind: function
- Signature: (method, amount, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "method", 
      "amount", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeTableHeaderVO

- Kind: function
- Signature: (method, objective, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "method", 
      "objective", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeTableViewBackgroundVO

- Kind: function
- Signature: (eType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeTableViewHeaderVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "eType", 
      "value", 
      "eventName", 
      "status", 
      "statusTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_vos.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.makeTooltip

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.namedtuple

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.partial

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.viewitems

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
    "first_line": 272, 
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

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENTBOARDS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sumn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_description_sumseqn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_param_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.summary_result (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.table_stripe_all_title (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_eventtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_objective_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.time_day (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.time_period (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.tooltip_top_amount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS.tooltip_top_description_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BOARDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup.setActiveRewardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup.showGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsAwardGroup — INHERITS → gui.Scaleform.daapi.view.meta.AwardGroupsMeta.AwardGroupsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsMaintenance — INHERITS → gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination.showPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination.updatePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsPagination — INHERITS → gui.Scaleform.daapi.view.meta.PaginationMeta.PaginationMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setAwardsStripesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setEmptyDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMaintenanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setMyPlaceVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setScrollPosS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setStatusDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setStatusVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setTableDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setTableHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.as_setWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.participateStatusClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.playerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.setMyPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta.showNextAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__calculateRewardCategories (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__cleanUp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchEventData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchLeaderboardPageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__fetchMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getCategoryByRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getMyPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__getPositionByRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__moveToMyPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__scrollToRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setPlayerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__setWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updatePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateRewardCategoriesPlayers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._EventBoardsTableView__updateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.changeLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.getEventID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onShowRewardCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.onStepPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.participateStatusClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.playerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.setMyPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.showNextAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.eventData (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView.leaderboardID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventBoardsTableView — INHERITS → gui.Scaleform.daapi.view.meta.EventBoardsTableViewMeta.EventBoardsTableViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__getImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__makeLeaderboards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__onImageReceive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__prefetchImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings._EventSettings__requestImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getAvailableServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getCardinality (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEndDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEndDateTs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getEventID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getFormattedRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getIsSquadAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getKeyArtBig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getKeyArtSmall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboardID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboardViewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLeaderboards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getManual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getObjectiveParameter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPageSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getParticipantsFreezeDeadline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getParticipantsFreezeDeadlineTs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPromoBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getPublishDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getRewardingDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getRewardsByRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getStartDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getStartDateTs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.hasCustomUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAfterEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAtBeginning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isAvailableServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isEndSoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isRegistrationFinishSoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isRegistrationFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isStartSoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.removeImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings.setImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.EventSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IEventBoardController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard._LeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getExcelItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getLeaderboardType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getPageNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getPagesAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getRecalculationInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.getRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderBoard — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData.excelItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData.pageNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LeaderboardData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.LobbySubView — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.battlesCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.fullData (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.pageNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo.rank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.MyInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view._es — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view._psr — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:11Z | runtime_introspection | Read-only REPL inventory: 374 symbols and 361 relationships.
