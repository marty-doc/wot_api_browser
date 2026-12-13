# gui.impl.dialogs.dialogs runtime API

- Module: gui.impl.dialogs.dialogs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:38Z
- Symbols: 196
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.dialogs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseDialog", 
    "BlueprintsConversionView", 
    "DialogButtons", 
    "DialogWindow", 
    "ExchangeToBuyItems", 
    "ExchangeToUpgradeDevice", 
    "FreeSkillConfirmationDialog", 
    "FullScreenDialogWindowWrapper", 
    "IGuiLoader", 
    "MentorAssignmentDialog", 
    "ProBoostConfirmDialog", 
    "ProBoostSwitchDialog", 
    "QuitGameDialogWindow", 
    "R", 
    "ServiceRecordCustomizationConfirmDialog", 
    "SingleDialogResult", 
    "SkillsTrainingConfirmDialog", 
    "SubscriptionAwardDialog", 
    "TrophyDeviceUpgradeConfirmView", 
    "UpgradableDeviceUpgradeConfirmView", 
    "WindowStatus", 
    "absolute_import", 
    "blueprintsConversion", 
    "dependency", 
    "isPremiumRetrainWarning", 
    "modernizedDeviceUpgradeConfirm", 
    "quitGame", 
    "show", 
    "showBaseDialog", 
    "showCrewBooksPurchaseDialog", 
    "showCustomBlurSingleDialog", 
    "showDismissTankmanDialog", 
    "showDocumentChangeDialog", 
    "showEnlargeBarracksDialog", 
    "showExchangeToBuyItemsDialog", 
    "showExchangeToUpgradeDeviceDialog", 
    "showFreeSkillConfirmationDialog", 
    "showLearnPerkConfirmationDialog", 
    "showMentorAssignmentConfirmDialog", 
    "showPerksDropDialog", 
    "showProBoostConfirmDialog", 
    "showProBoostSwitchDialog", 
    "showRecruitNewTankmanDialog", 
    "showRenewableSubscriptionRewardDialog", 
    "showRestoreTankmanDialog", 
    "showRetrainMassiveDialog", 
    "showRetrainPremiumVehicleDialog", 
    "showRetrainSingleDialog", 
    "showServiceRecordCustomizationConfirmDialog", 
    "showSimple", 
    "showSimpleWithResultData", 
    "showSingleDialog", 
    "showSingleDialogWithResultData", 
    "showSkillsTrainingConfirmDialog", 
    "showSkinApplyDialog", 
    "trophyDeviceUpgradeConfirm", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.dialogs.dialogs.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.dialogs.dialogs.BaseDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BACKGROUND_IMAGE", 
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_dumpContentParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.dialogs.dialogs.BaseDialog._addButton

- Kind: method
- Signature: (self, monoButton)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog._buildButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog._dumpContentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog._dumpResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_BlueprintsConversionView__blueprints", 
    "_BlueprintsConversionView__getInitialNationalUsageCounts", 
    "_BlueprintsConversionView__onBlueprintsBalanceChanged", 
    "_BlueprintsConversionView__onBlueprintsModeChanged", 
    "_BlueprintsConversionView__onBlueprintsSettingsChanged", 
    "_BlueprintsConversionView__onSelectItem", 
    "_BlueprintsConversionView__onSliderShift", 
    "_BlueprintsConversionView__setBalanceBlock", 
    "_BlueprintsConversionView__setNationalPriceOptions", 
    "_BlueprintsConversionView__setUsedFragmentsPrice", 
    "_BlueprintsConversionView__triggerSyncInitiator", 
    "_BlueprintsConversionView__updateBallanceBlock", 
    "_BlueprintsConversionView__updateBlocks", 
    "_BlueprintsConversionView__updateNotEnoughFields", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView"
  ]
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__blueprints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__getInitialNationalUsageCounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsBalanceChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsModeChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsSettingsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onSelectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onSliderShift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setBalanceBlock

- Kind: method
- Signature: (self, fragmentsBalance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setNationalPriceOptions

- Kind: method
- Signature: (self, optionsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setUsedFragmentsPrice

- Kind: method
- Signature: (self, mainPriceModel, usedAdditionalPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__triggerSyncInitiator

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateBallanceBlock

- Kind: method
- Signature: (self, fragmentsBallance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateNotEnoughFields

- Kind: method
- Signature: (self, priceOptions, usedPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.dialogs.dialogs.DialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.dialogs.dialogs.DialogWindow._addButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._getButton

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._onButtonClick

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._removeAllButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setAnimationHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setButtonEnabled

- Kind: method
- Signature: (self, buttonName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setIconHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setPreset

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setShowSoundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow.bottomContentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow.contentViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.ExchangeToBuyItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
  ]
}

### gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice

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
    "_getContentClass"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
  ]
}

### gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice._getContentClass

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice"
}

### gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FreeSkillConfirmationDialog__appLoader", 
    "_FreeSkillConfirmationDialog__skill", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

### gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.dialogs.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_MentorAssignmentDialog__getSkillLevel", 
    "_MentorAssignmentDialog__loseXp", 
    "_MentorAssignmentDialog__onInputChange", 
    "_MentorAssignmentDialog__sourceTankman", 
    "_MentorAssignmentDialog__targetTankman", 
    "_MentorAssignmentDialog__targetVehicle", 
    "_MentorAssignmentDialog__totalXp", 
    "_MentorAssignmentDialog__updateSubmitButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_finalize", 
    "_getEvents", 
    "_itemsCache", 
    "_itemsFactory", 
    "_onLoaded", 
    "_onLoading", 
    "_toolTipMgr", 
    "_updateData", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__getSkillLevel

- Kind: method
- Signature: (self, isDonor, skillName, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__onInputChange

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__updateSubmitButton

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_onAction", 
    "_setButtons"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog._buildContentParams

- Kind: method
- Signature: (self, contentParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostConfirmDialog"
}

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog._buildResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostConfirmDialog"
}

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostConfirmDialog"
}

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostConfirmDialog"
}

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_onAction", 
    "_setButtons"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog._buildContentParams

