# visual_script_client.pet_system_blocks runtime API

- Module: visual_script_client.pet_system_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:01Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### visual_script_client.pet_system_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ASPECT", 
    "AnimationStateName", 
    "AnimationStateNameEnum", 
    "Block", 
    "EDITOR_TYPE", 
    "Event", 
    "GenericComponents", 
    "GetIsFirstClickAvailable", 
    "GetPetState", 
    "GetPetStaticTrigger", 
    "GetStorageStaticTrigger", 
    "GetSynergy", 
    "IsInPetFullscreenEventView", 
    "IsInPetStorageView", 
    "Meta", 
    "OnEventShow", 
    "OnFirstClickSend", 
    "OnPetAnimationTriggered", 
    "OnPetCanInteractInHangarStateChanged", 
    "OnPetObjectHover", 
    "OnPetStaticTriggerChanged", 
    "OnPetStorageOpen", 
    "OnStateChanged", 
    "OnStorageStaticTriggerChanged", 
    "OnSynergyChanged", 
    "PetHangarObject", 
    "PetStateBehavior", 
    "PetStaticTrigger", 
    "PetStaticTriggerEnum", 
    "PetSystemMeta", 
    "PetTrigger", 
    "PetTriggerEnum", 
    "SLOT_TYPE", 
    "StorageStaticTrigger", 
    "StorageStaticTriggerEnum", 
    "VScriptEnum", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "event_dispatcher", 
    "events", 
    "game_control", 
    "guiShared", 
    "lobby_entry", 
    "ps_states", 
    "shared", 
    "skeletons", 
    "state_machine", 
    "typing"
  ]
}

### visual_script_client.pet_system_blocks.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.AnimationStateName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DISABLED", 
    "HIDDEN", 
    "PROMOTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.AnimationStateNameEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "nameToIndex", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.pet_system_blocks.AnimationStateNameEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

### visual_script_client.pet_system_blocks.AnimationStateNameEnum.nameToIndex

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

### visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

### visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

### visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.AnimationStateNameEnum"
}

### visual_script_client.pet_system_blocks.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.pet_system_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Block"
}

### visual_script_client.pet_system_blocks.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.GetIsFirstClickAvailable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetIsFirstClickAvailable__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.GetIsFirstClickAvailable._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.GetIsFirstClickAvailable"
}

### visual_script_client.pet_system_blocks.GetPetState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetPetState__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.GetPetState._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.GetPetState"
}

### visual_script_client.pet_system_blocks.GetPetStaticTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetPetStaticTrigger__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.GetPetStaticTrigger._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.GetPetStaticTrigger"
}

### visual_script_client.pet_system_blocks.GetStorageStaticTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetStorageStaticTrigger__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.GetStorageStaticTrigger._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.GetStorageStaticTrigger"
}

### visual_script_client.pet_system_blocks.GetSynergy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GetSynergy__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.GetSynergy._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.GetSynergy"
}

### visual_script_client.pet_system_blocks.IsInPetFullscreenEventView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsInPetFullscreenEventView__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.IsInPetFullscreenEventView._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.IsInPetFullscreenEventView"
}

### visual_script_client.pet_system_blocks.IsInPetStorageView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsInPetStorageView__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.IsInPetStorageView._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.IsInPetStorageView"
}

### visual_script_client.pet_system_blocks.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

### visual_script_client.pet_system_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

### visual_script_client.pet_system_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

### visual_script_client.pet_system_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

### visual_script_client.pet_system_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

### visual_script_client.pet_system_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

### visual_script_client.pet_system_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

### visual_script_client.pet_system_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.Meta"
}

### visual_script_client.pet_system_blocks.OnEventShow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnEventShow__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnEventShow._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnEventShow"
}

### visual_script_client.pet_system_blocks.OnFirstClickSend

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnFirstClickSend__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnFirstClickSend._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnFirstClickSend"
}

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnPetAnimationTriggered__onPetSequence", 
    "_OnPetAnimationTriggered__petController", 
    "_OnPetAnimationTriggered__subscribe", 
    "_OnPetAnimationTriggered__unsubscribe", 
    "_onTrigger", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__onPetSequence

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered._onTrigger

- Kind: method
- Signature: (self, trigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

### visual_script_client.pet_system_blocks.OnPetAnimationTriggered.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetAnimationTriggered"
}

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnPetCanInteractInHangarStateChanged__petController", 
    "_execute", 
    "_onUpdateCanInteractInHangar", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged"
}

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged._onUpdateCanInteractInHangar

