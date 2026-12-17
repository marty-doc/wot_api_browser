# holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model runtime API

- Module: holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:53:58Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Enum", 
    "FriendModel", 
    "FriendshipStatus", 
    "HoHangarNameModel", 
    "IntEnum", 
    "UserStatus", 
    "ViewModel"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getAmountOfCollectedResources", 
    "getAmountOfVisits", 
    "getCanCollectResourcesTime", 
    "getFriendshipStatus", 
    "getHangarNameType", 
    "getId", 
    "getIsRemoved", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevelProgress", 
    "getNickname", 
    "getServerName", 
    "getUserStatus", 
    "hangarName", 
    "setAmountOfCollectedResources", 
    "setAmountOfVisits", 
    "setCanCollectResourcesTime", 
    "setFriendshipStatus", 
    "setId", 
    "setIsRemoved", 
    "setLevel", 
    "setLevelProgress", 
    "setMaxLevelProgress", 
    "setNickname", 
    "setServerName", 
    "setUserStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getAmountOfCollectedResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getAmountOfVisits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getCanCollectResourcesTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getFriendshipStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getHangarNameType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getIsRemoved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getMaxLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getNickname

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getServerName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getUserStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.hangarName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel"
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setAmountOfCollectedResources

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setAmountOfVisits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setCanCollectResourcesTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setFriendshipStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setIsRemoved

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setLevelProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setMaxLevelProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setNickname

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setServerName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setUserStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friends/friend_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendshipStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BEST", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getTitle", 
    "setDescription", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_hangar_name_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_hangar_name_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_hangar_name_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_hangar_name_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_hangar_name_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.UserStatus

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

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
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

- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.Enum — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.Enum._convert (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getAmountOfCollectedResources (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getAmountOfVisits (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getCanCollectResourcesTime (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getFriendshipStatus (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getHangarNameType (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getId (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getIsRemoved (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getMaxLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getNickname (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getServerName (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.getUserStatus (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setAmountOfCollectedResources (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setAmountOfVisits (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setCanCollectResourcesTime (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setFriendshipStatus (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setId (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setIsRemoved (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setMaxLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setNickname (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setServerName (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.setUserStatus (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — DECLARES_PROPERTY → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel.hangarName (Runtime property descriptor)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.FriendshipStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel.getDescription (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel.getTitle (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel.setDescription (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel.setTitle (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.HoHangarNameModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.UserStatus — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addArrayProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addBoolProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addCommand (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addMapProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addNumberProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addRealProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addResourceProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addStringProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._addViewProperty (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getArray (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getBool (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getMap (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getNumber (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getReal (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getResource (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getString (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getView (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setArray (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setBool (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setMap (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setReal (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setResource (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setString (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setView (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel._setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel.commit (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel.hold (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friends.friend_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:53:58Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 78 relationships.