- Kind: method
- Signature: (self, contentParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostSwitchDialog"
}

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog._buildResourcesParams

- Kind: method
- Signature: (self, contentParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostSwitchDialog"
}

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostSwitchDialog"
}

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostSwitchDialog"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_QuitGameDialogWindow__appLoader", 
    "_QuitGameDialogWindow__onResize", 
    "_battleApp", 
    "_finalize", 
    "_initialize", 
    "handleEscKey"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow._QuitGameDialogWindow__onResize

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow._battleApp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog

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
    "_buildResourcesParams", 
    "_onAction", 
    "_setButtons"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

### gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._buildResourcesParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog"
}

### gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog"
}

### gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog"
}

### gui.impl.dialogs.dialogs.SingleDialogResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SingleDialogResult(busy, result)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "busy", 
    "result"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.dialogs.SingleDialogResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

### gui.impl.dialogs.dialogs.SingleDialogResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SingleDialogResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

### gui.impl.dialogs.dialogs.SingleDialogResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SingleDialogResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

### gui.impl.dialogs.dialogs.SingleDialogResult.busy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

### gui.impl.dialogs.dialogs.SingleDialogResult.result

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_SkillsTrainingConfirmDialog__availableSkillsData", 
    "_SkillsTrainingConfirmDialog__isClosed", 
    "_SkillsTrainingConfirmDialog__skillsList", 
    "_SkillsTrainingConfirmDialog__skillsRole", 
    "_SkillsTrainingConfirmDialog__tankman", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_getAdditionalData", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_SubscriptionAwardDialog__buildBenefits", 
    "_SubscriptionAwardDialog__buildWotPlusCoreContent", 
    "_SubscriptionAwardDialog__buildWotPlusCoreResources", 
    "_SubscriptionAwardDialog__buildWotPlusProContent", 
    "_SubscriptionAwardDialog__buildWotPlusProResources", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_finalize", 
    "_onAction", 
    "_onInfo", 
    "_onLoading", 
    "_sendNotificationsOnClose", 
    "_setButtons", 
    "_systemMessages", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildBenefits

