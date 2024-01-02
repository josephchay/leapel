# for python versions before 3.3

from core.effects.graphics import *
from core.effects.animations import *
from core.effects.audio import *
from core.effects.fx_manager import *


__all__ = graphics.__all__ + animations.__all__ + audio.__all__ + [
    'FXManager'
]
