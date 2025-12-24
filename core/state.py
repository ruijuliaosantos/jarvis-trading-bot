from enum import Enum

class BotState(Enum):
    IDLE = "idle"
    SCANNING = "scanning"
    READY = "ready"
    EXECUTING = "executing"
    ERROR = "error"

current_state = BotState.IDLE