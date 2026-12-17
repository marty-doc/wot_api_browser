# gui.shared.items_cache runtime API

- Module: gui.shared.items_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:09Z
- Symbols: 389
- Resources: 0

## Runtime symbols

### gui.shared.items_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "Achievements20Requester", 
    "AnonymizerRequester", 
    "BadgesRequester", 
    "BattlePassRequester", 
    "BattleRoyaleRequester", 
    "BlueprintsRequester", 
    "CACHE_SYNC_REASON", 
    "ChallengesRequester", 
    "CompatVehiclesCache", 
    "DossierRequester", 
    "EpicMetaGameRequester", 
    "GameRestrictionsRequester", 
    "GiftSystemRequester", 
    "GoodiesRequester", 
    "IFestivityFactory", 
    "IItemsCache", 
    "InventoryRequester", 
    "ItemsCache", 
    "ItemsRequester", 
    "LOG_DEBUG", 
    "PetRequesterRequester", 
    "RankedRequester", 
    "RecycleBinRequester", 
    "SafeEvent", 
    "SessionStatsRequester", 
    "ShopRequester", 
    "SoftException", 
    "StatsRequester", 
    "TokensRequester", 
    "VehicleRotationRequester", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "isSuitableForPM", 
    "range", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.shared.items_cache.Achievements20Requester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getAchievementBitmask", 
    "getLayout", 
    "getLayoutLength", 
    "getLayoutState"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IAchievements20Requester"
  ]
}

### gui.shared.items_cache.Achievements20Requester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.Achievements20Requester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.Achievements20Requester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.Achievements20Requester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.Achievements20Requester.getAchievementBitmask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.Achievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.Achievements20Requester.getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.Achievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.Achievements20Requester.getLayoutLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.Achievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.Achievements20Requester.getLayoutState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.Achievements20Requester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/achievements20_requester.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.AnonymizerRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_requestCache", 
    "contactsFeedback", 
    "isPlayerAnonymized"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IAnonymizerRequester"
  ]
}

### gui.shared.items_cache.AnonymizerRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.AnonymizerRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/anonymizer_requester.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.AnonymizerRequester.contactsFeedback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.AnonymizerRequester"
}

### gui.shared.items_cache.AnonymizerRequester.isPlayerAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.AnonymizerRequester"
}

### gui.shared.items_cache.BadgesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_requestCache", 
    "available", 
    "selected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBadgesRequester"
  ]
}

### gui.shared.items_cache.BadgesRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BadgesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/badges_requester.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BadgesRequester.available

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BadgesRequester"
}

### gui.shared.items_cache.BadgesRequester.selected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BadgesRequester"
}

### gui.shared.items_cache.BattlePassRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveChapterID", 
    "getChapterStats", 
    "getCurrentLevelByChapterID", 
    "getNonChapterPoints", 
    "getPointsByChapterID", 
    "getPointsForVehicle", 
    "getSeasonID", 
    "getState"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBattlePassRequester"
  ]
}

### gui.shared.items_cache.BattlePassRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester.getActiveChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester.getChapterStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester.getCurrentLevelByChapterID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester.getNonChapterPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester.getPointsByChapterID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester.getPointsForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattlePassRequester.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattlePassRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/battle_pass_requester.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattleRoyaleRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "accTitle", 
    "battleCount", 
    "dailyBonusUsedVehicles", 
    "getStats", 
    "killCount", 
    "topCount"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBattleRoyaleRequester"
  ]
}

### gui.shared.items_cache.BattleRoyaleRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/BattleRoyaleRequester.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattleRoyaleRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/BattleRoyaleRequester.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattleRoyaleRequester.accTitle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

### gui.shared.items_cache.BattleRoyaleRequester.battleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

### gui.shared.items_cache.BattleRoyaleRequester.dailyBonusUsedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

### gui.shared.items_cache.BattleRoyaleRequester.getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaBonusType", 
      "playerDatabaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/BattleRoyaleRequester.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BattleRoyaleRequester.killCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

### gui.shared.items_cache.BattleRoyaleRequester.topCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

### gui.shared.items_cache.BlueprintsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_BlueprintsRequester__bpfDecoder", 
    "_BlueprintsRequester__createLayoutData", 
    "_BlueprintsRequester__getAllyConversionCoefs", 
    "_BlueprintsRequester__itemsCache", 
    "_BlueprintsRequester__lobbyContext", 
    "_bpfConfig", 
    "_preprocessValidData", 
    "_requestCache", 
    "calculateCost", 
    "canConvertToVehicleFragment", 
    "clear", 
    "getAllNationalFragmentsData", 
    "getBlueprintCount", 
    "getBlueprintData", 
    "getBlueprintDiscount", 
    "getConvertibleFragmentCount", 
    "getFragmentDiscountAndCost", 
    "getIntelligenceCount", 
    "getLayout", 
    "getNationalAllianceFragments", 
    "getNationalFragments", 
    "getNationalRequiredOptions", 
    "getRequiredCountAndDiscount", 
    "getRequiredIntelligenceAndNational", 
    "hasBlueprintsOrFragments", 
    "hasUniversalFragments", 
    "isBlueprintsAvailable", 
    "isLastFragment"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBlueprintsRequester"
  ]
}

### gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__bpfDecoder

