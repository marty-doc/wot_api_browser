# open_bundle.messenger.formatters.service_channel runtime API

- Module: open_bundle.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:06Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### open_bundle.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "OpenBundleAchievesFormatter", 
    "QuestAchievesFormatter", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "absolute_import", 
    "backport", 
    "g_settings", 
    "getRecruitInfo", 
    "viewitems"
  ]
}

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BULLET", 
    "_processTankmanToken", 
    "_processTokens", 
    "formatData", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter._processTankmanToken

- Kind: method
- Signature: (cls, tokenName, tokenData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter.formatData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### open_bundle.messenger.formatters.service_channel.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### open_bundle.messenger.formatters.service_channel.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.messenger.formatters.service_channel.viewitems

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

- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter._processTankmanToken (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter._processTokens (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter.formatData (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:06Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 16 relationships.
