# advanced_achievements_client.getters runtime API

- Module: advanced_achievements_client.getters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:41Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### advanced_achievements_client.getters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ALLOWED_ACHIEVEMENT_TYPES", 
    "AchievementType", 
    "BONUS_PRIORITY_MAP", 
    "BonusTuple", 
    "DogTagComponentBonus", 
    "NEAREST_REQUIRED_COUNT", 
    "ROOT_ACHIEVEMENT_IDS", 
    "_NearestCollector", 
    "_RewardManager", 
    "_iterateRootAchievements", 
    "absolute_import", 
    "getAchievementByID", 
    "getAchievementDependencies", 
    "getAchievementsEarnedBeforeTime", 
    "getAllDependenciesInTree", 
    "getBonusTuples", 
    "getCache", 
    "getLastReceivedAchievements", 
    "getNearest", 
    "getTotalProgress", 
    "getTotalScore", 
    "getTrophiesAchievements", 
    "items", 
    "namedtuple", 
    "range", 
    "sys", 
    "typing"
  ]
}

### advanced_achievements_client.getters.AchievementType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CUMULATIVE", 
    "REGULAR", 
    "STEPPED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advanced_achievements_client.getters.BonusTuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BonusTuple(achievement, bonus)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "achievement", 
    "bonus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advanced_achievements_client.getters.BonusTuple._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.BonusTuple", 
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

### advanced_achievements_client.getters.BonusTuple._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BonusTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.BonusTuple", 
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

### advanced_achievements_client.getters.BonusTuple._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BonusTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.BonusTuple", 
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

### advanced_achievements_client.getters.BonusTuple.achievement

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.BonusTuple"
}

### advanced_achievements_client.getters.BonusTuple.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.BonusTuple"
}

### advanced_achievements_client.getters.DogTagComponentBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DogTagComponentRecord", 
    "getDogTagComponents", 
    "getUnlockedComponents", 
    "makeComponentRecord"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### advanced_achievements_client.getters.DogTagComponentBonus.getDogTagComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.DogTagComponentBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.DogTagComponentBonus.getUnlockedComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.DogTagComponentBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.DogTagComponentBonus.makeComponentRecord

