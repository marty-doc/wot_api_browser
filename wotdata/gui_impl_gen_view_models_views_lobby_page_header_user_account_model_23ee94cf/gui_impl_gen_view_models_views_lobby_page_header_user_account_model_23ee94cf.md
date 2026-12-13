# gui.impl.gen.view_models.views.lobby.page.header.user_account_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.page.header.user_account_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:51:06Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "SubscriptionsModel", 
    "UserAccountModel", 
    "UserInfoModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsCnRealm", 
    "getPremiumAccountType", 
    "getWotPlusType", 
    "onOpenPremium", 
    "onOpenWotPlus", 
    "premiumAccount", 
    "setIsCnRealm", 
    "wotPlus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.getIsCnRealm

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.getPremiumAccountType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.getWotPlusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.premiumAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.setIsCnRealm

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.wotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getSubscriptionsType", 
    "getUserInfoType", 
    "onOpenAccountDashboard", 
    "subscriptions", 
    "userInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel.getSubscriptionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel.getUserInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel.subscriptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel.userInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getAnonymized", 
    "getBadgeID", 
    "getClanAbbrev", 
    "getEmail", 
    "getHasSteamAccount", 
    "getIsInClan", 
    "getRoleInClan", 
    "getSteamEmailStatus", 
    "getSuffixBadgeID", 
    "getTeamKiller", 
    "getUserName", 
    "setAnonymized", 
    "setBadgeID", 
    "setClanAbbrev", 
    "setEmail", 
    "setHasSteamAccount", 
    "setIsInClan", 
    "setRoleInClan", 
    "setSteamEmailStatus", 
    "setSuffixBadgeID", 
    "setTeamKiller", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getAnonymized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getBadgeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getEmail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getHasSteamAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getIsInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getRoleInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getSteamEmailStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getSuffixBadgeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getTeamKiller

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setAnonymized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setBadgeID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setClanAbbrev

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setEmail

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setHasSteamAccount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setIsInClan

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setRoleInClan

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setSteamEmailStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setSuffixBadgeID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setTeamKiller

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel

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

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

### gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.getIsCnRealm (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.getPremiumAccountType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.getWotPlusType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.setIsCnRealm (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.premiumAccount (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel.wotPlus (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.SubscriptionsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel.getSubscriptionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel.getUserInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel.subscriptions (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel.userInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserAccountModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getAnonymized (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getBadgeID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getClanAbbrev (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getEmail (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getHasSteamAccount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getIsInClan (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getRoleInClan (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getSteamEmailStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getSuffixBadgeID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getTeamKiller (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.getUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setAnonymized (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setBadgeID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setClanAbbrev (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setEmail (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setHasSteamAccount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setIsInClan (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setRoleInClan (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setSteamEmailStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setSuffixBadgeID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setTeamKiller (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel.setUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.UserInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.page.header.user_account_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:51:06Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 76 relationships.