- Kind: method
- Signature: (cls, blueprintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "blueprintData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__createLayoutData

- Kind: method
- Signature: (self, vehicleCD, vLevel, hasBlueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel", 
      "hasBlueprints"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester._bpfConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

### gui.shared.items_cache.BlueprintsRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.calculateCost

- Kind: method
- Signature: (self, oldCost, discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldCost", 
      "discount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.canConvertToVehicleFragment

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getAllNationalFragmentsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getBlueprintCount

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getBlueprintData

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getBlueprintDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel", 
      "potentialFilledCount"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getConvertibleFragmentCount

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getFragmentDiscountAndCost

- Kind: method
- Signature: (self, vehicleCD, vLevel, xpFullCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel", 
      "xpFullCost"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getIntelligenceCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getLayout

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getNationalAllianceFragments

- Kind: method
- Signature: (self, fragmentCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fragmentCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getNationalFragments

- Kind: method
- Signature: (self, fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getNationalRequiredOptions

- Kind: method
- Signature: (self, fragmentCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fragmentCD", 
      "vehicleLevel"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getRequiredCountAndDiscount

- Kind: method
- Signature: (self, vehicleCD, vLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.getRequiredIntelligenceAndNational

- Kind: method
- Signature: (self, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.hasBlueprintsOrFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.hasUniversalFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.isBlueprintsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.BlueprintsRequester.isLastFragment

- Kind: method
- Signature: (self, totalCount, filledCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "totalCount", 
      "filledCount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_cache.ChallengesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getUsedFreeRestarts"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IChallengesRequester"
  ]
}

### gui.shared.items_cache.ChallengesRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ChallengesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_requester.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ChallengesRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ChallengesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/challenges/challenges_requester.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ChallengesRequester.getUsedFreeRestarts

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ChallengesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_requester.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_COMPAT_TYPES", 
    "_CompatVehiclesCache__addCacheForVehicle", 
    "_CompatVehiclesCache__compatCache", 
    "_CompatVehiclesCache__fittedCache", 
    "_CompatVehiclesCache__invVehicles", 
    "_CompatVehiclesCache__invalidateCompatCache", 
    "_CompatVehiclesCache__invalidateFittedCache", 
    "_CompatVehiclesCache__removeCacheForVehicle", 
    "_FITTED_TYPES", 
    "clear", 
    "getCompatCache", 
    "getFittedCache", 
    "invalidateData", 
    "invalidateFullData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__addCacheForVehicle

- Kind: method
- Signature: (self, vehicle, collectItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "collectItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache

- Kind: method
- Signature: (self, proxy, addedVehicle, removedVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "addedVehicle", 
      "removedVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle

- Kind: method
- Signature: (self, vehicleIntCD, collectItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleIntCD", 
      "collectItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache.getCompatCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache.getFittedCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache.invalidateData

- Kind: method
- Signature: (self, proxy, invalidItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "invalidItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.CompatVehiclesCache.invalidateFullData

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.DossierRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_requestCache", 
    "closeUserDossier", 
    "getUserDossierRequester", 
    "getVehDossiersIterator", 
    "getVehicleDossier", 
    "onCenterIsLongDisconnected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IDossierRequester"
  ]
}

### gui.shared.items_cache.DossierRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.DossierRequester.closeUserDossier

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.DossierRequester.getUserDossierRequester

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.DossierRequester.getVehDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.DossierRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.DossierRequester.getVehicleDossier

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.DossierRequester.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.DossierRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLongDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/DossierRequester.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.EpicMetaGameRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "averageXP", 
    "battleCount", 
    "playerLevelInfo", 
    "seasonData", 
    "selectedSkills", 
    "skillLevels", 
    "skillPoints"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IEpicMetaGameRequester"
  ]
}

### gui.shared.items_cache.EpicMetaGameRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/EpicMetaGameRequester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.EpicMetaGameRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/EpicMetaGameRequester.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.EpicMetaGameRequester.averageXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

### gui.shared.items_cache.EpicMetaGameRequester.battleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

### gui.shared.items_cache.EpicMetaGameRequester.playerLevelInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

### gui.shared.items_cache.EpicMetaGameRequester.seasonData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

### gui.shared.items_cache.EpicMetaGameRequester.selectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/EpicMetaGameRequester.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.EpicMetaGameRequester.skillLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

### gui.shared.items_cache.EpicMetaGameRequester.skillPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

### gui.shared.items_cache.GameRestrictionsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_requestCache", 
    "getKickAt", 
    "hasSessionLimit", 
    "privateChat", 
    "session", 
    "settings"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGameRestrictionsRequester"
  ]
}

### gui.shared.items_cache.GameRestrictionsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.GameRestrictionsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/game_restrictions_requester.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.GameRestrictionsRequester.getKickAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.GameRestrictionsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/game_restrictions_requester.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.GameRestrictionsRequester.hasSessionLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.GameRestrictionsRequester"
}

### gui.shared.items_cache.GameRestrictionsRequester.privateChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.GameRestrictionsRequester"
}

### gui.shared.items_cache.GameRestrictionsRequester.session

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.GameRestrictionsRequester"
}

### gui.shared.items_cache.GameRestrictionsRequester.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.GameRestrictionsRequester"
}

### gui.shared.items_cache.GiftSystemRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_requestCache", 
    "isHistoryReady"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGiftSystemRequester"
  ]
}

### gui.shared.items_cache.GiftSystemRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.GiftSystemRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/gift_system_requester.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.GiftSystemRequester.isHistoryReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.GiftSystemRequester"
}

### gui.shared.items_cache.GoodiesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGoodiesRequester"
  ]
}

### gui.shared.items_cache.GoodiesRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.GoodiesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.GoodiesRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.GoodiesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.GoodiesRequester.getActiveClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.GoodiesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.GoodiesRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.GoodiesRequester"
}

### gui.shared.items_cache.IFestivityFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_cache.IFestivityFactory.getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.IFestivityFactory.getProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.IFestivityFactory.getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.IItemsCache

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

### gui.shared.items_cache.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

### gui.shared.items_cache.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.IItemsCache", 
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

### gui.shared.items_cache.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.IItemsCache", 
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

### gui.shared.items_cache.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

### gui.shared.items_cache.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.IItemsCache", 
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

### gui.shared.items_cache.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.IItemsCache", 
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

### gui.shared.items_cache.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