- Kind: method
- Signature: (cls, dogTagInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.DogTagComponentBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTagInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.NEAREST_REQUIRED_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advanced_achievements_client.getters._NearestCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_NearestCollector__DESIRED_COUNT_BY_TYPE", 
    "_NearestCollector__MATCHING_TYPES", 
    "_NearestCollector__collectAll", 
    "_NearestCollector__collectForTree", 
    "_NearestCollector__compareAchievementsKey", 
    "_NearestCollector__getIndexOfTopAchievement", 
    "_NearestCollector__getTopAchievementsForType", 
    "_NearestCollector__sortAchievements", 
    "extract"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advanced_achievements_client.getters._NearestCollector._NearestCollector__collectAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._NearestCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._NearestCollector._NearestCollector__collectForTree

- Kind: method
- Signature: (self, rootAchievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._NearestCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rootAchievement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._NearestCollector._NearestCollector__compareAchievementsKey

- Kind: method
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._NearestCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "a"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._NearestCollector._NearestCollector__getIndexOfTopAchievement

- Kind: method
- Signature: (self, achievements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._NearestCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievements"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._NearestCollector._NearestCollector__getTopAchievementsForType

- Kind: method
- Signature: (self, aType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._NearestCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._NearestCollector._NearestCollector__sortAchievements

- Kind: method
- Signature: (self, achievements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._NearestCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievements"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._NearestCollector.extract

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._NearestCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._RewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RewardManager__hideInvisibleBonusTuples", 
    "_RewardManager__isVisibleBonusTuple", 
    "_RewardManager__sortBonusTuples", 
    "composeBonusTuples"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advanced_achievements_client.getters._RewardManager._RewardManager__hideInvisibleBonusTuples

- Kind: method
- Signature: (cls, bonusTuples)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._RewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusTuples"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._RewardManager._RewardManager__isVisibleBonusTuple

- Kind: method
- Signature: (cls, bonusTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._RewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusTuple"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._RewardManager._RewardManager__sortBonusTuples

- Kind: method
- Signature: (cls, bonusTuples)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._RewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusTuples"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._RewardManager.composeBonusTuples

- Kind: method
- Signature: (cls, achievements, hideInvisible, sort)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters._RewardManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "achievements", 
      "hideInvisible", 
      "sort"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters._iterateRootAchievements

- Kind: function
- Signature: (dossierDescr=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierDescr"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getAchievementByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievementID", 
      "achievementCategory", 
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getAchievementDependencies

- Kind: function
- Signature: (achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getAchievementsEarnedBeforeTime

- Kind: function
- Signature: (dossierDescr, requestedTimestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dossierDescr", 
      "requestedTimestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getAllDependenciesInTree

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievementCategory", 
      "achievementID", 
      "listOfDependecies"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getBonusTuples

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievements", 
      "hideInvisible", 
      "sort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getCache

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
    "filename": "scripts/common/achievements20/cache.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getLastReceivedAchievements

- Kind: function
- Signature: (dossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getNearest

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
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getTotalProgress

- Kind: function
- Signature: (dossierDescr=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getTotalScore

- Kind: function
- Signature: (dossierDescr=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.getTrophiesAchievements

- Kind: function
- Signature: (dossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advanced_achievements_client.getters.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advanced_achievements_client.getters.range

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

### advanced_achievements_client.getters.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.range", 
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

### advanced_achievements_client.getters.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.range", 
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

### advanced_achievements_client.getters.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.getters.range", 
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

### advanced_achievements_client.getters.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.range"
}

### advanced_achievements_client.getters.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.range"
}

### advanced_achievements_client.getters.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advanced_achievements_client.getters.AchievementType — INHERITS → enum.Enum (Runtime class __bases__)
- advanced_achievements_client.getters.BonusTuple — DECLARES_METHOD → advanced_achievements_client.getters.BonusTuple._asdict (Runtime class dictionary)
- advanced_achievements_client.getters.BonusTuple — DECLARES_METHOD → advanced_achievements_client.getters.BonusTuple._make (Runtime class dictionary)
- advanced_achievements_client.getters.BonusTuple — DECLARES_METHOD → advanced_achievements_client.getters.BonusTuple._replace (Runtime class dictionary)
- advanced_achievements_client.getters.BonusTuple — DECLARES_PROPERTY → advanced_achievements_client.getters.BonusTuple.achievement (Runtime property descriptor)
- advanced_achievements_client.getters.BonusTuple — DECLARES_PROPERTY → advanced_achievements_client.getters.BonusTuple.bonus (Runtime property descriptor)
- advanced_achievements_client.getters.BonusTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advanced_achievements_client.getters.DogTagComponentBonus — DECLARES_METHOD → advanced_achievements_client.getters.DogTagComponentBonus.getDogTagComponents (Runtime class dictionary)
- advanced_achievements_client.getters.DogTagComponentBonus — DECLARES_METHOD → advanced_achievements_client.getters.DogTagComponentBonus.getUnlockedComponents (Runtime class dictionary)
- advanced_achievements_client.getters.DogTagComponentBonus — DECLARES_METHOD → advanced_achievements_client.getters.DogTagComponentBonus.makeComponentRecord (Runtime class dictionary)
- advanced_achievements_client.getters.DogTagComponentBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- advanced_achievements_client.getters._NearestCollector — DECLARES_METHOD → advanced_achievements_client.getters._NearestCollector._NearestCollector__collectAll (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector — DECLARES_METHOD → advanced_achievements_client.getters._NearestCollector._NearestCollector__collectForTree (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector — DECLARES_METHOD → advanced_achievements_client.getters._NearestCollector._NearestCollector__compareAchievementsKey (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector — DECLARES_METHOD → advanced_achievements_client.getters._NearestCollector._NearestCollector__getIndexOfTopAchievement (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector — DECLARES_METHOD → advanced_achievements_client.getters._NearestCollector._NearestCollector__getTopAchievementsForType (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector — DECLARES_METHOD → advanced_achievements_client.getters._NearestCollector._NearestCollector__sortAchievements (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector — DECLARES_METHOD → advanced_achievements_client.getters._NearestCollector.extract (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.getters._RewardManager — DECLARES_METHOD → advanced_achievements_client.getters._RewardManager._RewardManager__hideInvisibleBonusTuples (Runtime class dictionary)
- advanced_achievements_client.getters._RewardManager — DECLARES_METHOD → advanced_achievements_client.getters._RewardManager._RewardManager__isVisibleBonusTuple (Runtime class dictionary)
- advanced_achievements_client.getters._RewardManager — DECLARES_METHOD → advanced_achievements_client.getters._RewardManager._RewardManager__sortBonusTuples (Runtime class dictionary)
- advanced_achievements_client.getters._RewardManager — DECLARES_METHOD → advanced_achievements_client.getters._RewardManager.composeBonusTuples (Runtime class dictionary)
- advanced_achievements_client.getters._RewardManager — INHERITS → __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.getters.range — DECLARES_METHOD → advanced_achievements_client.getters.range._newrange__getitem_slice (Runtime class dictionary)
- advanced_achievements_client.getters.range — DECLARES_METHOD → advanced_achievements_client.getters.range.count (Runtime class dictionary)
- advanced_achievements_client.getters.range — DECLARES_METHOD → advanced_achievements_client.getters.range.index (Runtime class dictionary)
- advanced_achievements_client.getters.range — DECLARES_PROPERTY → advanced_achievements_client.getters.range.start (Runtime property descriptor)
- advanced_achievements_client.getters.range — DECLARES_PROPERTY → advanced_achievements_client.getters.range.step (Runtime property descriptor)
- advanced_achievements_client.getters.range — DECLARES_PROPERTY → advanced_achievements_client.getters.range.stop (Runtime property descriptor)
- advanced_achievements_client.getters.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- advanced_achievements_client.getters — IMPORTS → advanced_achievements_client.items (Runtime module namespace reference)
- advanced_achievements_client.getters — IMPORTS → sys (Runtime module namespace reference)
- advanced_achievements_client.getters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:41Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 34 relationships.
