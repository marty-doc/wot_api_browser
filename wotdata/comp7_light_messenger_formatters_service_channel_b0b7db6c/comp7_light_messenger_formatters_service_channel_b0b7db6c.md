# comp7_light.messenger.formatters.service_channel runtime API

- Module: comp7_light.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:34Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### comp7_light.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "Comp7LightBattleResultsFormatter", 
    "Comp7LightProgressionAchievesFormatter", 
    "Comp7LightProgressionLockButtonDecorator", 
    "Comp7LightProgressionSystemMessageFormatter", 
    "IComp7LightController", 
    "IEventsCache", 
    "MessageData", 
    "QuestAchievesFormatter", 
    "R", 
    "SCENARIO_RESULT", 
    "ServiceChannelFormatter", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "parseTokenBonusCount"
  ]
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_BattleResultsFormatter__BRResultKeys", 
    "_BattleResultsFormatter__FLResultsKeys", 
    "_BattleResultsFormatter__MTResultKeys", 
    "_BattleResultsFormatter__StPatrickKeys", 
    "_BattleResultsFormatter__battleRoyaleController", 
    "_BattleResultsFormatter__battleRoyaleProgressionCtrl", 
    "_BattleResultsFormatter__eventsCache", 
    "_BattleResultsFormatter__getBrProgressionTokenQuestBonus", 
    "_BattleResultsFormatter__getCoinsQuestBonus", 
    "_BattleResultsFormatter__getRestBonusXPFactor", 
    "_BattleResultsFormatter__goldTemplateKey", 
    "_BattleResultsFormatter__lobbyContext", 
    "_BattleResultsFormatter__makeAchievementsAndBadgesStrings", 
    "_BattleResultsFormatter__makeBRCoinString", 
    "_BattleResultsFormatter__makeBRProgressionTokenString", 
    "_BattleResultsFormatter__makeBattlePassProgressionString", 
    "_BattleResultsFormatter__makeCommendationsString", 
    "_BattleResultsFormatter__makeCreditsExString", 
    "_BattleResultsFormatter__makeCurrencyString", 
    "_BattleResultsFormatter__makeFLModifierString", 
    "_BattleResultsFormatter__makeGoldString", 
    "_BattleResultsFormatter__makeMapsTrainingMsgCtx", 
    "_BattleResultsFormatter__makeMapsTrainingRewardsMsg", 
    "_BattleResultsFormatter__makePiggyBankString", 
    "_BattleResultsFormatter__makeQuestsAchieve", 
    "_BattleResultsFormatter__makeRankedBonusString", 
    "_BattleResultsFormatter__makeRankedFlowStrings", 
    "_BattleResultsFormatter__makeSTPCoinString", 
    "_BattleResultsFormatter__makeVehicleLockString", 
    "_BattleResultsFormatter__makeXpExString", 
    "_BattleResultsFormatter__questsTemplateKey", 
    "_BattleResultsFormatter__rankedController", 
    "_BattleResultsFormatter__restBonusCtrl", 
    "_battleResultKeys", 
    "_formatMessages", 
    "_getAdditionalBonusValue", 
    "_getBattleResultsKey", 
    "_getBattleTypeDescr", 
    "_getFairplayData", 
    "_prepareFormatData", 
    "format", 
    "isNotify"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Kind: method
- Signature: (self, completedQuestIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuestIDs"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Kind: method
- Signature: (self, battleResults, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleResults", 
      "currencyCode"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Kind: method
- Signature: (self, guiType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guiType", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Kind: method
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "accCredits", 
      "creditsPenalty", 
      "creditsContributionIn", 
      "creditsContributionOut"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Kind: method
- Signature: (self, currency, credit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "credit"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gold"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Kind: method
- Signature: (self, credits_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "credits_"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Kind: method
- Signature: (self, vehicleNames, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleNames", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Kind: method
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "xp", 
      "battleResKey", 
      "xpPenalty", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "arenaType", 
      "arenaCreateTime"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detailedRewards", 
      "bonusName"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.BattleResultsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightBattleResultsFormatter__comp7LightController", 
    "_Comp7LightBattleResultsFormatter__eventsCache", 
    "_Comp7LightBattleResultsFormatter__getProgressionTokenBonus", 
    "_Comp7LightBattleResultsFormatter__makeProgressionPointsString", 
    "_battleResultKeys", 
    "_prepareFormatData"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._Comp7LightBattleResultsFormatter__getProgressionTokenBonus

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/messenger/formatters/service_channel.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._Comp7LightBattleResultsFormatter__makeProgressionPointsString

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/messenger/formatters/service_channel.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/messenger/formatters/service_channel.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BULLET", 
    "_SEPARATOR", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/messenger/formatters/service_channel.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7LightProgressionLockButtonDecorator__update", 
    "_Comp7LightProgressionLockButtonDecorator__updateEntityButtons", 
    "_comp7LightProgressionController", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/notification/decorators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/notification/decorators.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/notification/decorators.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/notification/decorators.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightProgressionSystemMessageFormatter__TEMPLATE", 
    "_format", 
    "_formatSingleStageCompletion", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter._format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/messenger/formatters/service_channel.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter._formatSingleStageCompletion

- Kind: method
- Signature: (self, message, stageInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "stageInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/messenger/formatters/service_channel.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/messenger/formatters/service_channel.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController"
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.IEventsCache"
}

### comp7_light.messenger.formatters.service_channel.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_light.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData", 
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

### comp7_light.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData", 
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

### comp7_light.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData", 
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

### comp7_light.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData"
}

### comp7_light.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.messenger.formatters.service_channel.MessageData"
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 147531, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTags"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "count"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.SCENARIO_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LOSE", 
    "PARTIAL", 
    "WIN"
  ], 
  "bases": []
}

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "key", 
      "priorityLevel", 
      "messageType", 
      "messageSubtype", 
      "decorator"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.messenger.formatters.service_channel.parseTokenBonusCount

- Kind: function
- Signature: (bonus, tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "tokenName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 123, 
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

- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.BattleResultsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._Comp7LightBattleResultsFormatter__getProgressionTokenBonus (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._Comp7LightBattleResultsFormatter__makeProgressionPointsString (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightBattleResultsFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__update (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._Comp7LightProgressionLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator._make (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator.clear (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter._format (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter._formatSingleStageCompletion (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter.format (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.Comp7LightProgressionSystemMessageFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.clear (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.fini (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.init (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.start (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.stop (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.IEventsCache.update (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → comp7_light.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- comp7_light.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- comp7_light.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:34Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 148 relationships.
