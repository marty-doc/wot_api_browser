# gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:04Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AchievementsViewCtx", 
    "EVENT_BUS_SCOPE", 
    "ProfileSection", 
    "ProfileTabNavigator", 
    "ProfileTabNavigatorMeta", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

AchievementsViewCtx(menuName, userID, closeCallback)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "closeCallback", 
    "menuName", 
    "userID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx", 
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

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new AchievementsViewCtx object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx", 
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

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new AchievementsViewCtx object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx", 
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

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx.closeCallback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx.menuName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx.userID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ProfileSection__getData", 
    "_ProfileSection__initHandlers", 
    "_ProfileSection__receiveDossier", 
    "_dispose", 
    "_formIconLabelInitObject", 
    "_getNecessaryStats", 
    "_getTotalStatsBlock", 
    "_makeBattleTypesDropDown", 
    "_populate", 
    "_receiveFortDossier", 
    "_sendAccountData", 
    "invokeUpdate", 
    "isActive", 
    "itemsCache", 
    "lobbyContext", 
    "onSectionActivated", 
    "onSectionDeactivated", 
    "requestDossier", 
    "setActive"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileSectionMeta.ProfileSectionMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._ProfileSection__getData

- Kind: method
- Signature: (self, battleType, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleType", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._ProfileSection__initHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._ProfileSection__receiveDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._formIconLabelInitObject

- Kind: method
- Signature: (self, i18key, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i18key", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._getNecessaryStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._getTotalStatsBlock

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._makeBattleTypesDropDown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "accountDossier", 
      "forVehiclesPage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._receiveFortDossier

- Kind: method
- Signature: (self, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._sendAccountData

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.invokeUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.onSectionActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.onSectionDeactivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.requestDossier

- Kind: method
- Signature: (self, bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.setActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileSection.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ProfileTabNavigator__safeCall", 
    "_populate", 
    "gf_views_map", 
    "invokeUpdate", 
    "onTabChange", 
    "onViewReady", 
    "registerFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileTabNavigatorMeta.ProfileTabNavigatorMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator._ProfileTabNavigator__safeCall

- Kind: method
- Signature: (obj, attrName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "obj", 
      "attrName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTabNavigator.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTabNavigator.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator.invokeUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTabNavigator.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator.onTabChange

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTabNavigator.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator.onViewReady

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTabNavigator.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileTabNavigator.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setBtnTabCountersS", 
    "as_setInitDataS", 
    "onTabChange", 
    "onViewReady"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta.as_setBtnTabCountersS

- Kind: method
- Signature: (self, counters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileTabNavigatorMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileTabNavigatorMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta.onTabChange

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileTabNavigatorMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta.onViewReady

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ProfileTabNavigatorMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.viewvalues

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
    "first_line": 296, 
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

- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx.closeCallback (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx.menuName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx.userID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.AchievementsViewCtx — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._ProfileSection__getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._ProfileSection__initHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._ProfileSection__receiveDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._formIconLabelInitObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._getNecessaryStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._getTotalStatsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._makeBattleTypesDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._receiveFortDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection._sendAccountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.invokeUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.onSectionActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.onSectionDeactivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.requestDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileSection — INHERITS → gui.Scaleform.daapi.view.meta.ProfileSectionMeta.ProfileSectionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta.as_setBtnTabCountersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta.onTabChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta.onViewReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigatorMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator._ProfileTabNavigator__safeCall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator.invokeUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator.onTabChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator.onViewReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.ProfileTabNavigator — INHERITS → gui.Scaleform.daapi.view.meta.ProfileTabNavigatorMeta.ProfileTabNavigatorMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileTabNavigator — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:04Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 40 relationships.
