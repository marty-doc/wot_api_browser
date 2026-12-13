# gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:21:24Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ChallengesFailModel", 
    "NotificationBaseModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getChallengeName", 
    "onClick", 
    "setChallengeName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel"
}

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel.getChallengeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel"
}

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel.setChallengeName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel"
}

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel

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

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel"
}

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel.getIsPopUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel"
}

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel.setIsPopUp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel.getChallengeName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel.setChallengeName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.ChallengesFailModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel.getIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel.setIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_fail_model.NotificationBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:49:16Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
