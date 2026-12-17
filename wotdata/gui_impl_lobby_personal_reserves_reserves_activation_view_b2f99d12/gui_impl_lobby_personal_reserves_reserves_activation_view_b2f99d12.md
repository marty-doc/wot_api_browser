# gui.impl.lobby.personal_reserves.reserves_activation_view runtime API

- Module: gui.impl.lobby.personal_reserves.reserves_activation_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:47Z
- Symbols: 357
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_reserves.reserves_activation_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "Array", 
    "BoosterCategory", 
    "BoosterModel", 
    "BoosterTooltip", 
    "BoostersController", 
    "ClanReservePresenter", 
    "Currency", 
    "EventSystemEntity", 
    "GOODIES_TYPE_TO_CLAN_BOOSTERS", 
    "GroupCategory", 
    "IBoostersController", 
    "IEpicBattleMetaGameController", 
    "IGoodiesCache", 
    "IItemsCache", 
    "IWebController", 
    "PERSONAL_RESERVES_SOUND_SPACE", 
    "PERSONAL_RESOURCE_ORDER", 
    "R", 
    "ReservesActivationView", 
    "ReservesActivationViewModel", 
    "ReservesGroupModel", 
    "STORAGE_CONSTANTS", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "ViewEvent", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "_logger", 
    "addBoosterModel", 
    "addEventGroup", 
    "addPersonalBoostersGroup", 
    "args2params", 
    "boosterActivationFlow", 
    "contexts", 
    "dependency", 
    "getBuyPersonalReservesUrl", 
    "getNearestExpirationTimeAndCountForToday", 
    "getPersonalBoosterModelDataByResourceType", 
    "getPersonalReservesSettings", 
    "logging", 
    "showPersonalReservesIntro", 
    "showShop", 
    "showStorage"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Array", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_initialize", 
    "getBoosterID", 
    "getIconId", 
    "getInDepot", 
    "getInDepotExpirableAmount", 
    "getInactivationTime", 
    "getIsExpiringSoon", 
    "getIsNew", 
    "getIsPremium", 
    "getMaxBonus", 
    "getMinBonus", 
    "getNextExpirationAmount", 
    "getNextExpirationTime", 
    "getPriceType", 
    "getReserveKind", 
    "getReserveType", 
    "getState", 
    "getTotalDuration", 
    "getWillExpireAfter", 
    "price", 
    "setBoosterID", 
    "setIconId", 
    "setInDepot", 
    "setInDepotExpirableAmount", 
    "setInactivationTime", 
    "setIsExpiringSoon", 
    "setIsNew", 
    "setIsPremium", 
    "setMaxBonus", 
    "setMinBonus", 
    "setNextExpirationAmount", 
    "setNextExpirationTime", 
    "setReserveKind", 
    "setReserveType", 
    "setState", 
    "setTotalDuration", 
    "setWillExpireAfter"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getBoosterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getIconId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getInDepot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getInDepotExpirableAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getInactivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getIsExpiringSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getMaxBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getMinBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getNextExpirationAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getNextExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getReserveKind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getReserveType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getTotalDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getWillExpireAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setBoosterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setIconId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setInDepot

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setInDepotExpirableAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setInactivationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setIsExpiringSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setMaxBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setMinBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setNextExpirationAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setNextExpirationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setReserveKind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setReserveType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setTotalDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setWillExpireAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/booster_model.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_boosters", 
    "_getEvents", 
    "_loadBoosterDefaults", 
    "_loadExpirableBoosters", 
    "_onLoading", 
    "boosterID", 
    "context", 
    "goodiesCache", 
    "loadBooster", 
    "onBoosterChangeNotify", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/booster_tooltip.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip._loadBoosterDefaults

