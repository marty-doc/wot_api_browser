# open_bundle.web.w2c_api runtime API

- Module: open_bundle.web.w2c_api
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:07Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### open_bundle.web.w2c_api

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IOpenBundleController", 
    "OpenTabWebApi", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "registerOpenBundleWebApi", 
    "showOpenBundleMainView"
  ]
}

### open_bundle.web.w2c_api.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.web.w2c_api.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.IOpenBundleController"
}

### open_bundle.web.w2c_api.OpenTabWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### open_bundle.web.w2c_api.OpenTabWebApi.addTabIdCallback

- Kind: method
- Signature: (cls, tabId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

### open_bundle.web.w2c_api.OpenTabWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

### open_bundle.web.w2c_api.OpenTabWebApi.last_stand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

### open_bundle.web.w2c_api.OpenTabWebApi.open_bundle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

### open_bundle.web.w2c_api.OpenTabWebApi.resource_well

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.web.w2c_api.OpenTabWebApi"
}

### open_bundle.web.w2c_api._logger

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

### open_bundle.web.w2c_api.registerOpenBundleWebApi

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.web.w2c_api.showOpenBundleMainView

- Kind: function
- Signature: (bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_METHOD → open_bundle.web.w2c_api.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_PROPERTY → open_bundle.web.w2c_api.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.web.w2c_api.IOpenBundleController — DECLARES_PROPERTY → open_bundle.web.w2c_api.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.web.w2c_api.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — DECLARES_METHOD → open_bundle.web.w2c_api.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi — DECLARES_METHOD → open_bundle.web.w2c_api.OpenTabWebApi.getHandlers (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi — DECLARES_METHOD → open_bundle.web.w2c_api.OpenTabWebApi.last_stand (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi — DECLARES_METHOD → open_bundle.web.w2c_api.OpenTabWebApi.open_bundle (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi — DECLARES_METHOD → open_bundle.web.w2c_api.OpenTabWebApi.resource_well (Runtime class dictionary)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- open_bundle.web.w2c_api — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.web.w2c_api — IMPORTS → helpers.dependency (Runtime module namespace reference)
- open_bundle.web.w2c_api — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:07Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 41 relationships.
