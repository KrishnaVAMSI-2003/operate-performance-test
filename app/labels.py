import re

LABEL = re.compile(r"^(\w+\s?)*$")

DEFAULT_LABEL = "Standard shipping"
DEFAULT_LABEL_IS_VALID = bool(LABEL.match(DEFAULT_LABEL))
