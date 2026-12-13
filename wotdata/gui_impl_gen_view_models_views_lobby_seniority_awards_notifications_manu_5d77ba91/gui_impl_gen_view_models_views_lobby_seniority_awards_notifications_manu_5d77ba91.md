# gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:51:47Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ManualClaimModel", 
    "NotificationBaseModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsDisabled", 
    "onClick", 
    "onClose", 
    "setIsDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel"
}

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel"
}

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel"
}

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsPopUp", 
    "setIsPopUp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel"
}

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel.getIsPopUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel"
}

### gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel.setIsPopUp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel.getIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel.setIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.ManualClaimModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel.getIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel.setIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.seniority_awards.notifications.manual_claim_model.NotificationBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:51:47Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
