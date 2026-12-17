# holiday_ops_common.configs.general_config runtime API

- Module: holiday_ops_common.configs.general_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:00Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.general_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GeneralConfig", 
    "GeneralConsts", 
    "Optional", 
    "Tuple", 
    "absolute_import", 
    "randint"
  ]
}

### holiday_ops_common.configs.general_config.GeneralConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "calculateAtmosphereLevel", 
    "calculateInitialValueByReceived", 
    "calculateLevelByPoints", 
    "calculateReceivedValueByInitial", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereProgress", 
    "getEventEndTime", 
    "getEventStartTime", 
    "getFriendServiceEnabled", 
    "getFriendServiceRequestDelay", 
    "getHangarNameRerollToken", 
    "getHangarNameSetToken", 
    "getMaxLevelLimit", 
    "getMaxNameDescriptionID", 
    "getMaxNameTitleID", 
    "getRandomNameIDs", 
    "getResourceConverterCoefficients", 
    "getSurpriseToken", 
    "getTokenExpiryTime", 
    "makeHangarNameMask", 
    "parseHangarNameMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.general_config.GeneralConfig.calculateAtmosphereLevel

- Kind: method
- Signature: (self, atmPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "atmPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.calculateInitialValueByReceived

- Kind: method
- Signature: (self, receivedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "receivedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.calculateLevelByPoints

- Kind: method
- Signature: (self, totalPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.calculateReceivedValueByInitial

- Kind: method
- Signature: (self, initialValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getAtmosphereLevelLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getAtmosphereProgress

- Kind: method
- Signature: (self, totalPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getEventEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getEventStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getFriendServiceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getFriendServiceRequestDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getHangarNameRerollToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getHangarNameSetToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getMaxLevelLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getMaxNameDescriptionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getMaxNameTitleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getRandomNameIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getResourceConverterCoefficients

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getSurpriseToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.getTokenExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.makeHangarNameMask

- Kind: method
- Signature: (titleID, descriptionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "titleID", 
      "descriptionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConfig.parseHangarNameMask

- Kind: method
- Signature: (hangarNameMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.general_config.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hangarNameMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.general_config.GeneralConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ATMOSPHERE_LEVEL_LIMITS", 
    "CONFIG_NAME", 
    "EVENT_END_TIME", 
    "EVENT_START_TIME", 
    "FRIEND_SERVICE_ENABLED", 
    "FRIEND_SERVICE_REQUEST_DELAY", 
    "HANGAR_NAME_REROLL_TOKEN", 
    "HANGAR_NAME_SET_TOKEN", 
    "MAX_NAME_DESCRIPTION_ID", 
    "MAX_NAME_TITLE_ID", 
    "RESOURCE_CONVERTER_COEFFICIENTS", 
    "SURPRISE_TOKEN", 
    "TOKEN_EXPIRY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.general_config.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops_common.configs.general_config.randint

- Kind: function
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "a", 
      "b"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/Lib/random.py", 
    "first_line": 240, 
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

- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.calculateAtmosphereLevel (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.calculateLevelByPoints (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.calculateReceivedValueByInitial (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getAtmosphereProgress (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getEventEndTime (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getEventStartTime (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getFriendServiceEnabled (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getFriendServiceRequestDelay (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getHangarNameRerollToken (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getHangarNameSetToken (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getMaxLevelLimit (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getMaxNameDescriptionID (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getMaxNameTitleID (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getRandomNameIDs (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getSurpriseToken (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.getTokenExpiryTime (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.makeHangarNameMask (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — DECLARES_METHOD → holiday_ops_common.configs.general_config.GeneralConfig.parseHangarNameMask (Runtime class dictionary)
- holiday_ops_common.configs.general_config.GeneralConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.general_config.GeneralConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.general_config.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:00Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 24 relationships.
