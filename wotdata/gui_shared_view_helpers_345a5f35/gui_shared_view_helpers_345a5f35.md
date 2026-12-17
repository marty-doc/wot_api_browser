# gui.shared.view_helpers runtime API

- Module: gui.shared.view_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:57Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.shared.view_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ClanEmblemsHelper", 
    "CooldownHelper", 
    "UsersInfoController", 
    "UsersInfoHelper", 
    "absolute_import", 
    "blur_manager", 
    "emblems"
  ]
}

### gui.shared.view_helpers.ClanEmblemsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClanEmblemsHelper__default", 
    "_ClanEmblemsHelper__makeRequest", 
    "getDefaultClanEmblem", 
    "onClanEmblem128x128Received", 
    "onClanEmblem16x16Received", 
    "onClanEmblem256x256Received", 
    "onClanEmblem32x32Received", 
    "onClanEmblem64x64Received", 
    "requestClanEmblem128x128", 
    "requestClanEmblem16x16", 
    "requestClanEmblem256x256", 
    "requestClanEmblem32x32", 
    "requestClanEmblem64x64"
  ], 
  "bases": [
    "gui.shared.image_helper.ImageHelper"
  ]
}

### gui.shared.view_helpers.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Kind: method
- Signature: (self, clanDbID, size, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "size", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.getDefaultClanEmblem

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem16x16Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem256x256Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem64x64Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem128x128

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem16x16

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem256x256

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem32x32

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem64x64

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.ClanEmblemsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/emblems.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.CooldownHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_cancelCallback", 
    "_checkCooldowns", 
    "_handleSetCoolDown", 
    "_loadCallback", 
    "_onCooldownTimeLeft", 
    "isInCooldown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.CooldownHelper._cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/CooldownHelper.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.CooldownHelper._checkCooldowns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/CooldownHelper.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.CooldownHelper._handleSetCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/CooldownHelper.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.CooldownHelper._loadCallback

- Kind: method
- Signature: (self, cooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/CooldownHelper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.CooldownHelper._onCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/CooldownHelper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.CooldownHelper.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/CooldownHelper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.CooldownHelper.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/CooldownHelper.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.CooldownHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.CooldownHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/CooldownHelper.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.UsersInfoHelper.buildGuiUserData

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.fini

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getContact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getGuiUserData

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getGuiUserDataWithStatus

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getGuiUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "formatter", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getGuiUserRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userDbID", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getUserClanAbbrev

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getUserName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getUserRating

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getUserRegionCode

- Kind: method
- Signature: (self, userDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.getUserTags

- Kind: method
- Signature: (self, userID, igrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "igrType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.onUserClanAbbrevsReceived

- Kind: method
- Signature: (self, abbrevs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "abbrevs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.onUserRatingsReceived

- Kind: method
- Signature: (self, ratings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ratings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.view_helpers.UsersInfoHelper.syncUsersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.UsersInfoHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/UsersInfoHelper.py", 
    "first_line": 193, 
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

- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.shared.view_helpers.ClanEmblemsHelper — INHERITS → gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.shared.view_helpers.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.start (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper — DECLARES_METHOD → gui.shared.view_helpers.CooldownHelper.stop (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.clear (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.fini (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — DECLARES_METHOD → gui.shared.view_helpers.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.shared.view_helpers.UsersInfoHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers — IMPORTS → gui.shared.view_helpers.UsersInfoController (Runtime module namespace reference)
- gui.shared.view_helpers — IMPORTS → gui.shared.view_helpers.blur_manager (Runtime module namespace reference)
- gui.shared.view_helpers — IMPORTS → gui.shared.view_helpers.emblems (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:57Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 43 relationships.
