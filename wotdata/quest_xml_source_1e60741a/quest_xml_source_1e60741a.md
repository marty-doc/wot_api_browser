# quest_xml_source runtime API

- Module: quest_xml_source
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:31Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### quest_xml_source

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "ARENA_BONUS_TYPE", 
    "ATTACK_REASONS", 
    "ArenaType", 
    "BinarySetDossierBlockBuilder", 
    "DEFAULT_QUEST_FINISH_TIME", 
    "DEFAULT_QUEST_START_TIME", 
    "EVENT_TYPE", 
    "IGR_TYPE", 
    "LOG_WARNING", 
    "MAX_BONUS_LIMIT", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "NEAREST_TIME_BOUNDARY", 
    "QUESTS_SUPPORTED_EXCLUDE_TAGS", 
    "QUEST_BONUS_TYPES", 
    "QUEST_RUN_FLAGS", 
    "QuestValidationSerializer", 
    "RECORD_DB_IDS", 
    "ROLE_LABEL_TO_TYPE", 
    "ResMgr", 
    "SoftException", 
    "Source", 
    "StaticSizeBlockBuilder", 
    "StripVisitor", 
    "VEHICLE_CLASS_INDICES", 
    "WGPickleSerializer", 
    "XMLNode", 
    "_WEEKDAYS", 
    "_YEAR", 
    "absolute_import", 
    "accountDossierLayout", 
    "checkLogExtInfoLen", 
    "collectSections", 
    "deepcopy", 
    "getBattleResultsNames", 
    "getRealmFilePath", 
    "intern", 
    "isFileWithCurrentRealm", 
    "isFileWithRealm", 
    "nations", 
    "pformat", 
    "readBonusSection", 
    "readUTC", 
    "sys", 
    "time", 
    "timeDataToUTC", 
    "typing", 
    "vehicleDossierLayout", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### quest_xml_source.ACCOUNT_ATTR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

### quest_xml_source.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### quest_xml_source.BinarySetDossierBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BinarySetDossierBlockBuilder__buildValueToPosition", 
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### quest_xml_source.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Kind: method
- Signature: (self, valueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.BinarySetDossierBlockBuilder"
}

### quest_xml_source.BinarySetDossierBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.BinarySetDossierBlockBuilder"
}

### quest_xml_source.DEFAULT_QUEST_START_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### quest_xml_source.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### quest_xml_source.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### quest_xml_source.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.MAX_BONUS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### quest_xml_source.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### quest_xml_source.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### quest_xml_source.NEAREST_TIME_BOUNDARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### quest_xml_source.QUEST_RUN_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLICK", 
    "LOGIN", 
    "NAME_TO_TYPE", 
    "POSTBATTLE", 
    "POSTRANKED", 
    "RANGE", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### quest_xml_source.QuestValidationSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "deserialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.WGPickleSerializer"
  ]
}

### quest_xml_source.QuestValidationSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.QuestValidationSerializer"
}

### quest_xml_source.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### quest_xml_source.Source

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_Source__getAvailableBonuses", 
    "_Source__getConditionReaders", 
    "_Source__readBattleFilter_BonusTypes", 
    "_Source__readBattleFilter_CamouflageKind", 
    "_Source__readBattleFilter_GeometryNames", 
    "_Source__readBattleResultsConditionList", 
    "_Source__readConditionComplex_true", 
    "_Source__readCondition_DateTimeOrFloat", 
    "_Source__readCondition_IGRType", 
    "_Source__readCondition_achievements", 
    "_Source__readCondition_attackReason", 
    "_Source__readCondition_bool", 
    "_Source__readCondition_consumables", 
    "_Source__readCondition_consume", 
    "_Source__readCondition_correspondedEquipment", 
    "_Source__readCondition_cumulative", 
    "_Source__readCondition_cumulativeSum", 
    "_Source__readCondition_dossierRecord", 
    "_Source__readCondition_false", 
    "_Source__readCondition_float", 
    "_Source__readCondition_groupBy", 
    "_Source__readCondition_installedModules", 
    "_Source__readCondition_int", 
    "_Source__readCondition_keyResults", 
    "_Source__readCondition_rammingInfo", 
    "_Source__readCondition_set", 
    "_Source__readCondition_string", 
    "_Source__readCondition_true", 
    "_Source__readCritName", 
    "_Source__readGroupContent", 
    "_Source__readHeader", 
    "_Source__readListAccountAttributes", 
    "_Source__readListOfInts", 
    "_Source__readMetaSection", 
    "_Source__readVehicleFilter_classes", 
    "_Source__readVehicleFilter_excludeTags", 
    "_Source__readVehicleFilter_levels", 
    "_Source__readVehicleFilter_nations", 
    "_Source__readVehicleFilter_roles", 
    "_Source__readVehicleFilter_types", 
    "_Source__readVehicleTypeList", 
    "_Source__readXML", 
    "_Source__stripServerQuestData", 
    "readFromExternalFile", 
    "readFromInternalFile", 
    "readFromString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### quest_xml_source.Source._Source__getAvailableBonuses

