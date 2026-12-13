# comp7_light.gui.impl.lobby.platoon.view.platoon_members_view runtime API

- Module: comp7_light.gui.impl.lobby.platoon.view.platoon_members_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:37Z
- Symbols: 181
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "CLIENT_UNIT_CMD", 
    "ChatSubview", 
    "Comp7LightMembersView", 
    "Comp7LightSlotModel", 
    "Comp7LightWindowModel", 
    "DropdownItem", 
    "ErrorType", 
    "IComp7LightController", 
    "ILobbyContext", 
    "PrebattleTypes", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SquadBonusTooltipContent", 
    "SquadMembersView", 
    "_LayoutStyle", 
    "absolute_import", 
    "args2params", 
    "backport", 
    "dependency", 
    "g_eventDispatcher", 
    "getPlatoonBonusState", 
    "prbEntityProperty", 
    "prb_getters"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SET_COMP7_LIGHT_SQUAD_SIZE", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_ChatSubview__addListeners", 
    "_ChatSubview__addMessage", 
    "_ChatSubview__anonymizerController", 
    "_ChatSubview__clearMessages", 
    "_ChatSubview__onAnonymizerStateChanged", 
    "_ChatSubview__onChannelControllerChanged", 
    "_ChatSubview__onInputCleared", 
    "_ChatSubview__onSend", 
    "_ChatSubview__platoonCtrl", 
    "_ChatSubview__removeListeners", 
    "_ChatSubview__updateHeaderText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "addMessageToView", 
    "onChannelControllerInited", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Kind: method
- Signature: (self, channelController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_Comp7LightMembersView__comp7LightController", 
    "_Comp7LightMembersView__getDropDownItemTooltipText", 
    "_Comp7LightMembersView__getDropDownTooltipText", 
    "_Comp7LightMembersView__lobbyCtx", 
    "_Comp7LightMembersView__onMemberCountDropdown", 
    "_Comp7LightMembersView__updateDropDown", 
    "_Comp7LightMembersView__updateDropdownItem", 
    "_Comp7LightMembersView__updateEntityState", 
    "_Comp7LightMembersView__updateMemberCountDropdown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviews", 
    "_getLayoutStyle", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowModeSpecificData", 
    "_layoutID", 
    "_prebattleType", 
    "_removeListeners", 
    "_setModeSlotSpecificData", 
    "_slotModelClass", 
    "_updateHeader", 
    "_viewModelClass", 
    "createToolTipContent", 
    "prbEntity"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__getDropDownItemTooltipText

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__getDropDownTooltipText

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__onMemberCountDropdown

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateDropDown

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateDropdownItem

- Kind: method
- Signature: (self, item, playersCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateEntityState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateMemberCountDropdown

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.slot_model.SlotModel"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getHeaderType", 
    "getSlots", 
    "getSlotsType", 
    "header", 
    "setSlots"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getHeaderType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.header

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getMetaType", 
    "meta"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.gf_drop_down_item.GfDropDownItem"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.getMetaType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.meta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "MODEOFFLINE", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLEROYAL", 
    "COMP7", 
    "COMP7LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUNRANDOM", 
    "MAPBOX", 
    "SQUAD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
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

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 78, 
  "attribute_names": [
    "_SquadMembersView__getActionButtonStateVO", 
    "_SquadMembersView__getClientID", 
    "_SquadMembersView__handleSetPrebattleCoolDown", 
    "_SquadMembersView__onAvailableTiersForSearchChanged", 
    "_SquadMembersView__onFocusChange", 
    "_SquadMembersView__onMinimized", 
    "_SquadMembersView__onPlayerSpeaking", 
    "_SquadMembersView__onServerSettingsChange", 
    "_SquadMembersView__onStatusChangedContextMenu", 
    "_SquadMembersView__onUserActionReceived", 
    "_SquadMembersView__onUsersReceived", 
    "_SquadMembersView__setPreBattleCarouselFocus", 
    "_SquadMembersView__setPreBattleCarouselOpened", 
    "_SquadMembersView__updateVoiceChatToggleState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviewToLayout", 
    "_addSubviews", 
    "_convertSlotLabelData", 
    "_createPremiumBonusModel", 
    "_createXpBonusModel", 
    "_eventsCache", 
    "_finalize", 
    "_getActionButtonStateInfo", 
    "_getEstimatedTimeInQueue", 
    "_getIsVehiclePremium", 
    "_getLayoutStyle", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowData", 
    "_initWindowModeSpecificData", 
    "_initialize", 
    "_isCommander", 
    "_itemsCache", 
    "_layoutID", 
    "_lobbyContext", 
    "_onFindPlayers", 
    "_onHidden", 
    "_onInviteFriends", 
    "_onLeavePlatoon", 
    "_onLoading", 
    "_onShown", 
    "_onSwitchReady", 
    "_onToggleMuteAll", 
    "_platoonCtrl", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_setHeaderBg", 
    "_setModeSlotSpecificData", 
    "_setNoBonusInformation", 
    "_setPlayerData", 
    "_setVehicleData", 
    "_slotModelClass", 
    "_updateButtons", 
    "_updateFindPlayersButton", 
    "_updateHeader", 
    "_updateMembers", 
    "_updateReadyButton", 
    "_viewModelClass", 
    "bwProto", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "getPrebattleType", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Kind: method
- Signature: (self, windowStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Kind: method
- Signature: (self, isFocusIn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Kind: method
- Signature: (self, isWindowOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout

- Kind: method
- Signature: (self, subview)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData

- Kind: method
- Signature: (slotLabelArray, slotLabelHtml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData

- Kind: method
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HORIZONTAL", 
    "HORIZONTAL_SHORT", 
    "VERTICAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.getPlatoonBonusState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — INHERITS → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__getDropDownItemTooltipText (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__getDropDownTooltipText (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__onMemberCountDropdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateDropDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateDropdownItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateEntityState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._Comp7LightMembersView__updateMemberCountDropdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._addSubviews (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._getLayoutStyle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._initWindowModeSpecificData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._setModeSlotSpecificData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._updateHeader (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._slotModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView._viewModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView.prbEntity (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightSlotModel — INHERITS → gui.impl.gen.view_models.views.lobby.platoon.slot_model.SlotModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getHeaderType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getSlots (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.getSlotsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.setSlots (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel.header (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.Comp7LightWindowModel — INHERITS → gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.getMetaType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem.meta (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.DropdownItem — INHERITS → gui.impl.gen.view_models.ui_kit.gf_drop_down_item.GfDropDownItem (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ErrorType — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:46Z | runtime_introspection | Read-only REPL inventory: 181 symbols and 186 relationships.
- 2026-12-13T12:16:37Z | runtime_introspection | Read-only REPL inventory: 181 symbols and 186 relationships.
