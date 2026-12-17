# holiday_ops.gui.impl.lobby.ho_main_widget_helpers runtime API

- Module: holiday_ops.gui.impl.lobby.ho_main_widget_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:04Z
- Symbols: 189
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Event", 
    "GeneralConfig", 
    "HoWidgetFriendInfoModel", 
    "HolidayOpsAtmospherePresenter", 
    "IConnectionManager", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IS_ROMAN_NUMBERS_ALLOWED", 
    "NyFriendsTooltip", 
    "NyMainWidgetTooltip", 
    "R", 
    "SyncDataKeys", 
    "UserStatus", 
    "WidgetFriendStatusHelper", 
    "WidgetLevelProgressHelper", 
    "absolute_import", 
    "dependency", 
    "g_messengerEvents", 
    "getLanguageCode", 
    "typing"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig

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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.calculateAtmosphereLevel

- Kind: method
- Signature: (self, atmPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.calculateInitialValueByReceived

- Kind: method
- Signature: (self, receivedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.calculateLevelByPoints

- Kind: method
- Signature: (self, totalPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.calculateReceivedValueByInitial

- Kind: method
- Signature: (self, initialValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getAtmosphereLevelLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getAtmosphereProgress

- Kind: method
- Signature: (self, totalPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getEventEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getEventStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getFriendServiceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getFriendServiceRequestDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getHangarNameRerollToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getHangarNameSetToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getMaxLevelLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getMaxNameDescriptionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getMaxNameTitleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getRandomNameIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getResourceConverterCoefficients

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getSurpriseToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getTokenExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.makeHangarNameMask

- Kind: method
- Signature: (titleID, descriptionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.parseHangarNameMask

- Kind: method
- Signature: (hangarNameMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getIsShow", 
    "getNickname", 
    "getServerName", 
    "getUserStatus", 
    "setId", 
    "setIsShow", 
    "setNickname", 
    "setServerName", 
    "setUserStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getIsShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getNickname

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getServerName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getUserStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setIsShow

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setNickname

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setServerName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setUserStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_widget_friend_info_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getLevelProgress

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getNextLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getReachedLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.isMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager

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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IS_ROMAN_NUMBERS_ALLOWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_NyFriendsTooltip__cooldown", 
    "_NyFriendsTooltip__friendsService", 
    "_NyFriendsTooltip__getCooldown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip._NyFriendsTooltip__cooldown

- Kind: method
- Signature: (timeTill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeTill"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_friends_tooltip.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip._NyFriendsTooltip__getCooldown

- Kind: method
- Signature: (self, friendId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "friendId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_friends_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_friends_tooltip.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_NyMainWidgetTooltip__hoController", 
    "_NyMainWidgetTooltip__onStateChanged", 
    "_NyMainWidgetTooltip__updateLevels", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip._NyMainWidgetTooltip__onStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_main_widget_tooltip.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip._NyMainWidgetTooltip__updateLevels

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_main_widget_tooltip.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_main_widget_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_main_widget_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.UserStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "OFFLINE", 
    "ONLINE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WidgetFriendStatusHelper__connectionMgr", 
    "_WidgetFriendStatusHelper__friendsService", 
    "_WidgetFriendStatusHelper__getEvents", 
    "_WidgetFriendStatusHelper__onFriendHangarUpdate", 
    "_WidgetFriendStatusHelper__subscribe", 
    "_WidgetFriendStatusHelper__unsubscribe", 
    "_WidgetFriendStatusHelper__updateFriendOnlineStatus", 
    "_WidgetFriendStatusHelper__updateWidgetModel", 
    "clear", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__onFriendHangarUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateFriendOnlineStatus

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateWidgetModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_WidgetLevelProgressHelper__friendsService", 
    "_WidgetLevelProgressHelper__getEvents", 
    "_WidgetLevelProgressHelper__hoController", 
    "_WidgetLevelProgressHelper__initWidgetModel", 
    "_WidgetLevelProgressHelper__onAnimationEnd", 
    "_WidgetLevelProgressHelper__onDataUpdated", 
    "_WidgetLevelProgressHelper__onFriendHangarUpdate", 
    "_WidgetLevelProgressHelper__reset", 
    "_WidgetLevelProgressHelper__subscribe", 
    "_WidgetLevelProgressHelper__unsubscribe", 
    "_WidgetLevelProgressHelper__updateHangarName", 
    "_WidgetLevelProgressHelper__updateWidgetLevel", 
    "clear", 
    "createToolTipContent", 
    "initialize", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__initWidgetModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onDataUpdated

- Kind: method
- Signature: (self, keys, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keys", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onFriendHangarUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateHangarName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateWidgetLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.createToolTipContent

- Kind: method
- Signature: (event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_main_widget_helpers.getLanguageCode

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 50, 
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

- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.calculateAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.calculateLevelByPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.calculateReceivedValueByInitial (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getAtmosphereProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getEventEndTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getEventStartTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getFriendServiceEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getFriendServiceRequestDelay (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getHangarNameRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getHangarNameSetToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getMaxNameDescriptionID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getMaxNameTitleID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getRandomNameIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getSurpriseToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.getTokenExpiryTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.makeHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig.parseHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.GeneralConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getIsShow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getNickname (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getServerName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.getUserStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setIsShow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setNickname (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setServerName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel.setUserStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HoWidgetFriendInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.HolidayOpsAtmospherePresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.disconnect (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.initiateConnection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.isConnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.isDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.isStandalone (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.setLastLogin (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.areaID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.availableHosts (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.connectionMethod (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.databaseID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.lastLoginName (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.loginName (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.peripheryID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.serverUserName (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager.url (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip._NyFriendsTooltip__cooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip._NyFriendsTooltip__getCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyFriendsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip._NyMainWidgetTooltip__onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip._NyMainWidgetTooltip__updateLevels (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.NyMainWidgetTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.UserStatus — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__onFriendHangarUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__subscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateFriendOnlineStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateWidgetModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper.initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetFriendStatusHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__initWidgetModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onFriendHangarUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__reset (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__subscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateHangarName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateWidgetLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers.WidgetLevelProgressHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers — IMPORTS → Event (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_main_widget_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:04Z | runtime_introspection | Read-only REPL inventory: 189 symbols and 189 relationships.