### gui.shared.items_cache.InventoryRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "CUSTOMIZATION_PROGRESS_DATA", 
    "ITEM_DATA", 
    "OUTFIT_DATA", 
    "TMAN_DATA", 
    "VEH_DATA", 
    "_InventoryRequester__getC11nItemNoveltyDataForVehicle", 
    "_InventoryRequester__getCrewSkinsData", 
    "_InventoryRequester__getCustomizationsData", 
    "_InventoryRequester__getItemsData", 
    "_InventoryRequester__getMaker", 
    "_InventoryRequester__getNewCustomizationsItemsData", 
    "_InventoryRequester__getTankmanData", 
    "_InventoryRequester__getTankmenData", 
    "_InventoryRequester__getVehiclesData", 
    "_InventoryRequester__makeItem", 
    "_InventoryRequester__makeOutfit", 
    "_InventoryRequester__makeSimpleItem", 
    "_InventoryRequester__makeTankman", 
    "_InventoryRequester__makeVehicle", 
    "_InventoryRequester__updateC11nProgressionDataForItem", 
    "_requestCache", 
    "_response", 
    "clear", 
    "getC11nItemAppliedOnVehicleCount", 
    "getC11nItemAppliedVehicles", 
    "getC11nItemNoveltyData", 
    "getC11nItemsNoveltyCounters", 
    "getC11nProgressionData", 
    "getC11nProgressionDataForItem", 
    "getC11nProgressionDataForVehicle", 
    "getC11nSerialNumber", 
    "getDynSlotTypeID", 
    "getFreeSlots", 
    "getInstalledEnhancements", 
    "getInvIDsIterator", 
    "getInventoryEnhancements", 
    "getItemData", 
    "getItems", 
    "getItemsData", 
    "getIventoryVehiclesCDs", 
    "getOutfitData", 
    "getPreviousItem", 
    "getTankmanData", 
    "getVehExtData", 
    "getVehPostProgression", 
    "getVehPostProgressionFeaturesListByCD", 
    "getVehicleData", 
    "initC11nItemsNoveltyData", 
    "invalidateItem", 
    "updateC11nItemNoveltyData", 
    "updateC11nProgressionData", 
    "updateC11nProgressionDataForItem"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IInventoryRequester"
  ]
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getCrewSkinsData

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getCustomizationsData

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getItemsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDescr"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getMaker

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getTankmanData

- Kind: method
- Signature: (self, tankmanItemsData, invID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanItemsData", 
      "invID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getTankmenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inventoryID"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getVehiclesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inventoryID"
    ], 
    "code_flags": 81923, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invDataIdx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeOutfit

- Kind: method
- Signature: (self, intCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "season"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeSimpleItem

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeTankman

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD, itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemIntCD", 
      "itemData"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 81923, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resID", 
      "invData", 
      "callback"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getC11nItemAppliedOnVehicleCount

- Kind: method
- Signature: (self, itemCD, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemCD", 
      "vehicleIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getC11nItemAppliedVehicles

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getC11nItemNoveltyData

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getC11nItemsNoveltyCounters

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getC11nProgressionData

- Kind: method
- Signature: (self, itemIntCD, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemIntCD", 
      "vehicleIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getC11nProgressionDataForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getC11nSerialNumber

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getDynSlotTypeID

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getFreeSlots

- Kind: method
- Signature: (self, vehiclesSlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehiclesSlots"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getInstalledEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getInvIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getInventoryEnhancements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getItemData

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "dataIdx"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getItemsData

- Kind: method
- Signature: (self, itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getIventoryVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getOutfitData

- Kind: method
- Signature: (self, intCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "season"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invDataIdx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getTankmanData

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getVehExtData

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getVehPostProgression

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getVehPostProgressionFeaturesListByCD

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.getVehicleData

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.initC11nItemsNoveltyData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.invalidateItem

- Kind: method
- Signature: (self, itemTypeID, invIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invIdx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.updateC11nItemNoveltyData

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.updateC11nProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.InventoryRequester.updateC11nProgressionDataForItem

- Kind: method
- Signature: (self, itemIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.InventoryRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIntCD"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/InventoryRequester.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ItemsCache__invalidateData", 
    "_ItemsCache__invalidateFullData", 
    "_ItemsCache__pe_onDossiersResync", 
    "_ItemsCache__pe_onInventoryResync", 
    "_ItemsCache__pe_onStatsResync", 
    "_onCenterIsLongDisconnected", 
    "_onResync", 
    "clear", 
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "isSynced", 
    "items", 
    "onDisconnected", 
    "request", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.IItemsCache"
  ]
}

### gui.shared.items_cache.ItemsCache._ItemsCache__invalidateData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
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

### gui.shared.items_cache.ItemsCache._ItemsCache__invalidateFullData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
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

### gui.shared.items_cache.ItemsCache._ItemsCache__pe_onDossiersResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache._ItemsCache__pe_onInventoryResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache._ItemsCache__pe_onStatsResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache._onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLongDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache._onResync

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

### gui.shared.items_cache.ItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

### gui.shared.items_cache.ItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_cache.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ItemsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ItemsCache", 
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

### gui.shared.items_cache.ItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

### gui.shared.items_cache.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.items_cache.PetRequesterRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PetRequesterRequester__getSynergyStorage", 
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey", 
    "getActiveBonus", 
    "getActiveEventID", 
    "getActivePetID", 
    "getAppliedBonusCount", 
    "getBonuses", 
    "getFirstClickedSynergyPets", 
    "getSelectedName", 
    "getStateBehavior", 
    "getSynergyLevel", 
    "getSynergyPoints", 
    "getUnlockedPetIDs", 
    "isPetUnlocked"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IPetSystemRequester"
  ]
}

### gui.shared.items_cache.PetRequesterRequester._PetRequesterRequester__getSynergyStorage

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getActiveBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getActiveEventID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getActivePetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getAppliedBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getFirstClickedSynergyPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getSelectedName

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getSynergyLevel

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getSynergyPoints

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.getUnlockedPetIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.PetRequesterRequester.isPetUnlocked

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.RankedRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "accRank", 
    "dailyBonusBattles", 
    "divisionsStats", 
    "maxRank", 
    "persistentBonusBattles", 
    "season", 
    "seasonEfficiencyStamp", 
    "seasonStepsCount", 
    "shields", 
    "stepsCount"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IRankedRequester"
  ]
}

### gui.shared.items_cache.RankedRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.RankedRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RankedRequester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.RankedRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.RankedRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/RankedRequester.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.RankedRequester.accRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.dailyBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.divisionsStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.maxRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.persistentBonusBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.seasonEfficiencyStamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.seasonStepsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.shields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RankedRequester.stepsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

### gui.shared.items_cache.RecycleBinRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_requestCache", 
    "getTankman", 
    "getTankmen", 
    "getVehicleRestoreInfo", 
    "getVehiclesIntCDs", 
    "recycleBin", 
    "vehiclesBuffer"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IRecycleBinRequester"
  ]
}

