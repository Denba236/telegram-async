"""
WebApp data validation utilities.
Provides HMAC-based validation for Telegram WebApp data.
"""

import hmac
import hashlib
import json
from typing import Optional, Dict, Any
from urllib.parse import parse_qsl


def validate_webapp_data(bot_token: str, init_data: str) -> bool:
    """
    Validate Telegram WebApp init data using HMAC-SHA256.

    Usage:
        if validate_webapp_data(bot.token, webapp_init_data):
            data = parse_webapp_data(webapp_init_data)
            user_id = data.get('user', {}).get('id')

    Args:
        bot_token: Bot token used to compute the secret key
        init_data: Raw initData string from Telegram.WebApp

    Returns:
        True if the data is valid
    """
    try:
        secret_key = hmac.new(
            b"WebAppData",
            bot_token.encode("utf-8"),
            hashlib.sha256
        ).digest()

        data_check_string, hash_value = _extract_hash(init_data)

        computed_hash = hmac.new(
            secret_key,
            data_check_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

        return computed_hash == hash_value
    except Exception:
        return False


def _extract_hash(init_data: str):
    """Split init_data into check string and hash."""
    params = dict(parse_qsl(init_data))
    hash_value = params.pop("hash", "")
    sorted_params = sorted(params.items())
    data_check_string = "\n".join(f"{k}={v}" for k, v in sorted_params)
    return data_check_string, hash_value


def parse_webapp_data(init_data: str) -> Dict[str, Any]:
    """
    Parse WebApp init data into a dictionary.

    Args:
        init_data: Raw initData string

    Returns:
        Parsed dictionary
    """
    result = {}
    params = dict(parse_qsl(init_data))
    for key, value in params.items():
        if key == "user":
            try:
                result[key] = json.loads(value)
            except json.JSONDecodeError:
                result[key] = value
        elif key == "receiver" and value:
            try:
                result[key] = json.loads(value)
            except json.JSONDecodeError:
                result[key] = value
        elif key == "chat" and value:
            try:
                result[key] = json.loads(value)
            except json.JSONDecodeError:
                result[key] = value
        else:
            result[key] = value
    return result


def get_webapp_user(init_data: str) -> Optional[Dict[str, Any]]:
    """Extract user data from WebApp init data."""
    data = parse_webapp_data(init_data)
    return data.get("user")
