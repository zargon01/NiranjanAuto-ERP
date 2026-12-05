RESERVED_ROLE_CODES = {"ADMIN", "MANAGER", "OPERATOR"}
BUILT_IN_ROLE_CODES = {"ADMIN", "MANAGER", "OPERATOR"}
CUSTOM_ROLE_CODE_FORBIDDEN = RESERVED_ROLE_CODES


def normalize_username(username: str) -> str:
    return username.strip().lower()


def is_reserved_role_code(code: str) -> bool:
    return code.upper() in CUSTOM_ROLE_CODE_FORBIDDEN


def role_code_is_valid(code: str) -> bool:
    return bool(code) and len(code) <= 64 and code.replace("_", "").isalnum()