### gui.shared.items_cache.RecycleBinRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.RecycleBinRequester.getTankman

- Kind: method
- Signature: (self, invID, maxDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invID", 
      "maxDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.RecycleBinRequester.getTankmen

- Kind: method
- Signature: (self, maxDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.RecycleBinRequester.getVehicleRestoreInfo

- Kind: method
- Signature: (self, intCD, restoreDuration, restoreCooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "restoreDuration", 
      "restoreCooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.RecycleBinRequester.getVehiclesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.RecycleBinRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/recycle_bin_requester.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.RecycleBinRequester.recycleBin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RecycleBinRequester"
}

### gui.shared.items_cache.RecycleBinRequester.vehiclesBuffer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RecycleBinRequester"
}

### gui.shared.items_cache.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### gui.shared.items_cache.SessionStatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SessionStatsRequester__getStats", 
    "_SessionStatsRequester__getWtr", 
    "_requestCache", 
    "getAccountStats", 
    "getAccountWtr", 
    "getStatsVehList", 
    "getVehiclesStats", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ISessionStatsRequester"
  ]
}

### gui.shared.items_cache.SessionStatsRequester._SessionStatsRequester__getStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "arenaType", 
      "statsKind", 
      "isVehStats", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "dayStat", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.SessionStatsRequester._SessionStatsRequester__getWtr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "data", 
      "arenaType", 
      "statsKind", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.SessionStatsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.SessionStatsRequester.getAccountStats

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.SessionStatsRequester.getAccountWtr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.SessionStatsRequester.getStatsVehList

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.SessionStatsRequester.getVehiclesStats

- Kind: method
- Signature: (self, arenaType, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaType", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/session_stats_requester.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ShopRequester__applyGoodyToStudyCost", 
    "_ShopRequester__getDiscountsDescriptionsByTarget", 
    "_ShopRequester__getPriceWithDiscount", 
    "_ShopRequester__personalDiscountsByTarget", 
    "_preprocessValidData", 
    "_requestCache", 
    "_response", 
    "bestGoody", 
    "clear", 
    "customRoleSlotChangeCost", 
    "getPersonalVehicleDiscountPrice", 
    "getPetCostWithDiscount", 
    "getPremiumCostWithDiscount", 
    "getTankmanCostItemPrices", 
    "getTankmanCostWithGoodyDiscount", 
    "getValue", 
    "getVehicleDiscountDescriptions", 
    "getVehicleSlotsItemPrice", 
    "getVehicleSlotsPrice", 
    "isActionOnPremium", 
    "personalPetDiscounts", 
    "personalPremiumPacketsDiscounts", 
    "personalSlotDiscounts", 
    "personalTankmanDiscounts", 
    "personalVehicleDiscounts"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
    "skeletons.gui.shared.utils.requesters.IShopRequester"
  ]
}

### gui.shared.items_cache.ShopRequester._ShopRequester__applyGoodyToStudyCost

- Kind: method
- Signature: (self, prices, goody)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prices", 
      "goody"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget

