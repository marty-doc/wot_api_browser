# gui.game_control.season_provider runtime API

- Module: gui.game_control.season_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:51Z
- Symbols: 165
- Resources: 0

## Runtime symbols

### gui.game_control.season_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AlertData", 
    "EventInfoModel", 
    "GameSeason", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "ISeasonProvider", 
    "PERIOD_TO_STANDALONE", 
    "PeriodInfo", 
    "PeriodType", 
    "PrimeTime", 
    "PrimeTimeStatus", 
    "SeasonProvider", 
    "absolute_import", 
    "collapseIntervals", 
    "defaultdict", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_preDefinedHosts", 
    "itemgetter", 
    "iteritems", 
    "itervalues", 
    "season_common", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

### gui.game_control.season_provider.AlertData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PERIOD_TYPES_PRIME_ALERT", 
    "_PERIOD_TYPES_WITH_BUTTON", 
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getAlertLabel", 
    "_getAlertLabelParams", 
    "_getTooltip", 
    "additionalText", 
    "alertIcon", 
    "asDict", 
    "bgVisible", 
    "buttonIcon", 
    "buttonLabel", 
    "buttonTooltip", 
    "buttonVisible", 
    "construct", 
    "constructForVehicle", 
    "isSimpleTooltip", 
    "packCallbacks", 
    "popoverAlias", 
    "shadowFilterVisible", 
    "state", 
    "statusText", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.AlertData._getAlertLabel

- Kind: method
- Signature: (cls, periodInfo, serverShortName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "periodInfo", 
      "serverShortName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.AlertData._getAlertLabelParams

- Kind: method
- Signature: (cls, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "periodInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.AlertData._getTooltip

- Kind: method
- Signature: (cls, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "periodInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.AlertData.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.AlertData.construct

- Kind: method
- Signature: (cls, periodInfo, serverShortName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "periodInfo", 
      "serverShortName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.AlertData.constructForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "levelsStr", 
      "vehicleIsAvailableForBuy", 
      "vehicleIsAvailableForRestore", 
      "tooltip"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.AlertData.packCallbacks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "onBtnClickCallback", 
      "onBlockClickCallback"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_buildCycle", 
    "_buildCycles", 
    "getAllCycles", 
    "getCycleEndDate", 
    "getCycleID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getCycleStartDate", 
    "getEndDate", 
    "getFirstCycleInfo", 
    "getLastActiveCycleID", 
    "getLastActiveCycleInfo", 
    "getLastCycleInfo", 
    "getNextByTimeCycle", 
    "getNextCycleInfo", 
    "getNumber", 
    "getPassedCyclesNumber", 
    "getPreannounceStartDate", 
    "getSeasonID", 
    "getStartDate", 
    "getUserName", 
    "hasActiveCycle", 
    "hasTentativeDates", 
    "isLastCycle", 
    "isSingleCycleSeason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.GameSeason._buildCycle

- Kind: method
- Signature: (self, idx, status, start, end, number, announceOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "idx", 
      "status", 
      "start", 
      "end", 
      "number", 
      "announceOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason._buildCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getAllCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getCycleEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getCycleOrdinalNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getCycleStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getFirstCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getLastActiveCycleID

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getLastActiveCycleInfo

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getLastCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getNextByTimeCycle

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getNextCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getPassedCyclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getPreannounceStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.hasActiveCycle

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.hasTentativeDates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.isLastCycle

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.GameSeason.isSingleCycleSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/season_common.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.HOST_AVAILABILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.IConnectionManager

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

### gui.game_control.season_provider.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager", 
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

### gui.game_control.season_provider.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.ISeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getModeSettings", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.ISeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.ISeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_PeriodInfo__addBorderTechName", 
    "_PeriodInfo__buildDates", 
    "_PeriodInfo__buildDeltas", 
    "_PeriodInfo__buildNames", 
    "borders", 
    "cycleBorderLeft", 
    "cycleBorderRight", 
    "defaultDeltaFormatter", 
    "getVO", 
    "leftCycleBorder", 
    "leftSeasonBorder", 
    "now", 
    "periodType", 
    "primeDelta", 
    "rightCycleBorder", 
    "rightSeasonBorder", 
    "seasonBorderLeft", 
    "seasonBorderRight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__addBorderTechName

- Kind: method
- Signature: (self, border, techName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "border", 
      "techName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDates

- Kind: method
- Signature: (self, result, timeFormatter, dateFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "result", 
      "timeFormatter", 
      "dateFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDeltas

- Kind: method
- Signature: (self, result, deltaFormatter, bordersDeltas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "result", 
      "deltaFormatter", 
      "bordersDeltas"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo.defaultDeltaFormatter

- Kind: method
- Signature: (resRoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resRoot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo.getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "withBNames", 
      "withBDeltas", 
      "deltaFmt", 
      "timeFmt", 
      "dateFmt"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo.leftCycleBorder

- Kind: method
- Signature: (cycle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cycle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo.leftSeasonBorder

- Kind: method
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo.rightCycleBorder

- Kind: method
- Signature: (cycle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cycle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodInfo.rightSeasonBorder

- Kind: method
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.season_provider.PrimeTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAvailability", 
    "getNextPeriodStart", 
    "getPeriodsActiveForTime", 
    "getPeriodsBetween", 
    "hasAnyPeriods"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.PrimeTime.getAvailability

- Kind: method
- Signature: (self, forTime, cycleEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "forTime", 
      "cycleEnd"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PrimeTime.getNextPeriodStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fromTime", 
      "tillTime", 
      "includeBeginning"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PrimeTime.getPeriodsActiveForTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "periodTime", 
      "preferPeriodBounds"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PrimeTime.getPeriodsBetween

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "startTime", 
      "endTime", 
      "includeBeginning", 
      "includeEnd", 
      "preferPeriodBounds"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PrimeTime.hasAnyPeriods

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/models.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.season_provider.SeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.season_provider.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cycleInfo", 
      "seasonData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "states", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID", 
      "primeTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.collapseIntervals

- Kind: function
- Signature: (sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.season_provider.defaultdict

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

### gui.game_control.season_provider.findFirst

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

### gui.game_control.season_provider.first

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

### gui.game_control.season_provider.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### gui.game_control.season_provider.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.season_provider.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.season_provider.viewitems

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

- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData._getAlertLabel (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData._getAlertLabelParams (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData._getTooltip (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData.asDict (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData.construct (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData.constructForVehicle (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData.packCallbacks (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getStatus (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason._buildCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason._buildCycles (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getAllCycles (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleEndDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getEndDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getFirstCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getLastActiveCycleID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getLastActiveCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getLastCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getNextByTimeCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getNextCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getPassedCyclesNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getPreannounceStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getSeasonID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getUserName (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.hasActiveCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.hasTentativeDates (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.isLastCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.isSingleCycleSeason (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.HOST_AVAILABILITY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.disconnect (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.isConnected (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.areaID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.databaseID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.loginName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.url (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getModeSettings (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo._PeriodInfo__addBorderTechName (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDates (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDeltas (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildNames (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.defaultDeltaFormatter (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.getVO (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.leftCycleBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.leftSeasonBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.rightCycleBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.rightSeasonBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.season_provider.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.getAvailability (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.getNextPeriodStart (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.getPeriodsActiveForTime (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.getPeriodsBetween (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.hasAnyPeriods (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.season_provider.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.season_provider.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.game_control.season_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.season_provider — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.season_provider — IMPORTS → season_common (Runtime module namespace reference)
- gui.game_control.season_provider — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:51Z | runtime_introspection | Read-only REPL inventory: 165 symbols and 162 relationships.
