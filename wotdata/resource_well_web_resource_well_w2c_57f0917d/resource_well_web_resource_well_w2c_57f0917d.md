# resource_well.web.resource_well_w2c runtime API

- Module: resource_well.web.resource_well_w2c
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:03Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### resource_well.web.resource_well_w2c

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IResourceWellController", 
    "OpenTabWebApi", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "registerResourceWellOpenTabWebApi", 
    "showMainWindow"
  ]
}

### resource_well.web.resource_well_w2c.IResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### resource_well.web.resource_well_w2c.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController"
}

### resource_well.web.resource_well_w2c.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.OpenTabWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addTabIdCallback", 
    "getHandlers", 
    "last_stand", 
    "open_bundle", 
    "resource_well", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.hangar.HangarTabWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin", 
    "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin", 
    "web.web_client_api.ui.missions.MissionsWebApiMixin", 
    "web.web_client_api.ui.barracks.BarracksWebApiMixin", 
    "web.web_client_api.ui.shop.ShopWebApiMixin", 
    "web.web_client_api.ui.storage.StorageWebApiMixin", 
    "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
    "web.web_client_api.ui.missions.PersonalMissionsWebApiMixin", 
    "web.web_client_api.ui.badges.BadgesWebApiMixin", 
    "web.web_client_api.ui.frontline.OpenFrontLinePagesMixin", 
    "web.web_client_api.ui.referral.ReferralProgramPagesMixin", 
    "web.web_client_api.ui.maps_training.OpenMapsTrainingMixin", 
    "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin", 
    "web.web_client_api.battle_pass.BattlePassWebApiMixin"
  ]
}

### resource_well.web.resource_well_w2c.OpenTabWebApi.addTabIdCallback

- Kind: method
- Signature: (cls, tabId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tabId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.OpenTabWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.OpenTabWebApi.last_stand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.web.resource_well_w2c.OpenTabWebApi.open_bundle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.web.resource_well_w2c.OpenTabWebApi.resource_well

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.web.resource_well_w2c.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.web.resource_well_w2c._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### resource_well.web.resource_well_w2c.registerResourceWellOpenTabWebApi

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
    "filename": "resource_well/scripts/client/resource_well/web/resource_well_w2c.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.web.resource_well_w2c.showMainWindow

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_METHOD → resource_well.web.resource_well_w2c.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.web.resource_well_w2c.IResourceWellController — DECLARES_PROPERTY → resource_well.web.resource_well_w2c.IResourceWellController.config (Runtime property descriptor)
- resource_well.web.resource_well_w2c.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — DECLARES_METHOD → resource_well.web.resource_well_w2c.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi — DECLARES_METHOD → resource_well.web.resource_well_w2c.OpenTabWebApi.getHandlers (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi — DECLARES_METHOD → resource_well.web.resource_well_w2c.OpenTabWebApi.last_stand (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi — DECLARES_METHOD → resource_well.web.resource_well_w2c.OpenTabWebApi.open_bundle (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi — DECLARES_METHOD → resource_well.web.resource_well_w2c.OpenTabWebApi.resource_well (Runtime class dictionary)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- resource_well.web.resource_well_w2c — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.web.resource_well_w2c — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.web.resource_well_w2c — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:03Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 54 relationships.