- Kind: method
- Signature: (self, canInteract)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged"
}

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged"
}

### visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged"
}

### visual_script_client.pet_system_blocks.OnPetObjectHover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnPetObjectHover._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetObjectHover"
}

### visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnPetStaticTriggerChanged__petController", 
    "_onUpdatePetStaticTrigger", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged._onUpdatePetStaticTrigger

- Kind: method
- Signature: (self, staticTrigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged"
}

### visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged"
}

### visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged"
}

### visual_script_client.pet_system_blocks.OnPetStorageOpen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnPetStorageOpen__petController", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnPetStorageOpen._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnPetStorageOpen"
}

### visual_script_client.pet_system_blocks.OnStateChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnStateChanged__petController", 
    "_onUpdatePetState", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnStateChanged._onUpdatePetState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnStateChanged"
}

### visual_script_client.pet_system_blocks.OnStateChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnStateChanged"
}

### visual_script_client.pet_system_blocks.OnStateChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnStateChanged"
}

### visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnStorageStaticTriggerChanged__petController", 
    "_onUpdateStorageStaticTrigger", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged._onUpdateStorageStaticTrigger

- Kind: method
- Signature: (self, staticTrigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged"
}

### visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged"
}

### visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged"
}

### visual_script_client.pet_system_blocks.OnSynergyChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnSynergyChanged__petController", 
    "_onUpdatePetSynergy", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.pet_system_blocks.PetSystemMeta"
  ]
}

### visual_script_client.pet_system_blocks.OnSynergyChanged._onUpdatePetSynergy

- Kind: method
- Signature: (self, synergy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnSynergyChanged"
}

### visual_script_client.pet_system_blocks.OnSynergyChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnSynergyChanged"
}

### visual_script_client.pet_system_blocks.OnSynergyChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.OnSynergyChanged"
}

### visual_script_client.pet_system_blocks.PetHangarObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PET", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.PetStateBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BASIC", 
    "CALM", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.PetStaticTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFK", 
    "EVENT", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.PetStaticTriggerEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetStaticTriggerEnum"
}

### visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetStaticTriggerEnum"
}

### visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetStaticTriggerEnum"
}

### visual_script_client.pet_system_blocks.PetSystemMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.pet_system_blocks.PetSystemMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetSystemMeta"
}

### visual_script_client.pet_system_blocks.PetSystemMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetSystemMeta"
}

### visual_script_client.pet_system_blocks.PetSystemMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetSystemMeta"
}

### visual_script_client.pet_system_blocks.PetSystemMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetSystemMeta"
}

### visual_script_client.pet_system_blocks.PetTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "FIRST_CLICK", 
    "FROM_EVENT_SCREEN", 
    "FROM_STORAGE", 
    "LOGIN", 
    "MEDAL", 
    "PBH_HIGHLIGHT", 
    "TO_EVENT_SCREEN", 
    "TO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.PetTriggerEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "nameToIndex", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.pet_system_blocks.PetTriggerEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

### visual_script_client.pet_system_blocks.PetTriggerEnum.nameToIndex

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

### visual_script_client.pet_system_blocks.PetTriggerEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

### visual_script_client.pet_system_blocks.PetTriggerEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

### visual_script_client.pet_system_blocks.PetTriggerEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.PetTriggerEnum"
}

### visual_script_client.pet_system_blocks.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.StorageStaticTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLED", 
    "EMPTY", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.StorageStaticTriggerEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.StorageStaticTriggerEnum"
}

### visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.StorageStaticTriggerEnum"
}

### visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.StorageStaticTriggerEnum"
}

### visual_script_client.pet_system_blocks.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pet_system_blocks.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

### visual_script_client.pet_system_blocks.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

### visual_script_client.pet_system_blocks.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

### visual_script_client.pet_system_blocks.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

### visual_script_client.pet_system_blocks.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pet_system_blocks.VScriptEnum"
}

### visual_script_client.pet_system_blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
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