- Kind: method
- Signature: (self, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__getConditionReaders

- Kind: method
- Signature: (self, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readBattleFilter_BonusTypes

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readBattleFilter_CamouflageKind

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readBattleFilter_GeometryNames

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readBattleResultsConditionList

- Kind: method
- Signature: (self, conditionReaders, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readConditionComplex_true

- Kind: method
- Signature: (self, conditionReaders, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_DateTimeOrFloat

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_IGRType

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_achievements

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_attackReason

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_bool

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_consumables

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_consume

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_correspondedEquipment

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_cumulative

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_cumulativeSum

- Kind: method
- Signature: (self, conditionReaders, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_dossierRecord

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_false

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_float

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_groupBy

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_installedModules

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_int

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_keyResults

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_rammingInfo

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_set

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_string

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCondition_true

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readCritName

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readGroupContent

- Kind: method
- Signature: (self, questSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readHeader

- Kind: method
- Signature: (self, eventType, questSection, curTime, gStartTime, gFinishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readListAccountAttributes

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readListOfInts

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readMetaSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readVehicleFilter_classes

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readVehicleFilter_excludeTags

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readVehicleFilter_levels

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readVehicleFilter_nations

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readVehicleFilter_roles

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readVehicleFilter_types

- Kind: method
- Signature: (self, _, section, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readVehicleTypeList

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__readXML

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source._Source__stripServerQuestData

- Kind: method
- Signature: (self, questClientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source.readFromExternalFile

- Kind: method
- Signature: (self, path, gStartTime, gFinishTime, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source.readFromInternalFile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.Source.readFromString

- Kind: method
- Signature: (self, xml, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.Source"
}

### quest_xml_source.StaticSizeBlockBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### quest_xml_source.StaticSizeBlockBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.StaticSizeBlockBuilder"
}

### quest_xml_source.StripVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ValuesMerger", 
    "_StripVisitor__getShownProbability", 
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

### quest_xml_source.StripVisitor._StripVisitor__getShownProbability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.StripVisitor"
}

### quest_xml_source.StripVisitor.onAllOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.StripVisitor"
}

### quest_xml_source.StripVisitor.onGroup

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.StripVisitor"
}

### quest_xml_source.StripVisitor.onOneOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.StripVisitor"
}

### quest_xml_source.WGPickleSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.ISerializer"
  ]
}

### quest_xml_source.WGPickleSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.WGPickleSerializer"
}

### quest_xml_source.WGPickleSerializer.rollbackSideEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.WGPickleSerializer"
}

### quest_xml_source.WGPickleSerializer.serialize

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.WGPickleSerializer"
}

### quest_xml_source.XMLNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "addChild", 
    "bonus", 
    "bonusDelayed", 
    "getChildNode", 
    "getFirstChildValue", 
    "groupContent", 
    "info", 
    "isExistChildNode", 
    "name", 
    "questClientConditions", 
    "relatedGroup", 
    "scripts", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### quest_xml_source.XMLNode.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.XMLNode"
}

### quest_xml_source.XMLNode.getChildNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.XMLNode"
}

### quest_xml_source.XMLNode.getFirstChildValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.XMLNode"
}

### quest_xml_source.XMLNode.isExistChildNode

- Kind: method
- Signature: (self, nodeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "quest_xml_source.XMLNode"
}

### quest_xml_source._YEAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### quest_xml_source.checkLogExtInfoLen

