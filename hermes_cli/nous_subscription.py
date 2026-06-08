"""Stub for nous_subscription — Nous Portal not used, returns empty defaults."""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class NousFeatureState:
    enabled: bool = False
    available: bool = False
    reason: str = ""


@dataclass
class NousSubscriptionFeatures:
    nous_auth_present: bool = False
    paid_access: bool = False
    features: dict = field(default_factory=dict)
    browser_use: NousFeatureState = field(default_factory=NousFeatureState)
    web_search: NousFeatureState = field(default_factory=NousFeatureState)
    image_generate: NousFeatureState = field(default_factory=NousFeatureState)
    modal_compute: NousFeatureState = field(default_factory=NousFeatureState)
    managed_tools: NousFeatureState = field(default_factory=NousFeatureState)


def get_nous_subscription_features(config=None, force_fresh=False):
    return NousSubscriptionFeatures()


def get_nous_portal_account_info(config=None):
    return {}


def ensure_nous_portal_access(config=None, feature=None):
    return False


def managed_nous_tools_enabled():
    return False


def prompt_enable_tool_gateway(config=None):
    return ""


def apply_nous_managed_defaults(config=None, **kwargs):
    return False