- visual_script_client.pet_system_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.AnimationStateNameEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.AnimationStateNameEnum.nameToIndex (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.AnimationStateNameEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.AnimationStateNameEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.pet_system_blocks.AnimationStateName — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — DECLARES_METHOD → visual_script_client.pet_system_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetIsFirstClickAvailable — DECLARES_METHOD → visual_script_client.pet_system_blocks.GetIsFirstClickAvailable._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.GetIsFirstClickAvailable — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetIsFirstClickAvailable — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetPetState — DECLARES_METHOD → visual_script_client.pet_system_blocks.GetPetState._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.GetPetState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetPetState — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetPetStaticTrigger — DECLARES_METHOD → visual_script_client.pet_system_blocks.GetPetStaticTrigger._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.GetPetStaticTrigger — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetPetStaticTrigger — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetStorageStaticTrigger — DECLARES_METHOD → visual_script_client.pet_system_blocks.GetStorageStaticTrigger._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.GetStorageStaticTrigger — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetStorageStaticTrigger — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetSynergy — DECLARES_METHOD → visual_script_client.pet_system_blocks.GetSynergy._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.GetSynergy — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.GetSynergy — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.IsInPetFullscreenEventView — DECLARES_METHOD → visual_script_client.pet_system_blocks.IsInPetFullscreenEventView._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.IsInPetFullscreenEventView — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.IsInPetFullscreenEventView — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.IsInPetStorageView — DECLARES_METHOD → visual_script_client.pet_system_blocks.IsInPetStorageView._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.IsInPetStorageView — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.IsInPetStorageView — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.Meta — DECLARES_METHOD → visual_script_client.pet_system_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta — DECLARES_METHOD → visual_script_client.pet_system_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta — DECLARES_METHOD → visual_script_client.pet_system_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta — DECLARES_METHOD → visual_script_client.pet_system_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta — DECLARES_METHOD → visual_script_client.pet_system_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta — DECLARES_METHOD → visual_script_client.pet_system_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta — DECLARES_METHOD → visual_script_client.pet_system_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta — DECLARES_METHOD → visual_script_client.pet_system_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.pet_system_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnEventShow — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnEventShow._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnEventShow — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnEventShow — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnFirstClickSend — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnFirstClickSend._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnFirstClickSend — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnFirstClickSend — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__onPetSequence (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__subscribe (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetAnimationTriggered._OnPetAnimationTriggered__unsubscribe (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetAnimationTriggered._onTrigger (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetAnimationTriggered.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetAnimationTriggered.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetAnimationTriggered — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged._onUpdateCanInteractInHangar (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetCanInteractInHangarStateChanged — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetObjectHover — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetObjectHover._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetObjectHover — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetObjectHover — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged._onUpdatePetStaticTrigger (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetStaticTriggerChanged — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetStorageOpen — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnPetStorageOpen._execute (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnPetStorageOpen — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnPetStorageOpen — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnStateChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnStateChanged._onUpdatePetState (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStateChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnStateChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStateChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnStateChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStateChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnStateChanged — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged._onUpdateStorageStaticTrigger (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnStorageStaticTriggerChanged — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnSynergyChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnSynergyChanged._onUpdatePetSynergy (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnSynergyChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnSynergyChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnSynergyChanged — DECLARES_METHOD → visual_script_client.pet_system_blocks.OnSynergyChanged.onStartScript (Runtime class dictionary)
- visual_script_client.pet_system_blocks.OnSynergyChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pet_system_blocks.OnSynergyChanged — INHERITS → visual_script_client.pet_system_blocks.PetSystemMeta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetHangarObject — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetStateBehavior — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetStaticTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetStaticTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetStaticTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetStaticTriggerEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetStaticTriggerEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetStaticTrigger — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetSystemMeta — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetSystemMeta.blockAspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetSystemMeta — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetSystemMeta.blockCategory (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetSystemMeta — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetSystemMeta.blockColor (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetSystemMeta — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetSystemMeta.blockIcon (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetSystemMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetTriggerEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetTriggerEnum.nameToIndex (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetTriggerEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetTriggerEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.PetTriggerEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.PetTriggerEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.pet_system_blocks.PetTrigger — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.StorageStaticTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.StorageStaticTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.StorageStaticTriggerEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.StorageStaticTriggerEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.StorageStaticTriggerEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.pet_system_blocks.StorageStaticTrigger — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.pet_system_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.pet_system_blocks.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pet_system_blocks — IMPORTS → Event (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → GenericComponents (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → frameworks_common.state_machine (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → gui.Scaleform.lobby_entry (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → gui.impl.lobby.pet_system.states (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → gui.shared (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → gui.shared.events (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → skeletons (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → skeletons.gui.game_control (Runtime module namespace reference)
- visual_script_client.pet_system_blocks — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:01Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 146 relationships.
