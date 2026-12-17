# gui.event_boards.event_boards_items runtime API

- Module: gui.event_boards.event_boards_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:07Z
- Symbols: 385
- Resources: 0

## Runtime symbols

### gui.event_boards.event_boards_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "BigWorld", 
    "CALCULATION_METHODS", 
    "CALCULATION_METHODS_TYPE", 
    "CONST_CONTAINER", 
    "EVENTS_ERROR_CODE", 
    "EVENTS_TYPES", 
    "EVENT_DATE_TYPE", 
    "EVENT_STATE", 
    "EVENT_TYPE", 
    "EventBoardsSettings", 
    "EventSettings", 
    "EventsList", 
    "EventsSettings", 
    "ExcelItem", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "HangarFlagData", 
    "IPlayerProgression", 
    "InfoItem", 
    "InfoMax", 
    "InfoSumAll", 
    "InfoSumM", 
    "InfoSumMSeqN", 
    "InfoSumSeqN", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LeaderBoard", 
    "Limits", 
    "Method", 
    "MyEventsTop", 
    "MyInfoInLeaderBoard", 
    "OBJECTIVE_PARAMETERS", 
    "PLAYER_STATE_REASON", 
    "PlayerEventsData", 
    "PrimeTime", 
    "PrimeTimes", 
    "RES_ICONS", 
    "RewardByRank", 
    "RewardGroup", 
    "RewardGroups", 
    "RewardItem", 
    "RewardsByRank", 
    "SET_DATA_STATUS_CODE", 
    "TopItem", 
    "TopMetaItem", 
    "VEHICLE_TYPES_ORDER", 
    "WOODEN_RIBBON", 
    "_logger", 
    "defaultdict", 
    "event_boards_timer", 
    "findFirst", 
    "isDataSchemaValid", 
    "itertools", 
    "logging", 
    "mapTextureToTheMemory", 
    "parseIntCompactDescr", 
    "removeTextureFromMemory", 
    "time_utils", 
    "typing"
  ]
}

### gui.event_boards.event_boards_items.CALCULATION_METHODS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLECOUNTSTAT3", 
    "MAX", 
    "SUMALL", 
    "SUMMSEQN", 
    "SUMN", 
    "SUMSEQN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_items.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EVENTS_ERROR_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GET_DATA", 
    "JOIN", 
    "LEAVE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_items.EVENT_DATE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "END", 
    "PARTICIPANTS_FREEZE", 
    "PUBLISH", 
    "REWARDING", 
    "START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_items.EVENT_STATE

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

### gui.event_boards.event_boards_items.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLASS", 
    "LEVEL", 
    "NATION", 
    "ROLE", 
    "TEAMS", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_items.EventBoardsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "cleanEventsData", 
    "fini", 
    "getEventsSettings", 
    "getMyEventsTop", 
    "getPlayerEventsData", 
    "hasEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.EventBoardsSettings.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventBoardsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventBoardsSettings.getEventsSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventBoardsSettings.getMyEventsTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventBoardsSettings.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventBoardsSettings.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventBoardsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventSettings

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

### gui.event_boards.event_boards_items.EventSettings._EventSettings__getImage