- Kind: method
- Signature: (self, targetType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester._ShopRequester__getPriceWithDiscount

- Kind: method
- Signature: (price, resourceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price", 
      "resourceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester._ShopRequester__personalDiscountsByTarget

- Kind: method
- Signature: (self, targetType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resID", 
      "invData", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.bestGoody

- Kind: method
- Signature: (self, goodies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.customRoleSlotChangeCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "isRaw"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getPersonalVehicleDiscountPrice

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getPetCostWithDiscount

- Kind: method
- Signature: (self, petPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getPremiumCostWithDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "premiumPacketDiscounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getTankmanCostItemPrices

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getTankmanCostWithGoodyDiscount

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getVehicleDiscountDescriptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getVehicleSlotsItemPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.getVehicleSlotsPrice

- Kind: method
- Signature: (self, currentSlotsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSlotsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.isActionOnPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.ShopRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ShopRequester.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.ShopRequester.personalPetDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

### gui.shared.items_cache.ShopRequester.personalPremiumPacketsDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

### gui.shared.items_cache.ShopRequester.personalSlotDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

### gui.shared.items_cache.ShopRequester.personalTankmanDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

### gui.shared.items_cache.ShopRequester.personalVehicleDiscounts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

### gui.shared.items_cache.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.items_cache.StatsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "SPA", 
    "_preprocessValidData", 
    "_requestCache", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getTelecomBundleId", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isSubscriptionEnabled", 
    "isTeamKiller", 
    "lobbyContext", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs", 
    "wallet", 
    "wotPlusController"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IStatsRequester"
  ]
}

### gui.shared.items_cache.StatsRequester.SPA

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.accountDossier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.activePremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.activePremiumType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.actualBpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.actualCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.actualCrystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.actualEquipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.actualEventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.actualFreeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.actualGold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.actualMoney

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.additionalXPCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.applyAdditionalWoTPlusXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.applyAdditionalXPCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.attributes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.dailyAppliedAdditionalXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.dailyPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.denunciationsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.dummySessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.dynamicCurrencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.eliteVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.entitlements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.freeTankmenLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.freeVehiclesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.getABGroup

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getDailyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getDynamicMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getMapsBlackList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getMaxResearchedLevel

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getMaxResearchedLevelByNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getMoneyExt

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getPlayTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getTelecomBundleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getWeeklyTimeLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.getWeeklyVehicleCrystals

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.globalRating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.globalVehicleLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.initialUnlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.isActivePremium

- Kind: method
- Signature: (self, checkPremiumType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.StatsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkPremiumType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/StatsRequester.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.StatsRequester.isAnonymousRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.isEmergencyModeEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.isResourcesConsumptionAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.isSsrPlayEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.isSubscriptionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.luiVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.money

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.multipliedRankedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.multipliedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.oldVehInvIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.piggyBank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.playLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.postProgressionXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.premiumInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.prestigeMilestonesAchieved

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.restrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.tankmenBerthsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.todayPlayHours

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.totalPremiumExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.vehicleSellsLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.vehicleSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.vehicleTypeLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.StatsRequester.vehiclesXPs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

### gui.shared.items_cache.TokensRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_TokensRequester__clearLootBoxes", 
    "_TokensRequester__createLootBoxes", 
    "_TokensRequester__requestTokensCache", 
    "_TokensRequester__updateLootBoxes", 
    "_preprocessValidData", 
    "_requestCache", 
    "clear", 
    "getAttemptsAfterGuaranteedRewards", 
    "getAttemptsAfterRewardsWithBonusProbability", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "itemsFactory", 
    "lobbyContext", 
    "markTokenProgressAsViewed", 
    "onDisconnected", 
    "updateAllLootBoxes"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ITokensRequester"
  ]
}

### gui.shared.items_cache.TokensRequester._TokensRequester__clearLootBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "isRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester._TokensRequester__createLootBoxes

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester._TokensRequester__requestTokensCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester._TokensRequester__updateLootBoxes

- Kind: method
- Signature: (self, tokensCache, rerollHistory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokensCache", 
      "rerollHistory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester._requestCache

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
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

### gui.shared.items_cache.TokensRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getAttemptsAfterGuaranteedRewards

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getAttemptsAfterRewardsWithBonusProbability

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getFreeLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getLastViewedProgress

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getLootBoxByID

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getLootBoxByTokenID

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getLootBoxRerollHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getLootBoxesCountByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getLootBoxesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getRerollState

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getTokenCount

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getTokenExpiryTime

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getTokenInfo

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.getTokensByPrefixAndPostfix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.hasTokenCountChanged

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.isTokenAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.markTokenProgressAsViewed

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.TokensRequester.updateAllLootBoxes

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.VehicleRotationRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_groupLocks", 
    "_requestCache", 
    "getBattlesCount", 
    "getGroupNum", 
    "isGroupLocked", 
    "isInfinite", 
    "unlockedBy"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IVehicleRotationRequester"
  ]
}

### gui.shared.items_cache.VehicleRotationRequester._groupLocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester"
}

### gui.shared.items_cache.VehicleRotationRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.VehicleRotationRequester.getBattlesCount

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.VehicleRotationRequester.getGroupNum

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.VehicleRotationRequester.isGroupLocked

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.VehicleRotationRequester.isInfinite

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.VehicleRotationRequester.unlockedBy

- Kind: method
- Signature: (self, groupNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.shared.items_cache.isSuitableForPM

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.items_cache.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_cache.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.range"
}

### gui.shared.items_cache.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.range"
}

### gui.shared.items_cache.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.range"
}