- Kind: method
- Signature: (self, benefitsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._buildContentParams

- Kind: method
- Signature: (self, unlockedTier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._buildResourcesParams

- Kind: method
- Signature: (self, unlockedTier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._sendNotificationsOnClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._setButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_TrophyDeviceUpgradeConfirmView__appLoader", 
    "_TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade", 
    "_TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip", 
    "_TrophyDeviceUpgradeConfirmView__goldOperationsEnabled", 
    "_TrophyDeviceUpgradeConfirmView__itemsCache", 
    "_TrophyDeviceUpgradeConfirmView__onMoneyUpdated", 
    "_TrophyDeviceUpgradeConfirmView__onWalletStatusChanged", 
    "_TrophyDeviceUpgradeConfirmView__setUpgradeCost", 
    "_TrophyDeviceUpgradeConfirmView__trophyBasicModule", 
    "_TrophyDeviceUpgradeConfirmView__upgradePrice", 
    "_TrophyDeviceUpgradeConfirmView__wallet", 
    "_finalize", 
    "_getResultData", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow"
  ]
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip

- Kind: method
- Signature: (self, canUpgrade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onWalletStatusChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__setUpgradeCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._getResultData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_UpgradableDeviceUpgradeConfirmView__appLoader", 
    "_UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency", 
    "_UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade", 
    "_UpgradableDeviceUpgradeConfirmView__currentModule", 
    "_UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes", 
    "_UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory", 
    "_UpgradableDeviceUpgradeConfirmView__initBalance", 
    "_UpgradableDeviceUpgradeConfirmView__isSubmitDisabled", 
    "_UpgradableDeviceUpgradeConfirmView__itemsCache", 
    "_UpgradableDeviceUpgradeConfirmView__onDeconstructed", 
    "_UpgradableDeviceUpgradeConfirmView__onMoneyUpdated", 
    "_UpgradableDeviceUpgradeConfirmView__optDevicesUpdated", 
    "_UpgradableDeviceUpgradeConfirmView__setUpgradeCost", 
    "_UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus", 
    "_UpgradableDeviceUpgradeConfirmView__upgradePrice", 
    "_UpgradableDeviceUpgradeConfirmView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_setResult", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__initBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__isSubmitDisabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__optDevicesUpdated

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__setUpgradeCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

### gui.impl.dialogs.dialogs.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.dialogs.dialogs.blueprintsConversion

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.isPremiumRetrainWarning

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.modernizedDeviceUpgradeConfirm

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.quitGame

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.show

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showBaseDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showCrewBooksPurchaseDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showCustomBlurSingleDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showDismissTankmanDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showDocumentChangeDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showEnlargeBarracksDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showExchangeToBuyItemsDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showExchangeToUpgradeDeviceDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showFreeSkillConfirmationDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showLearnPerkConfirmationDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showMentorAssignmentConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showPerksDropDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showProBoostConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showProBoostSwitchDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showRecruitNewTankmanDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showRenewableSubscriptionRewardDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showRestoreTankmanDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showRetrainMassiveDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showRetrainPremiumVehicleDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showRetrainSingleDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showServiceRecordCustomizationConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showSimple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showSimpleWithResultData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showSingleDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showSingleDialogWithResultData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showSkillsTrainingConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.showSkinApplyDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.trophyDeviceUpgradeConfirm

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.dialogs.wg_await

- Kind: function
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

- gui.impl.dialogs.dialogs.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.BaseDialog._addButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.BaseDialog._buildButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.BaseDialog._dumpContentParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.BaseDialog._dumpResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.BaseDialog._getEvents (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.BaseDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.BaseDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.BaseDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.BaseDialog.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.BaseDialog — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__getInitialNationalUsageCounts (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsBalanceChanged (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsModeChanged (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsSettingsChanged (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onSelectItem (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onSliderShift (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setBalanceBlock (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setNationalPriceOptions (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setUsedFragmentsPrice (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__triggerSyncInitiator (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateBallanceBlock (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateBlocks (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateNotEnoughFields (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._getAdditionalData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_METHOD → gui.impl.dialogs.dialogs.BlueprintsConversionView.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__blueprints (Runtime property descriptor)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.BlueprintsConversionView.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.BlueprintsConversionView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.DialogWindow.wait (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.DialogWindow — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.DialogWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ExchangeToBuyItems — INHERITS → gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice — DECLARES_METHOD → gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice._getContentClass (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice — INHERITS → gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems (Runtime class __bases__)
- gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog — INHERITS → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_METHOD → gui.impl.dialogs.dialogs.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_METHOD → gui.impl.dialogs.dialogs.IGuiLoader.init (Runtime class dictionary)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__getSkillLevel (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__onInputChange (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__updateSubmitButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog._getEvents (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog._onLoaded (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog._updateData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.MentorAssignmentDialog.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.MentorAssignmentDialog.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog — INHERITS → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ProBoostConfirmDialog._buildContentParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ProBoostConfirmDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ProBoostConfirmDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ProBoostConfirmDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog — INHERITS → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ProBoostSwitchDialog._buildContentParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ProBoostSwitchDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ProBoostSwitchDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ProBoostSwitchDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog — INHERITS → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.QuitGameDialogWindow._QuitGameDialogWindow__onResize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.QuitGameDialogWindow._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.QuitGameDialogWindow._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow — DECLARES_METHOD → gui.impl.dialogs.dialogs.QuitGameDialogWindow.handleEscKey (Runtime class dictionary)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.QuitGameDialogWindow._battleApp (Runtime property descriptor)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow — INHERITS → gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow — INHERITS → gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog — INHERITS → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.dialogs.dialogs.SingleDialogResult — DECLARES_METHOD → gui.impl.dialogs.dialogs.SingleDialogResult._asdict (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SingleDialogResult — DECLARES_METHOD → gui.impl.dialogs.dialogs.SingleDialogResult._make (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SingleDialogResult — DECLARES_METHOD → gui.impl.dialogs.dialogs.SingleDialogResult._replace (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SingleDialogResult — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.SingleDialogResult.busy (Runtime property descriptor)
- gui.impl.dialogs.dialogs.SingleDialogResult — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.SingleDialogResult.result (Runtime property descriptor)
- gui.impl.dialogs.dialogs.SingleDialogResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._closeClickHandler (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildBenefits (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreContent (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreResources (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProContent (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProResources (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._buildContentParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onInfo (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._sendNotificationsOnClose (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — DECLARES_METHOD → gui.impl.dialogs.dialogs.SubscriptionAwardDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog — INHERITS → gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onMoneyUpdated (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__setUpgradeCost (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._getResultData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView — INHERITS → gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__initBalance (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__isSubmitDisabled (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__onMoneyUpdated (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__optDevicesUpdated (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__setUpgradeCost (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_METHOD → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._setResult (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — DECLARES_PROPERTY → gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.dialogs — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.dialogs — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:38Z | runtime_introspection | Read-only REPL inventory: 196 symbols and 163 relationships.
