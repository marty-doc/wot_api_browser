# gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:03Z
- Symbols: 222
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "AttachmentsPreviewFeature", 
    "ChallengeDifficulties", 
    "ChallengeMainRewardTypes", 
    "ChallengeMissions", 
    "ChallengeMissionsTab", 
    "ChallengesMissions", 
    "ChallengesPack", 
    "ChallengesRestartTooltip", 
    "Currency", 
    "GUI_ITEM_TYPE", 
    "IChallengesController", 
    "ICustomizationService", 
    "IItemsCache", 
    "Money", 
    "R", 
    "UpdateChildrenMixin", 
    "ViewComponent", 
    "absolute_import", 
    "args2params", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "findFirst", 
    "first", 
    "getPurchaseGoldForCredits", 
    "getSettings", 
    "getSuitableVehicles", 
    "getVehicleCDForStyle", 
    "replaceNoneKwargsModel", 
    "selectVehicleInHangar", 
    "setSettings", 
    "setVisitedChallenge", 
    "showAttachmentsSetPreview", 
    "showBuyGoldForBundle", 
    "showExchangeCurrencyWindowModal", 
    "showStylePreview", 
    "showVehicleHubOverview", 
    "typing", 
    "updateChallengeModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_PASS", 
    "CHALLENGES", 
    "OPEN_BUNDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "CREDITS", 
    "CREW_MEMBER", 
    "CRYSTAL", 
    "EMPTY", 
    "EQUIP_COIN", 
    "FREE_XP", 
    "GOLD", 
    "IMPROVED_EQUIPMENT", 
    "STYLE_2D", 
    "STYLE_3D", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTION_ACTIVATE", 
    "ACTION_RESTART", 
    "ACTION_SURRENDER", 
    "_initialize", 
    "getActiveChallengeID", 
    "getChallengesPacks", 
    "getChallengesPacksType", 
    "getEnabled", 
    "getIsSuitableVehicles", 
    "getSelectedChallengeExpireTime", 
    "getSelectedChallengeID", 
    "onAction", 
    "onSelectChallenge", 
    "openPreview", 
    "setActiveChallengeID", 
    "setChallengesPacks", 
    "setEnabled", 
    "setIsSuitableVehicles", 
    "setSelectedChallengeExpireTime", 
    "setSelectedChallengeID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getActiveChallengeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getIsSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setActiveChallengeID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setChallengesPacks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setIsSuitableVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeExpireTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_ChallengeMissionsTab__challenges", 
    "_ChallengeMissionsTab__chooseSelectedChallenge", 
    "_ChallengeMissionsTab__customizationService", 
    "_ChallengeMissionsTab__getAvailability", 
    "_ChallengeMissionsTab__getAvailableChallengesIDs", 
    "_ChallengeMissionsTab__itemsCache", 
    "_ChallengeMissionsTab__onAction", 
    "_ChallengeMissionsTab__onMoneyUpdated", 
    "_ChallengeMissionsTab__onSelectedChallengeChanged", 
    "_ChallengeMissionsTab__onSettingsChanged", 
    "_ChallengeMissionsTab__onVehiclesSyncCompleted", 
    "_ChallengeMissionsTab__openPreview", 
    "_ChallengeMissionsTab__setVisitedChallenge", 
    "_ChallengeMissionsTab__updateChallengePack", 
    "_ChallengeMissionsTab__updateChallenges", 
    "_ChallengeMissionsTab__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "selectedChallenge", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__openPreview

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.selectedChallenge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHALLENGES_BUNDLE_ANIMATION_SHOWN", 
    "CHALLENGES_BUNDLE_SHOWN", 
    "CHALLENGES_INFO_SHOWN", 
    "SETTINGS", 
    "VISITED_CHALLENGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getChallenges", 
    "getChallengesType", 
    "getComplexity", 
    "setChallenges", 
    "setComplexity"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallengesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getComplexity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setChallenges

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setComplexity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.createTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getPurchaseGoldForCredits

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getSuitableVehicles

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getVehicleCDForStyle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.selectVehicleInHangar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.setSettings

- Kind: function
- Signature: (settingName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.setVisitedChallenge

- Kind: function
- Signature: (challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showAttachmentsSetPreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showBuyGoldForBundle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showExchangeCurrencyWindowModal

- Kind: function
- Signature: (**ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showStylePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showVehicleHubOverview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.updateChallengeModel

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties — INHERITS → challenges_common._Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes — INHERITS → challenges_common._Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__openPreview (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.selectedChallenge (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getActiveChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacksType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getIsSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeExpireTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setActiveChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setChallengesPacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setIsSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeExpireTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesMissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallengesType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getComplexity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setComplexity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._copy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.apply (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.copy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.get (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.items (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.credits (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.gold (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:03Z | runtime_introspection | Read-only REPL inventory: 222 symbols and 205 relationships.