- Kind: method
- Signature: (self, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/booster_tooltip.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip._loadExpirableBoosters

- Kind: method
- Signature: (self, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/booster_tooltip.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/booster_tooltip.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip.loadBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/booster_tooltip.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip.onBoosterChangeNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/booster_tooltip.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "boosterType", 
    "category", 
    "clanReserveType", 
    "effectTime", 
    "effectValue", 
    "finishTime", 
    "getFormattedValue", 
    "inCooldown", 
    "state"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.boosterType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.clanReserveType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.effectTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.effectValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.GroupCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLAN", 
    "COMBINED_XP", 
    "CREDITS", 
    "EVENT", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getExpirableBoosters", 
    "isGameModeSupported", 
    "onBoostersDataUpdate", 
    "onClanReserveTick", 
    "onGameModeStatusChange", 
    "onPersonalReserveTick", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.getExpirableBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.isGameModeSupported

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.setCardHintSeenFor

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.shouldShowOnBoardingCardHint

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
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
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache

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

### gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.PERSONAL_RESERVES_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ReservesActivationView__onCurrencyBalanceChanged", 
    "_ReservesActivationView__onEpicUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_boosters", 
    "_epicController", 
    "_getCallbacks", 
    "_getEvents", 
    "_goodiesCache", 
    "_initialize", 
    "_itemsCache", 
    "_onLoading", 
    "_webController", 
    "addClanGroup", 
    "createToolTipContent", 
    "fillViewModel", 
    "getClanBoostersByType", 
    "onBoosterActivate", 
    "onBoostersDataUpdate", 
    "onCardHover", 
    "onClose", 
    "onNavigateToDepot", 
    "onNavigateToStore", 
    "onPersonalReserveTick", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._ReservesActivationView__onCurrencyBalanceChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._ReservesActivationView__onEpicUpdate

- Kind: method
- Signature: (self, diff, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.addClanGroup

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupsArray"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.getClanBoostersByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onBoosterActivate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onBoostersDataUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onCardHover

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onClose

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onNavigateToDepot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onNavigateToStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onPersonalReserveTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/reserves_activation_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCanActivateClanReserves", 
    "getGold", 
    "getNextExpirationAmount", 
    "getNextExpirationTime", 
    "getReserveGroups", 
    "getReserveGroupsType", 
    "onBoosterActivate", 
    "onCardHover", 
    "onClose", 
    "onNavigateToDepot", 
    "onNavigateToStore", 
    "setCanActivateClanReserves", 
    "setGold", 
    "setNextExpirationAmount", 
    "setNextExpirationTime", 
    "setReserveGroups"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getCanActivateClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getNextExpirationAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getNextExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getReserveGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getReserveGroupsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setCanActivateClanReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setGold

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setNextExpirationAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setNextExpirationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setReserveGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_activation_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getReserves", 
    "getReservesType", 
    "setCategory", 
    "setReserves"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.getReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.getReservesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.setReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/personal_reserves/reserves_group_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.personal_reserves.reserves_activation_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.contentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.decoratorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.hasArgument

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_event.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.mouse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.targetViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel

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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel", 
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

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.reserves_activation_view._logger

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

### gui.impl.lobby.personal_reserves.reserves_activation_view.addBoosterModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "boosterArray", 
      "resourceType", 
      "category", 
      "booster", 
      "depotCount", 
      "forcePremium", 
      "showHint"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.addEventGroup

- Kind: function
- Signature: (groupArray, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupArray", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.addPersonalBoostersGroup

- Kind: function
- Signature: (resourceType, boosterModelDataByType, groupArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "resourceType", 
      "boosterModelDataByType", 
      "groupArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.boosterActivationFlow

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.getBuyPersonalReservesUrl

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.getNearestExpirationTimeAndCountForToday

- Kind: function
- Signature: (boosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "boosters"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.getPersonalBoosterModelDataByResourceType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cache", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.getPersonalReservesSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/settings.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.showPersonalReservesIntro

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.showShop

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.reserves_activation_view.showStorage

- Kind: function
- Signature: (defaultSection=for_sell, tabId=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defaultSection", 
      "tabId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "for_sell", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 680, 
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

- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.remove (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getBoosterID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getIconId (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getInDepot (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getInactivationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getIsExpiringSoon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getMaxBonus (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getMinBonus (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getReserveKind (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getReserveType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getTotalDuration (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.getWillExpireAfter (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setBoosterID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setIconId (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setInDepot (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setInactivationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setIsExpiringSoon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setMaxBonus (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setMinBonus (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setReserveKind (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setReserveType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setTotalDuration (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.setWillExpireAfter (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel.price (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip._loadBoosterDefaults (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip._loadExpirableBoosters (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip.loadBooster (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip.onBoosterChangeNotify (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.BoosterTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.getFormattedValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.boosterType (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.category (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.clanReserveType (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.effectTime (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.effectValue (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.finishTime (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.inCooldown (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter.state (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ClanReservePresenter — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Currency — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Currency — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Currency — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.addListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.GroupCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.selectRandomBattle (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IBoostersController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getCanActivateClanReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getGold (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getReserveGroups (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.getReserveGroupsType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setCanActivateClanReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setGold (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel.setReserveGroups (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._ReservesActivationView__onCurrencyBalanceChanged (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._ReservesActivationView__onEpicUpdate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.addClanGroup (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.fillViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.getClanBoostersByType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onBoosterActivate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onBoostersDataUpdate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onCardHover (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onClose (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onNavigateToDepot (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onNavigateToStore (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.onPersonalReserveTick (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesActivationView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.getReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.getReservesType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel.setReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ReservesGroupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.getArgument (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.hasArgument (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.bbox (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.contentID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.decoratorID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.direction (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.eventType (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.isOn (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.mouse (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent.targetViewID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getArray (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getBool (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getMap (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getReal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getResource (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getView (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setArray (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setBool (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setMap (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setReal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setResource (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setView (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel.commit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel.hold (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel.rollback (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel.transaction (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.reserves_activation_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.reserves_activation_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.personal_reserves.reserves_activation_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.personal_reserves.reserves_activation_view — IMPORTS → gui.game_control.BoostersController (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.reserves_activation_view — IMPORTS → gui.shared.tooltips.contexts (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.reserves_activation_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.reserves_activation_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:47Z | runtime_introspection | Read-only REPL inventory: 357 symbols and 351 relationships.
