# gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model runtime API

- Module: gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:56Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleType", 
    "Enum", 
    "PlayerBattleTypeStatusModel", 
    "UserNameModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.BattleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLATOON", 
    "RANDOMPLATOON", 
    "SOLO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.Enum"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBattleType", 
    "getIsPlatoonWindowOpen", 
    "getUserType", 
    "onInviteToPlatoon", 
    "setBattleType", 
    "setIsPlatoonWindowOpen", 
    "user"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.getIsPlatoonWindowOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.getUserType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.setBattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.setIsPlatoonWindowOpen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.user

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "IGR_TYPE_BASE", 
    "IGR_TYPE_NONE", 
    "IGR_TYPE_PREMIUM", 
    "_initialize", 
    "badge", 
    "getBadgeType", 
    "getClanAbbrev", 
    "getDatabaseID", 
    "getHiddenUserName", 
    "getIgrType", 
    "getIsFakeNameVisible", 
    "getIsKilled", 
    "getIsTeamKiller", 
    "getSuffixBadgeType", 
    "getUserName", 
    "setClanAbbrev", 
    "setDatabaseID", 
    "setHiddenUserName", 
    "setIgrType", 
    "setIsFakeNameVisible", 
    "setIsKilled", 
    "setIsTeamKiller", 
    "setUserName", 
    "suffixBadge"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getBadgeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getHiddenUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getIgrType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getIsFakeNameVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getIsKilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getIsTeamKiller

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getSuffixBadgeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setClanAbbrev

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setDatabaseID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setHiddenUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setIgrType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setIsFakeNameVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setIsKilled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setIsTeamKiller

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.suffixBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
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

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

### gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.BattleType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.getBattleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.getIsPlatoonWindowOpen (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.getUserType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.setBattleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.setIsPlatoonWindowOpen (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel.user (Runtime property descriptor)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.PlayerBattleTypeStatusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getBadgeType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getClanAbbrev (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getDatabaseID (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getHiddenUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getIgrType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getIsFakeNameVisible (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getIsKilled (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getIsTeamKiller (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getSuffixBadgeType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.getUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setClanAbbrev (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setDatabaseID (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setHiddenUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setIgrType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setIsFakeNameVisible (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setIsKilled (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setIsTeamKiller (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.setUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.badge (Runtime property descriptor)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel.suffixBadge (Runtime property descriptor)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.UserNameModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle_royale.battle_results.player_battle_type_status_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:48:17Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 71 relationships.