### gui.shared.items_cache.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_cache.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.shared.items_cache.Achievements20Requester — DECLARES_METHOD → gui.shared.items_cache.Achievements20Requester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester — DECLARES_METHOD → gui.shared.items_cache.Achievements20Requester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester — DECLARES_METHOD → gui.shared.items_cache.Achievements20Requester.getAchievementBitmask (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester — DECLARES_METHOD → gui.shared.items_cache.Achievements20Requester.getLayout (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester — DECLARES_METHOD → gui.shared.items_cache.Achievements20Requester.getLayoutLength (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester — DECLARES_METHOD → gui.shared.items_cache.Achievements20Requester.getLayoutState (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.Achievements20Requester — INHERITS → skeletons.gui.shared.utils.requesters.IAchievements20Requester (Runtime class __bases__)
- gui.shared.items_cache.AnonymizerRequester — DECLARES_METHOD → gui.shared.items_cache.AnonymizerRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.AnonymizerRequester — DECLARES_PROPERTY → gui.shared.items_cache.AnonymizerRequester.contactsFeedback (Runtime property descriptor)
- gui.shared.items_cache.AnonymizerRequester — DECLARES_PROPERTY → gui.shared.items_cache.AnonymizerRequester.isPlayerAnonymized (Runtime property descriptor)
- gui.shared.items_cache.AnonymizerRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.AnonymizerRequester — INHERITS → skeletons.gui.shared.utils.requesters.IAnonymizerRequester (Runtime class __bases__)
- gui.shared.items_cache.BadgesRequester — DECLARES_METHOD → gui.shared.items_cache.BadgesRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.BadgesRequester — DECLARES_PROPERTY → gui.shared.items_cache.BadgesRequester.available (Runtime property descriptor)
- gui.shared.items_cache.BadgesRequester — DECLARES_PROPERTY → gui.shared.items_cache.BadgesRequester.selected (Runtime property descriptor)
- gui.shared.items_cache.BadgesRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.BadgesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBadgesRequester (Runtime class __bases__)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester.getActiveChapterID (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester.getChapterStats (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester.getCurrentLevelByChapterID (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester.getNonChapterPoints (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester.getPointsByChapterID (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester.getPointsForVehicle (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester.getSeasonID (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — DECLARES_METHOD → gui.shared.items_cache.BattlePassRequester.getState (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.BattlePassRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBattlePassRequester (Runtime class __bases__)
- gui.shared.items_cache.BattleRoyaleRequester — DECLARES_METHOD → gui.shared.items_cache.BattleRoyaleRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.BattleRoyaleRequester — DECLARES_METHOD → gui.shared.items_cache.BattleRoyaleRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.BattleRoyaleRequester — DECLARES_METHOD → gui.shared.items_cache.BattleRoyaleRequester.getStats (Runtime class dictionary)
- gui.shared.items_cache.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.items_cache.BattleRoyaleRequester.accTitle (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.items_cache.BattleRoyaleRequester.battleCount (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.items_cache.BattleRoyaleRequester.dailyBonusUsedVehicles (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.items_cache.BattleRoyaleRequester.killCount (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester — DECLARES_PROPERTY → gui.shared.items_cache.BattleRoyaleRequester.topCount (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.BattleRoyaleRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBattleRoyaleRequester (Runtime class __bases__)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__bpfDecoder (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__createLayoutData (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.calculateCost (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.canConvertToVehicleFragment (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.clear (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getAllNationalFragmentsData (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getBlueprintCount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getBlueprintData (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getBlueprintDiscount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getConvertibleFragmentCount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getFragmentDiscountAndCost (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getIntelligenceCount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getLayout (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getNationalAllianceFragments (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getNationalFragments (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getNationalRequiredOptions (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getRequiredCountAndDiscount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.getRequiredIntelligenceAndNational (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.hasBlueprintsOrFragments (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.hasUniversalFragments (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.isBlueprintsAvailable (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_METHOD → gui.shared.items_cache.BlueprintsRequester.isLastFragment (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester — DECLARES_PROPERTY → gui.shared.items_cache.BlueprintsRequester._bpfConfig (Runtime property descriptor)
- gui.shared.items_cache.BlueprintsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.BlueprintsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBlueprintsRequester (Runtime class __bases__)
- gui.shared.items_cache.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_cache.ChallengesRequester — DECLARES_METHOD → gui.shared.items_cache.ChallengesRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.ChallengesRequester — DECLARES_METHOD → gui.shared.items_cache.ChallengesRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.ChallengesRequester — DECLARES_METHOD → gui.shared.items_cache.ChallengesRequester.getUsedFreeRestarts (Runtime class dictionary)
- gui.shared.items_cache.ChallengesRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.ChallengesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IChallengesRequester (Runtime class __bases__)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__addCacheForVehicle (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache.clear (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache.getCompatCache (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache.getFittedCache (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache.invalidateData (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.items_cache.CompatVehiclesCache.invalidateFullData (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_cache.DossierRequester — DECLARES_METHOD → gui.shared.items_cache.DossierRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester — DECLARES_METHOD → gui.shared.items_cache.DossierRequester.closeUserDossier (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester — DECLARES_METHOD → gui.shared.items_cache.DossierRequester.getUserDossierRequester (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester — DECLARES_METHOD → gui.shared.items_cache.DossierRequester.getVehDossiersIterator (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester — DECLARES_METHOD → gui.shared.items_cache.DossierRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester — DECLARES_METHOD → gui.shared.items_cache.DossierRequester.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.DossierRequester — INHERITS → skeletons.gui.shared.utils.requesters.IDossierRequester (Runtime class __bases__)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_METHOD → gui.shared.items_cache.EpicMetaGameRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_METHOD → gui.shared.items_cache.EpicMetaGameRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_METHOD → gui.shared.items_cache.EpicMetaGameRequester.selectedSkills (Runtime class dictionary)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.items_cache.EpicMetaGameRequester.averageXP (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.items_cache.EpicMetaGameRequester.battleCount (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.items_cache.EpicMetaGameRequester.playerLevelInfo (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.items_cache.EpicMetaGameRequester.seasonData (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.items_cache.EpicMetaGameRequester.skillLevels (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester — DECLARES_PROPERTY → gui.shared.items_cache.EpicMetaGameRequester.skillPoints (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.EpicMetaGameRequester — INHERITS → skeletons.gui.shared.utils.requesters.IEpicMetaGameRequester (Runtime class __bases__)
- gui.shared.items_cache.GameRestrictionsRequester — DECLARES_METHOD → gui.shared.items_cache.GameRestrictionsRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.GameRestrictionsRequester — DECLARES_METHOD → gui.shared.items_cache.GameRestrictionsRequester.getKickAt (Runtime class dictionary)
- gui.shared.items_cache.GameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.items_cache.GameRestrictionsRequester.hasSessionLimit (Runtime property descriptor)
- gui.shared.items_cache.GameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.items_cache.GameRestrictionsRequester.privateChat (Runtime property descriptor)
- gui.shared.items_cache.GameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.items_cache.GameRestrictionsRequester.session (Runtime property descriptor)
- gui.shared.items_cache.GameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.items_cache.GameRestrictionsRequester.settings (Runtime property descriptor)
- gui.shared.items_cache.GameRestrictionsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.GameRestrictionsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IGameRestrictionsRequester (Runtime class __bases__)
- gui.shared.items_cache.GiftSystemRequester — DECLARES_METHOD → gui.shared.items_cache.GiftSystemRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.GiftSystemRequester — DECLARES_PROPERTY → gui.shared.items_cache.GiftSystemRequester.isHistoryReady (Runtime property descriptor)
- gui.shared.items_cache.GiftSystemRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.GiftSystemRequester — INHERITS → skeletons.gui.shared.utils.requesters.IGiftSystemRequester (Runtime class __bases__)
- gui.shared.items_cache.GoodiesRequester — DECLARES_METHOD → gui.shared.items_cache.GoodiesRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.GoodiesRequester — DECLARES_METHOD → gui.shared.items_cache.GoodiesRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.GoodiesRequester — DECLARES_METHOD → gui.shared.items_cache.GoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.items_cache.GoodiesRequester — DECLARES_PROPERTY → gui.shared.items_cache.GoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.items_cache.GoodiesRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.GoodiesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IGoodiesRequester (Runtime class __bases__)
- gui.shared.items_cache.IFestivityFactory — DECLARES_METHOD → gui.shared.items_cache.IFestivityFactory.getController (Runtime class dictionary)
- gui.shared.items_cache.IFestivityFactory — DECLARES_METHOD → gui.shared.items_cache.IFestivityFactory.getProcessor (Runtime class dictionary)
- gui.shared.items_cache.IFestivityFactory — DECLARES_METHOD → gui.shared.items_cache.IFestivityFactory.getRequester (Runtime class dictionary)
- gui.shared.items_cache.IFestivityFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_cache.IItemsCache — DECLARES_METHOD → gui.shared.items_cache.IItemsCache.fini (Runtime class dictionary)
- gui.shared.items_cache.IItemsCache — DECLARES_METHOD → gui.shared.items_cache.IItemsCache.init (Runtime class dictionary)
- gui.shared.items_cache.IItemsCache — DECLARES_METHOD → gui.shared.items_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.items_cache.IItemsCache — DECLARES_METHOD → gui.shared.items_cache.IItemsCache.update (Runtime class dictionary)
- gui.shared.items_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.items_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.items_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.items_cache.IItemsCache.items (Runtime property descriptor)
- gui.shared.items_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.items_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.items_cache.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getCrewSkinsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getCustomizationsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getItemsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getMaker (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getTankmanData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getTankmenData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__getVehiclesData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__makeItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__makeOutfit (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__makeSimpleItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__makeTankman (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__makeVehicle (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester._response (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.clear (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getC11nItemAppliedOnVehicleCount (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getC11nItemAppliedVehicles (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getC11nItemsNoveltyCounters (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getC11nProgressionData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getC11nProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getC11nSerialNumber (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getDynSlotTypeID (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getFreeSlots (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getInstalledEnhancements (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getInvIDsIterator (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getInventoryEnhancements (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getItemData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getItems (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getItemsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getIventoryVehiclesCDs (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getOutfitData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getTankmanData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getVehExtData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getVehPostProgressionFeaturesListByCD (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.getVehicleData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.initC11nItemsNoveltyData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.invalidateItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.updateC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.updateC11nProgressionData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — DECLARES_METHOD → gui.shared.items_cache.InventoryRequester.updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.InventoryRequester — INHERITS → skeletons.gui.shared.utils.requesters.IInventoryRequester (Runtime class __bases__)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache._ItemsCache__invalidateData (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache._ItemsCache__invalidateFullData (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache._ItemsCache__pe_onDossiersResync (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache._ItemsCache__pe_onInventoryResync (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache._ItemsCache__pe_onStatsResync (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache._onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache._onResync (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache.clear (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache.fini (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache.init (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache.isSynced (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache.request (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_METHOD → gui.shared.items_cache.ItemsCache.update (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache — DECLARES_PROPERTY → gui.shared.items_cache.ItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.items_cache.ItemsCache — DECLARES_PROPERTY → gui.shared.items_cache.ItemsCache.items (Runtime property descriptor)
- gui.shared.items_cache.ItemsCache — DECLARES_PROPERTY → gui.shared.items_cache.ItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.items_cache.ItemsCache — INHERITS → skeletons.gui.shared.IItemsCache (Runtime class __bases__)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester._PetRequesterRequester__getSynergyStorage (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getActiveBonus (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getActiveEventID (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getActivePetID (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getAppliedBonusCount (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getBonuses (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getFirstClickedSynergyPets (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getSelectedName (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getStateBehavior (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getSynergyLevel (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getSynergyPoints (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.getUnlockedPetIDs (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — DECLARES_METHOD → gui.shared.items_cache.PetRequesterRequester.isPetUnlocked (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.PetRequesterRequester — INHERITS → skeletons.gui.shared.utils.requesters.IPetSystemRequester (Runtime class __bases__)
- gui.shared.items_cache.RankedRequester — DECLARES_METHOD → gui.shared.items_cache.RankedRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.RankedRequester — DECLARES_METHOD → gui.shared.items_cache.RankedRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.accRank (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.dailyBonusBattles (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.divisionsStats (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.maxRank (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.persistentBonusBattles (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.season (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.seasonEfficiencyStamp (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.seasonStepsCount (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.shields (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — DECLARES_PROPERTY → gui.shared.items_cache.RankedRequester.stepsCount (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.RankedRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRankedRequester (Runtime class __bases__)
- gui.shared.items_cache.RecycleBinRequester — DECLARES_METHOD → gui.shared.items_cache.RecycleBinRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester — DECLARES_METHOD → gui.shared.items_cache.RecycleBinRequester.getTankman (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester — DECLARES_METHOD → gui.shared.items_cache.RecycleBinRequester.getTankmen (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester — DECLARES_METHOD → gui.shared.items_cache.RecycleBinRequester.getVehicleRestoreInfo (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester — DECLARES_METHOD → gui.shared.items_cache.RecycleBinRequester.getVehiclesIntCDs (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester — DECLARES_PROPERTY → gui.shared.items_cache.RecycleBinRequester.recycleBin (Runtime property descriptor)
- gui.shared.items_cache.RecycleBinRequester — DECLARES_PROPERTY → gui.shared.items_cache.RecycleBinRequester.vehiclesBuffer (Runtime property descriptor)
- gui.shared.items_cache.RecycleBinRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.RecycleBinRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRecycleBinRequester (Runtime class __bases__)
- gui.shared.items_cache.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- gui.shared.items_cache.SessionStatsRequester — DECLARES_METHOD → gui.shared.items_cache.SessionStatsRequester._SessionStatsRequester__getStats (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester — DECLARES_METHOD → gui.shared.items_cache.SessionStatsRequester._SessionStatsRequester__getWtr (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester — DECLARES_METHOD → gui.shared.items_cache.SessionStatsRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester — DECLARES_METHOD → gui.shared.items_cache.SessionStatsRequester.getAccountStats (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester — DECLARES_METHOD → gui.shared.items_cache.SessionStatsRequester.getAccountWtr (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester — DECLARES_METHOD → gui.shared.items_cache.SessionStatsRequester.getStatsVehList (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester — DECLARES_METHOD → gui.shared.items_cache.SessionStatsRequester.getVehiclesStats (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.SessionStatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.ISessionStatsRequester (Runtime class __bases__)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester._ShopRequester__applyGoodyToStudyCost (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester._ShopRequester__getPriceWithDiscount (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester._ShopRequester__personalDiscountsByTarget (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester._response (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.bestGoody (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.clear (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getValue (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_METHOD → gui.shared.items_cache.ShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester — DECLARES_PROPERTY → gui.shared.items_cache.ShopRequester.personalPetDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester — DECLARES_PROPERTY → gui.shared.items_cache.ShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester — DECLARES_PROPERTY → gui.shared.items_cache.ShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester — DECLARES_PROPERTY → gui.shared.items_cache.ShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester — DECLARES_PROPERTY → gui.shared.items_cache.ShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester — INHERITS → gui.shared.utils.requesters.ShopRequester.ShopCommonStats (Runtime class __bases__)
- gui.shared.items_cache.ShopRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.ShopRequester — INHERITS → skeletons.gui.shared.utils.requesters.IShopRequester (Runtime class __bases__)
- gui.shared.items_cache.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getABGroup (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getDailyTimeLimits (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getDynamicMoney (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getMapsBlackList (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getMoneyExt (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getPlayTimeLimits (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getTelecomBundleId (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_METHOD → gui.shared.items_cache.StatsRequester.isActivePremium (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.SPA (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.accountDossier (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.activePremiumType (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.actualBpcoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.actualCredits (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.actualCrystal (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.actualEquipCoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.actualEventCoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.actualFreeXP (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.actualGold (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.actualMoney (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.additionalXPCache (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.attributes (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.bpcoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.clanDBID (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.clanInfo (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.credits (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.crystal (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.dailyPlayHours (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.denunciationsLeft (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.dummySessionStats (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.dynamicCurrencies (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.eliteVehicles (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.entitlements (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.equipCoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.eventCoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.freeTankmenLeft (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.freeVehiclesLeft (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.freeXP (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.globalRating (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.globalVehicleLocks (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.gold (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.initialUnlocks (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.isAnonymousRestricted (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.isPremium (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.isSubscriptionEnabled (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.isTeamKiller (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.luiVersion (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.money (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.multipliedVehicles (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.oldVehInvIDs (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.piggyBank (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.playLimits (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.postProgressionXP (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.premiumInfo (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.restrictions (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.tankmenBerthsCount (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.todayPlayHours (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.unlocks (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.vehicleSellsLeft (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.vehicleSlots (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.vehicleTypeLocks (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — DECLARES_PROPERTY → gui.shared.items_cache.StatsRequester.vehiclesXPs (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.StatsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IStatsRequester (Runtime class __bases__)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester._TokensRequester__clearLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester._TokensRequester__createLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester._TokensRequester__requestTokensCache (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester._TokensRequester__updateLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.clear (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getAttemptsAfterRewardsWithBonusProbability (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getFreeLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getLastViewedProgress (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getLootBoxByID (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getLootBoxesStats (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getRerollState (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getToken (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getTokenCount (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getTokenExpiryTime (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getTokenInfo (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getTokens (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.hasTokenCountChanged (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.isTokenAvailable (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.onDisconnected (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — DECLARES_METHOD → gui.shared.items_cache.TokensRequester.updateAllLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.TokensRequester — INHERITS → skeletons.gui.shared.utils.requesters.ITokensRequester (Runtime class __bases__)
- gui.shared.items_cache.VehicleRotationRequester — DECLARES_METHOD → gui.shared.items_cache.VehicleRotationRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester — DECLARES_METHOD → gui.shared.items_cache.VehicleRotationRequester.getBattlesCount (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester — DECLARES_METHOD → gui.shared.items_cache.VehicleRotationRequester.getGroupNum (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester — DECLARES_METHOD → gui.shared.items_cache.VehicleRotationRequester.isGroupLocked (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester — DECLARES_METHOD → gui.shared.items_cache.VehicleRotationRequester.isInfinite (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester — DECLARES_METHOD → gui.shared.items_cache.VehicleRotationRequester.unlockedBy (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester — DECLARES_PROPERTY → gui.shared.items_cache.VehicleRotationRequester._groupLocks (Runtime property descriptor)
- gui.shared.items_cache.VehicleRotationRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.VehicleRotationRequester — INHERITS → skeletons.gui.shared.utils.requesters.IVehicleRotationRequester (Runtime class __bases__)
- gui.shared.items_cache.range — DECLARES_METHOD → gui.shared.items_cache.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.items_cache.range — DECLARES_METHOD → gui.shared.items_cache.range.count (Runtime class dictionary)
- gui.shared.items_cache.range — DECLARES_METHOD → gui.shared.items_cache.range.index (Runtime class dictionary)
- gui.shared.items_cache.range — DECLARES_PROPERTY → gui.shared.items_cache.range.start (Runtime property descriptor)
- gui.shared.items_cache.range — DECLARES_PROPERTY → gui.shared.items_cache.range.step (Runtime property descriptor)
- gui.shared.items_cache.range — DECLARES_PROPERTY → gui.shared.items_cache.range.stop (Runtime property descriptor)
- gui.shared.items_cache.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.items_cache — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.items_cache — IMPORTS → gui.shared.utils.requesters.ItemsRequester (Runtime module namespace reference)
- gui.shared.items_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:09Z | runtime_introspection | Read-only REPL inventory: 389 symbols and 408 relationships.
