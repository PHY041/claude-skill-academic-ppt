from .defense import DefenseTemplate
from .conference import ConferenceTemplate
from .seminar import SeminarTemplate
from .base_style import BaseTemplate, SlideBudget, SlideSpec

TEMPLATES = {
    "defense": DefenseTemplate,
    "conference": ConferenceTemplate,
    "seminar": SeminarTemplate,
}

__all__ = [
    "BaseTemplate", "SlideBudget", "SlideSpec",
    "DefenseTemplate", "ConferenceTemplate", "SeminarTemplate",
    "TEMPLATES",
]
