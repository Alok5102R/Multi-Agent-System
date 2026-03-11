from core.prompts import FEEDBACK_SYSTEM_PROMPT_DEV, FEEDBACK_SYSTEM_PROMPT_GENERAL
from core.prompts import INTENT_SYSTEM_PROMPT_DEV, INTENT_SYSTEM_PROMPT_GENERAL


def identify_prompt_via_agent_mode(agent_mode: str, agent_type: str):
    prompts = {
        "feedback_provider": {
            "dev": FEEDBACK_SYSTEM_PROMPT_DEV,
            "general": FEEDBACK_SYSTEM_PROMPT_GENERAL,
        },
        "intent_parser": {
            "dev": INTENT_SYSTEM_PROMPT_DEV,
            "general": INTENT_SYSTEM_PROMPT_GENERAL,
        },
    }
    return prompts.get(agent_type, {}).get(agent_mode.lower(), "You are a helpful assistant.")