- Kind: method
- Signature: (self, url, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings._EventSettings__makeLeaderboards

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings._EventSettings__onImageReceive

- Kind: method
- Signature: (self, url, img)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings._EventSettings__prefetchImages

- Kind: method
- Signature: (self, prefetchKeyArtBig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings._EventSettings__requestImage

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getAvailableServers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getCardinality

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getEndDateTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getFormattedRemainingTime

- Kind: method
- Signature: (self, dateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getImages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getIsSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getKeyArtBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getKeyArtSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getLeaderboard

- Kind: method
- Signature: (self, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getLeaderboardID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getLeaderboardViewSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getLeaderboards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getManual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getMethod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getObjectiveParameter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getPageSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getParticipantsFreezeDeadline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getParticipantsFreezeDeadlineTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getPromoBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getPublishDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getRewardingDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getRewardsByRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getStartDateTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.hasCustomUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isAfterEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isAtBeginning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isAvailableServer

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isEndSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isRegistrationFinishSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isRegistrationFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isStartSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.removeImages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.setData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventSettings.setImages

- Kind: method
- Signature: (self, images, prefetchKeyArtBig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventSettings", 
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

### gui.event_boards.event_boards_items.EventsList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getCanJoin", 
    "getEventID", 
    "getPlayerState", 
    "getPlayerStateReasons", 
    "getPlayersInEvent", 
    "setData", 
    "updateStateReason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.EventsList.getCanJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsList.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsList.getPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsList.getPlayerStateReasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsList.getPlayersInEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsList.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsList.updateStateReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_LIMITS", 
    "EXPECTED_FIELDS_METHOD", 
    "EXPECTED_FIELDS_PRIME_TIMES", 
    "EXPECTED_FIELDS_REWARDS_BY_RANK", 
    "EXPECTED_FIELDS_REWARDS_BY_RANK_GROUP", 
    "EXPECTED_FIELDS_REWARDS_CATEGORIES", 
    "EXPECTED_FIELDS_REWARDS_CATEGORIES_CATEGORY", 
    "_EventsSettings__isDataStructureValid", 
    "cleanData", 
    "fini", 
    "getEvent", 
    "getEventForVehicle", 
    "getEvents", 
    "hasActiveEvents", 
    "hasActiveEventsByState", 
    "hasAnotherActiveEvents", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.EventsSettings._EventsSettings__isDataStructureValid

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.cleanData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.getEvent

- Kind: method
- Signature: (self, eventId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.getEventForVehicle

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.hasActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.hasActiveEventsByState

- Kind: method
- Signature: (self, hangarFlagData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hangarFlagData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.hasAnotherActiveEvents

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.EventsSettings.setData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.EventsSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rawData", 
      "prefetchKeyArtBig"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ExcelItem__setInfoData", 
    "getClanColor", 
    "getClanTag", 
    "getInfo", 
    "getName", 
    "getP1", 
    "getP2", 
    "getP3", 
    "getRank", 
    "getSpaId", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.ExcelItem._ExcelItem__setInfoData

- Kind: method
- Signature: (self, methodType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "methodType", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getClanColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getP1

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getP2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getP3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.getSpaId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.ExcelItem.setData

- Kind: method
- Signature: (self, data, methodType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.ExcelItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "methodType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.GUI_ITEM_TYPE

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

### gui.event_boards.event_boards_items.HangarFlagData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_META", 
    "_HangarFlagData__isDataStructureValid", 
    "canJoin", 
    "cleanEventsData", 
    "getHangarFlags", 
    "isRegistered", 
    "isSpecialAccount", 
    "setData", 
    "wasCanceled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.HangarFlagData._HangarFlagData__isDataStructureValid

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.HangarFlagData.canJoin

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.HangarFlagData.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.HangarFlagData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.HangarFlagData.getHangarFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.HangarFlagData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.HangarFlagData.isRegistered

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.HangarFlagData.isSpecialAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.HangarFlagData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.HangarFlagData.setData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.HangarFlagData.wasCanceled

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.HangarFlagData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.IPlayerProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isDataStructureValid", 
    "fromRawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.IPlayerProgression._isDataStructureValid

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.IPlayerProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.IPlayerProgression.fromRawData

- Kind: method
- Signature: (cls, rawData, eventID, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.IPlayerProgression", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rawData", 
      "eventID", 
      "leaderboardID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMethodType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.InfoItem.getMethodType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getAssistedDamage", 
    "getBattleResult", 
    "getBattleTs", 
    "getBlockedDamage", 
    "getDamage", 
    "getExp", 
    "getFrags", 
    "getIsInSquad", 
    "getVehicleCd"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

### gui.event_boards.event_boards_items.InfoMax.getAssistedDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax.getBattleResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax.getBattleTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax.getBlockedDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax.getExp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax.getFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax.getIsInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoMax.getVehicleCd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoMax", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAvgAssistedDamage", 
    "getAvgDamageDealt", 
    "getExp", 
    "getWinRate"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

### gui.event_boards.event_boards_items.InfoSumAll.getAvgAssistedDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumAll.getAvgDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumAll.getExp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumAll.getWinRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumM

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getAssistedDamage", 
    "getBattleResult", 
    "getBattleTs", 
    "getDamage", 
    "getExp", 
    "getFrags", 
    "getIsInSquad", 
    "getVehicleCd"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

### gui.event_boards.event_boards_items.InfoSumM.getAssistedDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumM.getBattleResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumM.getBattleTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumM.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumM.getExp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumM.getFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumM.getIsInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumM.getVehicleCd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumM", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getAssistedDamage", 
    "getBattleResult", 
    "getBattleTs", 
    "getDamage", 
    "getExp", 
    "getFrags", 
    "getIsInSquad", 
    "getUsedInCalculations", 
    "getVehicleCd"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getAssistedDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getBattleResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getBattleTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getExp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getIsInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getUsedInCalculations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumMSeqN.getVehicleCd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumMSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumSeqN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getAssistedDamage", 
    "getBattleResult", 
    "getBattleTs", 
    "getDamage", 
    "getExp", 
    "getFrags", 
    "getIsInSquad", 
    "getVehicleCd"
  ], 
  "bases": [
    "gui.event_boards.event_boards_items.InfoItem"
  ]
}

### gui.event_boards.event_boards_items.InfoSumSeqN.getAssistedDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumSeqN.getBattleResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumSeqN.getBattleTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumSeqN.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumSeqN.getExp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumSeqN.getFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumSeqN.getIsInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.InfoSumSeqN.getVehicleCd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.InfoSumSeqN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.event_boards.event_boards_items.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.event_boards.event_boards_items.LeaderBoard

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

### gui.event_boards.event_boards_items.LeaderBoard._LeaderBoard__isDataStructureValid

- Kind: method
- Signature: (self, rawData, infoType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getExcelItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getLastLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getNextLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getPagesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getRecalculationInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.LeaderBoard.setData

- Kind: method
- Signature: (self, rawData, leaderboardID, infoType, leaderboardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.LeaderBoard", 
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

### gui.event_boards.event_boards_items.Limits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Limits__doesVehicleExist", 
    "getBattlesCountMin", 
    "getIsRegistrationNeeded", 
    "getNations", 
    "getRegistrationDateMax", 
    "getRegistrationDateMaxTs", 
    "getVehicles", 
    "getVehiclesClasses", 
    "getVehiclesLevels", 
    "getVehiclesWhiteList", 
    "getWinRateMax", 
    "getWinRateMin", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.Limits._Limits__doesVehicleExist

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getBattlesCountMin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getIsRegistrationNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getRegistrationDateMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getRegistrationDateMaxTs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getVehicles

- Kind: method
- Signature: (self, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leaderboardID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getVehiclesClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getVehiclesLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getVehiclesWhiteList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getWinRateMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.getWinRateMin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Limits.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Limits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Method

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCardinality", 
    "getDistance", 
    "getName", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.Method.getCardinality

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Method", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Method.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Method", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Method.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Method", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.Method.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.Method", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyEventsTop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_DATA", 
    "EXPECTED_FIELDS_ITEM_DATA", 
    "EXPECTED_FIELDS_ITEM_META", 
    "_MyEventsTop__isDataStructureValid", 
    "cleanData", 
    "getMyEventTop", 
    "getMyEventsTopList", 
    "getMyEventsTopMeta", 
    "getMyLeaderboardEventTop", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.MyEventsTop._MyEventsTop__isDataStructureValid

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyEventsTop.cleanData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyEventsTop.getMyEventTop

- Kind: method
- Signature: (self, eventId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyEventsTop.getMyEventsTopList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyEventsTop.getMyEventsTopMeta

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyEventsTop.getMyLeaderboardEventTop

- Kind: method
- Signature: (self, eventId, leadeboardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventId", 
      "leadeboardId"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyEventsTop.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyEventsTop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "_MyInfoInLeaderBoard__isDataStructureValid", 
    "getBattlesCount", 
    "getClanColor", 
    "getClanTag", 
    "getEventID", 
    "getIsInsideViewsize", 
    "getLastInLeaderboardValue", 
    "getLeaderboardID", 
    "getP1", 
    "getP2", 
    "getP3", 
    "getPageNumber", 
    "getRank", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard._MyInfoInLeaderBoard__isDataStructureValid

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getClanColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getClanTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getIsInsideViewsize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getLastInLeaderboardValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP1

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP2

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP3

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.MyInfoInLeaderBoard.setData

- Kind: method
- Signature: (self, rawData, eventID, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.MyInfoInLeaderBoard", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rawData", 
      "eventID", 
      "leaderboardID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.OBJECTIVE_PARAMETERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DAMAGEASSISTED", 
    "DAMAGEDEALT", 
    "ORIGINALXP", 
    "WINS", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_items.PLAYER_STATE_REASON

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

### gui.event_boards.event_boards_items.PlayerEventsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EXPECTED_FIELDS", 
    "EXPECTED_FIELDS_EVENTS_LIST", 
    "_PlayerEventsData__isDataStructureValid", 
    "cleanData", 
    "clearData", 
    "getBattlesCount", 
    "getEventsList", 
    "getPlayerStateByEventId", 
    "getWinRate", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.PlayerEventsData._PlayerEventsData__isDataStructureValid

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PlayerEventsData.cleanData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PlayerEventsData.clearData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PlayerEventsData.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PlayerEventsData.getEventsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PlayerEventsData.getPlayerStateByEventId

- Kind: method
- Signature: (self, eventId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PlayerEventsData.getWinRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PlayerEventsData.setData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PlayerEventsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getEndLocalTime", 
    "getEndTime", 
    "getServer", 
    "getStartLocalTime", 
    "getStartTime", 
    "isActive", 
    "setData", 
    "timeToActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.PrimeTime.getEndLocalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTime.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTime.getServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTime.getStartLocalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTime.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTime.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTime.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTime.timeToActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTime", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTimes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getPrimeTimes", 
    "isEmpty", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.PrimeTimes.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTimes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTimes.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTimes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.PrimeTimes.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.PrimeTimes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RES_ICONS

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

### gui.event_boards.event_boards_items.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RES_ICONS", 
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

### gui.event_boards.event_boards_items.RewardByRank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getCategoryMinMax", 
    "getLeaderboardID", 
    "getRewardCategoryNumber", 
    "getRewardGroups", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.RewardByRank.getCategoryMinMax

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardByRank.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardByRank.getRewardCategoryNumber

- Kind: method
- Signature: (self, myPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "myPosition"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardByRank.getRewardGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardByRank.setData

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardByRank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getRewardType", 
    "getRewardsAmount", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.RewardGroup.getRewardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardGroup.getRewardsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardGroup.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRankMinMax", 
    "getRewardCategoryNumber", 
    "getRewards", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.RewardGroups.getRankMinMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardGroups.getRewardCategoryNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardGroups.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardGroups.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getPageNumber", 
    "getRewardCategoryNumber", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.RewardItem.getPageNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardItem.getRewardCategoryNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardItem.setData

- Kind: method
- Signature: (self, data, pageNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "pageNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardsByRank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getRewardByRank", 
    "getRewardsByRank", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.RewardsByRank.getRewardByRank

- Kind: method
- Signature: (self, leaderboardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardsByRank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leaderboardID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardsByRank.getRewardsByRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardsByRank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.RewardsByRank.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.RewardsByRank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.SET_DATA_STATUS_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ERROR", 
    "OK", 
    "RETURN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.event_boards.event_boards_items.TopItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getBattlesCount", 
    "getEventID", 
    "getLastInLeaderboardValue", 
    "getLeaderboardID", 
    "getMyPosition", 
    "getMyValue", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.TopItem.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopItem.getEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopItem.getLastInLeaderboardValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopItem.getLeaderboardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopItem.getMyPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopItem.getMyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopItem.setData

- Kind: method
- Signature: (self, data, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopMetaItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getLastLeaderboardRecalculationTS", 
    "getNextLeaderboardRecalculationTS", 
    "getRecalculationInterval", 
    "setData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.event_boards.event_boards_items.TopMetaItem.getLastLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopMetaItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopMetaItem.getNextLeaderboardRecalculationTS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopMetaItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopMetaItem.getRecalculationInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopMetaItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.TopMetaItem.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.event_boards.event_boards_items.TopMetaItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.WOODEN_RIBBON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.event_boards.event_boards_items._logger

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

### gui.event_boards.event_boards_items.defaultdict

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

### gui.event_boards.event_boards_items.findFirst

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

### gui.event_boards.event_boards_items.isDataSchemaValid

- Kind: function
- Signature: (expectedFields, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "expectedFields", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/event_boards/event_boards_items.py", 
    "first_line": 1633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.mapTextureToTheMemory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "textureData", 
      "uniqueID", 
      "temp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.event_boards.event_boards_items.removeTextureFromMemory

- Kind: function
- Signature: (textureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "textureID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 416, 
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

- gui.event_boards.event_boards_items.CALCULATION_METHODS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.CONST_CONTAINER — DECLARES_METHOD → gui.event_boards.event_boards_items.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER — DECLARES_METHOD → gui.event_boards.event_boards_items.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER — DECLARES_METHOD → gui.event_boards.event_boards_items.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER — DECLARES_METHOD → gui.event_boards.event_boards_items.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER — DECLARES_METHOD → gui.event_boards.event_boards_items.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER — DECLARES_METHOD → gui.event_boards.event_boards_items.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.EVENTS_ERROR_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.EVENT_DATE_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.EVENT_STATE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.EVENT_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventBoardsSettings.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventBoardsSettings.fini (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventBoardsSettings.getEventsSettings (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventBoardsSettings.getMyEventsTop (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventBoardsSettings.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventBoardsSettings.hasEvents (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventBoardsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings._EventSettings__getImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings._EventSettings__makeLeaderboards (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings._EventSettings__onImageReceive (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings._EventSettings__prefetchImages (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings._EventSettings__requestImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getAvailableServers (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getBattleType (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getCardinality (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getDistance (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getEndDate (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getEndDateTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getFormattedRemainingTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getImages (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getIsSquadAllowed (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getKeyArtBig (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getKeyArtSmall (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getLeaderboard (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getLeaderboardViewSize (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getLeaderboards (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getLimits (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getManual (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getMethod (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getName (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getObjectiveParameter (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getPageSize (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getParticipantsFreezeDeadline (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getParticipantsFreezeDeadlineTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getPrimeTimes (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getPromoBonuses (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getPublishDate (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getRewardingDate (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getRewardsByRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getStartDate (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getStartDateTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.getType (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.hasCustomUI (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isActive (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isAfterEnd (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isAtBeginning (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isAvailableServer (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isEndSoon (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isFinished (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isRegistrationFinishSoon (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isRegistrationFinished (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isStartSoon (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.isStarted (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.removeImages (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventSettings.setImages (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventsList — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsList.getCanJoin (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsList.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsList.getPlayerState (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsList.getPlayerStateReasons (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsList.getPlayersInEvent (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsList.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsList.updateStateReason (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsList — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings._EventsSettings__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.cleanData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.fini (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.getEvent (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.getEventForVehicle (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.getEvents (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.hasActiveEvents (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.hasActiveEventsByState (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.hasAnotherActiveEvents (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — DECLARES_METHOD → gui.event_boards.event_boards_items.EventsSettings.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.EventsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem._ExcelItem__setInfoData (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getClanColor (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getClanTag (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getInfo (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getName (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getP1 (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getP2 (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getP3 (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.getSpaId (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — DECLARES_METHOD → gui.event_boards.event_boards_items.ExcelItem.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.ExcelItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_items.HangarFlagData._HangarFlagData__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_items.HangarFlagData.canJoin (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_items.HangarFlagData.cleanEventsData (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_items.HangarFlagData.getHangarFlags (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_items.HangarFlagData.isRegistered (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_items.HangarFlagData.isSpecialAccount (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_items.HangarFlagData.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData — DECLARES_METHOD → gui.event_boards.event_boards_items.HangarFlagData.wasCanceled (Runtime class dictionary)
- gui.event_boards.event_boards_items.HangarFlagData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.IPlayerProgression — DECLARES_METHOD → gui.event_boards.event_boards_items.IPlayerProgression._isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.IPlayerProgression — DECLARES_METHOD → gui.event_boards.event_boards_items.IPlayerProgression.fromRawData (Runtime class dictionary)
- gui.event_boards.event_boards_items.IPlayerProgression — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoItem — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoItem.getMethodType (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getBattleResult (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getBattleTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getBlockedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getFrags (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getIsInSquad (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoMax.getVehicleCd (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoMax — INHERITS → gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoSumAll — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumAll.getAvgAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumAll — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumAll.getAvgDamageDealt (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumAll — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumAll.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumAll — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumAll.getWinRate (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumAll — INHERITS → gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getBattleResult (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getBattleTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getFrags (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getIsInSquad (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getUsedInCalculations (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumMSeqN.getVehicleCd (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumMSeqN — INHERITS → gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoSumM — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumM.getAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumM.getBattleResult (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumM.getBattleTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumM.getDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumM.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumM.getFrags (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumM.getIsInSquad (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumM.getVehicleCd (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumM — INHERITS → gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.InfoSumSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumSeqN.getAssistedDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumSeqN.getBattleResult (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumSeqN.getBattleTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumSeqN.getDamage (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumSeqN.getExp (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumSeqN.getFrags (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumSeqN.getIsInSquad (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN — DECLARES_METHOD → gui.event_boards.event_boards_items.InfoSumSeqN.getVehicleCd (Runtime class dictionary)
- gui.event_boards.event_boards_items.InfoSumSeqN — INHERITS → gui.event_boards.event_boards_items.InfoItem (Runtime class __bases__)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard._LeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getExcelItems (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getLeaderboardType (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getPagesAmount (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getRecalculationInterval (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.getRewards (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.LeaderBoard.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.LeaderBoard — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits._Limits__doesVehicleExist (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getBattlesCountMin (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getIsRegistrationNeeded (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getNations (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getRegistrationDateMax (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getRegistrationDateMaxTs (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getVehicles (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getVehiclesClasses (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getVehiclesLevels (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getVehiclesWhiteList (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getWinRateMax (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.getWinRateMin (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — DECLARES_METHOD → gui.event_boards.event_boards_items.Limits.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.Limits — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.Method — DECLARES_METHOD → gui.event_boards.event_boards_items.Method.getCardinality (Runtime class dictionary)
- gui.event_boards.event_boards_items.Method — DECLARES_METHOD → gui.event_boards.event_boards_items.Method.getDistance (Runtime class dictionary)
- gui.event_boards.event_boards_items.Method — DECLARES_METHOD → gui.event_boards.event_boards_items.Method.getName (Runtime class dictionary)
- gui.event_boards.event_boards_items.Method — DECLARES_METHOD → gui.event_boards.event_boards_items.Method.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.Method — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.MyEventsTop — DECLARES_METHOD → gui.event_boards.event_boards_items.MyEventsTop._MyEventsTop__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop — DECLARES_METHOD → gui.event_boards.event_boards_items.MyEventsTop.cleanData (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop — DECLARES_METHOD → gui.event_boards.event_boards_items.MyEventsTop.getMyEventTop (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop — DECLARES_METHOD → gui.event_boards.event_boards_items.MyEventsTop.getMyEventsTopList (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop — DECLARES_METHOD → gui.event_boards.event_boards_items.MyEventsTop.getMyEventsTopMeta (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop — DECLARES_METHOD → gui.event_boards.event_boards_items.MyEventsTop.getMyLeaderboardEventTop (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop — DECLARES_METHOD → gui.event_boards.event_boards_items.MyEventsTop.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyEventsTop — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard._MyInfoInLeaderBoard__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getBattlesCount (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getClanColor (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getClanTag (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getIsInsideViewsize (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getLastInLeaderboardValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP1 (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP2 (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getP3 (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.getRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — DECLARES_METHOD → gui.event_boards.event_boards_items.MyInfoInLeaderBoard.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.MyInfoInLeaderBoard — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.OBJECTIVE_PARAMETERS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.PLAYER_STATE_REASON — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.PlayerEventsData — DECLARES_METHOD → gui.event_boards.event_boards_items.PlayerEventsData._PlayerEventsData__isDataStructureValid (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData — DECLARES_METHOD → gui.event_boards.event_boards_items.PlayerEventsData.cleanData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData — DECLARES_METHOD → gui.event_boards.event_boards_items.PlayerEventsData.clearData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData — DECLARES_METHOD → gui.event_boards.event_boards_items.PlayerEventsData.getBattlesCount (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData — DECLARES_METHOD → gui.event_boards.event_boards_items.PlayerEventsData.getEventsList (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData — DECLARES_METHOD → gui.event_boards.event_boards_items.PlayerEventsData.getPlayerStateByEventId (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData — DECLARES_METHOD → gui.event_boards.event_boards_items.PlayerEventsData.getWinRate (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData — DECLARES_METHOD → gui.event_boards.event_boards_items.PlayerEventsData.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PlayerEventsData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.PrimeTimes — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTimes.getPrimeTimes (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTimes — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTimes.isEmpty (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTimes — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTimes.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTimes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.PrimeTime — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTime.getEndLocalTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTime.getEndTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTime.getServer (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTime.getStartLocalTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTime.getStartTime (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTime.isActive (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTime.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime — DECLARES_METHOD → gui.event_boards.event_boards_items.PrimeTime.timeToActive (Runtime class dictionary)
- gui.event_boards.event_boards_items.PrimeTime — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getResource (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — DECLARES_METHOD → gui.event_boards.event_boards_items.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.event_boards.event_boards_items.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardByRank — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardByRank.getCategoryMinMax (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardByRank.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardByRank.getRewardCategoryNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardByRank.getRewardGroups (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardByRank.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardByRank — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardGroups — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardGroups.getRankMinMax (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroups — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardGroups.getRewardCategoryNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroups — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardGroups.getRewards (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroups — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardGroups.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroups — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardGroup — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardGroup.getRewardType (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroup — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardGroup.getRewardsAmount (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroup — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardGroup.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardItem — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardItem.getPageNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardItem — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardItem.getRewardCategoryNumber (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardItem — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardItem.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.RewardsByRank — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardsByRank.getRewardByRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardsByRank — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardsByRank.getRewardsByRank (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardsByRank — DECLARES_METHOD → gui.event_boards.event_boards_items.RewardsByRank.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.RewardsByRank — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.SET_DATA_STATUS_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.event_boards.event_boards_items.TopItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopItem.getBattlesCount (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopItem.getEventID (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopItem.getLastInLeaderboardValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopItem.getLeaderboardID (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopItem.getMyPosition (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopItem.getMyValue (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopItem.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.TopMetaItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopMetaItem.getLastLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopMetaItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopMetaItem.getNextLeaderboardRecalculationTS (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopMetaItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopMetaItem.getRecalculationInterval (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopMetaItem — DECLARES_METHOD → gui.event_boards.event_boards_items.TopMetaItem.setData (Runtime class dictionary)
- gui.event_boards.event_boards_items.TopMetaItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.event_boards.event_boards_items.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.event_boards.event_boards_items — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.event_boards.event_boards_items — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.event_boards.event_boards_items — IMPORTS → gui.event_boards.event_boards_timer (Runtime module namespace reference)
- gui.event_boards.event_boards_items — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.event_boards.event_boards_items — IMPORTS → itertools (Runtime module namespace reference)
- gui.event_boards.event_boards_items — IMPORTS → logging (Runtime module namespace reference)
- gui.event_boards.event_boards_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:07Z | runtime_introspection | Read-only REPL inventory: 385 symbols and 382 relationships.
