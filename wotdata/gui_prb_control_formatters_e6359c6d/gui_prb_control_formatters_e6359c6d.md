# gui.prb_control.formatters runtime API

- Module: gui.prb_control.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:57Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.prb_control.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "DETACHMENT_IS_NOT_SET", 
    "R", 
    "backport", 
    "datetime", 
    "getBattleSessionDetachment", 
    "getBattleSessionStartTimeString", 
    "getPrebattleDescription", 
    "getPrebattleEventName", 
    "getPrebattleFullDescription", 
    "getPrebattleLocalizedString", 
    "getPrebattleOpponents", 
    "getPrebattleOpponentsString", 
    "getPrebattleSessionName", 
    "getPrebattleStartTimeString", 
    "getStartTimeLeft", 
    "html", 
    "i18n", 
    "invites", 
    "makeLocalServerTime", 
    "makePrebattleWaitingID", 
    "messages", 
    "prb_getters", 
    "time", 
    "tooltips", 
    "unicode_literals"
  ]
}

### gui.prb_control.formatters.DETACHMENT_IS_NOT_SET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.formatters.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### gui.prb_control.formatters.getBattleSessionDetachment

- Kind: function
- Signature: (extraData, clanDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extraData", 
      "clanDBID"
    ], 
    "code_flags": 131139, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getBattleSessionStartTimeString

- Kind: function
- Signature: (startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "startTime"
    ], 
    "code_flags": 131139, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getPrebattleDescription

- Kind: function
- Signature: (extraData=, escapeHtml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extraData", 
      "escapeHtml"
    ], 
    "code_flags": 131139, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getPrebattleEventName

- Kind: function
- Signature: (extraData=, escapeHtml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extraData", 
      "escapeHtml"
    ], 
    "code_flags": 131139, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getPrebattleFullDescription

- Kind: function
- Signature: (extraData=, escapeHtml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extraData", 
      "escapeHtml"
    ], 
    "code_flags": 131139, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getPrebattleLocalizedString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "string", 
      "led", 
      "escapeHtml"
    ], 
    "code_flags": 131139, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getPrebattleOpponents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extraData", 
      "escapeHtml"
    ], 
    "code_flags": 131139, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getPrebattleOpponentsString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extraData", 
      "escapeHtml"
    ], 
    "code_flags": 131139, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getPrebattleSessionName

- Kind: function
- Signature: (extraData=, escapeHtml=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extraData", 
      "escapeHtml"
    ], 
    "code_flags": 131139, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getPrebattleStartTimeString

- Kind: function
- Signature: (startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "startTime"
    ], 
    "code_flags": 131139, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.getStartTimeLeft

- Kind: function
- Signature: (startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "startTime"
    ], 
    "code_flags": 131139, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "serverTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.formatters.makePrebattleWaitingID

- Kind: function
- Signature: (requestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "requestName"
    ], 
    "code_flags": 131139, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/formatters/__init__.py", 
    "first_line": 15, 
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

- gui.prb_control.formatters.datetime — INHERITS → datetime.date (Runtime class __bases__)
- gui.prb_control.formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.formatters — IMPORTS → gui.prb_control.formatters.invites (Runtime module namespace reference)
- gui.prb_control.formatters — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.formatters — IMPORTS → gui.prb_control.formatters.tooltips (Runtime module namespace reference)
- gui.prb_control.formatters — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.formatters — IMPORTS → helpers.html (Runtime module namespace reference)
- gui.prb_control.formatters — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.prb_control.formatters — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:57Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 9 relationships.
