# gui.marathon.marathon_resource_manager runtime API

- Module: gui.marathon.marathon_resource_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:54Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.marathon.marathon_resource_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BUYING_BUTTON_ICON_ALIGN", 
    "MarathonEventIconsData", 
    "MarathonEventTooltipData", 
    "MarathonFlagTooltip", 
    "MarathonResourceManager", 
    "MarathonState", 
    "ONE_DAY", 
    "ONE_HOUR", 
    "R", 
    "R_BUYING_PANEL", 
    "R_TITLE_TOOLTIP", 
    "backport", 
    "getTimeStructInLocal", 
    "makeTooltip", 
    "namedtuple", 
    "text_styles", 
    "time", 
    "typing"
  ]
}

### gui.marathon.marathon_resource_manager.BUYING_BUTTON_ICON_ALIGN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MarathonEventIconsData(tooltipHeader, okIcon, timeIcon, timeIconGlow, alertIcon, iconFlag, saleIcon, mapFlagHeaderIcon)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alertIcon", 
    "iconFlag", 
    "mapFlagHeaderIcon", 
    "okIcon", 
    "saleIcon", 
    "timeIcon", 
    "timeIconGlow", 
    "tooltipHeader"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData", 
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

### gui.marathon.marathon_resource_manager.MarathonEventIconsData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MarathonEventIconsData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData", 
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

### gui.marathon.marathon_resource_manager.MarathonEventIconsData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MarathonEventIconsData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData", 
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

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.alertIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.iconFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.mapFlagHeaderIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.okIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.saleIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.timeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.timeIconGlow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.tooltipHeader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MarathonEventTooltipData(header, body, bodyExtraVehicle, bodyExtraStyle, bodyExtraSmart, errorBattleType, errorVehType, extraStateSteps, extraStateDiscount, extraStateCompleted, stateStart, stateEnd, stateProgress, stateComplete, daysShort, hoursShort, minutesShort, previewAnnounce, previewInProgress)

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "body", 
    "bodyExtraSmart", 
    "bodyExtraStyle", 
    "bodyExtraVehicle", 
    "daysShort", 
    "errorBattleType", 
    "errorVehType", 
    "extraStateCompleted", 
    "extraStateDiscount", 
    "extraStateSteps", 
    "header", 
    "hoursShort", 
    "minutesShort", 
    "previewAnnounce", 
    "previewInProgress", 
    "stateComplete", 
    "stateEnd", 
    "stateProgress", 
    "stateStart"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData", 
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

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MarathonEventTooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData", 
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

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MarathonEventTooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData", 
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

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.body

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraSmart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.daysShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 14

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.errorBattleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.errorVehType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateSteps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.header

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.hoursShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 15

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.minutesShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 16

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.previewAnnounce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 17

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.previewInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 18

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "BaseTooltip", 
    "COUNTDOWN", 
    "CountdownHeaderTooltip", 
    "PROGRESS", 
    "ProgressHeaderTooltip", 
    "SimpleTextHeaderTooltip", 
    "TEXT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_getDateTimeText", 
    "_getIcons", 
    "_getIconsResource", 
    "_getLabelObject", 
    "_getResouce", 
    "_getTitleMakeTooltip", 
    "_getTooltipString", 
    "_getTooltips", 
    "_getVehiclePreviewBodyString", 
    "_initialize", 
    "getBuyBtnDisabledData", 
    "getBuyBtnDiscountData", 
    "getBuyBtnEnabledData", 
    "getEmptyTooltip", 
    "getExtraTimeToBuy", 
    "getHangarFlag", 
    "getHangarFlagTooltip", 
    "getTitleNotStartedTooltip", 
    "getTitleTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getDateTimeText

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getIconsResource

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getLabelObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getResouce

- Kind: method
- Signature: (self, obj, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getTitleMakeTooltip

- Kind: method
- Signature: (self, tooltipBody, addInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tooltipBody", 
      "addInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getTooltipString

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getVehiclePreviewBodyString

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnDisabledData

- Kind: method
- Signature: (self, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasIgbLink"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnDiscountData

- Kind: method
- Signature: (self, discount, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "discount", 
      "hasIgbLink"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnEnabledData

- Kind: method
- Signature: (self, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasIgbLink"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getEmptyTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getExtraTimeToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getHangarFlagTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getTitleNotStartedTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getTitleTooltip

- Kind: method
- Signature: (self, finishSaleTime, discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "finishSaleTime", 
      "discount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/marathon_resource_manager.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.MarathonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "DISABLED_STATE", 
    "ENABLED_STATE", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED", 
    "UNKNOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.marathon.marathon_resource_manager.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.marathon.marathon_resource_manager.ONE_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.marathon.marathon_resource_manager.getTimeStructInLocal

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_resource_manager.makeTooltip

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

### gui.marathon.marathon_resource_manager.namedtuple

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

- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonEventIconsData._asdict (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonEventIconsData._make (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonEventIconsData._replace (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventIconsData.alertIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventIconsData.iconFlag (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventIconsData.mapFlagHeaderIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventIconsData.okIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventIconsData.saleIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventIconsData.timeIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventIconsData.timeIconGlow (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventIconsData.tooltipHeader (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonEventTooltipData._asdict (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonEventTooltipData._make (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonEventTooltipData._replace (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.body (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraSmart (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraStyle (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraVehicle (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.daysShort (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.errorBattleType (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.errorVehType (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateCompleted (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateDiscount (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateSteps (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.header (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.hoursShort (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.minutesShort (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.previewAnnounce (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.previewInProgress (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateComplete (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateEnd (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateProgress (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — DECLARES_PROPERTY → gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateStart (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getDateTimeText (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getIcons (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getIconsResource (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getLabelObject (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getResouce (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getTitleMakeTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getTooltipString (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getTooltips (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._getVehiclePreviewBodyString (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager._initialize (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnDisabledData (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnDiscountData (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnEnabledData (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getEmptyTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getHangarFlagTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getTitleNotStartedTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_resource_manager.MarathonResourceManager.getTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_resource_manager.MarathonState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_resource_manager — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.marathon.marathon_resource_manager — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.marathon.marathon_resource_manager — IMPORTS → time (Runtime module namespace reference)
- gui.marathon.marathon_resource_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:54Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 61 relationships.