- Kind: function
- Signature: (info, infoName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.collectSections

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.getBattleResultsNames

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.getRealmFilePath

- Kind: function
- Signature: (filepath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.isFileWithCurrentRealm

- Kind: function
- Signature: (fileName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.isFileWithRealm

- Kind: function
- Signature: (fileName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.pformat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.readBonusSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.readUTC

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.timeDataToUTC

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### quest_xml_source.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- quest_xml_source.BinarySetDossierBlockBuilder — DECLARES_METHOD → quest_xml_source.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- quest_xml_source.BinarySetDossierBlockBuilder — DECLARES_METHOD → quest_xml_source.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- quest_xml_source.BinarySetDossierBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- quest_xml_source.QuestValidationSerializer — DECLARES_METHOD → quest_xml_source.QuestValidationSerializer.deserialize (Runtime class dictionary)
- quest_xml_source.QuestValidationSerializer — INHERITS → persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- quest_xml_source.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__getAvailableBonuses (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__getConditionReaders (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readBattleFilter_BonusTypes (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readBattleFilter_CamouflageKind (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readBattleFilter_GeometryNames (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readBattleResultsConditionList (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readConditionComplex_true (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_DateTimeOrFloat (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_IGRType (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_achievements (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_attackReason (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_bool (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_consumables (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_consume (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_correspondedEquipment (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_cumulative (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_cumulativeSum (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_dossierRecord (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_false (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_float (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_groupBy (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_installedModules (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_int (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_keyResults (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_rammingInfo (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_set (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_string (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCondition_true (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readCritName (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readGroupContent (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readHeader (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readListAccountAttributes (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readListOfInts (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readMetaSection (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readVehicleFilter_classes (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readVehicleFilter_excludeTags (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readVehicleFilter_levels (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readVehicleFilter_nations (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readVehicleFilter_roles (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readVehicleFilter_types (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readVehicleTypeList (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__readXML (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source._Source__stripServerQuestData (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source.readFromExternalFile (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source.readFromInternalFile (Runtime class dictionary)
- quest_xml_source.Source — DECLARES_METHOD → quest_xml_source.Source.readFromString (Runtime class dictionary)
- quest_xml_source.Source — INHERITS → __builtin__.object (Runtime class __bases__)
- quest_xml_source.StaticSizeBlockBuilder — DECLARES_METHOD → quest_xml_source.StaticSizeBlockBuilder.build (Runtime class dictionary)
- quest_xml_source.StaticSizeBlockBuilder — INHERITS → dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- quest_xml_source.StripVisitor — DECLARES_METHOD → quest_xml_source.StripVisitor._StripVisitor__getShownProbability (Runtime class dictionary)
- quest_xml_source.StripVisitor — DECLARES_METHOD → quest_xml_source.StripVisitor.onAllOf (Runtime class dictionary)
- quest_xml_source.StripVisitor — DECLARES_METHOD → quest_xml_source.StripVisitor.onGroup (Runtime class dictionary)
- quest_xml_source.StripVisitor — DECLARES_METHOD → quest_xml_source.StripVisitor.onOneOf (Runtime class dictionary)
- quest_xml_source.StripVisitor — INHERITS → optional_bonuses.NodeVisitor (Runtime class __bases__)
- quest_xml_source.WGPickleSerializer — DECLARES_METHOD → quest_xml_source.WGPickleSerializer.deserialize (Runtime class dictionary)
- quest_xml_source.WGPickleSerializer — DECLARES_METHOD → quest_xml_source.WGPickleSerializer.rollbackSideEffects (Runtime class dictionary)
- quest_xml_source.WGPickleSerializer — DECLARES_METHOD → quest_xml_source.WGPickleSerializer.serialize (Runtime class dictionary)
- quest_xml_source.WGPickleSerializer — INHERITS → persistent_data_cache_common.serializers.ISerializer (Runtime class __bases__)
- quest_xml_source.XMLNode — DECLARES_METHOD → quest_xml_source.XMLNode.addChild (Runtime class dictionary)
- quest_xml_source.XMLNode — DECLARES_METHOD → quest_xml_source.XMLNode.getChildNode (Runtime class dictionary)
- quest_xml_source.XMLNode — DECLARES_METHOD → quest_xml_source.XMLNode.getFirstChildValue (Runtime class dictionary)
- quest_xml_source.XMLNode — DECLARES_METHOD → quest_xml_source.XMLNode.isExistChildNode (Runtime class dictionary)
- quest_xml_source.XMLNode — INHERITS → __builtin__.object (Runtime class __bases__)
- quest_xml_source — IMPORTS → ArenaType (Runtime module namespace reference)
- quest_xml_source — IMPORTS → ResMgr (Runtime module namespace reference)
- quest_xml_source — IMPORTS → items.vehicles (Runtime module namespace reference)
- quest_xml_source — IMPORTS → nations (Runtime module namespace reference)
- quest_xml_source — IMPORTS → sys (Runtime module namespace reference)
- quest_xml_source — IMPORTS → time (Runtime module namespace reference)
- quest_xml_source — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:31Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 76 relationships.
